"""Descriptive post-registration check of finite Sinkhorn balancing on frozen validation inputs.

Definitions and matrix products follow https://arxiv.org/html/2601.05732v1#S4.SS3.
The PyTorch reference uses https://docs.pytorch.org/docs/stable/generated/torch.logsumexp.html.
"""

import argparse
import logging
from unittest.mock import patch

import torch

from .context import RESULTS, RUNS, STUDY, read, setup_log, write


def compose(matrices):
    """Output at depth j is H_j times the previous streams. Keep a separate product per token."""
    product = matrices[0]
    for matrix in matrices[1:]:
        product = matrix @ product
    return product


def error_summary(matrices):
    """Summarize the worst column of each individual matrix before pooling across positions."""
    cols = (matrices.sum(-2) - 1).abs().amax(-1)
    quantiles = torch.quantile(
        cols.flatten().double(), cols.new_tensor([0.5, 0.95, 0.99], dtype=torch.float64)
    )
    return dict(
        row_max=float((matrices.sum(-1) - 1).abs().max()),
        column_max=float(cols.max()),
        median=float(quantiles[0]),
        p95=float(quantiles[1]),
        p99=float(quantiles[2]),
        **{"over_0.01": int((cols > 0.01).sum()), "over_0.1": int((cols > 0.1).sum())},
    )


def audit_matrices(scores, actual):
    """Keep inputs fixed while changing precision and the iteration count, without a new model score."""
    if scores.ndim != 5 or scores.shape != actual.shape or scores.shape[-2:] != (4, 4):
        raise ValueError("Expected sublayer, document, token and two stream axes")
    if not torch.isfinite(scores).all() or not torch.isfinite(actual).all() or (actual < 0).any():
        raise ValueError("Invalid mixing matrices")
    logs = scores.double()
    data = dict(
        count=scores.numel() // 16,
        shape=list(scores.shape),
        actual=error_summary(actual),
        product=error_summary(compose(actual.double())),
        score_range_max=float((logs.amax((-2, -1)) - logs.amin((-2, -1))).max()),
        reference={},
    )
    for cycle in range(1, 401):
        # The independent reference remains in log space even for tiny entries.
        logs = logs - logs.logsumexp(-2, keepdim=True)
        logs = logs - logs.logsumexp(-1, keepdim=True)
        if cycle in (STUDY["sinkhorn"], 100, 400):
            matrix = logs.exp()
            data["reference"][str(cycle)] = error_summary(matrix)
            if cycle == STUDY["sinkhorn"]:
                data["kernel_max_abs"] = float((matrix - actual.double()).abs().max())
                torch.testing.assert_close(matrix, actual.double(), atol=5e-6, rtol=2e-5)
    return data


@torch.no_grad()
def inspect_balance(row):
    """Replay the same instrumented batch and compare the archived per-sublayer maxima."""
    from . import kernels
    from .diagnose import load_frozen, routing_inputs
    from .train import panel_tensor

    folder = RESULTS / row["id"]
    diag = read(folder / "diagnostics.json")
    net, train = load_frozen(row)
    if train["weights"]["sha256"] != diag["checkpoint"] or not net.mixers:
        raise ValueError("No matching stream checkpoint")
    inputs = routing_inputs(row["family"], panel_tensor("validation")[:192])[:16]
    pairs = []
    kernel = kernels.sinkhorn

    def capture(scores):
        """Keep exactly the input and output tensors of each actual model call."""
        matrix = kernel(scores)
        pairs.append((scores.clone(), matrix.clone()))
        return matrix

    with patch.object(kernels, "sinkhorn", capture):
        hidden = net(inputs, row["family"], hidden_only=True)
    torch.testing.assert_close(hidden, net(inputs, row["family"], hidden_only=True), rtol=0, atol=0)
    scores, matrices = (torch.stack(seq) for seq in zip(*pairs, strict=True))
    errors = torch.stack([(matrices.sum(axis) - 1).abs().flatten(1).amax(1) for axis in (-1, -2)], dim=1)
    torch.testing.assert_close(errors.cpu(), torch.tensor(diag["routing"]["errors"]), rtol=0, atol=0)
    out = audit_matrices(scores, matrices)
    out.update(checkpoint=diag["checkpoint"], run=row["id"])
    path = folder / "balance.json"
    if path.exists() and read(path) != out:
        raise ValueError("Replayed numbers differ from the original audit")
    write(path, out)
    logging.info("%s frozen matrix check %s", row["id"], out)


def main():
    """Only final models with a completed routing panel may be inspected."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", choices=[r["id"] for r in RUNS if r["residual"] in ("hybrid", "mhc")])
    args = parser.parse_args()
    setup_log("balance")
    torch.set_num_threads(2)
    inspect_balance(next(r for r in RUNS if r["id"] == args.run))


if __name__ == "__main__":
    main()
