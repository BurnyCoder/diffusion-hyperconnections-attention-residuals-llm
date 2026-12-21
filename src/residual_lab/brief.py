"""Report validation, held-out coverage and comparable resource measurements together.

Seed-matched differences come from analysis.py. Timing and energy follow compute.py.
For conventions see https://neurips.cc/public/guides/PaperChecklist.
"""

from statistics import mean

from .art import LABELS
from .highlights import FAMILIES
from .reports import fmt, table


def brief(data):
    """Distinguish finished training jobs, matched contrast denominators and missing scores."""
    budget = data["budget"]
    total = len(data["runs"])
    progress = (
        f"**{data['utc'][:16].replace('T', ' ')} UTC** · **{data['trained']}/{total} trained** · "
        f"**{data['evaluated']}/{total} evaluated**"
    )
    if budget.get("total"):
        progress += f" · {budget['updates'] / budget['total']:.2%} of training updates saved"
    pending = [row for row in data["runs"] if row["stage"] not in ("trained", "evaluated")]
    if pending:
        r = pending[0]
        progress += (
            f"\n\nFirst unfinished model is **{r['id']}**, {FAMILIES[r['family']].lower()} "
            f"with {LABELS[r['residual']]} (seed {r['seed']})."
        )
        if r.get("step") is not None:
            progress += f" The saved checkpoint covers {r['step']:,} of {data['updates']:,} updates."
    elif data["evaluated"] < total:
        first = next(r for r in data["runs"] if r["stage"] != "evaluated")
        progress += f"\n\nTraining is complete. First outstanding held-out evaluation is **{first['id']}**."
    elif report := data.get("completed_models"):
        progress += "\n\n" + report["status"]
    timing = budget.get("evaluation_timing", {})
    hours, minutes = budget.get("queue_hours"), timing.get("queue_min")
    if hours is not None and minutes is not None and (pending or timing.get("pending")):
        progress += (
            f" Estimated time remaining with typical gaps is **{hours + minutes / 60:.2f} h** "
            f"({hours:.2f} h training and {minutes:.0f} min evaluation). "
            "This excludes new interruptions and final review."
        )

    def gain(panel, key):
        effect = panel.get(key)
        return f"{effect['mean']:+.5f} ({len(effect['by_seed'])})" if effect else "—"

    rows = []
    for family, label in FAMILIES.items():
        group = [r for r in data["runs"] if r["family"] == family]
        rows.append(
            [
                label,
                f"{sum(r['stage'] in ('trained', 'evaluated') for r in group)}/{len(group)}",
                f"{sum(r['stage'] == 'evaluated' for r in group)}/{len(group)}",
            ]
        )
    rows.append(["Masked minus autoregressive gain", "—", "—"])
    for row, key in zip(rows, [*(f"{key}.G" for key in FAMILIES), "D"], strict=True):
        row.extend(
            [gain(panel, key) for panel in (data["validation_effects"], data["analysis"].get("test", {}))]
        )
    return "\n\n".join(
        [
            progress,
            table(rows, ["Objective", "Trained", "Tested", "Validation gain", "Story test gain"]),
            "Gain is standard loss minus hybrid loss in nats per token. Positive values mean the hybrid "
            "predicted better. Parentheses count paired seeds. The last row compares the two gains on "
            "matching seeds only. Validation tracks training. The decision uses the story test.",
        ]
    )


def outlook(data):
    """Project remaining jobs only from completed runs of the identical family and design."""
    budget = data["budget"]
    if not budget["hours_left"]:
        return ""
    jobs = data["runs"]
    evaluations = budget.get("evaluation_timing", {}).get("matched_min", {})
    rows = []
    for r in jobs:
        name = r["id"]
        if name not in budget["hours_left"]:
            continue
        peers = [
            p
            for p in jobs
            if p["stage"] in ("trained", "evaluated")
            and p["family"] == r["family"]
            and p["residual"] == r["residual"]
        ]

        def value(key, aggregate=max, digits=2, peers=peers):
            observations = [p[key] for p in peers if p.get(key) is not None]
            return fmt(aggregate(observations) if observations else None, digits)

        rows.append(
            [
                name,
                r["seed"],
                LABELS[r["family"]],
                LABELS[r["residual"]],
                ", ".join(p["id"] for p in peers) or "—",
                fmt(60 * budget["hours_left"][name], 1),
                fmt(evaluations.get(name), 1),
                value("gpu", mean, 1),
                value("vram"),
                value("device"),
                value("cpu", mean),
                value("ram"),
                value("host_ram"),
            ]
        )
    return (
        "### Estimates for unfinished training runs\n\n"
        "The table uses completed runs of the same objective and design as a guide. Training minutes "
        "cover remaining updates. Evaluation minutes cover the whole model. Hardware columns give "
        "mean GPU utilization and CPU cores, and the highest observed memory use in GiB among the "
        "listed runs. The device and system columns include other processes. These are historical "
        "readings. A dash means no matching measurement.\n\n"
        + table(
            rows,
            [
                "Run",
                "Seed",
                "Family",
                "Design",
                "Earlier runs",
                "Train min left",
                "Eval min",
                "GPU %",
                "Tensor VRAM",
                "Device VRAM",
                "CPU cores",
                "Process RAM",
                "System RAM",
            ],
        )
        + "\n\n"
    )
