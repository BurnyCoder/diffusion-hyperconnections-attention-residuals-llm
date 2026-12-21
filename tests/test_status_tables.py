"""Audit the shared progress and cost displays independently of any live trainer."""

import math

import pytest

from residual_lab.compute import resources, seed_rows
from residual_lab.context import RESULTS, ROOT, STUDY, read
from residual_lab.highlights import findings
from residual_lab.monitoring import matching_status
from residual_lab.publish import model_card


def test_sensors_match_the_exact_saved_progress():
    """A later validation or a different run must never inherit earlier measurements."""
    status = dict(run="T01", identity="first", step=512, total=2048, utc="t1")
    saved = dict(status, sensors={"power": 55})
    assert matching_status(status, saved) == {"power": 55}
    for key in status:
        assert not matching_status({**status, key: "changed"}, saved)
    assert not matching_status(status, {})


def test_attnres_has_matched_seeds_and_interval():
    effect = dict(mean=-0.002, ci=[-0.017, 0.012], by_seed={"17": -0.002})
    rows = dict(findings({"ar.B-A": effect}))
    assert "Autoregression (seed 17) −0.00200" in rows["AttnRes alone"].replace("-", "−")
    assert "0.01700 to +0.01200" in rows["AttnRes alone"]


def test_measurements_are_separate_from_remaining_time():
    """Unstarted jobs have no energy use and unfinished jobs keep their own progress."""
    common = dict(
        family="ar",
        residual="mhc",
        projected_min=90,
        eval_minutes=20,
        power=60,
        tps_seconds=1200,
    )
    jobs = [
        dict(**common, id="a", seed="17", stage="trained", step=100, hours=1.0),
        dict(**common, id="b", seed="29", stage="partial", step=75, hours=0.85),
        dict(**common, id="c", seed="43", stage="planned", step=None, hours=None),
    ]
    info = resources(dict(runs=jobs, updates=100))
    assert info["hours_left"] == {"b": 0.25, "c": 1.0}
    assert info["watt_hours"] == {"a": 20.0, "b": 20.0}
    assert info["kwh"] == pytest.approx(0.020)
    assert info["partial_kwh"] == pytest.approx(0.020)
    assert sum(info["hours_left"].values()) == info["remaining"]


def test_progress_costs_across_publications():
    """All active hours and seed totals must come from matching immutable run records."""
    data = read(ROOT / "docs/study.json")
    budget = data["budget"]
    assert budget == resources(data)
    assert math.isclose(sum(budget["seed_hours"].values()), budget["remaining"])
    assert [row[0] for row in seed_rows(data, budget)] == list(map(str, STUDY["seed_order"]))
    publications = [model_card(data, "example")]
    for name in (
        "README.md",
        "reports/compute.md",
        "reports/progress.md",
        "reports/summary.md",
        "reports/runs.md",
        "reports/experiments/experiments.md",
    ):
        publications.append((ROOT / name).read_text(encoding="utf-8"))
    for text in publications:
        assert "Training h left" in text
        assert "GPU Wh" in text
    for row in data["runs"]:
        name = row["id"]
        completed = row["stage"] in ("trained", "evaluated")
        assert (name in budget["hours_left"]) == (not completed and row["stage"] != "postponed")
        if not completed:
            continue
        training = read(RESULTS / name / "train.json")
        assert row["host_ram"] == training["host_ram_gib"]["peak"]
        if "power_w" in training:
            value = training["power_w"]["mean"] * training["seconds"] / 3600
            assert budget["watt_hours"][name] == pytest.approx(value)
            assert all(f"{value:.2f}" in text for text in publications)


def test_costs_of_the_two_freezes_use_actual_durations_and_dedicated_sensors():
    """Derive each total from the frozen IDs and receipts, independently of dashboard rows."""
    from residual_lab.compute import wave_costs

    data = read(ROOT / "docs/study.json")
    first, second = [
        list(read(RESULTS / path)["checkpoints"])
        for path in ("frozen-checkpoints.json", "continuation-checkpoints.json")
    ]
    report = wave_costs(data)
    for row, group in zip(report["rows"], [first, second, first + second], strict=True):
        jobs = [read(RESULTS / name / "train.json") for name in group]
        eval_seconds = sum(read(RESULTS / name / "evaluation.json")["seconds"] for name in group)
        seconds = sum(r["seconds"] for r in jobs)
        active = sum(r["elapsed"] for r in jobs)

        def weighted(field, jobs=jobs, seconds=seconds):
            return sum(r[field]["mean"] * r["seconds"] for r in jobs) / seconds

        assert row[1:] == [
            str(len(group)),
            f"{active / 3600:.2f}",
            f"{eval_seconds / 60:.2f}",
            f"{weighted('gpu_pct'):.1f}",
            f"{max(r['allocated_gib']['peak'] for r in jobs):.2f}",
            f"{max(r['device_gib']['peak'] for r in jobs):.2f}",
            f"{weighted('cpu_cores'):.2f}",
            f"{max(r['ram_gib']['peak'] for r in jobs):.2f}",
            f"{max(r['host_ram_gib']['peak'] for r in jobs):.2f}",
            f"{weighted('power_w') * seconds / 3_600_000:.3f}",
        ]
    data["runs"][-1]["stage"] = "trained"
    assert not wave_costs(data)
    data["runs"][-1].update(stage="evaluated", gpu=None, power=None, vram=None)
    assert wave_costs(data)["rows"][0] == report["rows"][0]
    for row in wave_costs(data)["rows"][1:]:
        assert row[4] == row[5] == row[-1] == "—"
    data["runs"].append(dict(id="T00", stage="planned"))
    assert not wave_costs(data)


def test_separate_intervals_for_objectives_and_interactions():
    """A positive estimate spanning zero must stay uncertain even if the secondary interval excludes it."""
    effects = {
        "D": dict(mean=0.02, ci=[-0.01, 0.04], by_seed={17: 0.02}),
        "block_D": dict(mean=0.03, ci=[0.01, 0.05], by_seed={17: 0.03}),
        "three_way": dict(mean=-0.01, ci=[-0.03, 0.04], by_seed={17: -0.01}),
    }
    text = dict(findings(effects))
    assert "uncertain" in text["Gain by objective"]
    assert "+0.03000" in text["Block comparison"]
    assert "−0.01000" in text["Three-way interaction"]
