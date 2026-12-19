"""Time the disposable pilot, lock the common tier, train and validate one row at a time."""

import logging
import math
import os
import time

import numpy as np
import torch
from safetensors.torch import save_file
from tokenizers import Tokenizer

from .context import CORPUS, HOME, RESULTS, RUNS, STUDY, digest, now, read, write
from .corpus import text_windows, verify
from .engine import allocate, build, free, tier
from .objective import optimizer, panels
from .score import Policy, score_windows
from .state import Checkpoint, Sensors, environment, fingerprint, source_identity

LOCK = RESULTS / "schedule.json"
LIVE = HOME / "live.json"


def locked():
    """Require the sealed update count and the unchanged run order."""
    config = read(LOCK)
    if config["matrix"] != fingerprint(RUNS) or config["updates"] not in STUDY["tiers"]:
        raise ValueError("Invalid schedule lock")
    return config


def synthetic(size, folder):
    """Use exactly ten warm-ups and fifty measured synthetic hybrid training updates."""
    model = build(RUNS[0], size)
    opt = optimizer(model)
    torch.cuda.reset_peak_memory_stats()
    sensors = Sensors()
    rng = np.random.default_rng([98123, 17])
    inventory = rng.integers(0, 4094, (60, 64, 128), dtype=np.int32)
    runner = allocate(model, opt, RUNS[0], 8192, 16)
    events = []
    for step, ids in enumerate(inventory, 1):
        info = runner.update(ids, step)
        info.update(utc=now(), sensors=sensors.sample(), warmup=step <= 10)
        logging.info(
            "Pilot %s update %d/60  %.1f ms  %.3f GiB",
            size,
            step,
            info["seconds"] * 1000,
            info["sensors"]["allocated_gib"],
        )
        events.append(info)
    sec = [x["seconds"] for x in events[10:]]
    p90 = float(np.quantile(sec, 0.9))
    summary = dict(
        size=size,
        p90=p90,
        median=float(np.median(sec)),
        microbatch=runner.micro,
        peak=sensors.sample(True),
        events=events,
        environment=environment(),
    )
    write(folder / "timing.json", summary)
    # Estimate validation overhead on synthetic inputs only. No corpus loss enters scheduling.
    policy = Policy(model.eval(), "masked", 16)
    inputs = torch.as_tensor(inventory[:4].reshape(256, 128), device="cuda", dtype=torch.long)
    score_windows(policy, inputs[:16])
    torch.cuda.synchronize()
    start = time.perf_counter()
    score_windows(policy, inputs)
    torch.cuda.synchronize()
    summary["synthetic_validation_s"] = time.perf_counter() - start
    write(folder / "timing.json", summary)
    return summary


def calibrate():
    """Lock the maximum feasible tier once. No study checkpoint is made by this procedure."""
    if LOCK.exists():
        return locked()
    data = verify()
    begun = time.time()
    for name, size in zip(("P01", "P02"), ("default", "fallback"), strict=True):
        folder = RESULTS / "pilot" / name
        folder.mkdir(parents=True, exist_ok=True)
        existing = folder / "timing.json"
        if existing.exists() and "synthetic_validation_s" in read(existing):
            sample = read(existing)
        else:
            sample = synthetic(size, folder)
        free()
        # The planning slots include 390 validation minutes. Charge any measured excess.
        projected_val = sample["synthetic_validation_s"] * 21 * 15 * (2 + 2.5) / 3600
        overhead = STUDY["nontrain_hours"] + max(0, projected_val - 6.5)
        total = tier(sample["p90"], overhead_hours=overhead)
        if total is not None:
            decision = dict(
                utc=now(),
                pilot=name,
                size=size,
                seconds=sample["p90"],
                updates=total,
                common_windows=total * 64,
                common_tokens=total * 8192,
                matrix=fingerprint(RUNS),
                corpus=data,
                source=source_identity(),
                overhead_hours=overhead,
                projected_training_hours=total * 67.5 * sample["p90"] / 3600,
                week_start=begun,
                deadline=begun + STUDY["week_hours"] * 3600,
            )
            write(LOCK, decision)
            logging.info("Locked %s updates on %s using %s p90=%.4f s", total, size, name, sample["p90"])
            return decision
    raise RuntimeError("Both registered sizes exceeded the smallest tier. Stop and report infeasibility.")


def panel_tensor(name):
    """Open one predeclared panel. The training loop only requests validation."""
    return torch.as_tensor(np.load(CORPUS / f"{name}.npy"), dtype=torch.long, device="cuda")


def training_examples(seed, start, stop):
    """Load bounded chunks of real crops to avoid random page faults in GPU timing."""
    order = np.load(CORPUS / f"order-{seed}.npy", mmap_mode="r")
    return text_windows(CORPUS, order[start * 64 : stop * 64]).reshape(-1, 64, 128)


def log_example(tokenizer, kind, prompt, output, reference=None):
    """Write all token IDs and decoded strings to terminal and the timestamped local log."""
    item = dict(kind=kind, utc=now())
    for key, ids in [("prompt", prompt), ("output", output), ("reference", reference)]:
        if ids is not None:
            array = [int(x) for x in ids]
            item[key] = tokenizer.decode(array)
            item[key + "_ids"] = array
    logging.info("Example %s", item)
    return item


class Validation:
    """One deterministic validation scorer plus reproducible free samples for the live view."""

    def __init__(self, model, family):
        self.data = panel_tensor("validation")
        self.scorer = Policy(model, family, 16)
        self.tokenizer = Tokenizer.from_file(str(CORPUS / "tokenizer.json"))

    def run(self, folder, step):
        """Measure common left-to-right loss. Free examples never replace reference scores."""
        start = time.monotonic()
        model = self.scorer.net
        model.eval()
        with torch.no_grad():
            result = score_windows(self.scorer, self.data)
            # Sample on the same validation prefix every time with fixed random variates.
            with torch.random.fork_rng(devices=[0]):
                torch.cuda.manual_seed(65537)
                generated = self.scorer.generate(self.data[:16, :96]).cpu().tolist()
            examples = [
                log_example(self.tokenizer, "validation", row[:96], out, row[96:])
                for row, out in zip(self.data[:16].cpu().tolist(), generated, strict=True)
            ]
        model.train()
        samples = folder / "validation"
        samples.mkdir(exist_ok=True)
        np.savez_compressed(samples / f"{step}.npz", logp=result["logp"], predictions=result["predictions"])
        write(samples / f"{step}.json", examples)
        item = dict(
            step=step,
            utc=now(),
            nll=result["nll"],
            ppl=math.exp(result["nll"]),
            accuracy=result["accuracy"],
            example=examples[0],
            seconds=time.monotonic() - start,
        )
        logging.info(
            "Validation step %d NLL %.6f accuracy %.3f%% time %.2fs",
            step,
            item["nll"],
            100 * item["accuracy"],
            item["seconds"],
        )
        return item


def export_model(net, row, plan, identity):
    """Use Safetensors for public weights. Keep private optimizer state out of the model repo."""
    path = HOME / "models" / row["id"]
    path.mkdir(parents=True, exist_ok=True)
    metadata = dict(
        family=row["family"],
        residual=row["residual"],
        seed=row["seed"],
        identity=identity,
        size=plan["size"],
        step=str(plan["updates"]),
    )
    model_file = path / "model.safetensors"
    tmp = path / "weights.tmp"
    save_file(net.state_dict(), tmp, metadata=metadata)
    os.replace(tmp, model_file)
    metadata["sha256"] = digest(model_file)
    metadata["backbone"] = STUDY["models"][plan["size"]]
    write(path / "config.json", metadata)
    return metadata


def summarize(events):
    """Weight per-update timing by work, keeping validation and publication overhead separate."""
    sec = np.array([r["seconds"] for r in events])
    sensors = [r["sensors"] for r in events]
    summary = dict(
        steps=len(sec),
        seconds=sec.sum().item(),
        median_s=float(np.median(sec)),
        p90_s=float(np.quantile(sec, 0.9)),
        tokens=len(sec) * 8192,
        source_tps=len(sec) * 8192 / sec.sum(),
        processed=sum(x["processed"] for x in events),
        targets=sum(x["targets"] for x in events),
    )
    for k in (
        "allocated_gib",
        "reserved_gib",
        "ram_gib",
        "host_ram_gib",
        "device_gib",
        "temp_c",
        "power_w",
        "gpu_pct",
        "cpu_cores",
        "clock_mhz",
        "free_ram_gib",
    ):
        pairs = [(r[k], s) for r, s in zip(sensors, sec, strict=True) if r.get(k) is not None]
        if pairs:
            values, durations = zip(*pairs, strict=True)
            summary[k] = dict(
                mean=float(np.average(values, weights=durations)), peak=max(values), minimum=min(values)
            )
    return summary


def _train(row, plan, micro):
    """Train in registered order. Every validation boundary is also a restart boundary."""
    run_id = row["id"]
    seed = int(row["seed"])
    updates = plan["updates"]
    folder = RESULTS / run_id
    folder.mkdir(exist_ok=True, parents=True)
    source = source_identity()
    identity = fingerprint(dict(source=source, plan=plan, row=row))
    store = Checkpoint(HOME / "checkpoints" / run_id, identity)
    model = build(row, plan["size"])
    opt = optimizer(model)
    environment_info = environment()
    state = dict(step=0, panels=[], elapsed=0.0, zero=0, started=now())
    if store.pointer.exists():
        state = store.load(model, opt)
    torch.cuda.reset_peak_memory_stats()
    sensors = Sensors()
    runner = allocate(model, opt, row, updates, micro)
    validation = Validation(model, row["family"])
    schedule = panels(updates)
    records = HOME / "metrics" / run_id
    records.mkdir(parents=True, exist_ok=True)
    events = []
    for k in range(1, state["step"] + 1, 128):
        events.extend(read(records / f"{k}.json")[: min(128, state["step"] - k + 1)])
    if len(events) != state["step"]:
        raise ValueError("Checkpoint is ahead of durable metrics")
    started = time.monotonic()
    previous = state["elapsed"]
    last_save = started
    last_live = 0

    def snapshot():
        """Commit the metrics through the checkpoint update before replacing the state pointer."""
        if events:
            start = (len(events) - 1) // 128 * 128
            write(records / f"{start + 1}.json", events[start:])
        state["elapsed"] = previous + time.monotonic() - started
        store.save(model, opt, state)
        write(
            folder / "status.json",
            dict(
                run=run_id,
                step=state["step"],
                total=updates,
                identity=identity,
                utc=now(),
                elapsed=state["elapsed"],
                panels=state["panels"],
                microbatch=runner.micro,
            ),
        )

    def live():
        """Keep local observations distinct from immutable public milestones."""
        current = events[-1] if events else {}
        write(
            LIVE,
            dict(
                run=run_id,
                row=row,
                step=state["step"],
                total=updates,
                phase="training",
                utc=now(),
                elapsed=previous + time.monotonic() - started,
                panels=state["panels"],
                latest=current,
                curve=[[x["step"], x["objective"], x["source_tps"]] for x in events[-400:]],
            ),
        )

    if not state["panels"]:
        live()
        point = validation.run(folder, 0)
        point["elapsed"] = previous + time.monotonic() - started
        state["panels"].append(point)
        snapshot()
        live()
    while state["step"] < updates:
        start = state["step"]
        end = min(updates, (start // 128 + 1) * 128)
        batch = training_examples(seed, start, end)
        for data in batch:
            if time.time() >= plan["deadline"] or (HOME / "PAUSE").exists():
                snapshot()
                logging.info("Stopped at the recorded budget or a local pause request")
                return None
            step = state["step"] + 1
            event = runner.update(data, step)
            event.update(utc=now(), elapsed=previous + time.monotonic() - started, sensors=sensors.sample())
            events.append(event)
            state["step"] = step
            state["zero"] = state["zero"] + 1 if event["qkv_grad_norm"] == 0 else 0
            if state["zero"] >= 2:
                raise FloatingPointError("Repeated zero shared attention gradients")
            logging.info(
                "%s step=%d/%d loss=%.6f grad=%.5f rate=%.8g tps=%.0f time=%.4fs",
                run_id,
                step,
                updates,
                event["objective"],
                event["grad_norm"],
                event["lr"],
                event["source_tps"],
                event["seconds"],
            )
            if step % 128 == 0:
                write(records / f"{step - 127}.json", events[-128:])
            if time.monotonic() - last_live >= 3:
                live()
                last_live = time.monotonic()
            if step in schedule:
                point = validation.run(folder, step)
                point["elapsed"] = previous + time.monotonic() - started
                state["panels"].append(point)
                snapshot()
                last_save = time.monotonic()
                live()
                if run_id == "T01" and step == schedule[5] and point["nll"] >= state["panels"][0]["nll"]:
                    write(folder / "halt.json", dict(utc=now(), reason="Quarter-horizon validation failed"))
                    raise RuntimeError("T01 did not improve. Diagnose on train and validation only.")
            elif time.monotonic() - last_save >= 720:
                snapshot()
                last_save = time.monotonic()
    if not all(torch.isfinite(p).all() for p in model.parameters()):
        raise FloatingPointError("Nonfinite final weights")
    weight_info = export_model(model, row, plan, identity)
    summary = summarize(events)
    summary.update(
        utc=now(),
        started=state["started"],
        elapsed=state["elapsed"],
        row=row,
        identity=identity,
        parameters=sum(p.numel() for p in model.parameters()),
        source=source,
        environment=environment_info,
        validation=state["panels"],
        weights=weight_info,
    )
    # Publish per-step logs and per-token validation evidence in compressed, reproducible form.
    publish_records(folder, events, summary)
    write(folder / "train.json", summary)
    write(
        LIVE,
        dict(run=run_id, phase="trained", utc=now(), step=updates, total=updates, panels=state["panels"]),
    )
    return summary


def publish_records(folder, events, summary):
    """Compress machine-readable evidence. Store only validation IDs, never raw transfer text."""
    import json

    import zstandard

    def compressed(path, rows):
        with path.open("wb") as stream, zstandard.ZstdCompressor(level=7).stream_writer(stream) as target:
            for row in rows:
                target.write((json.dumps(row, separators=(",", ":"), allow_nan=False) + "\n").encode())

    compressed(folder / "updates.jsonl.zst", events)
    logp = []
    for point in summary["validation"]:
        with np.load(folder / "validation" / f"{point['step']}.npz") as raw:
            logp.append(dict(step=point["step"], logp=raw["logp"].tolist()))
    compressed(folder / "validation.jsonl.zst", logp)


def train(row):
    """Restore a verified checkpoint after OOM and reduce only the microbatch size."""
    plan = locked()
    folder = RESULTS / row["id"]
    if (folder / "halt.json").exists():
        raise RuntimeError("Unresolved diagnostic stop")
    if (folder / "train.json").exists():
        return read(folder / "train.json")
    if verify() != plan["corpus"]:
        raise ValueError("Corpus changed after lock")
    micro = int(row["microbatch"])
    while micro:
        try:
            return _train(row, plan, micro)
        except torch.cuda.OutOfMemoryError:
            logging.exception("OOM at %s. Restore prior verified state and halve microbatch.", micro)
        free()
        micro //= 2
    raise MemoryError("No feasible microbatch")
