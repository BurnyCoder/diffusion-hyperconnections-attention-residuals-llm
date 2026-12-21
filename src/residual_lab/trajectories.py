"""Descriptive equal-exposure differences following Wang §5.1, with a separate timing summary.

https://aclanthology.org/2026.babylm-main.68.pdf#page=5
https://github.com/YpLarryWang/attnres4babylm2026/blob/5f5acd0d0898b2414e37cb00d6ca76a79cb396a9/analysis/diag_supp_analysis.py#L201-L221
"""

import math
from itertools import pairwise

from .art import COLORS, INK, LABELS, SVG
from .comparisons import STYLES, delta, grouped
from .context import STUDY, write
from .reports import save, table

TOKENS = STUDY["windows_per_update"] * STUDY["context"]


def trajectories(data):
    """Match final runs before comparing any earlier panels. Never compare across seeds."""
    paired = []
    for (seed, family), group in grouped(data).items():
        if "standard" not in group or len(group) < 2:
            continue
        base = group["standard"]["validation"]
        target = base[-1]["nll"]
        steps = [math.ceil(i * data["updates"] / 20) for i in range(21)]
        methods = {}
        for style in STYLES:
            if style not in group:
                continue
            row = group[style]
            series = row["validation"]
            times = [point["elapsed"] for point in series]
            if (
                [p["step"] for p in series] != steps
                or not all(math.isfinite(p["nll"]) for p in series)
                or not all(math.isfinite(t) and t > 0 for t in times)
                or any(b <= a for a, b in pairwise(times))
            ):
                raise ValueError(f"Unmatched or invalid trajectory for {row['id']}")
            gains = [b["nll"] - m["nll"] for b, m in zip(base, series, strict=True)]
            first = next((i for i, p in enumerate(series) if p["nll"] <= target), None)
            methods[style] = dict(
                id=row["id"], gain=gains, first=first, elapsed=times[first] if first is not None else None
            )
        paired.append(dict(seed=seed, family=family, steps=steps, target=target, methods=methods))
    return paired


def figure(groups):
    """Center a shared linear scale on zero and retain every signed validation difference."""
    peak = max(abs(v) for group in groups for m in group["methods"].values() for v in m["gain"])
    limit = max(0.01, math.ceil(peak * 100) / 100)
    height = 72 + 244 * len(groups)
    svg = SVG(1080, height, "Matched validation loss changes throughout training")
    svg.box(1, 1, 1078, height - 2, "#fff", "#cad7d4", 14)
    svg.label(24, 37, "Standard minus alternative   ·   nats/token", 20, INK, 700, "start")
    for j, style in enumerate(STYLES[1:]):
        x = 515 + j * 140
        svg.dot(x, 30, 5, COLORS[style])
        svg.label(x + 12, 36, LABELS[style], 17, COLORS[style], 650, "start")
    for i, group in enumerate(groups):
        center = 154 + 244 * i
        svg.label(22, center - 25, LABELS[group["family"]], 18, INK, 650, "start")
        svg.label(22, center + 2, f"Seed {group['seed']}", 16, INK, 500, "start")
        for tick in (1, 0, -1):
            y = center - 79 * tick
            svg.line(f"M180 {y} H1040", "#78918f" if not tick else "#d7e1df", thick=1.5)
            svg.label(166, y + 6, f"{tick * limit:+.2f}" if tick else "0", 16, anchor="end")
        steps = group["steps"]
        xs = [180 + 860 * step / steps[-1] for step in steps]
        for j in range(0, len(steps), 5):
            svg.label(xs[j], center + 104, f"{steps[j] * TOKENS / 1e6:.1f}", 16)
        svg.label(610, center + 129, "Million source tokens seen", 16)
        for style, values in group["methods"].items():
            if style == "standard":
                continue
            points = [(x, center - 79 * gain / limit) for x, gain in zip(xs, values["gain"], strict=True)]
            color = COLORS[style]
            svg.line("M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in points), color, thick=2.3)
            for x, y in points:
                svg.dot(x, y, 3.5, color)
    svg.save("validation-gains")


def publish_trajectories(data, directory):
    """Write observed first matches and every paired difference alongside the raw curves."""
    groups = trajectories(data)
    write(
        directory / "results/trajectories.json",
        dict(split="validation", tokens_per_update=TOKENS, groups=groups),
    )
    deferred = any(r["stage"] == "postponed" for r in data["runs"])
    scope_note = (
        "Postponed runs are excluded under the [amended scope](amendments.md#evaluation-after-t24). "
        if deferred
        else f"All {len(data['runs'])} completed runs across both waves are included. "
    )
    sections = [
        "# How did the gains change during training?",
        "This [post hoc comparison](amendments.md) uses the monitored stories. It includes every finished pair "
        f"with the same training seed, objective and source windows. {scope_note}"
        "See the [ordered runs](runs.md) and [held-out decision](preregistration.md).",
        "## Time to the standard model’s final loss",
        "Take the standard model’s final validation loss in nats per target token as the reference for that group. "
        "For each model, including standard, find the first recorded loss at or below the unrounded reference. "
        "Time includes validation on the retained trajectory. The ratio divides active time to this observation "
        "by the standard model’s time to its own first match. A ratio above one means slower. "
        "A dash means no recorded match. The last column checks whether the endpoint also meets the reference.",
        "A first match can be temporary. These times depend on the spacing of the checks and this GPU. "
        "The comparison does not locate the first crossing between checks, change stopping or show a compute saving.",
    ]
    rows, details = [], []
    for g in groups:
        models = g["methods"]
        label = f"{LABELS[g['family']]} · {g['seed']}"
        for style, m in models.items():
            first, seconds, run = m["first"], m["elapsed"], m["id"]
            step = g["steps"][first] if first is not None else None
            rows.append(
                [
                    label,
                    f"[{run}](../results/{run}/train.json)",
                    LABELS[style],
                    f"{g['target']:.5f}",
                    f"{step:,}" if step is not None else "—",
                    f"{step * TOKENS:,}" if step is not None else "—",
                    f"{seconds / 60:.2f}" if seconds is not None else "—",
                    f"{seconds / models['standard']['elapsed']:.2f}×" if seconds is not None else "—",
                    "Yes" if m["gain"][-1] >= 0 else "No",
                ]
            )
        differences = [
            [
                step,
                f"{step * TOKENS:,}",
                *[delta(models[s]["gain"][i]) if s in models else "—" for s in STYLES[1:]],
            ]
            for i, step in enumerate(g["steps"])
        ]
        details.extend(
            ["### " + label, table(differences, ["Update", "Tokens", *[LABELS[s] for s in STYLES[1:]]])]
        )
    if groups:
        figure(groups)
        sections.extend(
            [
                table(
                    rows,
                    [
                        "Objective · seed",
                        "Run",
                        "Design",
                        "Reference",
                        "Update",
                        "Source tokens",
                        "Minutes",
                        "Time ratio",
                        "At end?",
                    ],
                ),
                "## Validation advantage at equal exposure",
                "Following [Wang, Eq. 4](https://aclanthology.org/2026.babylm-main.68.pdf#page=5), subtract the "
                "alternative’s loss from standard loss at the same update. Positive values favor the alternative. "
                "The same documents and models recur along each line. These points are dependent. "
                "Lines connect scheduled measurements. The points at zero tokens describe initialization.",
                "![Validation advantage over standard at matched updates](../docs/figures/validation-gains.svg)",
                *details,
            ]
        )
    else:
        sections.append("No complete validation pair yet.")
    sections.append(
        "[Machine-readable comparison](../results/trajectories.json) · [Code](../src/residual_lab/trajectories.py) · "
        "[First masked group review](reviews/14-trajectory.md) · [Final paired intervals](validation-effects.md) · "
        "[Loss by active time](../docs/figures/nll-minutes.svg)"
    )
    save(directory / "reports/trajectories.md", "\n\n".join(sections))
