"""Report time scenarios separately from measured update energy and the fixed schedule.

NVML power https://docs.nvidia.com/deploy/nvml-api/latest/api/group__nvmlDeviceQueries.html
Unit conversion https://www.eia.gov/energyexplained/electricity/measuring-electricity.php
"""

from collections import defaultdict
from statistics import mean

from .context import write
from .reports import forecast, save, table


def resources(data):
    """Use completed times first. Estimate a new design's pace from its first quarter or later."""
    rows, n = data["runs"], data["updates"]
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
    by_seed = dict.fromkeys((r["seed"] for r in rows), 0.0)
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
        by_seed[r["seed"]] += (1 - fraction) * estimate
    # train.summarize weights every available watt reading by synchronized optimizer duration.
    measured = [r for r in finished if r.get("power") is not None and r.get("tps_seconds")]
    joules = sum(r["power"] * r["tps_seconds"] for r in measured)
    training, evaluation = forecast(data)
    return dict(
        updates=sum(r["step"] or 0 for r in rows),
        total=n * len(rows) if n else None,
        active=sum(r["hours"] for r in finished),
        remaining=sum(by_seed.values()),
        seed_hours=by_seed,
        block_multiplier=multiplier,
        matched_designs=len(ratios),
        pilot_fallback=training / 60,
        evaluation=evaluation / 60,
        observed=len(measured),
        kwh=joules / 3_600_000 if measured else None,
    )


def publish_resources(data, directory):
    """Use the same numbers on Pages and in the compute report, even without any sensor data."""
    info = resources(data)
    write(directory / "results/compute.json", info)
    rows = []
    for seed, hours in info["seed_hours"].items():
        subset = [r for r in data["runs"] if r["seed"] == seed]
        finished = sum(r["stage"] in ("trained", "evaluated") for r in subset)
        completed = sum(r["stage"] == "evaluated" for r in subset)
        updates = sum(r["step"] or 0 for r in subset)
        rows.append(
            [
                seed,
                f"{finished}/{len(subset)}",
                f"{completed}/{len(subset)}",
                f"{updates:,}",
                f"{hours * 60:.1f}",
                f"{hours:.2f}",
            ]
        )
    breakdown = table(
        rows, ["Seed", "Trained", "Tested", "Saved updates", "Training min left", "Training h left"]
    )
    energy = f"{info['kwh']:.4f} kWh" if info["kwh"] is not None else "unavailable"
    body = f"""# Time and GPU energy

Snapshot {data["utc"]}. The [ordered matrix](../README.md#ordered-run-matrix) and [preregistered rules](preregistration.md) fix the work. Neither estimate changes the budget. The [live monitor](http://127.0.0.1:8765/#monitor) may be ahead of this record.

{breakdown}

Completed models used **{info["active"]:.2f} active training hours**. The first estimate below gives the seed breakdown above. Include the evaluation allowance only once. Publication, restarts and review take additional time.

* **{info["remaining"]:.2f} training hours remaining using observed rates.** Use the mean active time of completed runs with the same objective and design. With no such run, use the pace of a partial run once it reaches a quarter of its updates. For an unseen autoregressive design, use its masked training time. For unseen block designs, multiply that time by the mean block-to-masked ratio of matching designs ({info["block_multiplier"]:.2f}× from {info["matched_designs"]} pairs of design means, using the planned multiplier if none are available). Otherwise fall back to the pilot projection.
* **{info["pilot_fallback"]:.2f} training hours remaining using the pilot for unmeasured designs.** The [progress ledger](progress.md) substitutes only fully measured runs of the same objective and residual design. Both projections scale partial training by the fraction left and assume comparable load. They are scenarios, not confidence bounds.
* **{info["evaluation"]:.2f} hours of held-out evaluation allowance left.** This is the sum of the [planned evaluation times](../config/runs.csv) of models without completed evaluations. It includes a full allowance for any evaluation in progress. The test clock is separate from training.

## What does it cost?

Local GPU, no cloud rental. Estimated whole-device energy during synchronized optimizer updates is **{energy}**, covering {info["observed"]} of {data["trained"]} completed models. No electricity tariff is assumed. The estimate can include unrelated GPU activity. It excludes CPU and other system power, validation, idle time, discarded updates, checkpoint I/O and publication. It cannot determine a household electricity bill or the energy attributable solely to this project.

We multiply the [duration-weighted mean power](../src/residual_lab/train.py) in watts by each completed run’s synchronized update seconds, sum, and divide by 3,600,000 to convert to [kWh](https://www.eia.gov/energyexplained/electricity/measuring-electricity.php). The [sensor](../src/residual_lab/state.py) uses [NVML device power](https://docs.nvidia.com/deploy/nvml-api/latest/api/group__nvmlDeviceQueries.html), sampled at most once per second during ordinary training and reused across intervening updates. This is a sampled approximation. Missing readings do not enter the mean. Jobs without power data contribute no estimate.

[Per-run hardware ledger](progress.md) · [Storage and timing interruptions](amendments.md) · [Calculation](../src/residual_lab/compute.py) · [Numeric record](../results/compute.json)
"""
    save(directory / "reports/compute.md", body)
    return info
