"""Display every estimated story-test contrast on one linear scale, with no missing-seed imputation.

Intervals come from analysis.py. SVG paths use the shared renderer in art.py.
https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path
"""

from math import ceil

from .art import GREEN, INK, SVG, VIOLET
from .highlights import FAMILIES
from .validation_effects import signed

WITHIN = {
    "G": "Standard − hybrid",
    "M-J": "mHC − hybrid",
    "A-J": "AttnRes − hybrid",
    "S": "Gain beyond addition",
    "J-MSAR": "Hybrid − MSAR",
    "A-MSAR": "AttnRes − MSAR",
}
BETWEEN = {
    "D": "Hybrid gain",
    "three_way": "Gain beyond addition",
    "msar_difference": "MSAR gain over hybrid",
}


def forest(test):
    """Report signed estimates and paired document intervals with a common zero line."""
    groups = []
    for key, label in FAMILIES.items():
        rows = [(title, test[f"{key}.{t}"]) for t, title in WITHIN.items() if f"{key}.{t}" in test]
        if rows:
            groups.append((label, rows, GREEN))
    for prefix, label in (("", "Masked diffusion"), ("block_", "Block diffusion")):
        rows = [(title, test[prefix + t]) for t, title in BETWEEN.items() if prefix + t in test]
        if rows:
            groups.append((f"{label} minus autoregression", rows, VIOLET))
    if not groups:
        return None
    if sum(len(r) for _, r, _ in groups) != len(test):
        raise ValueError("Unlabeled held-out contrast")
    limit = max(abs(x) for entry in test.values() for x in [*entry["ci"], entry["mean"]])
    extent = max(1, ceil(100 * limit)) / 100
    center, radius, row_height = 583, 232, 35
    height = 193 + row_height * len(test) + 46 * len(groups)
    chart = SVG(1280, height, "Held-out TinyStories loss differences and paired 95% document intervals")
    chart.box(0, 0, 1280, height, "#fbfcfa")
    chart.label(28, 46, "Which designs predicted new stories better?", 32, INK, 700, "start")
    chart.label(
        28,
        81,
        "Mean loss differences in nats per token   /   Positive pair differences favor the second design.",
        21,
        INK,
        400,
        "start",
    )
    chart.label(28, 126, "Comparison", 19, INK, 650, "start")
    chart.label(913, 126, "Seeds", 19, INK, 650)
    chart.label(1117, 126, "Mean  [95% interval]", 19, INK, 650)
    for position in (-1, -0.5, 0, 0.5, 1):
        x = center + radius * position
        tick = f"{extent * position:+.3f}".replace("-", "−") if position else "0"
        chart.label(x, 126, tick, 18)
        chart.line(f"M{x} 137 V{height - 53}", "#91a4a8" if not position else "#d7e4df", thick=1.5)
    y = 138
    for label, rows, color in groups:
        chart.box(12, y, 1256, 37, "#e4f2ee" if color == GREEN else "#eeeaf8", radius=4)
        chart.label(28, y + 26, label, 21, color, 700, "start")
        y += 46
        for title, effect in rows:
            low, high = effect["ci"]
            first, mean, last = (center + radius * value / extent for value in (low, effect["mean"], high))
            chart.label(28, y + 22, title, 20, INK, 500, "start")
            chart.line(f"M{first} {y + 15} H{last}", color, thick=4)
            for x in (first, last):
                chart.line(f"M{x} {y + 8} v14", color, thick=2)
            chart.dot(mean, y + 15, 7, color)
            chart.label(913, y + 22, ", ".join(map(str, effect["by_seed"])), 18)
            interval = f"{signed(effect['mean'])}  [{signed(low)}, {signed(high)}]"
            chart.label(1117, y + 22, interval, 18, INK, 550)
            y += row_height
    chart.label(
        28,
        height - 19,
        "Intervals resample paired stories at fixed weights. They exclude variation from retraining.",
        19,
        INK,
        500,
        "start",
    )
    return chart
