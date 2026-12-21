"""Check the completion table without loading weights or relying on dashboard aggregates."""

import csv
from datetime import datetime
from math import fsum

import numpy as np
import pytest

from residual_lab.context import RESULTS, ROOT, read


def test_all_model_rows_match_frozen_runs_and_costs():
    """Verify the seed columns, actual model sizes, held-out scores and two distinct clocks."""
    from residual_lab.completed_models import completed_models

    data = read(ROOT / "docs/study.json")
    report = completed_models(data)
    with (ROOT / "config/runs.csv").open(encoding="utf-8-sig", newline="") as stream:
        roster = list(csv.DictReader(stream))
    seeds = read(ROOT / "config/study.json")["seed_order"]
    visited = []
    for family, design, ids, count, story, web, training, scoring in report["rows"]:
        names = ids.split(" / ")
        visited.extend(names)
        runs = [next(r for r in roster if r["id"] == name) for name in names]
        assert [int(r["seed"]) for r in runs] == seeds
        assert {r["family"] for r in runs} == {family.lower()}
        assert {r["residual"] for r in runs} == {design.lower().removeprefix("direct ")}
        train = [read(RESULTS / name / "train.json") for name in names]
        test = [read(RESULTS / name / "evaluation.json") for name in names]
        assert {f"{t['parameters']:,}" for t in train} == {count}
        for label, key in [(story, "test"), (web, "transfer")]:
            nll = [np.mean(t[key]["per_document"]) for t in test]
            assert label == f"{np.mean(nll):.5f} ± {np.std(nll, ddof=1):.5f}"
        assert training == f"{fsum(t['elapsed'] for t in train) / 60 / len(train):.2f}"
        assert scoring == f"{fsum(t['seconds'] for t in test) / 60 / len(test):.2f}"
    assert sorted(visited) == sorted(job["id"] for job in roster)
    first = read(RESULTS / roster[0]["id"] / "train.json")
    last = read(RESULTS / roster[-1]["id"] / "evaluation.json")
    until_start = datetime.fromisoformat(last["utc"]) - datetime.fromisoformat(first["started"])
    assert f"{(until_start.total_seconds() + last['seconds']) / 3600:.2f} h" in report["elapsed"]
    assert str(len(roster)) in report["status"]


def test_no_completed_table_for_unfinished_or_misaligned_checkpoints():
    """Withhold averages when any cell is missing and reject a mislabeled final record."""
    from residual_lab.completed_models import completed_models

    data = read(ROOT / "docs/study.json")
    row = data["runs"][-1]
    row["stage"] = "trained"
    assert not completed_models(data)
    row["stage"] = "evaluated"
    row["seed"] = data["runs"][0]["seed"]
    with pytest.raises(ValueError, match="registered"):
        completed_models(data)
    data["runs"].pop()
    assert not completed_models(data)


def test_all_editions_include_the_same_measured_results():
    """Keep the live snapshot, Markdown, model card and paper tied to one source."""
    from residual_lab.completed_models import completed_models
    from residual_lab.paper import html_table
    from residual_lab.publish import model_card
    from residual_lab.reports import table

    data = read(ROOT / "docs/study.json")
    report = completed_models(data)
    assert data["completed_models"] == report
    grid = table(report["rows"], report["columns"])
    paths = [
        "README.md",
        "reports/progress.md",
        "reports/runs.md",
        "reports/summary.md",
        "reports/experiments/experiments.md",
    ]
    for text in [model_card(data, "example"), *((ROOT / p).read_text(encoding="utf-8") for p in paths)]:
        assert text.count(grid) == 1
        assert report["elapsed"] in text and report["status"] in text
    html = (ROOT / "reports/paper.html").read_text(encoding="utf-8")
    assert html_table(report["columns"], report["rows"]) in html
    assert report["elapsed"] in html and report["status"] in html


def test_chat_checks_are_distinct_from_test_scores():
    """Recount browser agreements using token IDs and reveal order on the fixed prompt."""
    data = read(ROOT / "docs/study.json")
    checks = read(RESULTS / "browser-chat.json")["rows"]
    text = dict(data["highlights"])["Browser verification"]
    assert [r["id"] for r in checks] == [r["id"] for r in data["runs"]]
    matches = sum(r["top_matches"] for r in checks)
    replies = sum(r["ids"] == r["reference_ids"] and r["order"] == r["reference_order"] for r in checks)
    assert f"{matches} of {sum(r['rows'] for r in checks)}" in text
    assert f"{replies} of {len(checks)}" in text
    assert text in (ROOT / "reports/paper.html").read_text(encoding="utf-8")
    assert text in (ROOT / "README.md").read_text(encoding="utf-8")
