"""Check the user-directed freeze using synthetic weight digests and no model inference."""

import hashlib

import pytest

from residual_lab.compute import resources, seed_rows
from residual_lab.context import RUNS, read, write
from residual_lab.scope import ACTIVE, POSTPONED, SCOPE_HASH


def test_amendment_retains_the_original_order_and_training_design():
    """Only the seed-29 autoregressive jobs and the entire third seed are postponed."""
    assert [r["id"] for r in ACTIVE] == [r["id"] for r in RUNS[:25]]
    assert ACTIVE[-1]["id"] == "T24"
    assert POSTPONED == {
        r["id"] for r in RUNS if r["seed"] == "43" or (r["seed"] == "29" and r["family"] == "ar")
    }


def test_freeze_is_exact_and_irreversible_without_a_new_protocol(tmp_path, monkeypatch):
    """Reject missing, extra or changed runs, altered scope and changed panel manifests."""
    from residual_lab import evaluate

    monkeypatch.setattr(evaluate, "RESULTS", tmp_path)
    monkeypatch.setattr(evaluate, "SEAL", tmp_path / "frozen-checkpoints.json")
    plan = dict(updates=10, corpus="fixed", deadline=9999999999)
    monkeypatch.setattr(evaluate, "locked", lambda: plan)
    monkeypatch.setattr(evaluate, "verify", lambda: "fixed")
    expected = {}
    for row in ACTIVE:
        if row == ACTIVE[-1]:
            with pytest.raises(RuntimeError, match="incomplete"):
                evaluate.seal()
        name = row["id"]
        expected[name] = hashlib.sha256(name.encode()).hexdigest()
        write(tmp_path / name / "train.json", dict(row=row, steps=10, weights={"sha256": expected[name]}))
    assert not evaluate.SEAL.exists()
    assert evaluate.seal() == evaluate.seal() == expected
    locked = read(evaluate.SEAL)
    assert locked["scope"] == SCOPE_HASH and locked["postponed"] == sorted(POSTPONED)
    write(evaluate.SEAL, {**locked, "scope": "altered"})
    with pytest.raises(ValueError, match="freeze"):
        evaluate.seal()
    write(evaluate.SEAL, locked)
    with pytest.raises(ValueError, match="sealed"):
        evaluate.evaluate(RUNS[25])
    monkeypatch.setattr(evaluate, "verify", lambda: "different")
    with pytest.raises(ValueError, match="Data changed"):
        evaluate.seal()
    monkeypatch.setattr(evaluate, "verify", lambda: "fixed")
    write(tmp_path / "T20/train.json", read(tmp_path / "T24/train.json"))
    with pytest.raises(ValueError, match="postponed"):
        evaluate.seal()
    (tmp_path / "T20/train.json").unlink()
    record = read(tmp_path / "T24/train.json")
    write(tmp_path / "T24/train.json", {**record, "weights": {"sha256": "0" * 64}})
    with pytest.raises(ValueError, match="freeze"):
        evaluate.seal()


def test_no_forecast_or_timing_for_deferred_jobs():
    """Keep 45 design rows but price and schedule only the 25 included evaluations."""
    rows = []
    for job in RUNS:
        held = job["id"] in POSTPONED
        rows.append(
            dict(
                **job,
                stage="postponed" if held else "trained",
                step=None if held else 10,
                hours=None if held else 1,
            )
        )
    data = dict(runs=rows, updates=10)
    info = resources(data)
    assert info["total"] == 450 and info["updates"] == info["active_total"] == 250
    assert info["remaining"] == info["pilot_fallback"] == 0 and not info["hours_left"]
    assert info["evaluation"] == pytest.approx(sum(float(r["eval_minutes"]) for r in ACTIVE) / 60)
    assert [row[1] for row in seed_rows(data, info)] == ["15/15", "10/10", "—"]
    rows[0].update(stage="evaluated", eval_seconds=60)
    assert resources(data)["evaluation_timing"]["pending"] == len(ACTIVE) - 1
