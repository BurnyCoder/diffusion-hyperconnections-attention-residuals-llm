"""Check the read-only chat catalogue separately from the study outcomes and inference."""

import json
import struct

import pytest

from residual_lab.browser_chat import catalogue, layout


def test_catalogue_includes_only_verified_releases(tmp_path):
    """Do not offer missing or postponed models, or let a stale replay point to different weights."""
    row = dict(id="T01", family="masked", residual="hybrid", seed="17")
    repo = tmp_path / "T01"
    repo.mkdir()
    rows = [row, dict(row, id="T20")]
    assert catalogue(tmp_path, rows) == []
    meta = dict(sha256="2" * 64, identity="7" * 64, backbone={})
    (repo / "train.json").write_text(json.dumps(dict(row=row, weights=meta, steps=20)))
    assert catalogue(tmp_path, rows) == []
    replay = dict(run="T01", sha256=meta["sha256"], hub_revision="a" * 40, max_abs=0)
    (repo / "hub-replay.json").write_text(json.dumps(replay))
    assert catalogue(tmp_path, rows) == [dict(**row, sha256="2" * 64, revision="a" * 40, steps=20)]
    replay["sha256"] = "1" * 64
    (repo / "hub-replay.json").write_text(json.dumps(replay))
    with pytest.raises(ValueError, match="replay"):
        catalogue(tmp_path, rows)


def test_offsets_are_relative_to_payload(tmp_path):
    """Safetensors offsets exclude the JSON and its length. Ignore the variable metadata."""
    header = dict(__metadata__={"seed": "17"}, x=dict(dtype="F32", shape=[2], data_offsets=[0, 8]))
    raw = json.dumps(header).encode()
    file = tmp_path / "model.safetensors"
    prefix = struct.pack("<Q", len(raw)) + raw
    file.write_bytes(prefix + bytes(8))
    assert layout(file) == {"x": header["x"]}
    file.write_bytes(prefix + bytes(7))
    with pytest.raises(ValueError):
        layout(file)


def test_score_links_select_only_verified_chat_checkpoints():
    """Follow a score directly to its browser checkpoint without linking postponed models."""
    from residual_lab.context import ROOT, read
    from residual_lab.reports import PAGES, results_table

    data = read(ROOT / "docs/study.json")
    available = {r["id"] for r in read(ROOT / "docs/inference/catalogue.json")["models"]}
    table = results_table(data, all_rows=True)
    for row in data["runs"]:
        name = row["id"]
        link = f"[{name}]({PAGES}chat.html?run={name})"
        assert (link in table) == (name in available)
    assert table.count("chat.html?run=") == len(available)
