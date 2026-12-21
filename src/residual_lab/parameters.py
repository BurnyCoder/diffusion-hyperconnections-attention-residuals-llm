"""Reconcile training totals with the actual FP32 tensors, without allocating a model."""

import re
from collections import Counter
from math import prod

from safetensors import safe_open

from .art import LABELS
from .context import HOME, RESULTS, RUNS, digest, read, write

RECORD = RESULTS / "parameters.json"


def total(groups):
    """Count each stored scalar once, including the shared embedding."""
    return sum(g["copies"] * prod(g["shape"]) for g in groups)


def checkpoint(run):
    """Read only tensor headers after verifying the file against the training record.

    https://huggingface.co/docs/safetensors/metadata_parsing
    """
    train = read(RESULTS / run / "train.json")
    path = HOME / "models" / run / "model.safetensors"
    weights = train["weights"]
    if digest(path) != weights["sha256"]:
        raise ValueError(f"{run} weight digest mismatch")
    shapes = Counter()
    with safe_open(path, framework="numpy") as archive:
        for key in archive.keys():
            tensor = archive.get_slice(key)
            if tensor.get_dtype() != "F32":
                raise ValueError(f"{run} unexpected dtype for {key}")
            # Group repetitions over layers, retaining the distinct filter indices.
            name = re.sub(r"\.\d+\.", ".*.", key, count=1)
            shapes[name, tuple(tensor.get_shape())] += 1
    groups = [dict(name=name, shape=list(shape), copies=n) for (name, shape), n in sorted(shapes.items())]
    if total(groups) != train["parameters"]:
        raise ValueError(f"{run} stored tensor count differs from model.parameters()")
    return dict(id=run, sha256=weights["sha256"], tensors=groups)


def counts(rows=()):
    """Make the audited totals available to offline renders and check all completed runs."""
    sizes = {}
    for design, item in read(RECORD).items():
        run = item["id"]
        train = read(RESULTS / run / "train.json")
        weights = train["weights"]
        sizes[design] = total(item["tensors"])
        if (
            weights["residual"] != design
            or weights["sha256"] != item["sha256"]
            or train["parameters"] != sizes[design]
        ):
            raise ValueError(f"{run} invalid parameter reference")
    for row in rows:
        if row["parameters"] is not None and row["parameters"] != sizes[row["residual"]]:
            raise ValueError(f"{row['id']} parameter count differs from its reference")
    return sizes


def span(sizes):
    """Express millions with decimal units, keeping exact counts in every table."""
    return f"{min(sizes.values()) / 1e6:.2f}–{max(sizes.values()) / 1e6:.2f}M"


def summary(data, reports="reports/"):
    """Build the same comparison on the Hub, in the README and in reports."""
    from .reports import table

    sizes = data["sizes"]
    base = sizes["standard"]
    rows = []
    for design, n in sorted(sizes.items(), key=lambda pair: pair[1]):
        added = n - base
        rows.append(
            [
                LABELS[design],
                f"{n:,}",
                f"{added:+,}" if added else "0",
                f"{100 * added / base:+.2f}%" if added else "Baseline",
            ]
        )
    return (
        "## Model sizes\n\n"
        "A parameter is a number the model can learn. Each row gives the count for **one model**. "
        "The same design has the same size across masked diffusion, block diffusion, autoregression "
        "and all seeds. Each run trains its own weights.\n\n"
        + table(rows, ["Residual design", "Parameters", "Extra vs. standard", "Increase"])
        + "\n\nThe hybrid has more parameters than the standard model, so a gain could reflect "
        "the extra capacity as well as how the model uses it. "
        f"[How we counted tied weights]({reports}parameters.md) · [Run order]({reports}runs.md)"
    )


def publish(data):
    """Keep enough evidence in Git to reproduce each subtotal without downloading weights."""
    from .reports import HUB, REPORTS, save, table

    evidence = read(RECORD)
    blocks = []
    for design in sorted(evidence, key=data["sizes"].get):
        item = evidence[design]
        run = item["id"]
        rows = [
            [f"`{g['name']}`", " × ".join(map(str, g["shape"])), g["copies"], f"{total([g]):,}"]
            for g in item["tensors"]
        ]
        rows.append(["**Total**", "", "", f"**{data['sizes'][design]:,}**"])
        blocks.append(
            f"## {LABELS[design]} · {run}\n\n[Training record](../results/{run}/train.json) · "
            f"[Weight file]({HUB}/tree/main/checkpoints/{run})\n\n"
            + table(rows, ["Tensor group", "Shape", "Copies", "Parameters"])
        )
    embed = next(g for g in evidence["standard"]["tensors"] if g["name"] == "embed.weight")
    text = f"""# Parameter counts per model

The five designs span **{span(data["sizes"])} parameters**. Each table uses the first masked checkpoint of that design. The [builder](../src/residual_lab/engine.py) selects the same network for a given residual design regardless of the objective or seed. The [run matrix](../README.md#ordered-run-matrix) lists all {len(data["runs"])} runs and their recorded status.

The [training code](../src/residual_lab/train.py) sums the number of elements in [PyTorch model parameters](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.parameters). The [optimizer](../src/residual_lab/objective.py) includes every named parameter. The [Transformer](../src/residual_lab/model.py) reuses the text rows of the input embedding to predict the next token or fill a blank. Its {total([embed]):,} entries count once, including the input-only start and mask rows. The count excludes fixed position and attention buffers, gradients, cached activations and optimizer state.

For an independent check, we verify the SHA-256 digest of each reference checkpoint and sum the products of its [Safetensors dimensions](https://huggingface.co/docs/safetensors/metadata_parsing). The star in a name stands for repeated layer indices. All stored weight tensors use FP32. Count and memory usage are different measurements. See [training resources](progress.md).

Run `uv run reslab render` to rebuild these tables from the [shape inventory](../results/parameters.json) and check every completed training total. With the reference exports under `RESLAB_HOME/models/<ID>/model.safetensors`, `uv run python -m residual_lab.parameters` rebuilds that inventory. The [tests](../tests/test_parameters.py) compare every locally available trained checkpoint to its reference.
"""
    save(REPORTS / "parameters.md", text + "\n" + "\n\n".join(blocks))


if __name__ == "__main__":
    # Select one reference per design in the approved training order.
    entries = {}
    for row in RUNS:
        if row["residual"] not in entries:
            entries[row["residual"]] = checkpoint(row["id"])
    write(RECORD, entries)
