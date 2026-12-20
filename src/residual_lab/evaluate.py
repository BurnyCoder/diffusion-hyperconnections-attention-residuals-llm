"""Sealed held-out evaluation. All outputs have a frozen checkpoint and source-panel identity."""

import json
import logging
import math
import time
from collections import defaultdict

import numpy as np
import torch
import zstandard
from tokenizers import Tokenizer
from torch.nn import functional as F

from .analysis import interval, pair_summary
from .context import CORPUS, RESULTS, RUNS, STUDY, digest, now, read, write
from .corpus import verify
from .diagnose import load_frozen
from .engine import free
from .observer import Observer
from .scope import ACTIVE, CONTINUATION, CONTINUATION_HASH, POSTPONED, SCOPE_HASH, check_origin, manifest
from .score import Policy, score_windows
from .state import Sensors, fingerprint
from .train import locked, log_example, panel_tensor

SEAL = RESULTS / "frozen-checkpoints.json"


def seal(continuation=False):
    """Require the entire specified wave before opening its first held-out panel."""
    plan = locked()
    rows = CONTINUATION if continuation else ACTIVE
    target = RESULTS / manifest(rows[0]["id"])
    if continuation:
        check_origin(RESULTS)
        if not target.exists() and any((RESULTS / r["id"] / "evaluation.json").exists() for r in rows):
            raise ValueError("Continuation already scored before freeze")
    elif any(
        (RESULTS / name / file).exists()
        for name in POSTPONED
        for file in ("train.json", "status.json", "evaluation.json")
    ):
        raise ValueError("A postponed run has evidence outside this freeze")
    ids = {}
    for row in rows:
        path = RESULTS / row["id"] / "train.json"
        if path.exists():
            entry = read(path)
            if entry["steps"] != plan["updates"] or entry["row"] != row:
                raise ValueError("Incomplete checkpoint included in final comparison")
            ids[row["id"]] = entry["weights"]["sha256"]
    if len(ids) != len(rows):
        raise RuntimeError("Held-out set is sealed while the specified cohort is incomplete")
    if verify() != plan["corpus"]:
        raise ValueError("Data changed before evaluation")
    evidence = dict(checkpoints=ids, plan=fingerprint(plan), scope=SCOPE_HASH, postponed=sorted(POSTPONED))
    if continuation:
        evidence.update(scope=CONTINUATION_HASH, postponed=[], previous=digest(RESULTS / SEAL.name))
    if target.exists():
        old = read(target)
        if any(old.get(k) != v for k, v in evidence.items()):
            raise ValueError("Checkpoint set, scope or schedule changed after freeze")
    else:
        write(target, dict(utc=now(), **evidence))
    return ids


def dump_records(path, rows):
    """Use a compressed line stream for per-token evidence and examples."""
    with path.open("wb") as stream, zstandard.ZstdCompressor(level=7).stream_writer(stream) as compressed:
        for record in rows:
            compressed.write((json.dumps(record, separators=(",", ":"), allow_nan=False) + "\n").encode())


def panel_result(policy, data, split, path):
    """Keep the per-document loss correlated with row order for the paired bootstrap."""
    begin = time.monotonic()
    scored = score_windows(policy, data)
    dump_records(
        path,
        (
            dict(i=i, logp=logp.tolist(), order=order.tolist(), prediction=pred.tolist())
            for i, (logp, order, pred) in enumerate(
                zip(scored["logp"], scored["order"], scored["predictions"], strict=True)
            )
        ),
    )
    raw = -scored["logp"].astype(float).mean(1)
    report = dict(
        nll=scored["nll"],
        ppl=math.exp(scored["nll"]),
        accuracy=scored["accuracy"],
        ci=interval(raw),
        per_document=raw.tolist(),
        windows=len(data),
        manifest=read(RESULTS / "data/manifest.json")["panels"][split]["manifest"],
        seconds=time.monotonic() - begin,
    )
    if split == "transfer":
        ascii_losses = raw[[item["ascii"] for item in read(RESULTS / "data/transfer.json")]]
        report["ascii_n"] = len(ascii_losses)
        if len(ascii_losses):
            report["ascii_nll"] = float(ascii_losses.mean())
            report["ascii_ci"] = interval(ascii_losses)
    return report


@torch.no_grad()
def reasoning(net, family, path, monitor):
    """Score only the first answer position. Removed contexts use the same scores for both labels."""
    tokenizer = Tokenizer.from_file(str(CORPUS / "tokenizer.json"))
    questions = read(CORPUS / "questions.json")
    groups = defaultdict(list)
    for row in questions:
        row["scores"] = [None] * 3
        answers = [tokenizer.encode(s).ids[0] for s in row["answers"]]
        for j, text in enumerate(row["prompts"] + [row["removed"]]):
            ids = tokenizer.encode(text).ids
            groups[len(ids)].append((ids, answers, row, j, text))
    completed = 0
    for prefix, items in groups.items():
        for start in range(0, len(items), 16):
            chunk = items[start : start + 16]
            x = torch.tensor([v[0] for v in chunk], device="cuda")
            options = torch.tensor([v[1] for v in chunk], device="cuda")
            if family == "ar":
                logits = net(F.pad(x, (1, 0), value=4094), "ar", select=slice(-1, None))
            else:
                x = F.pad(x, (0, 16), value=4095)
                logits = net(
                    x, "prefix" if family == "block" else "masked", select=slice(prefix, prefix + 1)
                )
            scores = logits[:, 0].float().log_softmax(-1).gather(1, options)
            if not torch.isfinite(scores).all():
                raise FloatingPointError("Invalid reasoning scores")
            for (_, _, row, j, text), pair in zip(chunk, scores.tolist(), strict=True):
                row["scores"][j] = pair
                logging.info("Reasoning prompt=%r alternatives=%r logp=%r", text, row["answers"], pair)
                completed += 1
                monitor.reasoning(row, j, text, pair, completed, len(questions) * 3)
    result = summarize_questions(questions)
    dump_records(path, questions)
    return result


def summarize_questions(questions):
    """Keep condition wins separate from the input field named 'removed'. See reports/amendments.md."""
    for row in questions:
        row["wins"] = {}
    result = {}
    for task in ("recall", "deduction"):
        data = [row for row in questions if row["task"] == task]
        rng = np.random.default_rng([2026, 1 if task == "recall" else 2])
        for condition in ("intact", "removed", "coin"):
            correct = []
            for row in data:
                accuracy = []
                for j, label in enumerate(row["correct"]):
                    scores = row["scores"][j if condition == "intact" else 2]
                    win = (
                        rng.integers(2) == label
                        if condition == "coin"
                        else scores[label] > scores[1 - label]
                    )
                    accuracy.append(bool(win))
                row["wins"][condition] = accuracy
                correct.append(accuracy)
            result[f"{task}.{condition}"] = pair_summary(np.array(correct))
            if task == "deduction":
                # Descriptive template breakdown added before evaluating any model. Preserve the
                # exact original pair decisions, including the already drawn random choices.
                for change in ("location", "container"):
                    subset = [r["wins"][condition] for r in data if r["change"] == change]
                    result[f"deduction_{change}.{condition}"] = pair_summary(np.asarray(subset))
    return result


def repeat_fraction(tokens):
    """Fraction of contiguous four-token windows in a single continuation that repeat an earlier window."""
    grams = [tuple(tokens[j : j + 4]) for j in range(len(tokens) - 3)]
    return 1 - len(set(grams)) / len(grams)


def benchmark(net, family, examples, rule, batch, folder, sensors, monitor):
    """Five warmups and three complete synchronized repeats. Exclude logging and graph compilation."""
    tokenizer = Tokenizer.from_file(str(CORPUS / "tokenizer.json"))
    policy = Policy(net, family, batch, rule)
    phase = f"Generating · {rule} · batch {batch}"
    monitor.update(f"Preparing inference graphs · {rule} · batch {batch}")
    prompts = examples[:, :96].contiguous()
    if len(prompts) % batch:
        raise ValueError("Timing panel must have full batches")
    torch.cuda.manual_seed(97881)
    # Prepare shapes and capture separately from the five measured warmups.
    prep = policy.generate(prompts[:batch])
    for ids, prefix in zip(prep.tolist(), prompts[:batch].tolist(), strict=True):
        log_example(tokenizer, "graph setup", prefix, ids)
    torch.cuda.reset_peak_memory_stats()
    warm = []
    records = []
    times = []
    repeats = []
    for rep in range(-1, 3):
        torch.cuda.manual_seed(600000 + rep)
        chunks = prompts.split(batch)
        for i, prefix in enumerate(chunks[:5] if rep < 0 else chunks):
            torch.cuda.synchronize()
            begin = time.perf_counter()
            output = policy.generate(prefix)
            torch.cuda.synchronize()
            duration = time.perf_counter() - begin
            (warm if rep < 0 else times).append(duration)
            stats = sensors.sample()
            for j, (ids, ctx) in enumerate(zip(output.tolist(), prefix.tolist(), strict=True)):
                example = log_example(tokenizer, "generation", ctx, ids)
                if j == 0:
                    monitor.update(
                        phase,
                        immediate=False,
                        progress=f"Warmup {i + 1} / 5"
                        if rep < 0
                        else f"Repeat {rep + 1} / 3 · batch {i + 1} / {len(chunks)}",
                        sample=dict(
                            kind="Generated continuation",
                            prompt=example["prompt"],
                            output=example["output"],
                            reference=tokenizer.decode(examples[i * batch, 96:].tolist()),
                        ),
                        scores={"Batch seconds": duration, "Generated tok/s": batch * 32 / duration},
                        latest={"sensors": stats},
                    )
                repetition = repeat_fraction(ids)
                if rep >= 0:
                    repeats.append(repetition)
                records.append(
                    dict(
                        prompt_index=i * batch + j,
                        rep=rep,
                        batch_s=duration,
                        repeat4=repetition,
                        example=example,
                        sensors=stats,
                    )
                )
    dump_records(folder / f"generation-{rule}-{batch}.jsonl.zst", records)
    total = sum(times)
    return dict(
        batch=batch,
        rule=rule,
        warmup_s=warm,
        elapsed_s=total,
        mean_batch_s=float(np.mean(times)),
        p50_batch_s=float(np.median(times)),
        p90_batch_s=float(np.quantile(times, 0.9)),
        samples=len(times) * batch,
        tokens_per_second=len(times) * batch * 32 / total,
        repeat4=float(np.mean(repeats)),
        resources=sensors.sample(True),
        example=next(item["example"] for item in records if item["rep"] == 0),
    )


def evaluate(row):
    """No final result is public until all required panels for the checkpoint succeed."""
    run_id = row["id"]
    folder = RESULTS / run_id
    path = RESULTS / manifest(run_id)
    if row not in RUNS or not path.exists():
        raise ValueError("The evaluation set is sealed")
    freeze = read(path)
    continuation = row in CONTINUATION
    if list(freeze["checkpoints"]) != [r["id"] for r in (CONTINUATION if continuation else ACTIVE)]:
        raise ValueError("Wrong checkpoint roster")
    if freeze.get("scope") != (CONTINUATION_HASH if continuation else SCOPE_HASH):
        raise ValueError("Changed evaluation scope")
    if continuation and freeze["previous"] != digest(RESULTS / SEAL.name):
        raise ValueError("Original freeze changed")
    if (folder / "evaluation.json").exists():
        return read(folder / "evaluation.json")
    plan = locked()
    if freeze["plan"] != fingerprint(plan):
        raise ValueError("Changed evaluation plan")
    monitor = Observer(run_id)
    monitor.update("Verifying and loading final weights")
    net, train = load_frozen(row)
    if train["weights"]["sha256"] != freeze["checkpoints"][run_id]:
        raise ValueError("Checkpoint changed after freeze")
    family = row["family"]
    sensors = Sensors()
    started = time.monotonic()
    result = dict(utc=now(), checkpoint=train["weights"]["sha256"], generation=[], policies={})
    scorer = Policy(net, family, 16)
    story = panel_tensor("test")
    for name, panel in [("test", story), ("transfer", panel_tensor("transfer"))]:
        monitor.update(f"Scoring {name} panel", progress=f"{len(panel)} fixed windows")
        result[name] = panel_result(scorer, panel, name, folder / f"{name}.jsonl.zst")
        monitor.update(
            f"Scored {name} panel",
            scores={"NLL": result[name]["nll"], "Accuracy %": result[name]["accuracy"] * 100},
        )
        logging.info("%s %s %.6f nats/token", run_id, name, result[name]["nll"])
    del scorer
    free()
    result["reasoning"] = reasoning(net, family, folder / "reasoning.jsonl.zst", monitor)
    generation = story[: STUDY["sampling_prompts"]]
    for rule in ["left"] if family == "ar" else ["left", "confidence1", "confidence4"]:
        if rule != "left":
            monitor.update(f"Scoring reveal policy · {rule}")
            policy = Policy(net, family, 16, rule)
            result["policies"][rule] = panel_result(
                policy, generation, "test", folder / f"{rule}.jsonl.zst"
            )
            del policy
            free()
        else:
            losses = np.array(result["test"]["per_document"][: len(generation)])
            result["policies"][rule] = dict(
                windows=len(losses), nll=float(losses.mean()), ci=interval(losses)
            )
        for batch in (1, 8):
            result["generation"].append(
                benchmark(net, family, generation, rule, batch, folder, sensors, monitor)
            )
            free()
    result["seconds"] = time.monotonic() - started
    write(folder / "evaluation.json", result)
    monitor.update(
        "Evaluation complete",
        scores={"Story NLL": result["test"]["nll"], "Web NLL": result["transfer"]["nll"]},
    )
    return result
