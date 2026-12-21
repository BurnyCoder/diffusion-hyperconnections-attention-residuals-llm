"""Show the preregistered gain difference for each training seed and both story panels.

See reports/preregistration.md#main-hypothesis-and-decision. Paired document intervals
belong to the seed average. The spread between runs is a different source of variation
(https://arxiv.org/abs/2103.03098).
"""

from math import ceil, isclose
from statistics import mean

from .art import GREEN, INK, SVG, VIOLET
from .context import STUDY
from .validation_effects import signed


def seed_note(data):
    """Distinguish variability between training seeds from uncertainty over stories."""
    test = data["analysis"]["test"]["D"]
    validation = data["validation_effects"]["D"]["by_seed"]
    seed, value = min(test["by_seed"].items(), key=lambda pair: abs(pair[1]))
    earlier = {str(k): v for k, v in validation.items()}[str(seed)]
    return (
        f"The gains were closest on seed {seed}. Masked minus autoregressive gain was "
        f"{signed(value)} on the story test and {signed(earlier)} on validation, in nats per token. "
        f"The test difference varied across training seeds (sample standard deviation {test['sd']:.5f}). "
        "The intervals resample stories with the models held fixed."
    )


def seed_markdown(data, root="", reports="reports/"):
    """Use the same figure and explanation across both repositories and nested reports."""
    if not (note := data.get("seed_note")):
        return ""
    return (
        f"\n\n![Masked minus autoregressive gain on validation and test by seed, with intervals "
        f"for the mean]({root}docs/figures/seed-gains.svg)\n\n{note} "
        f"[Checks and limitations]({reports}reviews/38-completed-matrix.md)"
    )


def seed_figure(data):
    """Use one zero-centered axis, separate rows for paired seeds and a mean with intervals."""
    validation = data.get("validation_effects", {}).get("D")
    test = data.get("analysis", {}).get("test", {}).get("D")
    seeds = STUDY["seed_order"]
    panels = []
    for effect in (validation, test):
        if not effect:
            return None
        values = {int(k): v for k, v in effect["by_seed"].items()}
        if set(values) != set(seeds):
            return None
        if not isclose(mean(values.values()), effect["mean"], abs_tol=1e-12, rel_tol=0):
            raise ValueError("The plotted contrast differs from its paired seed mean")
        panels.append(([values[s] for s in seeds] + [effect["mean"]], effect["ci"]))

    # Include every point and interval, rounding the two extremes away from zero.
    largest = max(abs(v) for points, limits in panels for v in points + limits)
    half = max(1, ceil(100 * largest)) / 100
    center, radius = 514, 340

    def axis(value):
        return round(center + radius * value / half, 3)

    bottom = 194 + 62 * len(seeds)
    title = "Did the hybrid help masked diffusion more than autoregression?"
    fig = SVG(1200, bottom + 120, title)
    fig.box(0, 0, 1200, bottom + 120, "#f9fbfa")
    fig.label(30, 48, title, 32, INK, 700, "start")
    fig.label(
        30, 84, "Difference in gains over standard residuals  ·  nats per token", 22, INK, 450, "start"
    )
    fig.label(30, 132, "Training", 19, INK, 650, "start")
    fig.label(174, 132, "← Larger gain for autoregression", 19, INK, 600, "start")
    fig.label(854, 132, "Larger gain for masked diffusion →", 19, INK, 600, "end")
    fig.box(15, bottom - 30, 1170, 60, "#e5f1ef", radius=6)
    for i in range(-3, 4):
        value = i * half / 3
        x = axis(value)
        fig.line(f"M{x} 155 V{bottom + 30}", "#5e7478" if not i else "#cedbd9", thick=2 if not i else 1)
        fig.label(x, bottom + 59, f"{value:+.3f}".replace("-", "−") if i else "0", 18)
    for i, label in enumerate([f"Seed {s}" for s in seeds] + ["Mean"]):
        fig.label(30, 202 + 62 * i, label, 23, INK, 650, "start")
    for (points, limits), label, x, color, offset in zip(
        panels, ("Validation", "Story test"), (966, 1114), (VIOLET, GREEN), (-10, 10), strict=True
    ):
        fig.label(x, 132, label, 21, color, 700)
        y = bottom + offset
        lo, hi = map(axis, limits)
        fig.line(f"M{lo} {y} H{hi} M{lo} {y - 6} v12 M{hi} {y - 6} v12", color, thick=3)
        for i, point in enumerate(points):
            row = 194 + 62 * i
            fig.dot(axis(point), row + offset, 7, color)
            fig.label(x, row + 8, signed(point), 22, color, 650)
    fig.label(30, bottom + 100, "95% document intervals for the mean", 19, INK, 600, "start")
    for (_, bounds), label, x, color in zip(
        panels, ("Validation", "Story test"), (403, 803), (VIOLET, GREEN), strict=True
    ):
        fig.label(
            x,
            bottom + 100,
            f"{label}   {signed(bounds[0])} to {signed(bounds[1])}",
            19,
            color,
            600,
            "start",
        )
    return fig
