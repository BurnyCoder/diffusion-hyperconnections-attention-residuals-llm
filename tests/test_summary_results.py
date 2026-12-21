"""Check the lay summary against matched seeds, and keep the figure on the correct denominator."""

from statistics import mean
from xml.etree import ElementTree

import pytest

from residual_lab.context import ROOT, read


def test_first_wave_excludes_the_unmatched_diffusion_seed():
    """Recreate the published first freeze even when all planned models are now available."""
    from residual_lab.interpretation import matched_answer

    data = read(ROOT / "docs/study.json")
    data["analysis"] = read(ROOT / "results/first-wave/analysis.json")
    postponed = read(ROOT / "results/frozen-checkpoints.json")["postponed"]
    for row in data["runs"]:
        if row["id"] in postponed:
            row["stage"] = "postponed"
    answer = matched_answer(data)
    study = {row["id"]: row for row in data["runs"]}
    for name in ("T01", "T03", "T08", "T02"):
        assert f"{study[name]['test']:.5f}" in answer
    # Deliberately change an unmatched model and check both the effect and description.
    study["T13"]["test"] = 100
    assert matched_answer(data) == answer
    study["T01"]["test"] += 0.1
    with pytest.raises(ValueError):
        matched_answer(data)


def test_full_answer_uses_the_four_means_across_all_matched_seeds():
    """A later diffusion checkpoint must now count when its AR controls have been scored."""
    from residual_lab.interpretation import matched_answer

    data = read(ROOT / "docs/study.json")
    assert not matched_answer({"analysis": {}})
    answer = matched_answer(data)
    study = {row["id"]: row for row in data["runs"] if row["stage"] == "evaluated"}
    for group in [
        ("T01", "T13", "T25"),
        ("T03", "T15", "T27"),
        ("T08", "T20", "T32"),
        ("T02", "T14", "T26"),
    ]:
        assert f"{mean(study[name]['test'] for name in group):.5f}" in answer
    study["T13"]["test"] += 0.1
    with pytest.raises(ValueError, match="matched checkpoint"):
        matched_answer(data)


def test_seed_plot_contains_all_values_and_never_uses_an_unmatched_seed():
    """Plot every registered seed in each panel and include both mean intervals."""
    from residual_lab.seed_plot import seed_figure, seed_markdown
    from residual_lab.validation_effects import signed

    data = read(ROOT / "docs/study.json")
    figure = seed_figure(data)
    svg = ElementTree.fromstring("".join(figure.items + ["</svg>"]))
    labels = list(svg.itertext())
    panels = data["validation_effects"]["D"], data["analysis"]["test"]["D"]
    marks = svg.findall(".//{*}circle")
    assert len(marks) == sum(1 + len(panel["by_seed"]) for panel in panels)
    for panel in panels:
        for value in [*panel["by_seed"].values(), panel["mean"]]:
            assert signed(value) in labels
        assert all(signed(value) in " ".join(labels) for value in panel["ci"])
    for path, prefix, reports in [
        ("README.md", "", "reports/"),
        ("reports/progress.md", "../", ""),
        ("reports/experiments/learnings.md", "../../", "../"),
    ]:
        text = (ROOT / path).read_text(encoding="utf-8")
        assert data["seed_note"] and seed_markdown(data, prefix, reports) in text
    panels[1]["mean"] += 0.1
    with pytest.raises(ValueError, match="paired seed mean"):
        seed_figure(data)
    data["analysis"] = read(ROOT / "results/first-wave/analysis.json")
    assert seed_figure(data) is None
    assert seed_figure({}) is None


def test_control_figure_and_held_out_denominators():
    from residual_lab.interpretation import control_figure

    data = read(ROOT / "docs/study.json")
    control = data["secondary"]
    if not control:
        assert control_figure(data) is None
        return
    plot = control_figure(data)
    svg = ElementTree.fromstring("".join(plot.items + ["</svg>"]))
    labels = " ".join(svg.itertext())
    assert len(svg.findall(".//{*}circle")) == len(control) * 2
    for record in control:
        assert record["id"] in labels
        assert f"{record['location']:.1%}" in labels and f"{record['container']:.1%}" in labels
        if "speed" in record:
            assert f"{record['speed']:.2f}×" in labels
    for row in data["runs"]:
        assert (row["id"] in labels) == (row["stage"] == "evaluated")
    data["secondary"] = control + control[:1]
    with pytest.raises(ValueError):
        control_figure(data)


def test_exponentiation_of_the_cross_objective_gain():
    from math import log

    from residual_lab.interpretation import practical_size

    statement = practical_size(dict(mean=log(1.02), ci=[log(0.98), log(1.05)]))
    assert "+2.00%" in statement and "-2.00% to +5.00%" in statement


def test_costs_use_paired_story_seeds_and_the_same_generation_rule():
    from residual_lab.interpretation import paired_costs

    def run(name, seed, design, hours, loss, targets=40):
        return dict(
            id=name,
            family="masked",
            seed=seed,
            residual=design,
            stage="evaluated",
            hours=hours,
            test=loss,
            targets=targets,
            processed=80,
        )

    data = dict(
        runs=[
            run("joint", "17", "hybrid", 1.5, 1.9),
            run("base", "17", "standard", 0.5, 2.0),
            run("single", "29", "standard", 1, 0.1),
        ],
        analysis={"test": {"masked.G": {"by_seed": {17: 0.1}}}},
        secondary=[
            dict(id="joint", left_tps={"1": 100.5, "8": 400.9}, speed=4000),
            dict(id="base", left_tps={"1": 900.1, "8": 7000.2}),
        ],
    )
    info = paired_costs(data)
    assert len(info["rows"]) == 1
    assert info["rows"][0][1:] == [
        "17",
        "base → joint",
        "2.00000",
        "1.90000",
        "+0.10000",
        "30.0 → 90.0",
        "900.1 → 100.5",
        "7000.2 → 400.9",
    ]
    data["runs"][0]["test"] += 0.1
    with pytest.raises(ValueError):
        paired_costs(data)
    data["analysis"] = {}
    assert not paired_costs(data)["rows"]


def test_cross_objective_interaction_is_distinct_from_the_primary_gain():
    from residual_lab.highlights import held_out_findings

    test = {
        "three_way": {"by_seed": {"17": -0.02}, "mean": -0.02, "ci": [-0.03, -0.01]},
        "block_three_way": {"by_seed": {"17": 0.001}, "mean": 0.001, "ci": [-0.003, 0.005]},
    }
    note = dict(held_out_findings({"test": test}))["Test · Interaction"]
    assert "seed 17" in note and "−0.02000" in note and "−0.03000" in note
    assert "block" in note.lower() and "+0.00100" in note and "uncertain" in note
    assert "−0.00300" in note and "+0.00500" in note


def test_headline_reports_wins_out_of_matched_pairs_including_ties():
    from residual_lab.interpretation import overview

    assert not overview({})
    effects = {
        "masked.G": {"by_seed": {17: 0.3, 29: -0.05}},
        "ar.G": {"by_seed": {17: 0.0}},
        "masked.A-J": {"by_seed": {17: 0.1}},
        "D": {"by_seed": {17: 0.3}},
    }
    headline = overview({"analysis": {"test": effects}})
    assert "1 of 3" in headline and "seed 17" in headline and "unresolved" in headline
