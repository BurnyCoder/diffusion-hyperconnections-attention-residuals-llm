"""Independently match both 32-step animations to unmodified inputs and cache contents."""

from xml.etree import ElementTree as ET

import pytest

from residual_lab.context import ROOT, STUDY, read
from residual_lab.paired_animation import comparison, samples
from residual_lab.sampling_trace import SINGLES


def test_paired_frames_preserve_every_position():
    """Compare every visible tile to the next recorded input, independently of confidence sorting."""
    data = samples()
    svg = comparison(data)
    doc = ET.fromstring(svg)
    groups = doc.findall("./{*}g[@data-stage]")
    assert [int(frame.get("data-stage")) for frame in groups] == list(range(33))
    assert not doc.findall(".//{*}script")
    assert "@keyframes" in svg and "prefers-reduced-motion" in svg
    names = {node.get("id") for node in doc.findall(".//*[@id]")}
    for run, path in SINGLES.items():
        record = read(path)
        mask = STUDY["mask"]
        end = record["output_ids"]
        previous = []
        for i, frame in enumerate(groups):
            context = frame.find(f"./{{*}}g[@data-run='{run}']")
            tiles = context.findall("./{*}use")
            assert all(t.get("href")[1:] in names for t in tiles)
            if i == 32:
                expected = end
            elif run == "T01":
                expected = record["steps"][i]["before"]
            elif i < 16:
                expected = record["steps"][i]["before"] + [None] * 16
            else:
                expected = record["commits"][1]["ids"] + record["steps"][i]["before"]
            assert [t.get("data-id") for t in tiles] == [str(token) for token in expected]
            assert sum(t.get("class") == "new" for t in tiles) == int(i > 0)
            assert sum(t.get("class") == "hidden" for t in tiles) == expected.count(mask)
            assert sum(t.get("class") == "future" for t in tiles) == expected.count(None)
            if i:
                assert [j for j, t in enumerate(tiles) if t.get("class") == "new"] == [
                    j for j, value in enumerate(previous) if value == mask and expected[j] != mask
                ]
            previous = expected


def test_paired_view_refuses_swapped_checkpoints():
    runs = samples()
    runs["T09"] = runs["T01"]
    with pytest.raises(ValueError):
        comparison(runs)


def test_one_renderer_supplies_every_publication():
    name = "docs/figures/token-replay.svg"
    assert (ROOT / name).read_text(encoding="utf-8") == comparison(samples())
    assert name in (ROOT / "README.md").read_text(encoding="utf-8")
    assert name.removeprefix("docs/") in (ROOT / "docs/index.html").read_text(encoding="utf-8")
    article = (ROOT / "reports/token-replay.md").read_text(encoding="utf-8")
    for run in samples().values():
        assert run["output"].strip() in article
