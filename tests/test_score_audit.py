"""Tamper with illustrative records only. These tests never open a study endpoint."""

from copy import deepcopy
from math import exp

import numpy as np
import pytest

from residual_lab.analysis import interval, pair_summary
from residual_lab.scope import POSTPONED, SCOPE_HASH
from residual_lab.score_audit import check_generation, check_questions, check_tokens


def token_records():
    """Both examples have the same accuracy but their per-document probabilities differ."""
    y = np.zeros((2, 32), dtype=int)
    rows = [
        dict(i=i, logp=[-v] * 32, prediction=y[i].tolist(), order=list(range(32)))
        for i, v in enumerate((0.2, 0.4))
    ]
    panel = dict(
        windows=2, nll=0.3, ppl=exp(0.3), accuracy=1.0, per_document=[0.2, 0.4], ci=interval([0.2, 0.4])
    )
    return rows, y, panel


def test_replay_tokens():
    rows, labels, score = token_records()
    assert check_tokens(rows, labels, score, "block", "left")["correct"] == 64
    for change in (
        dict(i=1),
        dict(logp=rows[1]["logp"]),
        dict(order=list(reversed(range(32)))),
        dict(prediction=[1] * 32),
    ):
        with pytest.raises(ValueError):
            check_tokens([{**rows[0], **change}, rows[1]], labels, score, "block", "left")
    with pytest.raises(ValueError):
        check_tokens(rows, labels, {**score, "ci": [0.3, 0.3]}, "masked", "left")


def test_policy_order():
    """Confidence changes order within a block. Crossing blocks or revealing a coordinate twice is illegal."""
    rows, labels, score = token_records()
    rows[0]["order"] = list(reversed(range(16))) + list(range(16, 32))
    check_tokens(rows, labels, score, "block", "confidence4")
    rows[0]["order"] = list(reversed(range(32)))
    check_tokens(rows, labels, score, "masked", "confidence1")
    with pytest.raises(ValueError):
        check_tokens(rows, labels, score, "block", "confidence4")
    rows[0]["order"][0] = 30
    with pytest.raises(ValueError):
        check_tokens(rows, labels, score, "masked", "confidence1")


def questions():
    """One strict tie, one perfect pair and deterministic reference guesses per task."""
    items, answers, reports = [], [], {}
    for task, seed in (("recall", 1), ("deduction", 2)):
        rng = np.random.default_rng([2026, seed])
        for i, k in enumerate(("location", "container")):
            item = dict(task=task, correct=[0, 1], pair=i, change=k, removed=f"Control prompt {task} {i}")
            items.append(item)
            answers.append(
                dict(
                    **item,
                    scores=[[-0.8, -1.1], [-1.2, -1.2 + i * 0.4], [-0.7, -1.2]],
                    wins=dict(
                        intact=[True, bool(i)],
                        removed=[True, False],
                        coin=[bool(rng.integers(2) == j) for j in range(2)],
                    ),
                )
            )
        for mode in ("intact", "removed", "coin"):
            reports[f"{task}.{mode}"] = pair_summary(np.asarray([x["wins"][mode] for x in answers[-2:]]))
            if task == "deduction":
                for x in answers[-2:]:
                    reports[f"{task}_{x['change']}.{mode}"] = pair_summary(np.asarray([x["wins"][mode]]))
    return items, answers, reports


def test_pair_replay():
    items, logged, reports = questions()
    check_questions(items, logged, reports)
    for field in ("intact", "coin", "removed"):
        corrupted = deepcopy(logged)
        corrupted[0]["wins"][field][1] = not corrupted[0]["wins"][field][1]
        with pytest.raises(ValueError):
            check_questions(items, corrupted, reports)
    wrong = deepcopy(reports)
    wrong["deduction_container.intact"]["both"] = 0
    with pytest.raises(ValueError):
        check_questions(items, logged, wrong)
    with pytest.raises(ValueError):
        check_questions(items, logged[::-1], reports)
    logged[0]["removed"] = "Changed the original control text"
    with pytest.raises(ValueError, match="Question or answer key"):
        check_questions(items, logged, reports)


def test_score_writer_keeps_the_control_prompt_and_all_decisions():
    """Run the actual summarizer on synthetic scores and replay the resulting records."""
    from residual_lab.evaluate import summarize_questions

    original, expected, reports = questions()
    scored = [{k: v for k, v in row.items() if k != "wins"} for row in expected]
    assert summarize_questions(scored) == reports
    assert scored == expected
    check_questions(original, scored, reports)


class ToyDecoder:
    def decode(self, ids):
        return "".join(str(x) for x in ids)


def test_control_recovery_requires_exact_log():
    """A missing or changed control log line cannot validate the repaired archive."""
    from residual_lab.question_recovery import restore

    class SameLength:
        def encode(self, text):
            return type("Encoding", (), {"ids": [0]})

    q = dict(prompts=["one", "two"], answers=["a", "b"], removed="neither", correct=[0, 1])
    archived = dict(
        q,
        scores=[[-2, -3], [-3, -2], [-3, -3]],
        intact=[True, True],
        removed=[False, False],
        coin=[False, True],
    )
    lines = [
        f"timeZ Reasoning prompt={text!r} alternatives={q['answers']!r} logp={values!r}"
        for text, values in zip(["one", "two", "neither"], archived["scores"], strict=True)
    ]
    result = restore([q], [archived], lines, SameLength())
    assert result[0]["removed"] == "neither" and result[0]["wins"]["removed"] == archived["removed"]
    for changed in [lines[:-1], lines[::-1], [*lines[:-1], lines[-1].replace("neither", "other")]]:
        with pytest.raises(ValueError, match="log mismatch"):
            restore([q], [archived], changed, SameLength())


def timing_fixture():
    """Two prompts share each batch time. The denominator must count it only once."""
    prompts = np.tile(np.arange(10, dtype=int)[:, None], (1, 96))
    rows = []
    for rep in range(-1, 3):
        for i, ids in enumerate(prompts):
            example = dict(
                prompt_ids=ids.tolist(), prompt=str(i) * 96, output_ids=[1] * 32, output="1" * 32
            )
            rows.append(
                dict(
                    rep=rep,
                    prompt_index=i,
                    batch_s=4.0 if rep < 0 else 1.0,
                    repeat4=28 / 29,
                    example=example,
                )
            )
    result = dict(
        batch=2,
        samples=30,
        warmup_s=[4.0] * 5,
        elapsed_s=15.0,
        mean_batch_s=1,
        p50_batch_s=1,
        p90_batch_s=1,
        tokens_per_second=64,
        repeat4=28 / 29,
        example=rows[10]["example"],
    )
    return rows, prompts, result


def test_generation_replay():
    records, prompts, result = timing_fixture()
    check_generation(records, prompts, result, ToyDecoder())
    for item in (dict(batch_s=0.1), dict(prompt_index=9), dict(repeat4=0), dict(rep=2)):
        altered = deepcopy(records)
        altered[21].update(item)
        assert altered[21] != records[21]
        with pytest.raises(ValueError):
            check_generation(altered, prompts, result, ToyDecoder())
    for incomplete in (records[:-1], records + records[-1:]):
        with pytest.raises(ValueError):
            check_generation(incomplete, prompts, result, ToyDecoder())
    with pytest.raises(ValueError):
        check_generation(records, prompts, {**result, "tokens_per_second": 32}, ToyDecoder())


def test_frozen_archive_round_trip(tmp_path, monkeypatch):
    """Run the full reader against a temporary corpus, then break the freeze and a sample archive."""
    from tokenizers import Tokenizer, models

    from residual_lab import score_audit
    from residual_lab.context import STUDY, digest, read, write
    from residual_lab.endpoints import validate_evaluation
    from residual_lab.evaluate import dump_records
    from residual_lab.state import fingerprint

    n = 40
    base = tmp_path / "results"
    local = tmp_path / "corpus"
    run = base / "toy"
    local.mkdir()
    run.mkdir(parents=True)
    monkeypatch.setattr(score_audit, "CORPUS", local)
    monkeypatch.setattr(score_audit, "RESULTS", base)
    monkeypatch.setattr(score_audit, "STUDY", {**STUDY, "sampling_prompts": n})
    row = dict(id="toy", family="masked")
    subjects, choices, reasoning = questions()
    tok = Tokenizer(models.WordLevel({"one": 0, "two": 1}))
    tok.save(str(local / "tokenizer.json"))
    write(local / "questions.json", subjects)
    dump_records(run / "reasoning.jsonl.zst", choices)
    meta = {}
    panel = dict(nll=0.25, accuracy=1.0, windows=n, ppl=exp(0.25), per_document=[0.25] * n, ci=[0.25, 0.25])
    for split in ("test", "transfer"):
        np.save(local / (split + ".npy"), np.zeros((n, 128), dtype=int))
        target = base / "data" / (split + ".json")
        write(target, [dict(i=i, ascii=i % 2 == 0) for i in range(n)])
        meta[split] = dict(manifest=digest(target), windows=n)
    for name in ("test", "transfer", "confidence1", "confidence4"):
        dump_records(
            run / (name + ".jsonl.zst"),
            [dict(i=i, logp=[-0.25] * 32, prediction=[0] * 32, order=list(range(32))) for i in range(n)],
        )
    manifest = base / "data/manifest.json"
    write(manifest, dict(artifacts={p.name: digest(p) for p in local.iterdir()}, panels=meta))
    plan = dict(corpus=digest(manifest))
    write(base / "schedule.json", plan)
    freeze = dict(
        checkpoints={"toy": "weights"},
        plan=fingerprint(plan),
        scope=SCOPE_HASH,
        postponed=sorted(POSTPONED),
    )
    write(base / "frozen-checkpoints.json", freeze)
    policies = {rule: {**panel, **meta["test"]} for rule in ("left", "confidence1", "confidence4")}
    example = dict(
        prompt_ids=[0] * 96, prompt=tok.decode([0] * 96), output_ids=[1] * 32, output=tok.decode([1] * 32)
    )
    generation = []
    for rule in policies:
        for batch in (1, 8):
            logs = [
                dict(prompt_index=i, rep=rep, batch_s=1.0, repeat4=28 / 29, example=example)
                for rep in range(-1, 3)
                for i in range(n if rep >= 0 else 5 * batch)
            ]
            dump_records(run / f"generation-{rule}-{batch}.jsonl.zst", logs)
            generation.append(
                dict(
                    rule=rule,
                    batch=batch,
                    samples=3 * n,
                    warmup_s=[1.0] * 5,
                    elapsed_s=3 * n / batch,
                    mean_batch_s=1,
                    p50_batch_s=1,
                    p90_batch_s=1,
                    tokens_per_second=32 * batch,
                    repeat4=28 / 29,
                    example=example,
                )
            )
    transfer = dict(**{**panel, **meta["transfer"]}, ascii_n=n // 2, ascii_nll=0.25, ascii_ci=[0.25, 0.25])
    report = dict(
        checkpoint="weights",
        test=policies["left"],
        transfer=transfer,
        policies=policies,
        reasoning=reasoning,
        generation=generation,
    )
    write(run / "evaluation.json", report)
    validate_evaluation(report, "weights", "masked")
    score_audit.replay(row, report)
    assert read(run / "score-check.json")["timing_jobs"] == 6
    score_audit.replay(row, report, force=True)
    write(base / "frozen-checkpoints.json", {**freeze, "plan": "unregistered"})
    with pytest.raises(ValueError, match="schedule"):
        score_audit.replay(row, report)
    write(base / "frozen-checkpoints.json", {**freeze, "scope": "different"})
    with pytest.raises(ValueError, match="scope"):
        score_audit.replay(row, report)
    write(base / "frozen-checkpoints.json", freeze)
    dump_records(run / "generation-left-1.jsonl.zst", [])
    with pytest.raises(ValueError, match="archive"):
        score_audit.replay(row, report)
