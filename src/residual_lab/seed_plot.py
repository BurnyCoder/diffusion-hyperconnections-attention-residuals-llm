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
    extra = ""
    if audit := data.get("audit_sensitivity", {}).get("primary_D"):
        extra = (
            f" Across the three seeds, a paired t-test gives p = {audit['p_seed']:.3f} "
            f"(seed 95% CI {signed(audit['seed_ci'][0])} to {signed(audit['seed_ci'][1])}), "
            f"two-way SE_total = {audit['se_total']:.5f} is {audit['se_ratio']:.2f}× larger than "
            f"fixed-weights SE_doc = {audit['se_doc']:.5f}, and Seed 17 accounts for "
            f"{audit['seed17_share_pct']:.1f}% of the three-seed sum while continuation seeds "
            "29 and 43 individually span zero."
        )
    return (
        f"The gains were closest on seed {seed}. Masked minus autoregressive gain was "
        f"{signed(value)} on the story test and {signed(earlier)} on validation, in nats per token. "
        f"The test difference varied across training seeds (sample standard deviation {test['sd']:.5f}). "
        "The intervals resample stories with the models held fixed."
        + extra
    )


def seed_markdown(data, root="", reports="reports/"):
    """Use the same figure and explanation across both repositories and nested reports."""
    if not (note := data.get("seed_note")):
        return ""
    return (
        f"\n\n![Masked minus autoregressive gain on validation and test by seed, with intervals "
        f"for the mean]({root}docs/figures/seed-gains.svg)\n\n{note} "
        f"[Checks and limitations]({reports}reviews/38-completed-matrix.md) · "
        f"[Independent audit]({reports}reviews/42-independent-audit.md)"
    )


def seed_figure(data):
    """Use one zero-centered axis, separate rows for paired seeds and a mean with intervals.

    Local explanation:
        When audit_sensitivity.primary_D.per_seed_ci is present in data, each
        individual Story test seed row also renders its paired 95% document CI
        so readers can directly see that Seeds 29 and 43 individually cross zero,
        and the footer reports the 3-seed t-test p-value and two-way SE_total.
    """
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

    audit_d = data.get("audit_sensitivity", {}).get("primary_D", {})
    per_seed_ci = audit_d.get("per_seed_ci", {})
    extra_bounds = [b for s in seeds if str(s) in per_seed_ci for b in per_seed_ci[str(s)]]

    # Include every point and interval, rounding the two extremes away from zero.
    largest = max([abs(v) for points, limits in panels for v in points + limits] + [abs(v) for v in extra_bounds])
    half = max(1, ceil(100 * largest)) / 100
    center, radius = 514, 340

    def axis(value):
        return round(center + radius * value / half, 3)

    bottom = 194 + 62 * len(seeds)
    extra_h = 34 if audit_d else 0
    title = "Did the hybrid help masked diffusion more than autoregression?"
    fig = SVG(1200, bottom + 120 + extra_h, title)
    fig.box(0, 0, 1200, bottom + 120 + extra_h, "#f9fbfa")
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
            if label == "Story test" and i < len(seeds) and str(seeds[i]) in per_seed_ci:
                s_lo, s_hi = map(axis, per_seed_ci[str(seeds[i])])
                sy = row + offset
                fig.line(f"M{s_lo} {sy} H{s_hi} M{s_lo} {sy - 5} v10 M{s_hi} {sy - 5} v10", color, thick=2)
            fig.dot(axis(point), row + offset, 7, color)
            fig.label(x, row + 8, signed(point), 22, color, 650)
    fig.label(30, bottom + 100, "95% document intervals (mean & seeds)", 18, INK, 600, "start")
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
    if audit_d:
        s_ci = audit_d["seed_ci"]
        fig.label(
            30,
            bottom + 132,
            f"3-seed test uncertainty: paired t₂ p = {audit_d['p_seed']:.3f}  ·  "
            f"seed 95% CI {signed(s_ci[0])} to {signed(s_ci[1])}  ·  "
            f"SE_total = {audit_d['se_total']:.5f} ({audit_d['se_ratio']:.2f}× SE_doc)",
            17,
            INK,
            550,
            "start",
        )
    return fig
