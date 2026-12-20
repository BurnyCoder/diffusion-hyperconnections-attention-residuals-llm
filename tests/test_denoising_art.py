"""Check every visible tile in the README animation against the recorded sampler input."""

from xml.etree import ElementTree as ET

import pytest

from residual_lab.context import ROOT, STUDY, read
from residual_lab.denoising_art import animation
from residual_lab.sampling_trace import TRACE, validate


def test_animation_is_offline_and_exact():
    """Both the animated image and manual viewer must preserve every model decision."""
    data = read(TRACE)
    source = animation(data)
    image = ET.fromstring(source)
    assert "prefers-reduced-motion" in source and "@keyframes" in source
    assert "http" not in source.replace('xmlns="http://www.w3.org/2000/svg"', "")
    assert not image.findall(".//{*}script")
    groups = image.findall("./{*}g[@data-stage]")
    frames = validate(data)
    assert len(groups) == len(frames) + 2
    assert groups[0].get("data-stage") == "original"
    states = [data["reference_ids"], data["steps"][0]["before"]] + [f["tokens"] for f in frames]
    for i, (group, state) in enumerate(zip(groups, states, strict=True)):
        tiles = group.findall("./{*}g[@data-id]")
        assert [int(t.get("data-id")) for t in tiles] == state
        new = [j for j, t in enumerate(tiles) if t.get("class") == "new"]
        assert new == ([] if i < 2 else frames[i - 2]["new"])
        if i:
            assert sum(v == STUDY["mask"] for v in state) == len(state) - 4 * (i - 1)
    assert source == (ROOT / "docs/figures/denoising.svg").read_text(encoding="utf-8")
    assert "](docs/figures/denoising.svg)" in (ROOT / "README.md").read_text(encoding="utf-8")


def test_wrong_reference_is_rejected():
    """The first frame must never silently show a different ending from the fixed validation story."""
    data = read(TRACE)
    data["reference_ids"][0] += 1
    with pytest.raises(ValueError, match="reference"):
        animation(data)
