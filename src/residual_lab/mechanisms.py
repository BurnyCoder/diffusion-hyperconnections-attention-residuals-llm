"""Frozen-checkpoint effects on two distinct outcomes, from the validation intervention archives.

Each point uses paired documents and the score is intervention minus comparator.
See reports/preregistration.md and https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html.
"""

from math import ceil, floor, log10

from .art import GREEN, INK, SVG, VIOLET
from .comparisons import CONTROLS
from .context import RESULTS, read


def domain(effects):
    """Choose one linear scale per outcome. Include zero and the full interval even for reversals."""
    values = [0.0]
    for _, record in effects:
        values.extend([record["mean"], *record["ci"]])
    lo, hi = min(values), max(values)
    step = 10 ** floor(log10(hi - lo if hi > lo else 1))
    return floor(lo / step) * step, max(ceil(hi / step) * step, floor(lo / step) * step + step)


def panels(d):
    """The last reconstruction effect compares two interventions, unlike the other three."""
    roles = d["routing"]
    return (
        [
            (CONTROLS[key], d["controls"][key]["delta"])
            for key in ("no_stream", "no_depth", "uniform", "identity")
        ],
        [
            ("Global − intact", roles["effects"]["global"]),
            ("Matched − intact", roles["effects"]["match"]),
            ("Swapped − intact", roles["effects"]["swap"]),
            ("Swapped − matched", roles["swap_minus_match"]),
        ],
    )


def draw_panel(svg, y, title, effects, color):
    """Directly label all points and whiskers, including effects too small to see at the full scale."""
    lo, hi = domain(effects)

    def x(v):
        return 277 + 354 * (v - lo) / (hi - lo)

    n = len(effects[0][1]["per_document"])
    svg.label(26, y, title, 20, color, 700, "start")
    svg.label(942, y, f"{n} stories", 17, color, 650, "end")
    for j in range(5):
        tick = lo + (hi - lo) * j / 4
        svg.line(f"M{x(tick)} {y + 18} v138", "#dce4e1", thick=1)
        svg.label(x(tick), y + 178, f"{tick:.3g}", 15)
    svg.line(f"M{x(0)} {y + 18} v138", "#70868a", thick=1.5)
    for i, (name, record) in enumerate(effects):
        yy = y + 36 + i * 35
        left, right = record["ci"]
        mean = record["mean"]
        svg.label(26, yy + 6, name, 17, INK, 600, "start")
        svg.line(
            f"M{x(left)} {yy} H{x(right)} M{x(left)} {yy - 6} v12 M{x(right)} {yy - 6} v12",
            color,
            thick=2.5,
        )
        svg.dot(x(mean), yy, 4.5, color)
        svg.label(655, yy + 6, f"{mean:+.4f}", 17, INK, 650, "start")
        svg.label(942, yy + 6, f"[{left:+.4f}, {right:+.4f}]", 16, INK, 450, "end")


def intervention_figure(row):
    """Generate an appendix figure for every direct masked hybrid in seed order."""
    name = row["id"]
    path = RESULTS / name / "diagnostics.json"
    d = read(path)
    continuation, reconstruction = panels(d)
    if d["checkpoint"] != read(path.with_name("train.json"))["weights"]["sha256"]:
        raise ValueError(f"Different intervention checkpoint in {name}")
    svg = SVG(970, 562, name + " validation loss changes with paired document bootstrap intervals")
    svg.box(1, 1, 968, 560, "#ffffff", "#d2dfdb", 14)
    svg.label(
        26,
        38,
        f"{name}   /   Masked diffusion with mHC and AttnRes   ·   Seed {row['seed']}",
        23,
        INK,
        700,
        "start",
    )
    svg.label(
        26,
        69,
        "Higher values mean greater loss. Whiskers show paired 95% intervals. Each panel has its own scale.",
        17,
        INK,
        500,
        "start",
    )
    draw_panel(svg, 111, "Continuation loss change   ·   nats per target token", continuation, GREEN)
    svg.line("M26 313 H943", "#d2dfdb", thick=1)
    draw_panel(svg, 354, "Reconstruction loss change   ·   nats per masked token", reconstruction, VIOLET)
    svg.save("interventions-" + name)
