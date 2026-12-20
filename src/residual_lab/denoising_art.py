"""Self-contained animated SVG for GitHub and the step-by-step validation viewer.

Relative embeds https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax
Frame timing https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@keyframes
"""

from html import escape
from itertools import accumulate
from textwrap import wrap

from tokenizers import Tokenizer

from .art import GREEN, INK, SVG, VIOLET
from .context import ROOT, STUDY, read
from .numeric_checks import require
from .reports import PAGES, save, table
from .sampling_trace import RULE, RUN, SEED, TOKENIZER, TRACE, original, validate

MASK = STUDY["mask"]
# Original text, empty ending, seven intermediate steps, then a long hold on the final sample.
SECONDS = (2.6, 1.6, *([1.5] * 7), 5.3)


def timing(seconds=SECONDS):
    """Keep the loop autonomous in a README, with a static final sample for reduced motion."""
    edges = [100 * value / sum(seconds) for value in accumulate(seconds, initial=0)]
    css = [
        ".phase{opacity:0}.final{opacity:1}",
        ".phase text{font-variant-numeric:tabular-nums}",
    ]
    for i, (start, end) in enumerate(zip(edges[:-1], edges[1:], strict=True)):
        name = f"show{i}"
        # The default final state remains visible to reduced-motion readers and static SVG renderers.
        stops = ("0%{opacity:0}" if start else "") + f"{start:g}%{{opacity:1}}"
        if end < 100:
            stops += f"{end:g}%{{opacity:0}}"
        css += [
            f"@keyframes {name}{{{stops}100%{{opacity:0}}}}",
            f"@media(prefers-reduced-motion:no-preference){{.p{i}{{animation:{name} {sum(seconds):g}s steps(1,end) infinite}}}}",
        ]
    return "<style>" + "".join(css) + "</style>"


def header(doc, prefix):
    """Show an exact excerpt of the fixed prompt with the missing ending on the following rows."""
    doc.box(1, 1, 1118, 780, "#fcfbf6", "#dce1db", 24)
    doc.label(
        36, 48, "MASKED DIFFUSION     /     " + RUN + "    ·    DIRECT HYBRID", 19, GREEN, 700, "start"
    )
    doc.label(1083, 48, "TinyStories    /    validation", 19, "#52686a", 600, "end")
    doc.line("M36 70H1084", "#d6dfd9", thick=1.5)
    doc.label(36, 105, f"FIXED PROMPT    ·    LAST 17 OF {len(prefix)} TOKENS", 17, "#52686a", 700, "start")
    tokenizer = Tokenizer.from_file(str(TOKENIZER))
    lines = ["…" + tokenizer.decode(prefix[-17:-8]), tokenizer.decode(prefix[-8:]).lstrip()]
    for y, line in zip((148, 188), lines, strict=True):
        doc.label(36, y, line, 33, INK, 600, "start")
    # Original illustration of the drum and singing bird, isolated from the evidence grid.
    doc.items.append("""<g transform="translate(944 82)" stroke-linecap="round" stroke-linejoin="round">
      <path d="M10 73v36q40 19 80 0V73" fill="#ffb982" stroke="#984124" stroke-width="2.5"/>
      <path d="M12 80l11 30 17-28 15 34 15-35 12 28 7-30" fill="none" stroke="#984124" stroke-width="2.5"/>
      <ellipse cx="50" cy="73" rx="40" ry="9" stroke="#984124" stroke-width="3" fill="#ffead5"/>
      <path d="M43 58v13m12-12v13" stroke="#172e35" stroke-width="3"/>
      <path d="M78 32l14 5-15 6z" fill="#dc743b"/>
      <path d="M7 29q19 12 35 1C53 7 82 13 80 36c-3 36-49 41-61 8Z" fill="#007b73"/>
      <path d="M25 35q19 24 33 4-18 2-33-4" fill="#87dbc4"/>
      <circle cx="69" cy="29" r="3" fill="white"/>
      <path d="M106 36V12l20-5v21" stroke="#6751ae" stroke-width="4" fill="none"/>
      <ellipse cx="101" cy="36" rx="7" ry="5" fill="#6751ae"/><ellipse cx="121" cy="29" rx="7" ry="5" fill="#6751ae"/>
    </g>""")


def tile(doc, i, token, word, kind):
    """Keep row and column fixed as a word piece is sampled, including standalone punctuation."""
    colors = {
        "original": ("#f0ebff", "#dcd3ee", "#4b3985"),
        "mask": ("#f1f2ed", "#d8dfd9", "#8d9c99"),
        "new": ("#ffd09d", "#bc5929", "#713113"),
        "kept": ("#d5efe6", "#b8ddcf", "#125c50"),
    }
    background, stroke, color = colors[kind]
    x, y = 36 + (i % 8) * 132, 282 + (i // 8) * 72
    doc.items.append(f'<g class="{kind}" data-id="{token}" transform="translate({x} {y})">')
    doc.box(0, 0, 124, 64, background, stroke, 10)
    doc.label(10, 18, f"{i + 1:02d}", 14, color if kind != "mask" else "#687b77", 600, "start")
    if kind == "mask":
        for cx in (52, 62, 72):
            doc.dot(cx, 35, 3.2, color)
    else:
        doc.label(62, 46, word.strip(), 24 if len(word.strip()) > 6 else 27, color, 650)
    doc.items.append("</g>")


def reading(ids, codec):
    """Keep punctuation and spacing. Collapse each contiguous masked region to one ellipsis."""
    pieces = []
    for j, token in enumerate(ids):
        if token != MASK:
            pieces.append(codec.decode([token]))
        elif not j or ids[j - 1] != MASK:
            pieces.append(" …")
    text = "".join(pieces).strip()
    if MASK not in ids:
        require(text == codec.decode(ids).strip(), "Token boundary changed the sentence")
    return text


def transcript(data):
    """Use one-based locations in reading order for both Markdown and print."""
    codec = Tokenizer.from_file(str(TOKENIZER))
    rows = []
    for i, frame in enumerate(validate(data), 1):
        positions = ", ".join(str(j + 1) for j in frame["new"])
        rows.append([str(i), positions, reading(frame["tokens"], codec)])
    return ["Round", "Positions filled", "Continuation so far"], rows


def stage(doc, i, ids, new, codec):
    """Display the actual input or sample and compress connected gaps only in the reading line."""
    reference, step = i == 0, i - 1
    count, total = len(ids) - ids.count(MASK), len(ids)
    title = (
        "Original ending"
        if reference
        else ("All positions hidden" if not step else f"Round {step} of {total // 4}")
    )
    kind = "original" if reference else str(step)
    last = i == len(SECONDS) - 1
    doc.items.append(
        f'<g data-stage="{kind}" data-seconds="{SECONDS[i]}" class="phase p{i}{" final" if last else ""}" opacity="{int(last)}">'
    )
    doc.label(36, 251, title, 30, VIOLET if reference else GREEN, 700, "start")
    if reference:
        doc.label(1084, 249, "For comparison only    ·    hidden from the model", 22, VIOLET, 600, "end")
    else:
        doc.label(727, 249, f"{count} / {total} filled", 23, INK, 600, "end")
        for j in range(total // 4):
            doc.box(756 + 42 * j, 232, 34, 15, GREEN if j < step else "#dae4de", radius=5)
    for j, token in enumerate(ids):
        word = codec.decode([token]) if token != MASK else ""
        role = "original" if reference else "mask" if token == MASK else "new" if j in new else "kept"
        tile(doc, j, token, word, role)
    if reference:
        doc.label(
            36,
            603,
            "One tile per token. Read across each row from left to right.",
            21,
            "#52686a",
            500,
            "start",
        )
    else:
        for x, color, label in [
            (36, "#83958f", "Still hidden"),
            (262, "#df783c", "New this round"),
            (543, GREEN, "Already filled"),
        ]:
            doc.dot(x + 8, 596, 8, color)
            doc.label(x + 28, 603, label, 21, INK, 600, "start")
        doc.label(1084, 602, "Four tokens per round", 20, "#52686a", 500, "end")
    doc.box(22, 628, 1076, 134, INK, radius=17)
    legend = "REFERENCE" if reference else "MODEL OUTPUT" if last else "MODEL OUTPUT    ·    … MARKS A GAP"
    doc.label(46, 664, legend, 17, "#ccbdfa" if reference else "#8edecb", 700, "start")
    text = reading(ids, codec)
    lines = wrap(text, width=78)
    require(len(lines) <= 2, "Continuation does not fit")
    doc.items.append('<g class="reading">')
    for line, value in enumerate(lines):
        doc.label(46, 704 + line * 35, value, 26, "#fffdf1", 500, "start")
    doc.items.append("</g></g>")


def animation(data):
    """The first frame is the reference. All remaining frames follow the model input history."""
    _, example = original()
    require(data["reference_ids"] == example["reference_ids"], "Changed reference")
    require((data["run"], data["rule"], data["seed"]) == (RUN, RULE, SEED), "Changed sampling protocol")
    frames = validate(data)
    width, height = 1120, 782
    doc = SVG(width, height, "A story ending masked and generated by the T01 diffusion language model")
    # Give a shrink-to-fit model-card link an intrinsic size while retaining the responsive viewBox.
    # https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/svg
    doc.items[0] = doc.items[0].replace("<svg ", f'<svg width="{width}" height="{height}" ', 1)
    doc.items.append(
        "<desc>" + escape("The model received the prompt, then generated" + data["output"]) + "</desc>"
    )
    doc.items.append(timing())
    header(doc, data["prompt_ids"])
    codec = Tokenizer.from_file(str(TOKENIZER))
    states = [(data["reference_ids"], []), (data["steps"][0]["before"], [])]
    states.extend((frame["tokens"], frame["new"]) for frame in frames)
    for i, (ids, new) in enumerate(states):
        stage(doc, i, ids, new, codec)
    return "\n".join(doc.items + ["</svg>"]) + "\n"


def draw():
    """Regenerate the README animation without model execution or access to held-out data."""
    data = read(TRACE)
    save(ROOT / "docs/figures/denoising.svg", animation(data))
    headings, rows = transcript(data)
    prompt = data["prompt"].strip().replace("\n", "\n\n")
    save(
        ROOT / "reports/denoising.md",
        f"""# How the masked hybrid filled the gaps

[Watch or pause the animation]({PAGES}#denoising) · [Sampling record](../results/examples/T01-confidence4.json) · [Reproduction guide](../docs/guide.md#trace-a-masked-continuation)

The [first validation prompt](../results/T01/validation/16384.json) begins partway through a story. The generator read {len(data["prompt_ids"])} prompt tokens followed by {len(data["output_ids"])} mask tokens. It had no access to the original ending. At each blank, confidence is the probability of the most likely token. In every round the model chose the four blanks with the highest confidence, then sampled independently at those positions before updating the context. Each ellipsis below stands for one or more missing pieces. Positions start at one after the prompt.

## What the model read

{prompt}

## How its continuation developed

{table(rows, headings)}

**Original ending** · {data["reference"].strip()}

The first word fits the prompt. The model then introduces the sun without explanation, and the line about the song watching Tim is difficult to interpret. Both sequences stop at a fixed token count. The first draw was retained unchanged. This is one qualitative example, separate from the accuracy and generation benchmarks.

The [illustration protocol](amendments.md#20-december-2026--illustrative-denoising-example) uses {RUN}, sampling seed {data["seed"]}, {data["device"]} and the [confidence4 rule](../src/residual_lab/score.py). The [recorder](../src/residual_lab/sampling_trace.py) checked that an uninstrumented call gave identical tokens. The [renderer](../src/residual_lab/denoising_art.py) uses the same saved states for this table and the animation.
""",
    )
