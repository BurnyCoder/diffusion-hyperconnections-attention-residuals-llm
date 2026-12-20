"""Check the frozen read measurements and axis mappings without running a model."""

from xml.etree import ElementTree

import pytest

from residual_lab import art, profiles


def test_profile_uses_all_sublayers_and_head(tmp_path, monkeypatch):
    """The first and final positions belong to different operations, even for a tiny fixture."""
    monkeypatch.setattr(art, "FIGURES", tmp_path)
    row = {"id": "T01", "family": "masked", "seed": "17", "residual": "hybrid"}
    trace = [[2, 1, 1], [1, 3, 0], [4, 2, -1]]
    profiles.draw(row, trace, ceiling=4)
    svg = ElementTree.parse(tmp_path / "readouts-T01.svg")
    labels = [x.text for x in svg.findall(".//{*}text")]
    assert "Head" in labels and "1" in labels and "2" in labels
    assert "−1" in labels and "0" in labels and "+1" in labels
    dots = svg.findall(".//{*}circle")
    assert len(dots) == 6  # stream and cosine use circles, depth uses squares
    assert len({c.get("cx") for c in dots}) == len(trace)
    # Agreement, orthogonality and opposition must have equal vertical spacing.
    y = [float(c.get("cy")) for c in dots[-3:]]
    assert y[0] < y[1] < y[2] and y[1] - y[0] == pytest.approx(y[2] - y[1])


def test_small_roundoff_is_bounded_and_impossible_values_fail():
    """Do not plot malformed dimensions, negative lengths or cosines outside the unit interval."""
    observed = [[1.0, 0.1, 1.0000001], [0.5, 0.3, -1.0], [0, 0, 0]]
    assert profiles.checked(observed, 1)[0][-1] == 1
    assert observed[0][-1] > 1  # Do not rewrite the evidence.
    for bad in ([1, 2, 1.02], [1, 2, -1.1], [1, -2, 0], [float("nan"), 1, 0], [1, 2]):
        with pytest.raises(ValueError):
            profiles.checked([bad, *observed[1:]], 1)
    with pytest.raises(ValueError):
        profiles.checked(observed[:-1], 1)


def test_publish_matches_archived_measurements(tmp_path, monkeypatch):
    """Only matching completed hybrids can supply evidence, with a single scale across families."""
    monkeypatch.setattr(art, "FIGURES", tmp_path)
    monkeypatch.setattr(profiles, "RESULTS", tmp_path)
    from residual_lab.context import write

    rows = [
        {"id": f"T0{i}", "family": family, "seed": 17, "residual": style}
        for i, (family, style) in enumerate(
            [("ar", "hybrid"), ("masked", "hybrid"), ("masked", "mhc"), ("block", "hybrid")]
        )
    ]
    data = {"plan": {"size": "default"}, "runs": rows}
    assert profiles.publish(data) == {}
    for i, row in enumerate(rows[:3]):
        folder = tmp_path / row["id"]
        write(folder / "train.json", {"weights": {"sha256": row["id"]}})
        routing = {"reads": [[1, 3 + 10 * i, 0.5]] * 25} if i < 2 else {}
        write(folder / "diagnostics.json", {"checkpoint": row["id"], "routing": routing})
    emitted = profiles.publish(data)
    assert list(emitted) == ["T00", "T01"]
    assert emitted["T01"][-1] == [1, 13, 0.5]
    for name in emitted:
        assert ">14<" in (tmp_path / f"readouts-{name}.svg").read_text(encoding="utf-8")
    write(tmp_path / "T00/train.json", {"weights": {"sha256": "wrong"}})
    with pytest.raises(ValueError, match="T00"):
        profiles.publish(data)
