"""Report time scenarios separately from measured update energy and the fixed schedule.

NVML power https://docs.nvidia.com/deploy/nvml-api/latest/api/group__nvmlDeviceQueries.html
Unit conversion https://www.eia.gov/energyexplained/electricity/measuring-electricity.php
"""

from collections import defaultdict
from datetime import datetime
from statistics import mean, median

from .art import LABELS
from .context import write
from .evaluation_time import evaluation_timing, timing_text
from .inference_resources import publish as inference_details
from .inference_resources import summary as inference_summary
from .interpretation import paired_costs
from .reports import fmt, forecast, save, table
from .scope import ACTIVE, CONTINUATION, included


def queue_estimate(rows, remaining):
    """A serial queue with k outstanding jobs has k−1 gaps before its final weight export."""
    gaps = []
    for left, right in zip(rows, rows[1:], strict=False):
        if left.get("exported") and right.get("started"):
            delta = datetime.fromisoformat(right["started"]) - datetime.fromisoformat(left["exported"])
            if delta.total_seconds() < 0:
                raise ValueError("Overlapping runs in a serial training schedule")
            gaps.append(delta.total_seconds() / 60)
    typical = median(gaps) if gaps else None
    hours = sum(remaining.values())
    if len(remaining) > 1:
        hours = hours + (len(remaining) - 1) * typical / 60 if gaps else None
    return dict(gap_minutes=gaps, median_gap=typical, queue_hours=hours)


def remaining_energy(rows, energy, remaining, updates):
    """Scale completed watt-hours by the remaining fraction for the exact same configuration."""
    means = defaultdict(list)
    for r in rows:
        if r["id"] in energy and r["id"] not in remaining:
            means[r["family"], r["residual"]].append(energy[r["id"]])
    total = 0.0
    for r in rows:
        if r["id"] in remaining:
            matched = means.get((r["family"], r["residual"]))
            if not updates or not matched:
                return None
            total += mean(matched) * (1 - (r["step"] or 0) / updates)
    return total / 1000


def resources(data):
    """Use completed times first. Estimate a new design's pace from its first quarter or later."""
    rows, n = included(data["runs"]), data["updates"]
    finished = [r for r in rows if r["stage"] in ("trained", "evaluated")]
    rates = defaultdict(list)
    for r in finished:
        rates[r["family"], r["residual"]].append(r["hours"])
    active = {key: mean(x) for key, x in rates.items()}
    for r in rows:
        if n and r["stage"] == "partial" and (r["step"] or 0) >= n / 4 and r["hours"]:
            active.setdefault((r["family"], r["residual"]), r["hours"] * n / r["step"])
    # Estimate the cost of the second input copy from pairs with the same residual design.
    ratios = [
        time / active["masked", design]
        for (family, design), time in active.items()
        if family == "block" and active.get(("masked", design))
    ]
    multiplier = mean(ratios) if ratios else 2.5
    by_seed = dict.fromkeys((r["seed"] for r in data["runs"]), 0.0)
    remaining = {}
    for r in rows:
        if r["stage"] in ("trained", "evaluated"):
            continue
        family, design = r["family"], r["residual"]
        estimate = active.get((family, design))
        if estimate is None and ("masked", design) in active:
            estimate = active["masked", design] * (multiplier if family == "block" else 1)
        if estimate is None:
            estimate = r["projected_min"] / 60
        fraction = (r["step"] or 0) / n if n else 0
        remaining[r["id"]] = (1 - fraction) * estimate
        by_seed[r["seed"]] += remaining[r["id"]]
    # train.summarize weights every available watt reading by synchronized optimizer duration.
    energy = {
        r["id"]: r["power"] * r["tps_seconds"] / 3600
        for r in rows
        if r["stage"] != "planned" and r.get("power") is not None and r.get("tps_seconds")
    }
    measured = [energy[r["id"]] for r in finished if r["id"] in energy]
    interim = [value for run, value in energy.items() if run in remaining]
    training, evaluation = forecast(data)
    return dict(
        updates=sum(r["step"] or 0 for r in rows),
        total=n * len(data["runs"]) if n else None,
        active_total=n * len(rows) if n else None,
        active=sum(r["hours"] for r in finished),
        remaining=sum(by_seed.values()),
        seed_hours=by_seed,
        hours_left=remaining,
        block_multiplier=multiplier,
        matched_designs=len(ratios),
        pilot_fallback=training / 60,
        evaluation=evaluation / 60,
        observed=len(measured),
        watt_hours=energy,
        kwh=sum(measured) / 1000 if measured else None,
        partial_kwh=sum(interim) / 1000 if interim else None,
        forecast_kwh=remaining_energy(rows, energy, remaining, n),
        **queue_estimate(rows, remaining),
        **evaluation_timing(rows),
    )


SEED_COLUMNS = [
    "Seed",
    "Trained",
    "Tested",
    "Postponed",
    "Saved updates",
    "Train min left",
    "Training h left",
]
HARDWARE_COLUMNS = [
    "Run",
    "Seed",
    "Family",
    "Design",
    "Min",
    "GPU %",
    "VRAM",
    "Device",
    "Cores",
    "RSS",
    "RAM",
    "GPU Wh",
]
HARDWARE_NOTE = (
    "Minutes include validation and checkpointing during active training. An asterisk marks a saved "
    "partial run. GPU use and CPU cores are time averages during updates. Memory columns are peaks "
    "in GiB. VRAM covers allocated tensors and Device covers the whole GPU. Block MSAR runs "
    "(T43, T44, T45) trained with microbatch 8 × 8 accumulation (same 64-crop batch), whereas all "
    "other 42 runs used 16 × 4; peak VRAM scales with microbatch size and is not equal-batch "
    "comparable across those two settings. RSS sums resident memory "
    "for the training process and its children. The process can retain memory from earlier runs, "
    "so RSS cannot isolate the RAM required by a model. RAM covers the whole computer. "
    "GPU Wh estimates whole-device watt-hours during optimizer "
    "updates. It includes other GPU work and excludes CPU power, validation and idle time. "
    "A dash means no reading."
)


def seed_rows(data, info):
    """Keep actual training coverage, test coverage and projected remaining time distinct."""
    rows = []
    for seed, hours in info["seed_hours"].items():
        jobs = [r for r in data["runs"] if r["seed"] == seed]
        subset = included(jobs)
        finished = sum(r["stage"] in ("trained", "evaluated") for r in subset)
        completed = sum(r["stage"] == "evaluated" for r in subset)
        updates = sum(r["step"] or 0 for r in subset)
        rows.append(
            [
                seed,
                f"{finished}/{len(subset)}" if subset else "—",
                f"{completed}/{len(subset)}" if subset else "—",
                str(len(jobs) - len(subset)),
                f"{updates:,}",
                f"{hours * 60:.1f}",
                f"{hours:.2f}",
            ]
        )
    return rows


def hardware_rows(data, info, seed=None):
    """Use one measured resource table for Markdown, the paper and the dashboard."""
    for r in data["runs"]:
        if not r.get("step") or (seed is not None and r["seed"] != str(seed)):
            continue
        pending = r["id"] in info["hours_left"]
        yield [
            r["id"] + ("*" if pending else ""),
            r["seed"],
            LABELS[r["family"]],
            LABELS[r["residual"]],
            fmt(60 * r["hours"] if r["hours"] is not None else None, 1),
            fmt(r["gpu"], 1),
            fmt(r["vram"], 2),
            fmt(r["device"], 2),
            fmt(r["cpu"], 2),
            fmt(r["ram"], 2),
            fmt(r["host_ram"], 2),
            fmt(info["watt_hours"].get(r["id"]), 2),
        ]


def pace(data):
    """Format the small by-seed forecast near the headline results."""
    return "### Remaining training by seed\n\n" + table(seed_rows(data, data["budget"]), SEED_COLUMNS)


def wave_costs(data):
    """Split measured costs at the first freeze and keep each sensor on its own time base."""
    jobs = data["runs"]
    if any(r["stage"] != "evaluated" for r in jobs) or [r["id"] for r in jobs] != [
        r["id"] for r in ACTIVE + CONTINUATION
    ]:
        return {}

    def row(label, group):
        # Weight power and utilization by optimizer seconds. Active hours also include validation.
        seconds = sum(r["tps_seconds"] for r in group)

        def weighted(key):
            if not seconds or any(r.get(key) is None for r in group):
                return None
            return sum(r[key] * r["tps_seconds"] for r in group) / seconds

        def peak(key):
            if any(r.get(key) is None for r in group):
                return "—"
            return fmt(max(r[key] for r in group), 2)

        watts = weighted("power")
        return [
            label,
            str(len(group)),
            fmt(sum(r["hours"] for r in group), 2),
            fmt(sum(r["eval_seconds"] for r in group) / 60, 2),
            fmt(weighted("gpu"), 1),
            peak("vram"),
            peak("device"),
            fmt(weighted("cpu"), 2),
            peak("ram"),
            peak("host_ram"),
            fmt(watts * seconds / 3_600_000 if watts is not None else None, 3),
        ]

    return dict(
        columns=[
            "Models",
            "Runs",
            "Train h",
            "Eval min",
            "GPU %",
            "VRAM",
            "Device",
            "CPU cores",
            "RSS",
            "RAM",
            "GPU kWh",
        ],
        rows=[
            row("First set", jobs[: len(ACTIVE)]),
            row("Resumed", jobs[len(ACTIVE) :]),
            row("All", jobs),
        ],
        note=(
            "The resumed runs completed seed 29 autoregression and all of seed 43. Training hours include "
            "validation. Evaluation starts after loading. Both exclude publication gaps. GPU use and CPU "
            "cores are averages weighted by update time. GPU energy covers updates only. Peaks in GiB "
            "cover tensors (VRAM), the whole GPU (Device), trainer memory (RSS) and system RAM."
        ),
    )


def cost_table(data):
    """Show the same matched comparisons wherever we give resource numbers."""
    info = data.get("matched_costs", {})
    if not info.get("rows"):
        return ""
    waves = data.get("wave_costs")
    breakdown = (
        "### Cost of completing the matrix\n\n"
        + table(waves["rows"], waves["columns"])
        + "\n\n"
        + waves["note"]
        + "\n\n"
        if waves
        else ""
    )
    return (
        breakdown
        + "### What did the hybrid gain and cost?\n\n"
        + info["note"]
        + "\n\n"
        + table(info["rows"], info["columns"])
        + "\n\n"
    )


def hardware(data):
    """Include every measured run, with no future measurements imputed."""
    from .brief import outlook

    rows = list(hardware_rows(data, data["budget"]))
    if not rows:
        return ""
    return (
        cost_table(data)
        + outlook(data)
        + "### Measured training time, hardware and energy\n\n"
        + HARDWARE_NOTE
        + "\n\n"
        + table(rows, HARDWARE_COLUMNS)
        + ("\n\n" + inference_summary(data) if data.get("inference") else "")
    )


def publish_resources(data, directory):
    """Use the same numbers on Pages and in the compute report, even without any sensor data."""
    info = resources(data)
    data["budget"] = info
    data["coverage"] = dict(columns=SEED_COLUMNS, rows=seed_rows(data, info))
    data["hardware"] = dict(
        columns=HARDWARE_COLUMNS, rows=list(hardware_rows(data, info)), note=HARDWARE_NOTE
    )
    write(directory / "results/compute.json", info)
    generation = inference_details(data, directory)
    data["matched_costs"] = paired_costs(data)
    data["wave_costs"] = wave_costs(data)
    breakdown = pace(data)
    energy = f"{info['kwh']:.4f} kWh" if info["kwh"] is not None else "unavailable"
    gaps = info["gap_minutes"]
    elapsed = ""
    if gaps:
        elapsed = (
            f"The median gap between a weight export and the next training start was **{median(gaps):.2f} minutes** "
            f"over {len(gaps)} consecutive pairs of completed runs (range {min(gaps):.2f}–{max(gaps):.2f} min). "
            "These intervals can include validation controls, publication, setup, review and other delays. "
            "We subtract the two UTC timestamps in adjacent [training records](../results/) and use the "
            "[median](https://docs.python.org/3/library/statistics.html#statistics.median) as a typical gap. "
        )
        if info["hours_left"]:
            elapsed += (
                f"Adding {len(info['hours_left']) - 1} such gaps to remaining active training gives "
                f"**{info['queue_hours']:.2f} hours to the last export** assuming immediate work on the first "
                "unfinished run. This scenario excludes new interruptions, final release and held-out work."
            )
    if clock := info.get("evaluation_timing"):
        elapsed += (
            "\n\n## Measured evaluation time\n\n"
            + timing_text(clock)
            + "\n\nEach [evaluation](../src/residual_lab/evaluate.py) records elapsed "
            "[seconds](https://docs.python.org/3/library/time.html#time.monotonic) after loading weights. "
            "The [projection](../src/residual_lab/evaluation_time.py) averages observed times for the "
            "same objective and residual design over completed seeds. For each missing match it retains "
            "the original allowance. Count any current job in full. The median time between evaluation "
            "starts after subtracting the earlier evaluation's duration estimates the gap for publication, "
            "verification and setup. We include gaps only between pending jobs and exclude final release."
        )
    estimate = ""
    if info["forecast_kwh"] is not None and info["hours_left"]:
        estimate = (
            f"The remaining optimizer updates project to **{info['forecast_kwh']:.3f} kWh** of GPU activity. "
            "For each remaining run, multiply mean completed GPU energy for its objective and residual design "
            "by the fraction of updates left. This projection assumes comparable load, cooling and clock speeds. "
            "It is withheld until every pending design has at least one completed match."
        )
    body = f"""# Time and GPU energy

Snapshot {data["utc"]}. The [ordered matrix](../README.md#ordered-run-matrix) includes the [continuation](amendments.md#completing-the-registered-matrix-after-seeing-test-scores) after the first held-out analysis. Forecasts include all unfinished jobs. The [live monitor](http://127.0.0.1:8765/#monitor) may be ahead of this record.

{breakdown}

Completed models used **{info["active"]:.2f} active training hours**. The first estimate below gives the seed breakdown above. Include the evaluation allowance only once. Publication, restarts and review take additional time.

* **{info["remaining"]:.2f} training hours remaining using observed rates.** Use the mean active time of completed runs with the same objective and design. With no such run, use the pace of a partial run once it reaches a quarter of its updates. For an unseen autoregressive design, use its masked training time. For unseen block designs, multiply that time by the mean block-to-masked ratio of matching designs ({info["block_multiplier"]:.2f}× from {info["matched_designs"]} pairs of design means, using the planned multiplier if none are available). Otherwise fall back to the pilot projection.
* **{info["pilot_fallback"]:.2f} training hours remaining using the pilot for unmeasured designs.** The [progress ledger](progress.md) substitutes only fully measured runs of the same objective and residual design. Both projections scale partial training by the fraction left and assume comparable load. They are scenarios, not confidence bounds.
* **{info["evaluation"]:.2f} hours of held-out evaluation allowance left.** This is the sum of the [planned evaluation times](../config/runs.csv) of models without completed evaluations. It includes a full allowance for any evaluation in progress. The test clock is separate from training.

{elapsed}

## What does it cost?

{estimate}

Local GPU, no cloud rental. Estimated whole-device energy during synchronized optimizer updates is **{energy}**, covering {info["observed"]} of {data["trained"]} completed models. No electricity tariff is assumed. The estimate can include unrelated GPU activity. It excludes CPU and other system power, validation, idle time, discarded updates, checkpoint I/O and publication. It cannot determine a household electricity bill or the energy attributable solely to this project.

We multiply the [duration-weighted mean power](../src/residual_lab/train.py) in watts by each completed run’s synchronized update seconds, sum, and divide by 3,600,000 to convert to [kWh](https://www.eia.gov/energyexplained/electricity/measuring-electricity.php). The [sensor](../src/residual_lab/state.py) uses [NVML device power](https://docs.nvidia.com/deploy/nvml-api/latest/api/group__nvmlDeviceQueries.html), sampled at most once per second during ordinary training and reused across intervening updates. This is a sampled approximation. Missing readings do not enter the mean. Jobs without power data contribute no estimate.

{hardware(data)}

{generation}

The [sampler](../src/residual_lab/state.py) reads [process memory](https://psutil.io/faq/) for the running queue. Summing resident set sizes can count shared pages more than once. Between models, [cleanup](../src/residual_lab/engine.py) releases unused [CUDA cache](https://docs.pytorch.org/docs/stable/notes/cuda.html#memory-management). The Python process continues across runs unless restarted. Memory measurements describe the actual run order and machine state. To estimate each design’s standalone memory requirement, a separate measurement in a fresh process would be needed.

[Per-run hardware ledger](progress.md) · [Storage and timing interruptions](amendments.md) · [Calculation](../src/residual_lab/compute.py) · [Numeric record](../results/compute.json)
"""
    save(directory / "reports/compute.md", body)
    return info
