"""Maintain local restart state and process/device telemetry independently of model code.

Memory accounting: https://docs.pytorch.org/docs/stable/notes/cuda.html#memory-management
Device sensors: https://docs.nvidia.com/deploy/nvml-api/ ; host: https://psutil.readthedocs.io/
"""

import hashlib
import json
import logging
import os
import platform
import subprocess
import time
from pathlib import Path

import psutil
import pynvml
import torch

from .context import ROOT, digest, now, read, write

GIB = 1024**3


def source_identity():
    """Track training semantics separately from regenerated reports or documentation."""
    files = ("engine", "model", "objective", "residuals", "kernels", "msar_gpu", "train", "score", "state")
    hashes = {k: digest(Path(__file__).with_name(k + ".py")) for k in files}
    for path in ["config/study.json", "config/runs.csv", "uv.lock"]:
        hashes[path] = digest(ROOT / path)
    return hashes


def fingerprint(record):
    """Canonical identity for a checkpoint's configuration and data."""
    return hashlib.sha256(json.dumps(record, sort_keys=True).encode()).hexdigest()


def commit_id():
    """Report the exact revision in new logs."""
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()


class Checkpoint:
    """Two alternating slots plus an atomically replaced, checksummed pointer."""

    def __init__(self, folder, identity):
        self.folder = folder
        self.identity = identity
        self.pointer = folder / "latest.json"
        folder.mkdir(parents=True, exist_ok=True)

    def file(self):
        """Locate the previous complete payload without trusting an arbitrary path."""
        meta = read(self.pointer)
        if meta["slot"] not in (0, 1):
            raise ValueError("Invalid checkpoint slot")
        return self.folder / f"state-{meta['slot']}.pt"

    def save(self, net, opt, state):
        """The deterministic crop and corruption generators restart from the saved update."""
        slot = 1 - read(self.pointer)["slot"] if self.pointer.exists() else 0
        path = self.folder / f"state-{slot}.pt"
        tmp = path.with_suffix(".tmp")
        payload = dict(
            net=net.state_dict(),
            opt=opt.state_dict(),
            state=state,
            identity=self.identity,
            cpu_rng=torch.get_rng_state(),
            cuda_rng=torch.cuda.get_rng_state() if net.embed.weight.is_cuda else None,
        )
        with tmp.open("wb") as stream:
            torch.save(payload, stream)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(tmp, path)
        meta = dict(utc=now(), identity=self.identity, sha256=digest(path), step=state["step"], slot=slot)
        write(self.folder / f"state-{slot}.json", meta)
        write(self.pointer, meta)
        logging.info("Checkpoint %d saved %s", state["step"], meta["sha256"])

    def load(self, net, opt):
        """Fail closed before deserializing a mismatched checkpoint."""
        meta = read(self.pointer)
        path = self.file()
        if meta["identity"] != self.identity or meta["sha256"] != digest(path):
            raise ValueError(f"Unverified checkpoint {path}")
        payload = torch.load(path, map_location="cpu", weights_only=True)
        if payload["identity"] != self.identity or payload["state"]["step"] != meta["step"]:
            raise ValueError("State mismatch")
        net.load_state_dict(payload["net"])
        opt.load_state_dict(payload["opt"])
        torch.set_rng_state(payload["cpu_rng"])
        if payload["cuda_rng"] is not None:
            torch.cuda.set_rng_state(payload["cuda_rng"])
        logging.info("Resumed verified step %d", meta["step"])
        return payload["state"]


class Sensors:
    """Sample at most once per second and distinguish process state from whole-device usage."""

    def __init__(self):
        self.proc = psutil.Process()
        self.prev_t = time.monotonic()
        self.prev_cpu = self.cpu_seconds()
        self.handle = None
        try:
            pynvml.nvmlInit()
            self.handle = pynvml.nvmlDeviceGetHandleByIndex(0)
        except pynvml.NVMLError as exc:
            logging.warning("No device sensors: %s", exc)
        self.last = {}

    def cpu_seconds(self):
        """Include child time without counting the entire host as part of this study."""
        times = self.proc.cpu_times()
        return (
            times.user
            + times.system
            + sum(
                t.user + t.system
                for t in (p.cpu_times() for p in self.proc.children(recursive=True) if p.is_running())
            )
        )

    def sample(self, force=False):
        """Resource readings may include unrelated GPU activity. Never turn missing data into zero."""
        t = time.monotonic()
        if self.last and t - self.prev_t < 1 and not force:
            return self.last
        cpu = self.cpu_seconds()
        procs = [self.proc] + self.proc.children(recursive=True)
        memory = psutil.virtual_memory()
        data = dict(
            utc=now(),
            cpu_cores=(cpu - self.prev_cpu) / max(0.001, t - self.prev_t),
            ram_gib=sum(p.memory_info().rss for p in procs if p.is_running()) / GIB,
            free_ram_gib=memory.available / GIB,
            host_ram_gib=(memory.total - memory.available) / GIB,
            allocated_gib=torch.cuda.max_memory_allocated() / GIB,
            reserved_gib=torch.cuda.max_memory_reserved() / GIB,
        )
        self.prev_t, self.prev_cpu = t, cpu
        if self.handle is not None:
            for field, query in {
                "gpu_pct": lambda h: pynvml.nvmlDeviceGetUtilizationRates(h).gpu,
                "device_gib": lambda h: pynvml.nvmlDeviceGetMemoryInfo(h).used / GIB,
                "temp_c": lambda h: pynvml.nvmlDeviceGetTemperature(h, pynvml.NVML_TEMPERATURE_GPU),
                "clock_mhz": lambda h: pynvml.nvmlDeviceGetClockInfo(h, pynvml.NVML_CLOCK_SM),
                "power_w": lambda h: pynvml.nvmlDeviceGetPowerUsage(h) / 1000,
            }.items():
                try:
                    data[field] = query(self.handle)
                except pynvml.NVMLError:
                    data[field] = None
        self.last = data
        return data


def environment():
    """Record the hardware and precision assumptions used in comparisons."""
    device = torch.cuda.get_device_properties(0)
    return dict(
        python=platform.python_version(),
        system=platform.platform(),
        torch=str(torch.__version__),
        cuda=torch.version.cuda,
        gpu=device.name,
        vram_gib=device.total_memory / GIB,
        logical_cores=psutil.cpu_count(),
        host_ram_gib=psutil.virtual_memory().total / GIB,
        commit=commit_id(),
        cloud_rental_usd=0,
        electricity="unmeasured",
    )
