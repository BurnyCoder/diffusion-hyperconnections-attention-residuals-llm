"""Verify that the first screen, visible media and examples survive every report rebuild."""

import re
import shutil
import subprocess
from itertools import accumulate
from math import exp
from statistics import mean

import numpy as np
import pytest
from PIL import Image

from residual_lab.context import RESULTS, ROOT, STUDY, read

README = ROOT / "README.md"
FIGURES = ROOT / "docs/figures"
ORIGINAL = {
    "seed-gains.svg",
    "token-replay.svg",
    "held-out.svg",
    "paired-controls.svg",
    "denoising.svg",
    "interventions-T01.svg",
    "readouts-T01.svg",
    "validation-gains.svg",
    "effects.png",
    "social.png",
    "pipeline.svg",
    "dashboard.png",
    "nll-tokens.svg",
    "training-efficiency.svg",
    "chat.png",
    "stories.png",
}


def test_readme_has_a_skimmable_answer_and_all_visible_media():
    """Keep the original figures inline, including the two different reveal policies."""
    doc = README.read_text(encoding="utf-8")
    images = re.findall(r"!\[[^\]]+\]\(docs/figures/([^)]+)\)", doc)
    assert "<details" not in doc.lower() and "{{" not in doc
    assert len(images) == len(set(images))
    assert ORIGINAL | {"poster.png", "hybrid.svg", "next-token.gif"} <= set(images)
    assert all((FIGURES / name).is_file() for name in images)
    assert "figures/token-replay.mp4" in doc
    assert doc.index("Masked loss") < doc.index("docs/figures/next-token.gif")
    for image in ("token-replay.svg", "denoising.svg", "next-token.gif", "stories.png"):
        assert doc.index("docs/figures/" + image) < doc.index("### Completed models by objective")
    assert doc.index("## Running the study") < doc.index("### Measured training time, hardware and energy")
    assert "uv sync --frozen" in doc and "uv run reslab serve" in doc
    assert "45/45" in doc and "## Ordered run matrix" in doc


def test_opening_reproduces_averages_and_examples_from_recorded_checkpoints():
    """Use the unrounded test records for comparisons, plus the same original validation example."""
    from residual_lab.publish import model_card
    from residual_lab.readme import overview_table, render_markdown

    doc = README.read_text(encoding="utf-8")
    data = read(ROOT / "docs/study.json")
    assert doc == render_markdown(data)
    grid = overview_table(data)
    assert grid in doc[:2600]
    assert grid in model_card(data, "example")
    for design in data["sizes"]:
        for family in ("masked", "block", "ar"):
            jobs = [r for r in data["runs"] if r["residual"] == design and r["family"] == family]
            assert [int(r["seed"]) for r in jobs] == STUDY["seed_order"]
            nll = mean(read(RESULTS / r["id"] / "evaluation.json")["test"]["nll"] for r in jobs)
            minutes = mean(read(RESULTS / r["id"] / "train.json")["elapsed"] / 60 for r in jobs)
            assert f"{nll:.4f} ({minutes:.2f})" in grid.replace("**", "")
    for run in ("T01", "T03", "T05", "T07", "T37", "T08", "T09"):
        sample = read(RESULTS / run / "validation" / f"{data['updates']}.json")[0]
        assert sample["output"].strip().replace("\n", "<br>") in doc
        assert sample["reference"].strip() in doc
        assert sample["prompt"].splitlines()[-1] in doc


def test_every_animated_prediction_is_a_recorded_choice():
    """Match the displayed probability to the reference token even on a wrong top prediction."""
    from residual_lab.readme_media import decisions

    examples = read(ROOT / "docs/examples.json")
    reference = examples["prompts"][0]["reference_ids"]
    frames = decisions(examples)
    with Image.open(FIGURES / "next-token.gif") as gif:
        assert gif.n_frames == len(frames) == len(reference)
        assert gif.info["loop"] == 0
        previous = None
        for i in range(gif.n_frames):
            gif.seek(i)
            assert gif.info["duration"] == 1500
            pixels = gif.convert("RGB").tobytes()
            assert pixels != previous
            previous = pixels
    for i, frame in enumerate(frames):
        assert frame["target"] == examples["vocabulary"][str(reference[i])].strip()
        assert {r["id"] for r in frame["rows"]} == {"T01", "T03", "T05", "T07", "T37"}
        for row in frame["rows"]:
            record = examples["outputs"][row["id"]][0]
            assert row["token"] == examples["vocabulary"][str(record["predicted"][i])].strip()
            assert row["correct"] == (record["predicted"][i] == reference[i])
            assert row["prob"] == exp(record["logp"][i])
    assert (FIGURES / "token-replay.mp4").read_bytes()[4:8] == b"ftyp"


@pytest.mark.skipif(not shutil.which("ffmpeg"), reason="FFmpeg needed to decode the optional video")
def test_video_changes_at_every_recorded_token_and_holds_the_final_step():
    """Verify all transition times in the encoded video against the original SVG timeline."""
    svg = (FIGURES / "token-replay.svg").read_text(encoding="utf-8")
    durations = [float(t) for t in re.findall(r'data-seconds="([\d.]+)"', svg)]
    expected = [round(20 * t) for t in accumulate(durations)]
    assert len(expected) == 1 + STUDY["context"] - STUDY["prefix"]
    # Decode reduced luminance frames to detect token changes while ignoring codec noise.
    # https://ffmpeg.org/ffmpeg-filters.html#scale
    pixels = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(FIGURES / "token-replay.mp4"),
            "-vf",
            "fps=20,scale=160:150:flags=area,format=gray",
            "-f",
            "rawvideo",
            "pipe:1",
        ]
    )
    frames = np.frombuffer(pixels, dtype=np.uint8).reshape((-1, 150, 160))
    assert len(frames) == expected[-1]
    transitions = [
        i
        for i in range(1, len(frames))
        if np.count_nonzero(np.abs(frames[i].astype(np.int16) - frames[i - 1]) > 16) > 50
    ]
    assert transitions == expected[:-1]


def test_random_and_missing_fact_controls_come_from_the_same_run():
    """Separate the measured coin control from its theoretical chance rate."""
    doc = README.read_text(encoding="utf-8")
    for run in ("T01", "T03", "T07", "T05", "T37"):
        record = read(RESULTS / run / "evaluation.json")["reasoning"]
        row = " | ".join(f"{record[f'{task}.intact']['both']:.1%}" for task in ("recall", "deduction"))
        assert row in doc
    for control in ("removed", "coin"):
        record = read(RESULTS / "T01/evaluation.json")["reasoning"]
        row = " | ".join(f"{record[f'{task}.{control}']['both']:.1%}" for task in ("recall", "deduction"))
        assert row in doc


def test_frozen_interventions_are_distinct_from_retraining():
    """Make it possible to spot the loss from disabling an already learned path."""
    doc = README.read_text(encoding="utf-8")
    result = read(RESULTS / "T01/diagnostics.json")
    for measurement in result["controls"].values():
        delta = measurement["delta"]
        row = f"{measurement['nll']:.5f} | {delta['mean']:+.5f} | {delta['ci'][0]:+.5f} to {delta['ci'][1]:+.5f}"
        assert row in doc


def test_top_table_withholds_incomplete_comparisons():
    """Partial runs or stale means cannot support the headline."""
    from residual_lab.readme import overview_table

    assert not overview_table({"completed_models": {}})
    data = read(ROOT / "docs/study.json")
    data["runs"][0]["test"] = 0.0
    with pytest.raises(ValueError, match="headline"):
        overview_table(data)
