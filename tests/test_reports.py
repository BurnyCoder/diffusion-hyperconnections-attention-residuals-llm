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


def test_matrix_distinguishes_elapsed_time_and_estimates_for_postponed_runs():
    """Observed training and held-out times require separate records even for paired architectures."""
    from residual_lab.compute import resources
    from residual_lab.reports import matrix

    data = inventory()
    data["budget"] = resources(data)
    lines = matrix(data).splitlines()
    assert "Train min / h¹" in lines[0] and "Eval min / h¹" in lines[0]
    for row, line in zip(data["runs"], lines[2:], strict=True):
        fields = [cell.strip() for cell in line.strip("|").split("|")]
        assert fields[1] == row["id"]
        for value, seconds in zip(
            fields[-2:],
            [row["hours"] * 3600 if row["hours"] is not None else None, row["eval_seconds"]],
            strict=True,
        ):
            assert value == ("—" if seconds is None else f"{seconds / 60:.2f} / {seconds / 3600:.3f}")


def test_snapshot_links_and_figure_claim():
    """Keep the paper reachable without JS and label a changing validation measurement explicitly."""
    from residual_lab.publication import poster
    from residual_lab.reports import REPO

    html = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    assert f'href="{REPO}/blob/main/reports/paper.pdf"' in html
    data = inventory()
    for tall in [True, False]:
        source, _, _ = poster(data, tall)
        measured = [r for r in data["runs"] if r["validation"]]
        if measured:
            latest = measured[-1]["validation"][-1]
            assert "Validation" in source and f"{latest['nll']:.4f}" in source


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
