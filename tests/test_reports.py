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
