"""Display the preregistered hybrid reads without re-evaluating the network.

See model.combine and diagnose.routing. PyTorch computes the cosine per token before averaging.
https://docs.pytorch.org/docs/2.16/generated/torch.nn.functional.cosine_similarity.html
"""

import math

from .art import GREEN, INK, LABELS, SVG, VIOLET
from .context import RESULTS, STUDY, read


def checked(trace, layers):
    """Keep both sublayers of every block and the output head, allowing FP32 cosine roundoff."""
    if len(trace) != 2 * layers + 1:
        raise ValueError("Incomplete hybrid profile")
    clean = []
    for stream, depth, cosine in trace:
        if (
            not all(map(math.isfinite, (stream, depth, cosine)))
            or min(stream, depth) < 0
            or abs(cosine) > 1 + 1e-6
        ):
            raise ValueError("Invalid hybrid profile")
        clean.append([stream, depth, max(-1, min(1, cosine))])
    return clean


def draw(row, trace, ceiling):
    """Plot lengths on a common zero-based axis and alignment on its full possible scale."""
    name = row["id"]
    title = f"{name}   /   {LABELS[row['family']]}   ·   Seed {row['seed']}"
    svg = SVG(1000, 372, title + ". Mean lengths of the two residual reads and mean cosine by sublayer.")
    svg.box(1, 1, 998, 370, "#fff", "#cad7d4", 14)
    svg.label(24, 33, title, 22, INK, 700, "start")
    svg.label(502, 33, "●  mHC stream read", 19, GREEN, 700, "start")
    svg.label(739, 33, "■  AttnRes depth read", 19, VIOLET, 700, "start")
    svg.label(24, 72, "Mean", 18, INK, 600, "start")
    svg.label(24, 94, "length", 18, INK, 600, "start")
    svg.label(24, 218, "Mean", 18, INK, 600, "start")
    svg.label(24, 240, "cosine", 18, INK, 600, "start")
    svg.label(24, 352, "Sublayer", 17, INK, 600, "start")
    # Keep the head separate from the numbered attention / feed-forward operations.
    last = len(trace) - 1
    xs = [150 + i * 800 / last for i in range(len(trace))]
    for i, x in enumerate(xs):
        svg.label(x + 7 if i == last else x, 352, "Head" if i == last else i + 1, 17)
    for y, tick in [(62, ceiling), (117, ceiling // 2), (172, 0), (212, "+1"), (267, 0), (322, "−1")]:
        svg.line(f"M150 {y} H950", "#9aaead" if tick == 0 else "#d7e1df", thick=1.5)
        svg.label(132, y + 6, tick, 17, anchor="end")

    def plot(column, position, color):
        """Use different markers to distinguish the two lengths without relying on color."""
        points = [(x, position(values[column])) for x, values in zip(xs, trace, strict=True)]
        svg.line("M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in points), color, thick=2.5)
        for x, y in points:
            if column == 1:
                svg.box(x - 4.5, y - 4.5, 9, 9, color, radius=0)
            else:
                svg.dot(x, y, 4.6, color)

    for index, ink in enumerate((GREEN, VIOLET)):
        plot(index, lambda value: 172 - 110 * value / ceiling, ink)
    plot(2, lambda value: 267 - 55 * value, INK)
    svg.save("readouts-" + name)


def publish(data):
    """Extract completed traces once for the paper and the interactive figure."""
    profiles = {}
    models = {}
    for row in data["runs"]:
        name = row["id"]
        folder = RESULTS / name
        path = folder / "diagnostics.json"
        if row["residual"] != "hybrid" or not path.exists():
            continue
        model, observation = read(folder / "train.json"), read(path)
        if observation["checkpoint"] != model["weights"]["sha256"]:
            raise ValueError(f"{name} profile belongs to a different checkpoint")
        layers = STUDY["models"][data["plan"]["size"]]["layers"]
        profiles[name] = checked(observation["routing"]["reads"], layers)
        models[name] = row
    if profiles:
        peak = max(max(s, d) for values in profiles.values() for s, d, _ in values)
        ceiling = 2 * max(1, math.ceil(peak / 2))
        for name, trace in profiles.items():
            draw(models[name], trace, ceiling)
    return profiles
