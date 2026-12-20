"""Publication must preserve pending cells and correct registration order."""

import json

from residual_lab.context import ROOT, RUNS
from residual_lab.reports import inventory


def test_reporting_order():
    """Detect accidental lexicographic sorting by the stable run ID."""
    data = inventory()
    assert len(data["runs"]) == 45
    assert [r["id"] for r in data["runs"]] == [r["id"] for r in RUNS]
    assert [r["id"] for r in data["runs"][:7]] == ["T01", "T37", "T03", "T05", "T07", "T09", "T43"]
    for row in data["runs"]:
        if row["stage"] == "planned":
            assert row["validation"] == [] and row["test"] is None
    json.dumps(data, allow_nan=False)


def test_matrix_and_manifest():
    """Both public views share one source schedule and publicly verifiable manifests."""
    from residual_lab.context import RESULTS, digest, read

    data = read(RESULTS / "data/manifest.json")
    for key, panel in data["panels"].items():
        assert panel["manifest"] == digest(RESULTS / "data" / f"{key}.json")
    assert (ROOT / "docs/index.html").exists()


def test_resource_projection_never_extrapolates_partial_controls():
    """Only estimate rows with the same objective and architecture from a completed observation."""
    from residual_lab.reports import forecast

    record = dict(
        seed="17",
        family="masked",
        residual="hybrid",
        hours=0.5,
        step=100,
        stage="trained",
        projected_min=55.0,
        eval_minutes="65",
    )
    pending = {**record, "stage": "planned", "hours": None, "step": None, "seed": "29"}
    active = {**pending, "stage": "partial", "step": 25, "hours": 0.1}
    other = {**pending, "residual": "msar"}
    data = dict(updates=100, runs=[record, active, other])
    assert forecast(data) == (22.5 + 55, 3 * 65)
    assert forecast(dict(updates=100, runs=[{**record, "stage": "evaluated"}])) == (0, 0)
