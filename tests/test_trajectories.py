"""Threshold crossings use raw panel means, including later reversals, within one seed and family."""

import math

import pytest

from residual_lab.trajectories import trajectories


def row(style, *, seed=17, family="masked", losses=None, stage="trained", speed=1):
    """Use a monotone baseline with a late increase and deliberately unsmoothed alternatives."""
    if losses is None:
        losses = [2.4] * 18 + [1.95, 2.2, 2.0]
    return {
        "id": style,
        "residual": style,
        "family": family,
        "seed": seed,
        "stage": stage,
        "validation": [
            dict(step=math.ceil(i * 8192 / 20), elapsed=(i + 1) * speed, nll=loss)
            for i, loss in enumerate(losses)
        ],
    }


def panels(*records):
    return trajectories({"runs": list(records), "updates": 8192})


def test_first_observation_is_not_a_stopping_decision():
    hybrid = row("hybrid", losses=[2.6] * 15 + [2.0] + [2.1] * 5, speed=2)
    missed = row("attnres", losses=[2.000000001] * 21)
    (group,) = panels(row("standard"), hybrid, missed, row("mhc", stage="partial"))
    assert group["target"] == 2.0 and len(group["steps"]) == 21
    assert group["steps"][1] == 410
    methods = group["methods"]
    assert set(methods) == {"standard", "hybrid", "attnres"}
    assert methods["standard"]["first"] == 18
    assert methods["hybrid"]["gain"] == pytest.approx([-0.2] * 15 + [0.4, 0.3, 0.3, -0.15, 0.1, -0.1])
    assert methods["hybrid"]["first"] == 15
    assert methods["hybrid"]["elapsed"] == 32 and methods["standard"]["elapsed"] == 19
    assert methods["attnres"]["first"] is None and methods["attnres"]["elapsed"] is None


def test_baseline_must_match_seed_family_and_grid():
    assert not panels(row("hybrid"), row("standard", family="block"), row("standard", seed=29))
    for field, corrupt in [("elapsed", 0), ("nll", float("inf")), ("step", 8)]:
        other = row("msar")
        other["validation"][1][field] = corrupt
        with pytest.raises(ValueError):
            panels(row("standard"), other)
    other = row("hybrid")
    del other["validation"][1]
    with pytest.raises(ValueError):
        panels(row("standard"), other)
