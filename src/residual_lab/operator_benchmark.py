"""Measure isolated synthetic FP32 MSAR operator cost, separately from any study training.

Run after offline and GPU parity checks, with the training device otherwise idle.
https://docs.pytorch.org/docs/stable/notes/cuda.html#asynchronous-execution
"""

import gc
import logging
import time

import numpy as np
import torch

from .context import RESULTS, now, setup_log, write
from .msar_gpu import read_views, temporal
from .residuals import Augment, depth_read
from .state import environment


def measurement(function, params):
    """Include backward and record peak allocated CUDA storage above permanently live inputs."""

    def call():
        output = function()
        dx = torch.autograd.grad(output, params, torch.ones_like(output))
        return output, dx

    for _ in range(10):
        call()
    torch.cuda.synchronize()
    start = torch.cuda.memory_allocated()
    torch.cuda.reset_peak_memory_stats()
    measurements = []
    for _ in range(50):
        tick = time.perf_counter()
        call()
        torch.cuda.synchronize()
        measurements.append(time.perf_counter() - tick)
    return dict(
        median_ms=float(np.median(measurements)) * 1000,
        p90_ms=float(np.quantile(measurements, 0.9)) * 1000,
        peak_mib=(torch.cuda.max_memory_allocated() - start) / 2**20,
        seconds=measurements,
    )


def compare(reference, custom, params):
    """Use one independent random adjoint for all outputs of a fixed shape."""
    plain = reference()
    fused = custom()
    adjoint = torch.randn_like(plain) * 0.05
    gs1 = torch.autograd.grad(plain, params, adjoint)
    gs2 = torch.autograd.grad(fused, params, adjoint)
    torch.testing.assert_close(fused, plain, atol=2e-5, rtol=3e-5)
    errors = []
    for a, b in zip(gs1, gs2, strict=True):
        torch.testing.assert_close(a, b, rtol=3e-4, atol=8e-5)
        errors.append(float((a - b).abs().max()))
    error = float((plain.detach() - fused.detach()).abs().max())
    del plain, fused, gs1, gs2, adjoint
    gc.collect()
    return dict(
        max_abs=error,
        gradient_max_abs=errors,
        reference=measurement(reference, params),
        candidate=measurement(custom, params),
    )


def run():
    """Probe the largest registered depth and both training layouts without any LM forward pass."""
    setup_log("operators")
    torch.manual_seed(1107)
    torch.set_num_threads(2)
    result = dict(utc=now(), environment=environment(), tests={})
    with torch.backends.cudnn.flags(enabled=True, benchmark=False, deterministic=True, allow_tf32=False):
        for mode, batch, length in [("masked", 16, 128), ("block", 8, 256)]:
            x = torch.randn(batch, length, 192, device="cuda", requires_grad=True)
            bank = Augment(192).cuda()
            for f in bank.taps:
                torch.nn.init.normal_(f, std=0.03)
            entry = compare(
                lambda mode=mode, x=x, bank=bank: bank(x, mode, 16),
                lambda mode=mode, x=x, bank=bank: temporal(x, bank.taps, mode == "block"),
                [x, *bank.taps],
            )
            result["tests"][mode] = entry
        sources = [torch.randn(16, 128, 4, 192, device="cuda", requires_grad=True) for _ in range(7)]
        q = (torch.randn(4, 192, device="cuda") * 0.02).requires_grad_()
        result["tests"]["depth"] = compare(
            lambda: depth_read(sources, q, eps=1e-6), lambda: read_views(sources, q), [q, *sources]
        )
    for key, entry in result["tests"].items():
        logging.info(
            "%s median %.4f -> %.4f ms, %.2f -> %.2f MiB",
            key,
            entry["reference"]["median_ms"],
            entry["candidate"]["median_ms"],
            entry["reference"]["peak_mib"],
            entry["candidate"]["peak_mib"],
        )
    write(RESULTS / "engineering/msar-operators.json", result)


if __name__ == "__main__":
    run()
