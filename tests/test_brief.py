"""Distinguish measured hardware, a prior-seed scenario, and validation-only results."""

from residual_lab.brief import brief, outlook
from residual_lab.context import ROOT, read


def test_overview_separates_validation_and_test():
    data = read(ROOT / "docs/study.json")
    text = brief(data)
    for count, label in [(data["trained"], "trained"), (data["evaluated"], "evaluated")]:
        assert f"{count}/{len(data['runs'])} {label}" in text
    for part in (data["analysis"].get("test", {}), data["validation_effects"]):
        for name in ("masked.G", "block.G", "ar.G", "D"):
            if name in part:
                record = part[name]
                assert f"{record['mean']:+.5f} ({len(record['by_seed'])})" in text
    assert "— (0)" not in text


def test_forecast_does_not_count_partial_telemetry_as_a_completed_match():
    measured = dict(
        id="T01",
        stage="evaluated",
        family="masked",
        residual="hybrid",
        seed="17",
        gpu=90,
        cpu=0.8,
        ram=2,
        host_ram=27,
        device=5,
        vram=1.2,
    )
    pending = dict(measured, id="T25", stage="partial", seed="43", gpu=100, vram=7)
    other = dict(measured, id="T02", family="ar", ram=30)
    budget = {"hours_left": {"T25": 0.25}, "evaluation_timing": {"matched_min": {"T25": 2.5}}}
    data = {"runs": [measured, other, pending], "budget": budget}
    result = outlook(data)
    assert "| T25 |" in result and "15.0" in result and "2.5" in result
    assert "1.20" in result and "90.0" in result
    assert "| 7.00 |" not in result and "| 30.00 |" not in result
    budget["hours_left"] = {}
    assert outlook(data) == ""


def test_mixed_coverage_does_not_impute_a_missing_pair():
    data = read(ROOT / "docs/study.json")
    data["analysis"].get("test", {}).pop("D", None)
    assert "Masked minus autoregressive gain | — | — |" in brief(data)
    assert (
        brief(data).split("Masked minus autoregressive gain | — | — |")[1].splitlines()[0].endswith("— |")
    )
