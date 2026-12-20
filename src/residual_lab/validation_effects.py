"""Descriptive comparisons on final validation windows, separate from held-out decisions."""

import numpy as np

from .analysis import analyze, contrast
from .comparisons import grouped
from .context import STUDY, write
from .numeric_checks import require, same
from .reports import fmt, save, table


def comparative(data, vectors):
    """Keep the additional comparisons to standard residuals confined to validation."""
    cells = {}
    additional = {}
    count = None
    for (seed, family), group in grouped(data).items():
        for style, row in group.items():
            vector = vectors[row["id"]]
            if count is None:
                count = len(vector)
            require(
                vector.shape == (count,) and np.isfinite(vector).all(), "Incompatible validation vectors"
            )
            same(vector.mean(), row["validation"][-1]["nll"], "Final validation loss")
            cells[family, style, int(seed)] = vector
        # Compare only within the same objective and seed. See reports/amendments.md.
        if "standard" in group:
            baseline = vectors[group["standard"]["id"]]
            for name, style in (("B-M", "mhc"), ("B-A", "attnres"), ("B-MSAR", "msar")):
                if style in group:
                    diff = baseline - vectors[group[style]["id"]]
                    additional.setdefault(f"{family}.{name}", {})[int(seed)] = diff
    effects = analyze(cells)
    effects.update({key: contrast(diffs) for key, diffs in additional.items()})
    # A primary verdict is defined only for the test panel, even once every training seed is present.
    for effect in effects.values():
        effect.pop("decision")
    return effects


def signed(value):
    """Keep the original sign even when a small number rounds to zero."""
    return "—" if value is None else f"{value:+.5f}".replace("-", "−")


def display_rows(effects):
    """Use one column per registered seed and never replace absent cells with zero."""
    for name, effect in effects.items():
        yield [
            name,
            *(
                signed(effect["by_seed"].get(seed, effect["by_seed"].get(str(seed))))
                for seed in STUDY["seed_order"]
            ),
            signed(effect["mean"]),
            fmt(effect["sd"], 5),
            " to ".join(signed(x) for x in effect["ci"]),
        ]


def report(effects):
    """Describe the scale, the source of uncertainty and the direction of every contrast."""
    body = [
        "# Paired validation differences",
        "This [post-registration display](amendments.md#20-december-2026--matched-validation-summaries) "
        "uses only completed models at the common training horizon. The same stories were repeatedly monitored. "
        "These differences cannot decide the [held-out hypotheses](preregistration.md#main-hypothesis-and-decision).",
        "Each entry is a loss difference in natural-log units per token. For a subtraction, positive values mean "
        "that the second model assigned more probability to the actual continuation. A negative value favors the first. "
        "The mean compares matched seeds only. The standard deviation describes the seed estimates. The 95% interval "
        "resamples matched validation documents after averaging their differences over the included seeds. "
        "It excludes variation from retraining. A dash means that the required pair or variance estimate is unavailable.",
        "## Within an objective",
        "B denotes standard residuals, M denotes mHC, A denotes Block AttnRes and J denotes the direct hybrid. "
        "G equals B − J. Positive M−J and A−J indicate an advantage over both individual components. "
        "S equals M + A − B − J. A positive S means the joint loss reduction exceeded the sum of individual "
        "reductions. J−MSAR and A−MSAR compare the separate multi-stream alternative with the two indicated designs.",
        "The [extra validation contrasts](amendments.md#20-december-2026--single-method-comparisons-on-validation) "
        "B−M, B−A and B−MSAR give each method's gain over standard residuals. The masked B−M and B−A rows "
        "directly test adding one residual method to a masked denoiser under this training recipe. "
        "These rows were added after seeing the first Block AttnRes result.",
        "## Across objectives",
        "D subtracts the autoregressive gain G from the masked diffusion gain. The three-way contrast does the same "
        "for S. The MSAR difference does it for J−MSAR. The block prefix substitutes block diffusion for masked diffusion. "
        "An advantage relative to another objective can coexist with a loss increase within either one.",
        table(
            list(display_rows(effects)),
            [
                "Contrast",
                *[str(s) for s in STUDY["seed_order"]],
                "Mean",
                "Seed SD",
                "95% document interval",
            ],
        )
        if effects
        else "All paired comparisons are pending until both models in at least one pair finish.",
        "[Absolute scores and samples](validation.md) · [Numeric record](../results/validation-effects.json) · "
        "[Registered contrasts](../src/residual_lab/analysis.py) · "
        "[Extra comparisons](../src/residual_lab/validation_effects.py) · [Held-out results](endpoints.md)",
    ]
    return "\n\n".join(body)


def publish_validation(data, vectors, directory):
    """Use the figure renderer’s output root so isolated layout fixtures cannot publish a result."""
    effects = comparative(data, vectors)
    write(
        directory / "results/validation-effects.json",
        dict(split="validation", updates=data["updates"], effects=effects),
    )
    save(directory / "reports/validation-effects.md", report(effects))
    return effects
