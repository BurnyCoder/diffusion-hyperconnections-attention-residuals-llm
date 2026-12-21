"""Interpret the predeclared contrast without pooling unmatched training seeds.

The gain is standard minus hybrid loss. The practical-size reference comes from
reports/preregistration.md. The SVG uses the same archived records as reports/endpoints.md.
"""

from itertools import groupby
from math import expm1, isclose
from statistics import mean

from .art import GREEN, INK, LABELS, ORANGE, SVG, VIOLET
from .validation_effects import signed


def overview(data):
    """Count descriptive wins on held-out stories without interpreting paired runs as independent."""
    test = data.get("analysis", {}).get("test", {})
    gains = [
        value for key, item in test.items() if key.endswith(".G") for value in item["by_seed"].values()
    ]
    if not gains:
        return ""
    statement = (
        f"The hybrid predicted unseen story endings better than standard residuals in "
        f"{sum(x > 0 for x in gains)} of {len(gains)} matched comparisons. Each comparison holds "
        "the training objective and seed fixed."
    )
    if (item := test.get("masked.M-J")) and min(item["by_seed"].values()) < 0 < max(
        item["by_seed"].values()
    ):
        statement += " Against mHC alone, the masked models changed rank across seeds."
    if (d := test.get("D")) and len(d["by_seed"]) == 1:
        seed, difference = next(iter(d["by_seed"].items()))
        if difference > 0:
            statement += (
                f" The gain was larger for masked diffusion than for autoregression on seed {seed}."
            )
        else:
            statement += (
                f" The gain was no larger for masked diffusion than for autoregression on seed {seed}."
            )
        statement += " Only that seed allows the comparison, so the main hypothesis remains unresolved."
    elif d:
        gains = d["by_seed"].values()
        statement += (
            f" The masked gain exceeded the autoregressive gain on {sum(x > 0 for x in gains)} "
            f"of {len(gains)} matched seeds."
        )
        if (s := test.get("masked.S")) and max(s["by_seed"].values()) < 0:
            statement += (
                " In masked diffusion, combining the methods gave less than the sum of their "
                "separate gains on every matched seed."
            )
        if data.get("runs"):
            cells = scored_models(data)
            if all(
                cells[str(seed), "ar", "hybrid"]["test"] < cells[str(seed), "masked", "hybrid"]["test"]
                for seed in d["by_seed"]
            ):
                statement += (
                    " The autoregressive hybrid still had lower absolute loss on every matched seed."
                )
    statement += " We resumed training after seeing the first test results and reused the same stories."
    return statement


def scored_models(data):
    """Keep the original seed on each complete test record, including the AR controls."""
    return {
        (str(row["seed"]), row["family"], row["residual"]): row
        for row in data["runs"]
        if row["stage"] == "evaluated"
    }


def paired_costs(data):
    """Join full-panel losses to matched training times and measured left-to-right sampling rates."""
    cells = scored_models(data)
    test = data.get("analysis", {}).get("test", {})
    rates = {row["id"]: row["left_tps"] for row in data.get("secondary", [])}
    rows = []
    for family in ("masked", "block", "ar"):
        for seed, gain in test.get(f"{family}.G", {}).get("by_seed", {}).items():
            seed = str(seed)
            b, j = (cells[seed, family, design] for design in ("standard", "hybrid"))
            if not isclose(b["test"] - j["test"], gain, abs_tol=1e-12, rel_tol=0):
                raise ValueError(f"{family} {seed} published gain differs from matched losses")
            base, joint = b["id"], j["id"]
            rows.append(
                [
                    LABELS[family],
                    seed,
                    f"{base} → {joint}",
                    f"{b['test']:.5f}",
                    f"{j['test']:.5f}",
                    signed(gain),
                    f"{60 * b['hours']:.1f} → {60 * j['hours']:.1f}",
                    *(f"{rates[base][n]:.1f} → {rates[joint][n]:.1f}" for n in ("1", "8")),
                ]
            )
    return dict(
        columns=["Family", "Seed", "B → J", "Loss B", "Loss J", "Gain", "Train min", "Batch 1", "Batch 8"],
        rows=rows,
        note=(
            "Arrows go from standard (B) to hybrid (J). Positive B − J means lower TinyStories test "
            "loss in nats per token. Active minutes include validation and checkpointing. Batch rates "
            "are total tokens/s for left-to-right GPU generation. Browser chat runs on the CPU. "
            "Timing depends on implementation, order and machine load."
        ),
    )


def matched_answer(data):
    """Report the four absolute scores and two gains on exactly the primary matched seeds."""
    contrast = data.get("analysis", {}).get("test", {}).get("D")
    if not contrast:
        return ""
    seeds = [str(seed) for seed in contrast["by_seed"]]
    cells = scored_models(data)

    def loss(family, design):
        return mean(cells[s, family, design]["test"] for s in seeds)

    b, j = loss("masked", "standard"), loss("masked", "hybrid")
    base, joint = loss("ar", "standard"), loss("ar", "hybrid")
    gain, ar_gain = b - j, base - joint
    d = contrast["mean"]
    if not isclose(gain - ar_gain, d, abs_tol=1e-12, rel_tol=0):
        raise ValueError("The four matched checkpoint scores do not reproduce the primary contrast")
    coverage = ("seed " if len(seeds) == 1 else "seeds ") + ", ".join(seeds)
    result = (
        f"On {coverage}, combining the two paths changed masked diffusion loss from {b:.5f} to {j:.5f} "
        f"and autoregressive loss from {base:.5f} to {joint:.5f} nats per token. "
    )
    if gain > ar_gain > 0 and joint < j:
        result += "Masked diffusion improved more, but the autoregressive hybrid still predicted the story endings better."
    else:
        result += f"The respective gains were {gain:+.5f} and {ar_gain:+.5f}. Positive values indicate lower loss."
    return result


def practical_size(effect):
    """Exponentiate both limits in the original order because the mapping is increasing."""
    low, high = map(expm1, effect["ci"])
    return (
        "Divide standard by hybrid perplexity in each family. Comparing those ratios for masked "
        f"diffusion versus autoregression gives a relative difference of {expm1(effect['mean']):+.2%} "
        f"(paired 95% document interval {low:+.2%} to {high:+.2%}). "
        "The preregistered practical reference is 1%."
    )


def control_figure(data, seed=None):
    """Two-point plot for complete pairs and a separate table of generation trade-offs."""
    records = data.get("secondary", [])
    if not records:
        return None
    tested = [r for r in data["runs"] if r["stage"] == "evaluated"]
    if [r["id"] for r in tested] != [q["id"] for q in records]:
        raise ValueError("Secondary summaries are missing or out of evaluation order")
    if seed is not None:
        tested = [r for r in tested if str(r["seed"]) == str(seed)]
        selected = {r["id"] for r in tested}
        records = [r for r in records if r["id"] in selected]
        if not records:
            return None
    groups = [
        (family, seed, list(group))
        for (family, seed), group in groupby(
            zip(tested, records, strict=True), key=lambda x: (x[0]["family"], x[0]["seed"])
        )
    ]
    height = 246 + len(records) * 34 + len(groups) * 42
    fig = SVG(1280, height, "Two-fact pair accuracy by question type and confidence-group speed and loss")
    fig.box(0, 0, 1280, height, "#fbfcfa")
    fig.label(25, 45, "When do the models answer both questions correctly?", 31, INK, 700, "start")
    fig.label(25, 83, "Change the location", 20, GREEN, 700, "start")
    fig.label(258, 83, "One candidate appears.", 20, INK, 450, "start")
    fig.label(25, 114, "Change the container", 20, VIOLET, 700, "start")
    fig.label(258, 114, "Both candidates appear.", 20, INK, 450, "start")
    fig.label(1248, 83, "Generation · four positions versus one", 20, ORANGE, 700, "end")
    fig.label(1248, 114, "Confidence order, batch size one", 20, INK, 450, "end")
    fig.label(25, 164, "Checkpoint", 19, INK, 650, "start")
    start, width = 294, 458
    for step in (0, 0.25, 0.5, 0.75, 1):
        x = start + step * width
        fig.label(x, 164, f"{step:.0%}", 18)
        fig.line(f"M{x} 174 V{height - 72}", "#859190" if step == 0.25 else "#d7e4df", thick=1.5)
    for x, label, color in [
        (839, "Location", GREEN),
        (956, "Container", VIOLET),
        (1083, "Speed", INK),
        (1200, "Δ loss", INK),
    ]:
        fig.label(x, 164, label, 19, color, 650)
    y = 176
    for family, seed, entries in groups:
        fig.box(12, y, 1256, 34, "#e4f2ee", radius=4)
        fig.label(25, y + 24, f"{LABELS[family]}  ·  seed {seed}", 20, INK, 700, "start")
        y += 42
        for model, result in entries:
            fig.label(25, y + 21, f"{model['id']}  ·  {LABELS[model['residual']]}", 19, INK, 500, "start")
            points = [start + width * result[k] for k in ("location", "container")]
            fig.line(f"M{points[0]} {y + 14} H{points[1]}", "#afc0bb", thick=3)
            for x, key, color, label_x in [
                (points[0], "location", GREEN, 839),
                (points[1], "container", VIOLET, 956),
            ]:
                fig.dot(x, y + 14, 7, color)
                fig.label(label_x, y + 21, f"{result[key]:.1%}", 19, color, 600)
            rate = "—" if family == "ar" else f"{result['speed']:.2f}×"
            loss = "—" if family == "ar" else f"{result['penalty']:+.4f}"
            fig.label(1083, y + 21, rate, 19)
            fig.label(1200, y + 21, loss, 19)
            y += 34
    fig.label(
        25,
        height - 42,
        "Independent guesses have 25% expected pair accuracy. The two subsets differ in more than word overlap.",
        19,
        INK,
        500,
        "start",
    )
    fig.label(
        25,
        height - 15,
        "Speed is a tokens-per-second ratio. Positive Δ loss means worse reference likelihood in nats per token. Dashes mark inapplicable rules.",
        18,
        INK,
        500,
        "start",
    )
    return fig
