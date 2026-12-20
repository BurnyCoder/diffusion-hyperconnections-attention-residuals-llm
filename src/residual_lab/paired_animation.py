"""Replay the same story one token at a time, keeping future blocks distinct from masks.

The GitHub image needs no script. The website player reads the same frames.
https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/use
"""

from html import escape
from textwrap import wrap

from tokenizers import Tokenizer

from .art import GREEN, INK, SVG, VIOLET
from .context import ROOT, STUDY, read
from .denoising_art import MASK, reading, timing
from .numeric_checks import require
from .reports import PAGES, save, table
from .sampling_trace import SINGLES, TOKENIZER, validate

N = STUDY["context"] - STUDY["prefix"]
BLOCK = STUDY["block"]
LABELS = {"T01": "Masked diffusion", "T09": "Block diffusion"}
WIDTH, HEIGHT = 1120, 1050
# Hold after the clean first block enters the cache and at the final text.
SECONDS = [2.8] + [2.7 if i == BLOCK else 1.15 for i in range(1, N)] + [6]


def samples():
    """Only these two preselected records supply the paired animation."""
    return {key: read(path) for key, path in SINGLES.items()}


def states(records):
    """Keep global position, local block input and realized token probability aligned."""
    codec = Tokenizer.from_file(str(TOKENIZER))
    result = {}
    for run in LABELS:
        record = records[run]
        require(record["run"] == run and record["rule"] == "confidence1", "Unexpected trace")
        for field in ("prompt_ids", "reference_ids", "seed"):
            require(record[field] == records["T01"][field], "Mismatched paired example")
        frames = validate(record)
        first = record["steps"][0]["before"]
        rows = [dict(new=[], tokens=first + [None] * (N - len(first)), reading="…")]
        for frame, step in zip(frames, record["steps"], strict=True):
            (pos,) = frame["new"]
            token = codec.decode([frame["tokens"][pos]])
            frame.update(
                position=pos + 1,
                token=token,
                reading=reading([MASK if t is None else t for t in frame["tokens"]], codec),
                confidence=step["confidence"][pos % len(step["before"])],
                probability=step["probability"],
            )
            rows.append(frame)
        result[run] = rows
    return result


def symbols(doc, records, codec):
    """Share tile shapes between frames to keep the standalone image small."""
    colors = {
        "hidden": ("#f0f3f1", "#d0dad4", "#617772"),
        "future": ("#f0edf8", "#dfd9ec", "#75688d"),
        "new": ("#ffd09d", "#aa4514", "#6a2c0d"),
        "kept": ("#d5efe6", "#b8ddcf", "#125c50"),
    }
    doc.items.append("<defs>")
    for run, record in records.items():
        for j, value in enumerate(record["output_ids"]):
            word = codec.decode([value]).strip()
            for role, (fill, stroke, color) in colors.items():
                if role == "future" and (run != "T09" or j < BLOCK):
                    continue
                label = {"future": "later", "hidden": "•••"}.get(role, word)
                doc.items.append(f'<g id="{run}-{j}-{role}">')
                doc.box(0, 0, 123, 51, fill, stroke, 8)
                doc.label(7, 15, f"{j + 1:02d}", 14, color, 650, "start")
                size = 20 if len(label) > 8 else 23 if len(label) > 6 or role == "future" else 26
                doc.label(62, 38, label, size, color, 650)
                doc.items.append("</g>")
    doc.items.append("</defs>")


def scope(run, i):
    """After step 16 the unmasked block has been committed for the second half."""
    if i == N:
        return "All positions filled" if run == "T01" else "Both blocks complete"
    if run == "T01":
        return "Choose any blank from 01–32"
    if i == BLOCK:
        return "Block 1 saved   ·   Open 17–32"
    return "Block 1 only   ·   01–16" if i < BLOCK else "Block 2 only   ·   17–32"


def panel(doc, run, frame, i):
    """Use one full grid per model, with the same fixed position numbers in both columns."""
    offset = 32 if run == "T01" else 576
    chance = "" if not i else f'data-probability="{frame["probability"]:.2%}"'
    doc.items.append(f'<g data-run="{run}" {chance} transform="translate({offset} 0)">')
    doc.label(0, 178, scope(run, i), 22, "#52686a", 600, "start")
    for j, value in enumerate(frame["tokens"]):
        if value is None:
            role = "future"
        elif value == MASK:
            role = "hidden"
        else:
            role = "new" if j in frame["new"] else "kept"
        x, y = 130 * (j % 4), 194 + 57 * (j // 4) + (12 if j >= BLOCK else 0)
        doc.items.append(
            f'<use href="#{run}-{j}-{role}" x="{x}" y="{y}" data-id="{value}" class="{role}"/>'
        )
    if i:
        detail = f"Position {frame['position']:02d}   ·   {frame['token'].strip()}"
    else:
        detail = f"{N if run == 'T01' else BLOCK} blanks available"
    doc.items.append('<g class="decision">')
    doc.label(0, 697, detail, 25, "#9d431c", 700, "start")
    doc.items.append("</g>")
    doc.box(0, 715, 513, 157, INK, radius=14)
    lines = wrap(frame["reading"], width=38)
    require(len(lines) <= 4, "Sample needs more space")
    doc.items.append('<g class="reading">')
    for j, line in enumerate(lines):
        doc.label(17, 754 + 32 * j, line, 23, "#fffdfa", 500, "start")
    doc.items.append("</g></g>")


def comparison(records):
    """Render the initial state plus every real sampling decision in one synchronized loop."""
    frames = states(records)
    codec = Tokenizer.from_file(str(TOKENIZER))
    doc = SVG(WIDTH, HEIGHT, "Two diffusion models fill the same story one token at a time")
    doc.items[0] = doc.items[0].replace("<svg ", f'<svg width="{WIDTH}" height="{HEIGHT}" ', 1)
    doc.items.append(
        "<desc>"
        + escape(" ".join(f"{LABELS[r]} generated{v['output']}" for r, v in records.items()))
        + "</desc>"
    )
    doc.items.append(timing(SECONDS))
    symbols(doc, records, codec)
    doc.box(1, 1, WIDTH - 2, HEIGHT - 2, "#fcfbf6", "#dce1db", 22)
    doc.label(32, 38, "SAME STORY    /    LAST 17 PROMPT TOKENS", 18, "#52686a", 700, "start")
    excerpt = codec.decode(records["T01"]["prompt_ids"][-17:])
    doc.label(32, 79, "…" + excerpt, 27, INK, 600, "start")
    doc.line("M32 98H1088", "#d1dcd5", thick=1.5)
    for run, x, color in [("T01", 32, GREEN), ("T09", 576, VIOLET)]:
        doc.label(x, 143, LABELS[run], 32, color, 700, "start")
        doc.label(x + 513, 142, run, 20, color, 700, "end")
    doc.line("M576 425H1089", VIOLET, thick=2)
    for i, duration in enumerate(SECONDS):
        last = i == N
        doc.items.append(
            f'<g data-stage="{i}" data-seconds="{duration}" class="phase p{i}{" final" if last else ""}" opacity="{int(last)}">'
        )
        doc.label(1088, 41, f"Step {i} of {N}", 26, INK, 700, "end")
        for run in LABELS:
            panel(doc, run, frames[run][i], i)
        doc.items.append("</g>")
    for x, color, label in [
        (32, "#da6724", "New token"),
        (263, GREEN, "Already filled"),
        (519, "#748581", "•••   Available blank"),
        (826, VIOLET, "Later block"),
    ]:
        doc.dot(x + 8, 905, 8, color)
        doc.label(x + 27, 912, label, 21, INK, 600, "start")
    doc.line("M32 935H1088", "#d1dcd5", thick=1.5)
    doc.label(32, 965, "REFERENCE    /    HIDDEN FROM BOTH MODELS", 18, VIOLET, 700, "start")
    for j, line in enumerate(wrap(records["T01"]["reference"].strip(), width=83)):
        doc.label(32, 997 + 29 * j, line, 23, INK, 500, "start")
    return "\n".join(doc.items + ["</svg>"]) + "\n"


def decisions(records):
    """Use visible space markers so the reader can distinguish a word from a suffix."""
    frames = states(records)
    rows = []
    for step in range(1, N + 1):
        row = [str(step)]
        for run in LABELS:
            f = frames[run][step]
            row.extend(
                [
                    str(f["position"]),
                    f["token"].replace(" ", "␣"),
                    f"{f['confidence']:.2%}",
                    f"{f['probability']:.2%}",
                ]
            )
        rows.append(row)
    return ["Step"] + [f"{run} {k}" for run in LABELS for k in ("pos.", "token", "max", "draw")], rows


def draw_pair():
    """Build the complete visual and its accessible equivalent from existing JSON files."""
    records = samples()
    save(ROOT / "docs/figures/token-replay.svg", comparison(records))
    headings, rows = decisions(records)
    left, right = records["T01"], records["T09"]
    prompt = left["prompt"].strip().replace("\n", "\n\n")
    frames = states(records)
    sentences = [[str(i), frames["T01"][i]["reading"], frames["T09"][i]["reading"]] for i in range(N + 1)]
    save(
        ROOT / "reports/token-replay.md",
        f"""# One story, two denoising orders

[Play, pause or choose any step]({PAGES}#token-replay) · [Display protocol](amendments.md#20-december-2026--paired-token-replay) · [Reproduction commands](../docs/guide.md#trace-a-masked-continuation)

![T01 and T09 fill their continuations one token per step. The first sixteen decisions of T09 stay inside its first block.](../docs/figures/token-replay.svg)

## What both models read

{prompt}

**Hidden reference** · {left["reference"].strip()}

**Masked diffusion** · {left["output"].strip()}

**Block diffusion** · {right["output"].strip()}

Both begin with the same phrase. Their stories then diverge. The masked sample repeats “bird” and the block sample introduces an unexplained joke. Neither continuation establishes how often a model succeeds. The display ends after {N} tokens, even mid-sentence.

## Which piece appeared when

The two hybrids each see the same {len(left["prompt_ids"])} prompt tokens. [T01](../results/examples/T01-confidence1.json) can fill any blank. [T09](../results/examples/T09-confidence1.json) fills its first {BLOCK} positions before seeing the second group. Its [cache](../src/residual_lab/score.py) holds the prompt and each completed block. Purple “later” tiles have no input or probability yet.

Position counts from one after the prompt. A ␣ stands for a space. **Max** is the probability of the most likely token at the chosen blank. That value determines which blank is selected. **Draw** is the probability assigned to the token actually sampled there. It can be far lower. See the [one-token sampling rule](../src/residual_lab/score.py) and [recorder](../src/residual_lab/sampling_trace.py).

{table(rows, headings)}

## Read every step

An ellipsis covers one or more missing pieces. T01 can sample a suffix before its stem. Step 17 fills the letter “s” at position 18. Step 32 fills “voice” at position 17 to form “voices”.

{table(sentences, ["Step", "Masked diffusion", "Block diffusion"])}

Each checkpoint used the first available validation story, sampling seed {left["seed"]}, batch size one and {left["device"]}. The generator received only the prompt. The [training code](../src/residual_lab/objective.py) samples a corruption level directly. This replay shows generation from blank positions. It is separate from the left-to-right [likelihood measurement](preregistration.md#primary-endpoint) and the [four-token illustration](denoising.md).
""",
    )
