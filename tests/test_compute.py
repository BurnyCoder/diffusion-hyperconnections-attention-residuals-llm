"""Check both forecast assumptions, missing power, overlap and the watt-hour conversion."""

import math

import pytest

from residual_lab.compute import resources
from residual_lab.context import RESULTS, ROOT, read
from residual_lab.evaluation_time import timing_text
from residual_lab.integrity import records


def test_update_energy_matches_the_published_sensor_series():
    """Reconstruct run-level watts from archived samples before combining them into energy."""
    snapshot = read(ROOT / "docs/study.json")
    budget = read(RESULTS / "compute.json")
    assert snapshot["budget"] == budget == resources(snapshot)
    observed, joules = 0, 0
    for row in snapshot["runs"]:
        if row["stage"] not in ("trained", "evaluated"):
            continue
        seconds = weight = duration = 0.0
        for point in records(RESULTS / row["id"] / "updates.jsonl.zst"):
            dt = point["seconds"]
            seconds += dt
            power = point["sensors"].get("power_w")
            if power is not None:
                duration += dt
                weight += dt * power
        if duration:
            observed += 1
            joules += seconds * weight / duration
    assert budget["observed"] == observed
    if observed:
        assert math.isclose(joules / 3_600_000, budget["kwh"])
    else:
        assert budget["kwh"] is None


def job(family, seed, name="hybrid", hours=None, step=None, stage="planned"):
    """Build a training budget row with deliberately different planning and observed times."""
    return dict(
        id=family + str(seed) + name,
        seed=str(seed),
        family=family,
        residual=name,
        hours=hours,
        step=step,
        stage=stage,
        projected_min=180,
        eval_minutes=60,
        tps_seconds=1800,
        power=50,
    )


def test_two_forecasts_and_energy():
    """Unobserved AR has the same assumed speed as masked. Matched observations take precedence."""
    jobs = [
        job("masked", 17, hours=1, step=100, stage="trained"),
        job("block", 17, hours=2, step=100, stage="evaluated"),
        job("ar", 17, hours=0.25, step=50, stage="partial"),
        job("masked", 29),
        job("block", 29),
        job("ar", 29),
    ]
    info = resources(dict(runs=jobs, updates=100))
    assert info["seed_hours"] == {"17": pytest.approx(0.25), "29": pytest.approx(3.5)}
    assert info["remaining"] == pytest.approx(3.75)
    assert info["pilot_fallback"] == pytest.approx(7.5)
    assert info["evaluation"] == 5
    assert info["active"] == 3
    assert info["updates"] == 250 and info["total"] == 600
    assert info["kwh"] == pytest.approx(0.05)
    assert info["observed"] == 2
    assert "evaluation_timing" not in info


def test_evaluation_time_preserves_the_original_allowance_and_matches_both_factors():
    """Only reuse durations from the same objective and residual design on a different seed."""
    jobs = [
        job("masked", 17, hours=1, step=100, stage="evaluated"),
        job("masked", 29, hours=1, step=100, stage="evaluated"),
        job("masked", 43, hours=1, step=100, stage="trained"),
        job("block", 43, hours=1, step=100, stage="trained"),
        job("masked", 43, "msar", hours=1, step=100, stage="trained"),
    ]
    jobs[0].update(eval_started="2026-12-20T23:56:00+00:00", eval_seconds=180)
    jobs[1].update(eval_started="2026-12-21T00:01:00+00:00", eval_seconds=300)
    info = resources(dict(runs=jobs, updates=100))
    assert info["evaluation"] == 3
    timing = info["evaluation_timing"]
    assert timing["measured_min"] == 8
    assert timing["matched_min"] == {"masked43hybrid": 4}
    assert timing["fallback_min"] == 120
    assert timing["median_gap_min"] == 2
    assert timing["pending"] == 3
    # From the next start, there are only two further between-evaluation gaps.
    assert timing["queue_min"] == 128
    text = timing_text(timing)
    assert "8.0 min" in text and "124.0 min" in text and "1 of 3" in text and "2.13 h" in text


def test_evaluation_time_handles_no_data_one_job_and_completion():
    """Never use training gaps, backfill missing times or predict another publication after completion."""
    first = job("masked", 17, hours=1, step=100, stage="evaluated")
    first.update(eval_seconds=90, eval_started="2026-12-20T10:01:00+00:00")
    second = job("masked", 29, hours=1, step=100, stage="trained")
    third = job("masked", 43, hours=1, step=100, stage="trained")
    all_jobs = dict(runs=[first, second, third], updates=100)
    timing = resources(all_jobs)["evaluation_timing"]
    assert timing["median_gap_min"] is None and timing["queue_min"] is None
    assert timing["fallback_min"] == 0
    assert resources(dict(runs=[first, second], updates=100))["evaluation_timing"]["queue_min"] == 1.5
    done = resources(dict(runs=[first], updates=100))["evaluation_timing"]
    assert done["pending"] == done["queue_min"] == 0
    assert "remain" not in timing_text(done)
    second.update(stage="evaluated", eval_seconds=90, eval_started="2026-12-20T10:01:10+00:00")
    assert resources(all_jobs)["evaluation_timing"]["median_gap_min"] is None
    second["eval_seconds"] = None
    assert "evaluation_timing" not in resources(all_jobs)


def test_training_gaps_and_energy_use_only_matched_finished_runs():
    """Include between-run time once. A partial checkpoint cannot supply its own energy rate."""
    jobs = [
        job("masked", 17, hours=1, step=100, stage="trained"),
        job("block", 17, hours=2, step=100, stage="trained"),
        job("masked", 29, hours=1, step=100, stage="trained"),
        job("block", 29, hours=1, step=50, stage="partial"),
        job("masked", 43),
        job("block", 43),
    ]
    for r, start, end in zip(
        jobs[:3], ("01:00", "02:05", "04:20"), ("02:00", "04:05", "05:20"), strict=True
    ):
        r.update(started=f"2026-12-20T{start}:00Z", exported=f"2026-12-20T{end}:00Z")
    jobs[3]["power"] = 100
    info = resources(dict(runs=jobs, updates=100))
    assert info["gap_minutes"] == [5, 15]
    assert info["median_gap"] == 10
    assert info["queue_hours"] == pytest.approx(4 + 20 / 60)
    assert info["forecast_kwh"] == pytest.approx((0.5 + 1 + 1) * 0.025)
    # No power forecast until every pending design has at least one matched observation.
    jobs.append(job("ar", 43))
    assert resources(dict(runs=jobs, updates=100))["forecast_kwh"] is None
    # The final model has no additional handoff before its export.
    last = resources(dict(runs=jobs[:4], updates=100))
    assert last["queue_hours"] == 1
    done = resources(dict(runs=jobs[:3], updates=100))
    assert done["queue_hours"] == 0
    assert done["forecast_kwh"] == 0


def test_cross_family_is_an_explicit_fallback():
    """A first block measurement can scale a different residual design, not replace actual data."""
    jobs = [
        job("masked", 17, hours=1, step=100, stage="trained"),
        job("block", 17, hours=2, step=100, stage="trained"),
        job("masked", 17, name="mhc", hours=0.4, step=100, stage="trained"),
        job("block", 17, name="mhc", hours=0.8, step=10, stage="partial"),
        job("ar", 17, name="mhc"),
    ]
    for job_record in jobs:
        job_record["power"] = None
    info = resources(dict(runs=jobs, updates=100))
    assert info["remaining"] == pytest.approx(0.8 * 0.9 + 0.4)
    assert info["kwh"] is None and info["observed"] == 0
    assert info["updates"] == 310
    empty = resources(dict(runs=[job("masked", 17)], updates=None))
    assert empty["total"] is None and empty["remaining"] == 3
