"""Check the lay summary against matched seeds, and keep the figure on the correct denominator."""

from xml.etree import ElementTree

import pytest

from residual_lab.context import ROOT, read


def test_matched_answer_excludes_the_second_diffusion_seed():
    from residual_lab.interpretation import matched_answer

    data = read(ROOT / "docs/study.json")
    if "D" not in data["analysis"].get("test", {}):
        assert not matched_answer(data)
        return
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
    assert "T20" not in labels and "T30" not in labels
    data["secondary"] = control + control[:1]
    with pytest.raises(ValueError):
        control_figure(data)


def test_exponentiation_of_the_cross_objective_gain():
    from math import log

    from residual_lab.interpretation import practical_size

    statement = practical_size(dict(mean=log(1.02), ci=[log(0.98), log(1.05)]))
    assert "+2.00%" in statement and "-2.00% to +5.00%" in statement
