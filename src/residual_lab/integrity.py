"""Recompute the reported validation metrics and training ledger without model execution.

Only frozen validation labels enter this audit. Scoring the held-out panels is a separate stage.
https://python-zstandard.readthedocs.io/en/latest/decompressor.html
https://numpy.org/doc/stable/reference/random/generator.html
"""

import argparse
import io
import json
import logging
import math
from itertools import islice

import numpy as np
import zstandard
from tokenizers import Tokenizer

from .context import CORPUS, HOME, RESULTS, RUNS, STUDY, digest, read, setup_log, write


def records(path):
    """Iterate linewise over the same compressed JSON format used by the public archives."""
    with path.open("rb") as stream, zstandard.ZstdDecompressor().stream_reader(stream) as data:
        with io.TextIOWrapper(data, encoding="utf-8") as text:
            for line in text:
                yield json.loads(line)


def require(value, message):
    """Preserve integrity checks even if Python is run with assertions disabled."""
    if not value:
        raise ValueError(message)


def same(measured, claimed, label):
    """Catch nonfinite scalars and changes greater than a double-precision reduction tolerance."""
    require(
        math.isfinite(measured) and math.isclose(measured, claimed, abs_tol=1e-10, rel_tol=1e-10),
        f"{label} mismatch, recomputed {measured} but report gives {claimed}",
    )


def check_panel(labels, predictions, logp, point):
    """Reconstruct equal-weight document loss, perplexity and top-one accuracy from individual tokens."""
    require(labels.ndim == 2 and labels.shape == predictions.shape == logp.shape, "Validation shape")
    require(
        np.issubdtype(predictions.dtype, np.integer)
        and predictions.min() >= 0
        and predictions.max() < STUDY["text_vocab"],
        "Invalid predicted text ID",
    )
    require(np.isfinite(logp).all() and (logp <= 0).all(), "Invalid log probability")
    correct = predictions == labels
    # A true token assigned more than half of all mass must be the unique argmax.
    require(not np.any((logp > math.log(0.5) + 1e-6) & ~correct), "Argmax contradicts probability")
    require(not np.any((logp < -math.log(STUDY["text_vocab"]) - 1e-5) & correct), "Impossible maximum")
    loss = -logp.astype(np.float64).mean(axis=1).mean().item()
    same(loss, point["nll"], "Loss")
    if "ppl" in point:
        same(math.exp(loss), point["ppl"], "Perplexity")
    same(correct.mean().item(), point["accuracy"], "Accuracy")
    return dict(correct=int(correct.sum()), scored=int(correct.size), nll=loss)


def check_change(delta, reported):
    """Recreate paired intervals in a single draw matrix, independently of the batched analysis."""
    data = np.asarray(delta, dtype=np.float64)
    require(data.ndim == 1 and np.isfinite(data).all(), "Nonfinite control effect")
    require(np.array_equal(data, reported["per_document"]), "Unpaired control documents")
    same(math.fsum(data) / len(data), reported["mean"], "Control change")
    rng = np.random.default_rng(STUDY["seeds_for_bootstrap"])
    indices = rng.integers(len(data), size=(STUDY["draws"], len(data)), dtype=np.int32)
    limits = np.quantile(np.take(data, indices).mean(1), [0.025, 0.975])
    for boundary, value in zip(limits, reported["ci"], strict=True):
        same(boundary, value, "Paired control interval")


def check_reconstruction(routing):
    """The reconstruction diagnostic excludes the calibration documents and uses its own target set."""
    scores = {k: np.asarray(v, dtype=float) for k, v in routing["per_document"].items()}
    require(set(scores) == {"intact", "match", "swap", "global"}, "Missing role replacement")
    for name, vec in scores.items():
        require(vec.shape == (128,) and (vec >= 0).all(), "Incorrect reconstruction panel")
        same(vec.mean(), routing["masked_ce"][name], "Reconstruction")
        if name != "intact":
            check_change(vec - scores["intact"], routing["effects"][name])
    check_change(scores["swap"] - scores["match"], routing["swap_minus_match"])


def check_controls(folder, train, result, labels, reference):
    """Recover every registered frozen intervention from the compressed prediction records."""
    row = train["row"]
    expected = {
        "hybrid": {"no_stream", "no_depth", "uniform", "identity"},
        "mhc": {"identity"},
        "attnres": {"uniform"},
        "msar": {"uniform", "copies", "average"},
        "standard": set(),
    }[row["residual"]]
    require(train["weights"]["sha256"] == result["checkpoint"], "Different control weights")
    require(set(result["controls"]) == expected, "Missing control")
    same(reference.mean(), result["intact"], "Intact reference")
    role_test = row["family"] == "masked" and row["residual"] in ("hybrid", "mhc")
    routing = result.get("routing", {})
    require(("masked_ce" in routing) == role_test, "Incorrect role diagnostic")
    if row["residual"] in ("hybrid", "mhc"):
        require(routing["instrumentation_max_abs"] == 0, "Instrumentation changed logits")
    if role_test:
        check_reconstruction(routing)
    if not expected:
        return
    archive = folder / "controls.jsonl.zst"
    require(digest(archive) == result["controls_sha256"], "Changed control scores")
    for item in records(archive):
        name = item["control"]
        require(name in expected, "Unknown or duplicate control")
        expected.remove(name)
        actual = result["controls"][name]
        logp = np.asarray(item["logp"], dtype=np.float64)
        check_panel(labels, np.asarray(item["predictions"]), logp, actual)
        check_change(-logp.mean(1) - reference, actual["delta"])
    require(not expected, "Incomplete control archive")


def target_count(row, step):
    """Regenerate only the first random draw, independent of the masking routine and token values."""
    family = row["family"]
    if family == "ar":
        return 64 * 128
    unit = {"masked": 128, "block": 16}[family]
    rng = np.random.default_rng([int(row["seed"]), step, unit, 341])
    return int(rng.integers(1, unit + 1, 64 * 128 // unit).sum())


def check_updates(events, row, horizon, stop=None):
    """Check all step numbers, LR values, target counts, finite gradients and processed token counts."""
    target = horizon if stop is None else stop
    warmup = math.ceil(horizon / 20)
    n = targets = processed = 0
    elapsed = 0.0
    previous_zero = False
    for n, event in enumerate(events, 1):
        require(n == event["step"], f"Out of order at update {n}")
        fields = ["objective", "qkv_grad_norm", "grad_norm", "lr", "seconds"]
        require(all(math.isfinite(event[k]) and event[k] >= 0 for k in fields), f"Invalid update {n}")
        require(
            event["seconds"] > 0 and event["microbatch"] in (1, 2, 4, 8, 16, 32, 64), "Update resources"
        )
        zero = event["qkv_grad_norm"] == 0
        require(not (previous_zero and zero), "Repeated zero shared gradients")
        previous_zero = zero
        scale = (
            n / warmup
            if n <= warmup
            else 0.1 + 0.9 * math.cos(math.pi * (n - warmup) / (2 * (horizon - warmup))) ** 2
        )
        same(STUDY["learning_rate"] * scale, event["lr"], "Learning rate")
        require(event["targets"] == target_count(row, n), f"Prediction target count at {n}")
        require(event["processed"] == 8192 * (2 if row["family"] == "block" else 1), f"Token count at {n}")
        elapsed += event["seconds"]
        targets += event["targets"]
        processed += event["processed"]
    require(n == target, f"Expected {target} updates and found {n}")
    return dict(steps=n, tokens=n * 8192, targets=targets, processed=processed, seconds=elapsed)


def interim_updates(run, stop):
    """Read only the saved prefix. A running trainer can continue writing later updates."""
    for start in range(1, stop + 1, 128):
        chunk = read(HOME / "metrics" / run / f"{start}.json")
        yield from islice(chunk, min(128, stop - start + 1))


def raw_arrays(folder, points):
    """Read local per-token PyTorch scoring outputs before they are compressed for release."""
    for p in points:
        with np.load(folder / "validation" / f"{p['step']}.npz", allow_pickle=False) as z:
            yield p["step"], z["logp"], z["predictions"]


def archived_arrays(folder):
    """Pair compressed public scores and predicted IDs by step. Refuse missing or duplicated records."""
    scores = records(folder / "validation.jsonl.zst")
    guesses = records(folder / "predictions.jsonl.zst")
    for a, b in zip(scores, guesses, strict=True):
        require(a["step"] == b["step"], "Validation archive order")
        yield a["step"], np.asarray(a["logp"]), np.asarray(b["predictions"])


def check_examples(folder, point, windows, tokenizer):
    """Check every sample against its original unseen suffix and byte-level text decoding."""
    examples = read(folder / "validation" / f"{point['step']}.json")
    require(len(examples) == 16 and examples[0] == point["example"], "Displayed validation sample")
    for example, row in zip(examples, windows[:16], strict=True):
        require(example["prompt_ids"] + example["reference_ids"] == row.tolist(), "Sample has wrong source")
        for kind, n in [("prompt", 96), ("reference", 32), ("output", 32)]:
            tokens = example[kind + "_ids"]
            require(
                len(tokens) == n and min(tokens) >= 0 and max(tokens) < STUDY["text_vocab"], "Sample IDs"
            )
            require(tokenizer.decode(tokens) == example[kind], "Sample decoding")
    return len(examples)


def audit(row, publish=False):
    """Check a live or finalized run. A finalized run can be rechecked from a reconstructed corpus."""
    run = row["id"]
    folder = RESULTS / run
    plan = read(RESULTS / "schedule.json")
    status = read(folder / "status.json")
    manifest = RESULTS / "data/manifest.json"
    require(digest(manifest) == plan["corpus"], "Changed corpus record")
    meta = read(manifest)
    for name in ("validation.npy", "tokenizer.json"):
        require(digest(CORPUS / name) == meta["artifacts"][name], "Validation input changed")
    windows = np.load(CORPUS / "validation.npy", allow_pickle=False)
    require(windows.shape == (meta["panels"]["validation"]["windows"], 128), "Validation documents")
    tokenizer = Tokenizer.from_file(str(CORPUS / "tokenizer.json"))
    points = status["panels"]
    stop = status["step"]
    total = plan["updates"]
    expected = [math.ceil(total * i / 20) for i in range(21)]
    require(status["run"] == run and status["total"] == total and 0 <= stop <= total, "Wrong run or step")
    require([p["step"] for p in points] == [k for k in expected if k <= stop], "Off-schedule validation")
    complete = (folder / "train.json").exists()
    if complete:
        train = read(folder / "train.json")
        require(train["row"] == row and train["identity"] == status["identity"], "Model identity")
        require(train["validation"] == points and stop == total, "Final validation metadata")
        updates = records(folder / "updates.jsonl.zst")
        predictions = folder / "predictions.jsonl.zst"
        if publish and not predictions.exists():
            from .evaluate import dump_records

            temp = predictions.with_suffix(".tmp")
            dump_records(
                temp, (dict(step=s, predictions=g.tolist()) for s, _, g in raw_arrays(folder, points))
            )
            temp.replace(predictions)
        arrays = archived_arrays(folder)
    else:
        require(not publish, "Can only publish finalized validation audits")
        updates = interim_updates(run, stop)
        arrays = raw_arrays(folder, points)
    recomputed = check_updates(updates, row, total, stop)
    if complete:
        for key, value in recomputed.items():
            same(value, train[key], key)
        same(recomputed["tokens"] / recomputed["seconds"], train["source_tps"], "Update throughput")
    results = []
    for p, (step, logp, pred) in zip(points, arrays, strict=True):
        require(p["step"] == step, "Wrong validation update")
        require("ppl" in p, "Validation perplexity missing")
        result = check_panel(windows[:, 96:], pred, logp, p)
        count = check_examples(folder, p, windows, tokenizer)
        results.append(dict(step=step, examples=count, **result))
    report = dict(
        run=run,
        identity=status["identity"],
        final=complete,
        ledger=recomputed,
        validation_sha256=meta["artifacts"]["validation.npy"],
        panels=results,
    )
    if complete:
        if (folder / "diagnostics.json").exists():
            check_controls(folder, train, read(folder / "diagnostics.json"), windows[:, 96:], -logp.mean(1))
        report["archives"] = {
            name: digest(folder / name)
            for name in ("updates.jsonl.zst", "validation.jsonl.zst", "predictions.jsonl.zst", "train.json")
        }
        if publish:
            write(folder / "integrity.json", report)
        elif (folder / "integrity.json").exists():
            require(read(folder / "integrity.json") == report, "Changed audit record")
    logging.info(
        "%s checked %d updates, %d validation panels, %d scores and %d complete samples",
        run,
        stop,
        len(results),
        sum(r["scored"] for r in results),
        sum(r["examples"] for r in results),
    )
    return report


def main():
    """Run offline with a single ID or all available runs. No new scores or weight loading."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", choices=[r["id"] for r in RUNS] + ["all"])
    args = parser.parse_args()
    setup_log("integrity")
    for row in RUNS:
        if args.run == row["id"] or (args.run == "all" and (RESULTS / row["id"] / "status.json").exists()):
            audit(row)


if __name__ == "__main__":
    main()
