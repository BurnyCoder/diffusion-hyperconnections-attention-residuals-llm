"""Recover measured generation costs from synchronized batches. Never time a replay.

https://docs.nvidia.com/deploy/nvml-api/latest/api/group__nvmlDeviceQueries.html
https://docs.pytorch.org/docs/stable/notes/cuda.html#memory-management
https://docs.python.org/3/library/itertools.html#itertools.batched
"""

from itertools import batched
from math import fsum, isclose

from .context import read, write
from .integrity import records
from .reports import fmt, table

COLUMNS = [
    "Run",
    "Eval min",
    "Gen s",
    "GPU %",
    "VRAM",
    "Reserved",
    "Device",
    "Cores",
    "RSS",
    "RAM",
    "GPU Wh",
]
NOTE = (
    "Eval min covers evaluation after loading weights. Gen s counts only synchronized generation batches, "
    "excluding warmups. GPU use and CPU cores are batch-duration-weighted sensor readings. "
    "Memory is in GiB. VRAM and Reserved are PyTorch peaks since the start of warmups. "
    "Device, process RSS and system RAM are sampled maxima. GPU Wh estimates whole-device energy "
    "during timed generation only. The estimates exclude scoring and setup times. The sensors can also "
    "reflect other processes and activity immediately before each batch. "
    "Diffusion runs time three reveal rules and AR times only one. Compare speeds at the same rule and batch size."
)


def weighted(pairs):
    """Report unknown when any contributing job lacks this reading."""
    if any(value is None for value, _ in pairs):
        return None
    return fsum(value * seconds for value, seconds in pairs) / fsum(seconds for _, seconds in pairs)


def measure(job, rows):
    """Every example in a batch repeats its time and telemetry. Count the batch just once."""
    calls = []
    for group in batched(rows, job["batch"], strict=True):
        first = group[0]
        if first["rep"] < 0:
            continue
        if any(any(r[key] != first[key] for key in ("rep", "batch_s", "sensors")) for r in group):
            raise ValueError("Inconsistent telemetry within a batch")
        calls.append((first["batch_s"], first["sensors"]))
    seconds = fsum(t for t, _ in calls)
    if len(calls) * job["batch"] != job["samples"] or not isclose(seconds, job["elapsed_s"]):
        raise ValueError("Generation time or batch count changed")

    def average(key):
        return weighted([(s.get(key), t) for t, s in calls])

    def peak(key):
        values = [s.get(key) for _, s in calls]
        return max(values) if all(v is not None for v in values) else None

    power = average("power_w")
    return dict(
        rule=job["rule"],
        batch=job["batch"],
        calls=len(calls),
        seconds=seconds,
        readings=len({s["utc"] for _, s in calls}),
        gpu=average("gpu_pct"),
        cpu=average("cpu_cores"),
        vram=job["resources"]["allocated_gib"],
        reserved=job["resources"]["reserved_gib"],
        device=peak("device_gib"),
        process=peak("ram_gib"),
        system=peak("host_ram_gib"),
        wh=power * seconds / 3600 if power is not None else None,
    )


def summarize(name, evaluation, jobs):
    """Combine timings only within the model and keep evaluation and batch totals distinct."""
    result = dict(id=name, eval_min=evaluation["seconds"] / 60, seconds=fsum(j["seconds"] for j in jobs))
    for key in ("gpu", "cpu"):
        result[key] = weighted([(j[key], j["seconds"]) for j in jobs])
    for key in ("vram", "reserved", "device", "process", "system", "wh"):
        values = [job[key] for job in jobs]
        result[key] = (fsum(values) if key == "wh" else max(values)) if None not in values else None
    return result


def display(entry):
    """Preserve sub-GiB allocations and sub-Wh generation energy."""
    return [
        fmt(entry["seconds"], 2),
        fmt(entry["gpu"], 1),
        fmt(entry["vram"], 3),
        fmt(entry["reserved"], 3),
        fmt(entry["device"], 2),
        fmt(entry["cpu"], 2),
        fmt(entry["process"], 2),
        fmt(entry["system"], 2),
        fmt(entry["wh"], 4),
    ]


def publish(data, root):
    """Read only evaluated rows already checked by score_audit. Save each policy and each model."""
    rows, details, raw = [], [], {}
    for run in data["runs"]:
        if run["stage"] != "evaluated":
            continue
        name = run["id"]
        folder = root / "results" / name
        evaluation = read(folder / "evaluation.json")
        jobs = []
        for entry in evaluation["generation"]:
            file = folder / f"generation-{entry['rule']}-{entry['batch']}.jsonl.zst"
            item = measure(entry, records(file))
            jobs.append(item)
            details.append([name, item["rule"], item["batch"], item["readings"], *display(item)])
        result = summarize(name, evaluation, jobs)
        raw[name] = dict(summary=result, jobs=jobs)
        rows.append([name, fmt(result["eval_min"], 2), *display(result)])
    if not rows:
        return ""
    data["inference"] = dict(columns=COLUMNS, rows=rows, note=NOTE)
    energy = [v["summary"]["wh"] for v in raw.values()]
    seconds = fsum(v["summary"]["seconds"] for v in raw.values())
    wh = fsum(energy) if None not in energy else None
    data["inference"]["wh"] = wh
    data["inference"]["seconds"] = seconds
    write(root / "results/inference-resources.json", dict(runs=raw, seconds=seconds, wh=wh))
    return (
        "### Generation by policy and batch size\n\n"
        "Readings counts distinct sensor timestamps within each job. Several batches can share a "
        "[sensor reading](../src/residual_lab/state.py). The "
        "[device power estimate](https://docs.nvidia.com/deploy/nvml-api/latest/api/group__nvmlDeviceQueries.html) "
        "averages over roughly one second on this hardware. Short jobs can inherit samples from warmup. "
        "Multiply power by the batch duration and divide by 3,600 to estimate watt-hours. Repeated samples "
        "are not independent observations. Dashes mark unavailable readings. "
        "[Calculation](../src/residual_lab/inference_resources.py) · [Numeric record](../results/inference-resources.json) · "
        "[Synchronized speed and quality](endpoints.md)\n\n"
        + table(details, ["Run", "Rule", "Batch", "Readings", *COLUMNS[2:]])
    )


def summary(data):
    """Share the identical table with the paper, explorer and Markdown editions."""
    if not (info := data.get("inference")):
        return ""
    return (
        "### Measured held-out evaluation and generation\n\n" + NOTE + "\n\n" + table(info["rows"], COLUMNS)
    )
