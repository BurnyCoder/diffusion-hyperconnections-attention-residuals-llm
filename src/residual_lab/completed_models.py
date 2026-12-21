"""Report absolute held-out losses and time by architecture after the last scheduled run.

The [registration](../../reports/preregistration.md) fixes the seed set and paired endpoint.
The [NeurIPS checklist](https://neurips.cc/public/guides/PaperChecklist) calls for explicit
units of uncertainty and resource accounting. The estimates here are descriptive.
"""

from datetime import datetime, timedelta, timezone
from math import isfinite
from statistics import mean, stdev

from .art import LABELS
from .comparisons import STYLES, grouped
from .context import RUNS, STUDY
from .reports import table
from .scope import ACTIVE, CONTINUATION


def _elapsed(rows):
    """The UTC field in evaluate.py is a start. Its monotonic duration gives the estimated end."""
    start = min(datetime.fromisoformat(r["started"]) for r in rows).astimezone(timezone.utc)
    finish = max(
        datetime.fromisoformat(r["eval_started"]) + timedelta(seconds=r["eval_seconds"]) for r in rows
    ).astimezone(timezone.utc)
    hours = (finish - start).total_seconds() / 3600
    return (
        f"About {hours:.2f} h elapsed from the first training start ({start:%d %b %Y %H:%M} UTC) "
        f"to the end of the last evaluation ({finish:%d %b %Y %H:%M} UTC). This includes pauses "
        "and publication between runs. It excludes preparation and the final release."
    )


def _loss(jobs, metric):
    """Across-seed sample SD uses n−1. See https://docs.python.org/3/library/statistics.html#statistics.stdev."""
    values = [r[metric] for r in jobs]
    if not all(isfinite(x) and x >= 0 for x in values):
        raise ValueError(f"Invalid {metric} loss")
    return f"{mean(values):.5f} ± {stdev(values):.5f}"


def completed_models(data):
    """Never infer completion from an active subset or pool unmatched checkpoints."""
    runs = data["runs"]
    if len(runs) != len(RUNS) or any(row["stage"] != "evaluated" for row in runs):
        return {}
    for job, row in zip(RUNS, runs, strict=True):
        if any(job[key] != row[key] for key in ("id", "seed", "family", "residual")):
            raise ValueError("Completed model differs from its registered assignment")
    groups = grouped(data)
    seeds = [str(seed) for seed in STUDY["seed_order"]]
    rows = []
    for family in dict.fromkeys(r["family"] for r in RUNS):
        for style in STYLES:
            jobs = [groups[seed, family][style] for seed in seeds]
            rows.append(
                [
                    LABELS[family],
                    LABELS[style],
                    " / ".join(r["id"] for r in jobs),
                    f"{data['sizes'][style]:,}",
                    _loss(jobs, "test"),
                    _loss(jobs, "web"),
                    f"{60 * mean(r['hours'] for r in jobs):.2f}",
                    f"{mean(r['eval_seconds'] for r in jobs) / 60:.2f}",
                ]
            )
    return dict(
        title="Completed models by objective",
        status=(
            f"All {len(runs)} scheduled runs are complete. No jobs or waiting time remain. "
            f"The first {len(ACTIVE)} covered all of seed {seeds[0]} and both diffusion objectives "
            f"on seed {seeds[1]}. The final {len(CONTINUATION)} completed autoregression on seed "
            f"{seeds[1]} and all of seed {seeds[2]} with the same training schedule."
        ),
        elapsed=_elapsed(runs),
        columns=[
            "Family",
            "Design",
            "Run IDs",
            "Parameters",
            "Story loss",
            "Web loss",
            "Train min",
            "Eval min",
        ],
        rows=rows,
        note=(
            f"Run IDs follow seeds {', '.join(seeds)}. AR means autoregression. Loss is the mean ± "
            "sample standard deviation across seeds in nats per token. Lower is better. Story uses "
            "TinyStories and web uses FineWeb-Edu. Times are averages per run. Training includes "
            "validation. Evaluation starts after loading and includes generation."
        ),
    )


def model_table(data, reports="reports/"):
    """Keep the rendered cells and their provenance consistent throughout the publication."""
    if not (info := data.get("completed_models")):
        return ""
    return (
        f"### {info['title']}\n\n{info['note']}\n\n"
        + table(info["rows"], info["columns"])
        + f"\n\n{info['elapsed']}\n\n"
        + f"[Losses by checkpoint]({reports}endpoints.md#language-modeling) · "
        + f"[Paired document intervals]({reports}endpoints.md#paired-effects) · "
        + f"[Time and hardware]({reports}compute.md#cost-of-completing-the-matrix)"
    )
