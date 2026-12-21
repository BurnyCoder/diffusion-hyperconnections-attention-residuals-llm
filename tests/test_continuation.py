"""Check the disclosed continuation without training a model or accessing a test panel."""

import pytest

from residual_lab.context import RESULTS, RUNS, digest, read, write
from residual_lab.scope import ACTIVE, CONTINUATION, CONTINUATION_HASH, check_origin, manifest


def test_precommitted_roster_and_original_results():
    """Reject any change in order, coverage or protected first-wave artifacts."""
    check_origin(RESULTS)
    assert ACTIVE + CONTINUATION == RUNS
    assert len({r["id"] for r in RUNS}) == len(RUNS)
    assert {manifest(r["id"]) for r in ACTIVE} == {"frozen-checkpoints.json"}
    assert {manifest(r["id"]) for r in CONTINUATION} == {"continuation-checkpoints.json"}
    with pytest.raises(ValueError):
        manifest("T99")


def test_preflight_lineage():
    """Compare the archived source manifests to the actual training records in execution order."""
    original = read(RESULTS / "checks/before-msar.json")["source"]
    later = read(RESULTS / "verification.json")["source"]
    assert original == read(RESULTS / "schedule.json")["source"]
    assert {k for k in original.keys() | later.keys() if original.get(k) != later.get(k)} == {
        "state",
        "model",
        "residuals",
        "msar_gpu",
    }
    for row in RUNS:
        trained = read(RESULTS / row["id"] / "train.json")
        assert trained["row"] == row
        assert trained["source"] == (original if row["id"] == "T01" else later)


def test_protected_origin_requires_every_digest(tmp_path):
    """Missing or edited historical evidence must stop training."""
    with pytest.raises(ValueError, match="protected"):
        check_origin(tmp_path)
    write(tmp_path / "schedule.json", {"updates": 1})
    with pytest.raises(ValueError, match="protected"):
        check_origin(tmp_path)


def test_second_freeze_cannot_shrink_or_change(tmp_path, monkeypatch):
    """Prevent early scoring, selection, stale schedules and writes to the original freeze."""
    from residual_lab import evaluate

    monkeypatch.setattr(evaluate, "RESULTS", tmp_path)
    monkeypatch.setattr(evaluate, "check_origin", lambda root: None)
    monkeypatch.setattr(evaluate, "locked", lambda: dict(updates=10, corpus="fixed"))
    monkeypatch.setattr(evaluate, "verify", lambda: "fixed")
    first = tmp_path / "frozen-checkpoints.json"
    write(first, {"first": True})
    for row in CONTINUATION:
        if row == CONTINUATION[-1]:
            with pytest.raises(RuntimeError, match="incomplete"):
                evaluate.seal(continuation=True)
        path = tmp_path / row["id"] / "train.json"
        write(path, dict(row=row, steps=10, weights={"sha256": digest(first)}))
    assert evaluate.seal(continuation=True) == evaluate.seal(continuation=True)
    record = read(tmp_path / "continuation-checkpoints.json")
    assert record["previous"] == digest(first) and record["scope"] == CONTINUATION_HASH
    assert list(record["checkpoints"]) == [r["id"] for r in CONTINUATION]
    assert not record["postponed"] and read(first) == {"first": True}
    write(path, dict(row=row, steps=10, weights={"sha256": "0" * 64}))
    with pytest.raises(ValueError, match="freeze"):
        evaluate.seal(continuation=True)
