"""Export filmed steps from recorded decisions only. Neither display invokes a model.

The GIF shows the common left-to-right scoring policy. The MP4 uses the original
confidence-ordered animation, including every hold and both block boundaries.
"""

import subprocess
from math import exp
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.sync_api import sync_playwright

from .art import FIGURES, GREEN, INK, LABELS, ORANGE, SVG, VIOLET
from .context import ROOT, RUNS, STUDY, read
from .numeric_checks import require
from .paired_animation import HEIGHT, SECONDS, WIDTH

SEED = STUDY["seed_order"][0]
DESIGNS = ("hybrid", "standard", "mhc", "attnres", "msar")
MASKED = {
    row["residual"]: row["id"] for row in RUNS if row["family"] == "masked" and int(row["seed"]) == SEED
}


def decisions(examples):
    """Track top predictions and probabilities assigned to the reference, which can differ."""
    story = examples["prompts"][0]
    context = story["prompt"]
    frames = []
    for i, token in enumerate(story["reference_ids"]):
        target = examples["vocabulary"][str(token)]
        rows = []
        for design in DESIGNS:
            run = MASKED[design]
            output = examples["outputs"][run][0]
            guess = output["predicted"][i]
            rows.append(
                dict(
                    id=run,
                    label=LABELS[design],
                    token=examples["vocabulary"][str(guess)].strip(),
                    prob=exp(output["logp"][i]),
                    correct=guess == token,
                )
            )
        frames.append(dict(context=context, target=target.strip(), rows=rows))
        # Feed back the true piece regardless of each model's prediction.
        context += target
    require(context == story["prompt"] + story["reference"], "Validation text lost a token")
    return frames


def prediction_frame(frame, step, count):
    """Keep row order and a common probability scale fixed as the reference advances."""
    doc = SVG(1024, 570, "The same story, scored by five masked models")
    doc.box(0, 0, 1024, 570, "#f7f8f3", radius=0)
    doc.label(30, 39, f"MASKED DIFFUSION    /    VALIDATION    /    SEED {SEED}", 19, GREEN, 700, "start")
    doc.label(990, 39, f"Token {step} of {count}", 22, INK, 700, "end")
    doc.box(30, 55, 960, 8, "#dce6e1", radius=3)
    doc.box(30, 55, 960 * step / count, 8, GREEN, radius=3)
    excerpt = frame["context"][-52:].split(" ", 1)[-1]
    doc.label(30, 115, "…" + excerpt, 28, INK, 550, "start")
    doc.label(30, 157, "Original next token", 22, VIOLET, 550, "start")
    doc.label(255, 157, frame["target"], 30, VIOLET, 700, "start")
    for x, text in [(30, "Model"), (350, "First choice"), (554, "Match?"), (705, "Chance of original")]:
        doc.label(x, 210, text, 21, "#53676a", 600, "start")
    for j, r in enumerate(frame["rows"]):
        y = 222 + 56 * j
        shade = GREEN if r["correct"] else ORANGE
        doc.box(24, y, 976, 52, "#e4f2ee" if r["correct"] else "#f9ece1", radius=8)
        doc.label(37, y + 34, r["id"], 19, "#53676a", 600, "start")
        doc.label(104, y + 35, r["label"], 24, INK, 650, "start")
        doc.label(350, y + 35, r["token"], 26, INK, 650, "start")
        doc.label(554, y + 35, "Yes" if r["correct"] else "No", 23, shade, 700, "start")
        doc.box(705, y + 20, 167, 13, "#fff", radius=4)
        doc.box(705, y + 20, 167 * r["prob"], 13, shade, radius=4)
        doc.label(982, y + 34, f"{r['prob']:.1%}", 22, INK, 650, "end")
    doc.label(
        30,
        543,
        "Each model sees the original words so far. The bar shows 0–100% probability.",
        21,
        INK,
        500,
        "start",
    )
    return "".join(doc.items + ["</svg>"])


def encode(folder, target, *options):
    """Encode local PNG frames with FFmpeg. https://ffmpeg.org/ffmpeg-filters.html#paletteuse"""
    result = folder / target
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", *options, target], cwd=folder, check=True)
    result.replace(FIGURES / target)


def export():
    """Capture each discrete state once with Chromium, then encode both media from those frames."""
    from .publication import browser_for

    frames = decisions(read(ROOT / "docs/examples.json"))
    with TemporaryDirectory(dir=FIGURES) as temp, sync_playwright() as pw:
        folder = Path(temp)
        browser = browser_for(pw)
        page = browser.new_page(viewport={"width": 1024, "height": 570}, reduced_motion="reduce")
        for i, frame in enumerate(frames, 1):
            page.set_content('<body style="margin:0">' + prediction_frame(frame, i, len(frames)))
            require(
                page.locator("text").evaluate_all(
                    "els=>els.every(e=>e.getBoundingClientRect().right<=innerWidth)"
                ),
                "A reference label would be clipped",
            )
            page.screenshot(path=folder / f"prediction-{i:02}.png")
        # A static alternative for print and reduced motion. Show the common mask panel
        # where the standard model alone predicts the reference word "great".
        contrast = next(
            i
            for i, frame in enumerate(frames, 1)
            if frame["target"] == "great"
            and [r["id"] for r in frame["rows"] if r["correct"]] == [MASKED["standard"]]
        )
        (FIGURES / "original-token.png").write_bytes(
            (folder / f"prediction-{contrast:02}.png").read_bytes()
        )
        encode(
            folder,
            "next-token.gif",
            "-framerate",
            "2/3",
            "-start_number",
            "1",
            "-i",
            "prediction-%02d.png",
            "-filter_complex",
            "split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=none:diff_mode=rectangle",
            "-loop",
            "0",
        )
        page.set_viewport_size({"width": WIDTH, "height": HEIGHT})
        page.goto((FIGURES / "token-replay.svg").as_uri())
        # Select whole original phases. No interpolation between token decisions.
        stages = page.locator("g[data-stage]")
        require(stages.count() == len(SECONDS), "Missing paired replay stage")
        playlist = ["ffconcat version 1.0"]
        for i, seconds in enumerate(SECONDS):
            require(float(stages.nth(i).get_attribute("data-seconds")) == seconds, "Replay timing mismatch")
            stages.evaluate_all(
                """(nodes,i)=>nodes.forEach(n=>{
                n.style.opacity=Number(n.dataset.stage)===i ? "1" : "0";
            })""",
                i,
            )
            name = f"reveal-{i:02}.png"
            page.screenshot(path=folder / name)
            if i == STUDY["block"]:
                # This exact boundary shows which half of the text is available to each model.
                (FIGURES / "block-boundary.png").write_bytes((folder / name).read_bytes())
            playlist.extend([f"file {name}", "option framerate 20", f"duration {seconds}"])
        browser.close()
        # A final boundary makes the last frame's full duration explicit to the concat demuxer.
        # https://ffmpeg.org/ffmpeg-formats.html#concat
        playlist.extend([f"file {name}", "option framerate 20"])
        (folder / "frames.txt").write_text("\n".join(playlist) + "\n", encoding="ascii", newline="\n")
        encode(
            folder,
            "token-replay.mp4",
            "-safe",
            "0",
            "-f",
            "concat",
            "-i",
            "frames.txt",
            "-t",
            f"{sum(SECONDS):.2f}",
            "-vf",
            "fps=20",
            "-c:v",
            "libx264",
            "-threads",
            "4",
            "-crf",
            "16",
            "-pix_fmt",
            "yuv420p",
            "-movflags",
            "+faststart",
        )


if __name__ == "__main__":
    export()
