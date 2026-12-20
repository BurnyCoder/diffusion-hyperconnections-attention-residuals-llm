"""Frozen-checkpoint interventions. No optimizer, test panel or model selection.

Read-gate replacement design adapted from https://arxiv.org/html/2610.18407v1#S5.
"""

import logging
import time

import numpy as np
import torch
from safetensors.torch import load_file

from .analysis import interval
from .context import HOME, RESULTS, digest, now, read, write
from .engine import build, free
from .observer import Observer
from .score import Policy, score_windows
from .state import Sensors
from .train import locked, panel_tensor


def load_frozen(row):
    """Use only the final scheduled raw state and match the published evidence hash."""
    model_file = HOME / "models" / row["id"] / "model.safetensors"
    train = read(RESULTS / row["id"] / "train.json")
    plan = locked()
    if train["steps"] != plan["updates"] or digest(model_file) != train["weights"]["sha256"]:
        raise ValueError(f"Unverified final checkpoint for {row['id']}")
    model = build(row, plan["size"])
    model.load_state_dict(load_file(model_file))
    return model.eval(), train


def masked_roles(clean):
    """Each corrupted input has exactly 64 masks, with an independent fixed diagnostic stream."""
    rng = np.random.default_rng([2026, 137])
    mask = rng.permuted(np.broadcast_to(np.arange(128), clean.shape), axis=1) < 64
    return clean.masked_fill(torch.as_tensor(mask, device=clean.device), 4095)


def role_means(gates, masked):
    """Average visible and masked positions independently, for every layer and gate."""
    return torch.stack([gates[:, ~masked].mean(1), gates[:, masked].mean(1)], dim=1)


def role_gates(means, masked, condition):
    """Never use clean token identity to choose replacement gates."""
    if condition == "global":
        return means.mean(1)[:, None, None, :]
    if condition not in ("match", "swap"):
        raise ValueError(condition)
    return means[:, (masked if condition == "match" else ~masked).long()]


def paired_change(left, right):
    """Positive differences indicate higher NLL on the intervention than on its comparator."""
    delta = np.asarray(left) - np.asarray(right)
    return dict(mean=float(delta.mean()), ci=interval(delta), per_document=delta.tolist())


def routing_inputs(family, clean):
    """Keep the original row order and fixed corruption for the numerical replay."""
    inputs = masked_roles(clean)
    if family == "ar":
        inputs = torch.nn.functional.pad(clean[:, :-1], (1, 0), value=4094)
    if family == "block":
        inputs = torch.cat([inputs, clean], 1)
    return inputs


@torch.no_grad()
def routing(net, family, validation, swap):
    """Check that instrumentation leaves logits invariant before reporting mechanism statistics."""
    clean = validation[:192]
    inputs = routing_inputs(family, clean)
    trace = {}
    observed = net(inputs[:16], family, trace=trace)
    original = net(inputs[:16], family)
    torch.testing.assert_close(observed, original, atol=0, rtol=0)
    report = dict(instrumentation_max_abs=float((observed - original).abs().max()))
    for key in ("errors", "spread", "reads"):
        if key in trace:
            report[key] = torch.stack(trace[key]).cpu().tolist()
    if not swap:
        return report
    calibration = []
    for batch in inputs[:64].split(16):
        probe = {}
        net(batch, "masked", trace=probe, hidden_only=True)
        calibration.append(torch.stack(probe["gates"]))
    means = role_means(torch.cat(calibration, 1), inputs[:64] == 4095)
    report["means"] = means.cpu().tolist()
    losses = {}
    for name in ("intact", "global", "match", "swap"):
        scores = []
        for x, y in zip(inputs[64:192].split(16), clean[64:192].split(16), strict=True):
            masked = x == 4095
            substitute = None if name == "intact" else role_gates(means, masked, name)
            logits = net(x, "masked", gates=substitute)
            ce = -logits.log_softmax(-1).gather(-1, y.unsqueeze(-1)).squeeze(-1)
            scores.extend(((ce * masked).sum(1) / 64).cpu().tolist())
        losses[name] = scores
    report["masked_ce"] = {k: float(np.mean(v)) for k, v in losses.items()}
    report["per_document"] = losses
    report["effects"] = {k: paired_change(v, losses["intact"]) for k, v in losses.items() if k != "intact"}
    report["swap_minus_match"] = paired_change(losses["swap"], losses["match"])
    return report


def diagnose(row):
    """Keep the original validation score fixed. Reuse its token log probabilities for pairing."""
    from .evaluate import dump_records
    from .integrity import check_controls

    folder = RESULTS / row["id"]
    path = folder / "diagnostics.json"
    if path.exists():
        return read(path)
    monitor = Observer(row["id"])
    monitor.update("Verifying and loading frozen checkpoint")
    begun = time.monotonic()
    net, train = load_frozen(row)
    sensors = Sensors()
    final = train["validation"][-1]
    with np.load(folder / "validation" / f"{final['step']}.npz") as raw:
        reference = -raw["logp"].astype(float).mean(1)
    data = panel_tensor("validation")
    results = dict(utc=now(), checkpoint=train["weights"]["sha256"], intact=final["nll"], controls={})
    archive = []
    if net.mixers:
        monitor.update("Checking residual routing on validation stories")
        results["routing"] = routing(net, row["family"], data, "S" in row["extras"])
    for code, changes in {
        "D": ["no_stream", "no_depth"],
        "U": ["uniform"],
        "I": ["identity"],
        "X": ["copies", "average"],
    }.items():
        if code not in row["extras"]:
            continue
        for control in changes:
            monitor.update("Validation control · " + control.replace("_", " "))
            began = time.monotonic()
            policy = Policy(net, row["family"], 16, control=control)
            scored = score_windows(policy, data)
            archive.append(
                dict(
                    control=control,
                    logp=scored["logp"].tolist(),
                    predictions=scored["predictions"].tolist(),
                )
            )
            vector = -scored["logp"].astype(float).mean(1)
            results["controls"][control] = dict(
                nll=scored["nll"],
                accuracy=scored["accuracy"],
                delta=paired_change(vector, reference),
                seconds=time.monotonic() - began,
                sensors=sensors.sample(True),
            )
            logging.info(
                "%s intervention %s NLL %.5f, change %+.5f",
                row["id"],
                control,
                scored["nll"],
                scored["nll"] - final["nll"],
            )
            monitor.update(
                "Measured · " + control.replace("_", " "),
                scores={"Control NLL": scored["nll"], "Change": scored["nll"] - final["nll"]},
            )
            del policy
            free()
    results["seconds"] = time.monotonic() - begun
    if archive:
        path_scores = folder / "controls.jsonl.zst"
        dump_records(path_scores, archive)
        results["controls_sha256"] = digest(path_scores)
    check_controls(folder, train, results, data[:, 96:].cpu().numpy(), reference)
    write(path, results)
    monitor.update(
        "Validation controls complete",
        scores={k: v["delta"]["mean"] for k, v in results["controls"].items()},
    )
    return results
