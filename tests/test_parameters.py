"""Check model size against archived tensor shapes, logged counts and published views."""

from math import prod

import pytest
from pypdf import PdfReader

from residual_lab.context import HOME, RESULTS, ROOT, RUNS, read
from residual_lab.parameters import RECORD, checkpoint, counts
from residual_lab.publish import model_card


def test_shape_sums_and_all_completed_runs():
    """Each export must match the selected architecture, even across training objectives."""
    evidence = read(RECORD)
    sizes = counts()
    assert set(sizes) == {row["residual"] for row in RUNS}
    for design, item in evidence.items():
        total = sum(group["copies"] * prod(group["shape"]) for group in item["tensors"])
        assert sizes[design] == total == read(RESULTS / item["id"] / "train.json")["parameters"]
    assert sizes["hybrid"] == sizes["mhc"] + sizes["attnres"] - sizes["standard"]
    for row in RUNS:
        run = row["id"]
        path = RESULTS / run / "train.json"
        if path.exists():
            train = read(path)
            assert sizes[row["residual"]] == train["parameters"]
            # The public archive also works without a private model cache.
            if (HOME / "models" / run / "model.safetensors").exists():
                assert checkpoint(run)["tensors"] == evidence[row["residual"]]["tensors"]


def test_parameter_mismatch_fails_closed():
    """Never silently publish a changed model under an earlier design's size."""
    with pytest.raises(ValueError, match="T01"):
        counts([dict(id="T01", residual="hybrid", parameters=1)])
    assert counts([dict(id="T01", residual="hybrid", parameters=None)]) == counts()


def test_sizes_in_publications():
    """Each exact per-model count is visible and incomplete runs keep their status."""
    data = read(ROOT / "docs/study.json")
    assert data["sizes"] == counts(data["runs"])
    outputs = [model_card(data, "example")]
    for name in (
        "README.md",
        "reports/parameters.md",
        "reports/summary.md",
        "reports/progress.md",
        "reports/runs.md",
        "reports/experiments/experiments.md",
        "reports/paper.html",
    ):
        outputs.append((ROOT / name).read_text(encoding="utf-8"))
    for number in data["sizes"].values():
        assert all(f"{number:,}" in output for output in outputs)
    pdf = PdfReader(ROOT / "reports/paper.pdf")
    coverage = [text for p in pdf.pages if "Checkpoint coverage" in (text := p.extract_text())]
    assert len(coverage) == len({row["seed"] for row in RUNS})
    for appendix in coverage:
        for number in data["sizes"].values():
            assert appendix.count(f"{number:,}") == len({row["family"] for row in RUNS})
    for row in data["runs"]:
        if row["stage"] in ("partial", "planned"):
            assert row["parameters"] is None
        if row["validation"]:
            page = ROOT / "reports" / "experiments" / row["id"] / "experiment.md"
            assert f"{data['sizes'][row['residual']]:,}" in page.read_text(encoding="utf-8")
