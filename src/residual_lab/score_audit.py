"""Check recorded held-out scores only after a completed, frozen evaluation.

No model calls. Source definitions are in reports/preregistration.md. Archive parsing uses
https://python-zstandard.readthedocs.io/en/latest/decompressor.html.
"""

import argparse
import logging
import math
from collections import Counter

import numpy as np
from tokenizers import Tokenizer

from .context import CORPUS, RESULTS, RUNS, STUDY, digest, read, setup_log, write
from .integrity import check_panel, records
from .numeric_checks import check_interval, require, same
from .scope import CONTINUATION_HASH, POSTPONED, SCOPE_HASH, manifest


def check_tokens(rows, labels, score, family, rule):
    """Match file order to panel order, then reproduce all token aggregates and uncertainty."""
    require(len(rows) == score["windows"] == len(labels), "Panel length")
    width = labels.shape[1]
    require([x["i"] for x in rows] == list(range(len(rows))), "Changed document order")
    order = np.asarray([x["order"] for x in rows])
    require(order.shape == labels.shape and np.issubdtype(order.dtype, np.integer), "Reveal dimensions")
    require((np.sort(order, axis=1) == np.arange(width)).all(), "Duplicated or missing target")
    if rule == "left":
        require((order == np.arange(width)).all(), "Left-to-right reveal order")
    if family == "block":
        require((order // STUDY["block"] == np.arange(width) // STUDY["block"]).all(), "Cross-block reveal")
    values = np.asarray([x["logp"] for x in rows], dtype=float)
    predictions = np.asarray([x["prediction"] for x in rows])
    reconstructed = check_panel(labels, predictions, values, score)
    losses = -values.mean(1)
    np.testing.assert_allclose(losses, score["per_document"], rtol=0, atol=1e-12)
    check_interval(losses, score["ci"])
    return reconstructed


def check_questions(original, rows, reported):
    """Rebuild paired and individual wins, including ties and the original matched control draws."""
    for expected, record in zip(original, rows, strict=True):
        require(expected == {k: record[k] for k in expected}, "Question or answer key changed")
    for task, seed in (("recall", 1), ("deduction", 2)):
        group = [q for q in rows if q["task"] == task]
        rng = np.random.default_rng([2026, seed])
        for item in group:
            scores = np.asarray(item["scores"])
            require(scores.shape == (3, 2) and np.isfinite(scores).all(), "Missing candidate scores")
            require((np.exp(scores).sum(1) <= 1.00001).all(), "Invalid candidate probabilities")
            labels = item["correct"]
            require(sorted(labels) == [0, 1], "Invalid paired answer")
            coin = [bool(rng.integers(2) == label) for label in labels]
            require(coin == item["wins"]["coin"], "Wrong random control")
            for mode in ("intact", "removed"):
                for j, label in enumerate(labels):
                    pair = scores[2 if mode == "removed" else j]
                    win = pair[label] > pair[1 - label]
                    require(win == item["wins"][mode][j], "Incorrect forced choice")
        subsets = {task: group}
        if task == "deduction":
            for k in ("location", "container"):
                subsets[f"{task}_{k}"] = [q for q in group if q["change"] == k]
        for name, subset in subsets.items():
            for mode in ("intact", "removed", "coin"):
                result = reported[f"{name}.{mode}"]
                wins = np.asarray([q["wins"][mode] for q in subset], dtype=int)
                require(len(subset) == result["pairs"], "Incorrect pair count")
                for key, vector in (("individual", wins.sum(1) / 2), ("both", wins.prod(1))):
                    same(vector.mean(), result[key], key)
                    check_interval(vector, result[key + "_ci"])


def check_generation(rows, prompts, entry, tokenizer):
    """Count each timed batch once, keeping warmup and repetitive generations visible."""
    batch = entry["batch"]
    require(len(prompts) % batch == 0 and len(prompts) >= 5 * batch, "Incomplete generation panel")
    cursor = iter(rows)
    warm, times, repeats = [], [], []
    for rep in (-1, 0, 1, 2):
        limit = 5 * batch if rep == -1 else len(prompts)
        for i in range(limit):
            item = next(cursor, None)
            require(
                item is not None and (item["prompt_index"], item["rep"]) == (i, rep), "Generation order"
            )
            duration = item["batch_s"]
            require(duration > 0 and math.isfinite(duration), "Invalid latency")
            timing = warm if rep == -1 else times
            if i % batch == 0:
                timing.append(duration)
            else:
                same(duration, timing[-1], "Inconsistent batch duration")
            example = item["example"]
            if rep == 0 and i == 0:
                require(example == entry["example"], "Changed displayed output")
            ids = example["output_ids"]
            require(example["prompt_ids"] == prompts[i].tolist(), "Changed generation prefix")
            require(len(ids) == 32 and all(0 <= x < STUDY["text_vocab"] for x in ids), "Generated IDs")
            for key in ("prompt", "output"):
                require(tokenizer.decode(example[key + "_ids"]) == example[key], "Sample decoding")
            grams = Counter(zip(ids, ids[1:], ids[2:], ids[3:], strict=False))
            fraction = sum(k - 1 for k in grams.values()) / (len(ids) - 3)
            same(fraction, item["repeat4"], "Repetition")
            if rep >= 0:
                repeats.append(fraction)
    require(next(cursor, None) is None and warm == entry["warmup_s"], "Timing panel size")
    require(len(repeats) == entry["samples"], "Generation sample count")
    total = math.fsum(times)
    for name, value in dict(
        elapsed_s=total,
        mean_batch_s=total / len(times),
        p50_batch_s=np.median(times),
        p90_batch_s=np.percentile(times, 90),
        tokens_per_second=32 * len(repeats) / total,
        repeat4=np.mean(repeats),
    ).items():
        same(value, entry[name], name)


def replay(row, evidence, force=False):
    """Bind the audit to archive checksums. A new clone can verify hashes before rebuilding the corpus."""
    from .state import fingerprint

    name = row["id"]
    root = RESULTS / name
    freeze = read(RESULTS / manifest(name))
    continuation = name in POSTPONED
    scope = CONTINUATION_HASH if continuation else SCOPE_HASH
    plan = read(RESULTS / "schedule.json")
    require(freeze["plan"] == fingerprint(plan), "Changed schedule after freeze")
    require(freeze.get("scope") == scope, "Changed evaluation scope")
    require(freeze["postponed"] == ([] if continuation else sorted(POSTPONED)), "Wrong cohort")
    if continuation:
        require(freeze["previous"] == digest(RESULTS / "frozen-checkpoints.json"), "First freeze")
    require(freeze["checkpoints"][name] == evidence["checkpoint"], "Weights changed after freeze")
    require(read(root / "evaluation.json") == evidence, "Evaluation summary changed")
    source = RESULTS / "data" / "manifest.json"
    require(digest(source) == plan["corpus"], "Changed inventory")
    indexes = read(source)
    policies = [rule for rule in evidence["policies"] if rule != "left"]
    files = ["test", "transfer", "reasoning", *policies]
    files.extend(f"generation-{e['rule']}-{e['batch']}" for e in evidence["generation"])
    archives = {base: root / (base + ".jsonl.zst") for base in files}
    hashes = {p.name: digest(p) for p in [root / "evaluation.json", *archives.values()]}
    stamp = dict(corpus=plan["corpus"], scope=scope, checkpoint=evidence["checkpoint"], archives=hashes)
    record = root / "score-check.json"
    if record.exists():
        require(read(record)["inputs"] == stamp, "Changed evaluation archive")
        if not force:
            return
    for part in ("test.npy", "transfer.npy", "tokenizer.json", "questions.json"):
        require(digest(CORPUS / part) == indexes["artifacts"][part], f"Changed input {part}")
    verified = {}
    n = STUDY["sampling_prompts"]
    stories = np.load(CORPUS / "test.npy", allow_pickle=False)
    for key in ("test", "transfer", *policies):
        panel = evidence["policies"][key] if key in policies else evidence[key]
        split = "transfer" if key == "transfer" else "test"
        meta = indexes["panels"][split]
        panel_path = RESULTS / "data" / (split + ".json")
        require(panel["manifest"] == meta["manifest"] == digest(panel_path), "Wrong panel inventory")
        windows = np.load(CORPUS / "transfer.npy", allow_pickle=False) if split == "transfer" else stories
        if key in policies:
            windows = windows[:n]
        verified[key] = check_tokens(
            list(records(archives[key])),
            windows[:, 96:],
            panel,
            row["family"],
            key if key in policies else "left",
        )
        if key == "transfer":
            selected = np.asarray(panel["per_document"])[[q["ascii"] for q in read(panel_path)]]
            require(len(selected) == panel["ascii_n"], "ASCII subset membership")
            if len(selected):
                same(selected.mean(), panel["ascii_nll"], "ASCII mean")
                check_interval(selected, panel["ascii_ci"])
    left = evidence["policies"]["left"]
    losses = np.asarray(evidence["test"]["per_document"][:n])
    require(len(losses) == left["windows"] == n, "Left-to-right sampling panel")
    same(losses.mean(), left["nll"], "Left-to-right policy loss")
    check_interval(losses, left["ci"])
    questions = read(CORPUS / "questions.json")
    check_questions(questions, list(records(archives["reasoning"])), evidence["reasoning"])
    tokenizer = Tokenizer.from_file(str(CORPUS / "tokenizer.json"))
    for entry in evidence["generation"]:
        key = f"generation-{entry['rule']}-{entry['batch']}"
        check_generation(records(archives[key]), stories[:n, :96], entry, tokenizer)
    report = dict(
        inputs=stamp, panels=verified, pairs=len(questions), timing_jobs=len(evidence["generation"])
    )
    if record.exists():
        require(read(record) == report, "Changed replay result")
    else:
        write(record, report)
    logging.info("%s checked archived likelihoods, order, pairs and generation timings", name)


def main():
    """Only reopen an existing evaluation for a frozen checkpoint, without running a model."""
    from .endpoints import validate_evaluation

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", choices=[r["id"] for r in RUNS] + ["all"])
    arg = parser.parse_args().run
    setup_log("score-audit")
    count = 0
    for row in RUNS:
        path = RESULTS / row["id"] / "evaluation.json"
        if path.exists() and arg in (row["id"], "all"):
            result = read(path)
            weights = read(path.with_name("train.json"))["weights"]["sha256"]
            validate_evaluation(result, weights, row["family"])
            replay(row, result, force=True)
            count += 1
    if not count:
        logging.info("No completed evaluations for this selection. No panels opened.")


if __name__ == "__main__":
    main()
