"""Make a browser catalogue using the published training record and verified Hub revisions.

All offsets follow https://github.com/huggingface/safetensors#format. Only exported FP32
weights are eligible. No private optimizer state or held-out prompts enter the catalogue.
"""

import json
import math
import re
import struct

from .context import HOME, RESULTS, ROOT, STUDY, digest, read, write
from .scope import ACTIVE

DEST = ROOT / "docs" / "inference"


def catalogue(results, rows):
    """Link only the exact, immutable revisions already replayed for the requested runs."""
    models = []
    for row in rows:
        folder = results / row["id"]
        if not (folder / "hub-replay.json").exists():
            continue
        evidence = read(folder / "hub-replay.json")
        training = read(folder / "train.json")
        if (
            training["row"] != row
            or evidence["run"] != row["id"]
            or evidence["sha256"] != training["weights"]["sha256"]
            or not re.fullmatch("[a-f0-9]{64}", evidence["sha256"])
            or not re.fullmatch("[a-f0-9]{40}", evidence["hub_revision"])
            or evidence["max_abs"] != 0
        ):
            raise ValueError(f"Inconsistent published replay of {row['id']}")
        item = {key: row[key] for key in ("id", "family", "residual", "seed")}
        item.update(steps=training["steps"], revision=evidence["hub_revision"], sha256=evidence["sha256"])
        models.append(item)
    return models


def layout(path):
    """Require a complete FP32 payload with exact contiguity and no trailing data."""
    with path.open("rb") as stream:
        size = struct.unpack("<Q", stream.read(8))[0]
        if size > 1_000_000:
            raise ValueError("Unexpected checkpoint header")
        fields = json.loads(stream.read(size))
    fields.pop("__metadata__", None)
    cursor = 0
    for value in sorted(fields.values(), key=lambda field: field["data_offsets"][0]):
        end = cursor + math.prod(value["shape"]) * 4
        if value["dtype"] != "F32" or value["data_offsets"] != [cursor, end]:
            raise ValueError("Invalid weight layout")
        cursor = end
    if 8 + size + cursor != path.stat().st_size:
        raise ValueError("Wrong checkpoint length")
    return fields


def export(build):
    """Verify every file sharing a graph and give the browser a digest for every download."""
    models = catalogue(RESULTS, ACTIVE)
    layouts = {}
    for model in models:
        name, style = model["id"], model["residual"]
        weights = HOME / "models" / name / "model.safetensors"
        if digest(weights) != model["sha256"]:
            raise ValueError(f"Missing or changed checkpoint {name}")
        fields = layout(weights)
        if layouts.setdefault(style, fields) != fields:
            raise ValueError(f"Changed tensor offsets for {name}")
        model["bytes"] = weights.stat().st_size
        model["parameters"] = sum(math.prod(field["shape"]) for field in fields.values())
    DEST.mkdir(exist_ok=True)
    graphs = {}
    for style, fields in layouts.items():
        path = DEST / f"{style}.onnx"
        build(style, fields, path)
        graphs[style] = digest(path)
    tokenizer = RESULTS / "data" / "tokenizer.json"
    if digest(tokenizer) != read(RESULTS / "data" / "manifest.json")["artifacts"]["tokenizer.json"]:
        raise ValueError("Changed tokenizer")
    (DEST / "tokenizer.json").write_bytes(tokenizer.read_bytes())
    write(
        DEST / "catalogue.json",
        dict(models=models, graphs=graphs, tokenizer=digest(tokenizer), repo=STUDY["repo"]),
    )


if __name__ == "__main__":
    from .browser_graph import build
    from .context import setup_log

    setup_log("browser-export")
    export(build)
