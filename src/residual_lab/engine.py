"""One effective update, with a reusable forward/backward CUDA graph.

Graph lifecycle and static storage: https://docs.pytorch.org/docs/stable/notes/cuda.html#cuda-graphs
"""

import gc
import logging
import time

import numpy as np
import torch

from .context import STUDY
from .model import Transformer
from .objective import corrupt, learning_rate, loss


def tier(seconds, remaining_hours=168, overhead_hours=57):
    """Choose one common horizon without consulting any comparative quality result."""
    hours = min(STUDY["train_hours"], remaining_hours - max(overhead_hours, STUDY["nontrain_hours"]))
    factor = 15 * (2 + STUDY["assumed_block_ratio"])
    return next((n for n in STUDY["tiers"] if n * seconds * factor <= hours * 3600), None)


def build(row, size):
    """Use CUDA BF16 only for shared Transformer projections and attention."""
    net = Transformer(row["residual"], int(row["seed"]), **STUDY["models"][size])
    if not torch.cuda.is_available() or not torch.cuda.is_bf16_supported():
        raise RuntimeError("The study runner requires an available BF16 CUDA GPU")
    net.amp = net.fast = True
    return net.cuda()


def free():
    """Release unused graph segments between runs, never in the measured inner loop."""
    gc.collect()
    torch.cuda.empty_cache()


class Stepper:
    """Static microbatch buffers allow replay with live FP32 parameters and optimizer gradients."""

    def __init__(self, net, opt, family, seed, total, micro, graph=True):
        self.net, self.opt, self.family = net, opt, family
        self.seed, self.total, self.micro = seed, total, micro
        if not 1 <= micro <= 64 or 64 % micro:
            raise ValueError(micro)
        self.device = net.embed.weight.device
        self.is_gpu = self.device.type == "cuda"
        self.graph = None
        self.batch = torch.zeros(
            (micro, 256 if family == "block" else 128), device=self.device, dtype=torch.long
        )
        self.target = torch.zeros((micro, 128), device=self.device, dtype=torch.long)
        self.weight = torch.full((micro, 128), 1 / 128, device=self.device)
        self.shared = [layer.qkv.weight for layer in net.blocks]
        if graph and self.is_gpu:
            self.capture()

    def backward(self):
        """Each microbatch contributes its own fraction of one mean loss."""
        logits = self.net(self.batch, self.family, select=slice(0, 128))
        value = loss(logits, self.target, self.weight) * (self.micro / 64)
        value.backward()
        return value.detach()

    def capture(self):
        """Warm up in a side stream. Preserve allocated gradient slots for additive replay."""
        active = torch.cuda.current_stream()
        side = torch.cuda.Stream()
        side.wait_stream(active)
        with torch.cuda.stream(side):
            for _ in range(3):
                self.opt.zero_grad(set_to_none=False)
                self.backward()
            self.opt.zero_grad(set_to_none=False)
        active.wait_stream(side)
        self.graph = torch.cuda.CUDAGraph()
        with torch.cuda.graph(self.graph, stream=side):
            self.output = self.backward()
        self.opt.zero_grad(set_to_none=False)

    def update(self, clean, step):
        """Time corruption, transfer, accumulation, clipping and AdamW with synchronized boundaries."""
        if self.is_gpu:
            torch.cuda.synchronize()
        start = time.perf_counter()
        if clean.shape != (64, 128):
            raise ValueError(clean.shape)
        data, weights = corrupt(clean, self.family, self.seed, step)
        arrays = (data, clean, weights)
        buffers = self.batch, self.target, self.weight
        device_batch = [
            torch.as_tensor(a, device=self.device, dtype=b.dtype)
            for a, b in zip(arrays, buffers, strict=True)
        ]
        self.opt.zero_grad(set_to_none=False)
        total = torch.zeros((), device=self.device)
        for begin in range(0, 64, self.micro):
            for array, buf in zip(device_batch, buffers, strict=True):
                buf.copy_(array[begin : begin + self.micro])
            if self.graph:
                self.graph.replay()
                total.add_(self.output)
            else:
                total.add_(self.backward())
        shared = torch.linalg.vector_norm(torch.stack(torch._foreach_norm([p.grad for p in self.shared])))
        grad = torch.nn.utils.clip_grad_norm_(self.net.parameters(), STUDY["clip"], foreach=True)
        objective, norm, backbone = torch.stack([total, grad, shared]).tolist()
        if not np.isfinite([objective, norm, backbone]).all():
            raise FloatingPointError(f"Nonfinite loss or gradient at step {step}")
        rate = learning_rate(step, self.total)
        for group in self.opt.param_groups:
            group["lr"] = rate
        self.opt.step()
        if self.is_gpu:
            torch.cuda.synchronize()
        seconds = time.perf_counter() - start
        return dict(
            step=step,
            objective=objective,
            grad_norm=norm,
            qkv_grad_norm=backbone,
            lr=rate,
            targets=int(np.count_nonzero(weights)),
            seconds=seconds,
            source_tps=8192 / seconds,
            processed=int(data.size),
            microbatch=self.micro,
        )


def allocate(net, opt, row, updates, micro):
    """Training memory fallback keeps both the total and example order fixed."""
    while micro:
        try:
            logging.info("Preparing graph for %s with microbatch %d", row["id"], micro)
            return Stepper(net, opt, row["family"], int(row["seed"]), updates, micro)
        except torch.cuda.OutOfMemoryError:
            logging.warning("CUDA graph memory exceeded at microbatch %d", micro)
        opt.zero_grad(set_to_none=True)
        free()
        micro //= 2
    raise MemoryError("No training microbatch fits")
