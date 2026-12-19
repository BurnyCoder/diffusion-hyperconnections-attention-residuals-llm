"""Common update schedule and unbiased positive-count discrete masking.

See https://arxiv.org/html/2409.02908v6#S3.SS1 and reports/architecture.md.
"""

import math

import numpy as np
import torch
from torch.nn import functional as F

from .context import STUDY


def panels(updates):
    """Preserve update zero and all twenty five-percent boundaries."""
    return [math.ceil(updates * k / 20) for k in range(21)]


def learning_rate(update, total):
    """Use one-based optimizer updates. The last update reaches exactly 10% of peak."""
    warm = math.ceil(total / 20)
    if update <= warm:
        return STUDY["learning_rate"] * update / warm
    progress = (update - warm) / (total - warm)
    return STUDY["learning_rate"] * (0.55 + 0.45 * math.cos(math.pi * progress))


def optimizer(net):
    """https://docs.pytorch.org/docs/stable/generated/torch.optim.AdamW.html"""
    decay = []
    rest = []
    for name, parameter in net.named_parameters():
        (decay if name.startswith("blocks.") and parameter.ndim == 2 else rest).append(parameter)
    return torch.optim.AdamW(
        [{"params": decay, "weight_decay": STUDY["weight_decay"]}, {"params": rest, "weight_decay": 0.0}],
        lr=STUDY["learning_rate"],
        betas=tuple(STUDY["betas"]),
        eps=1e-8,
        fused=net.embed.weight.is_cuda,
    )


def corrupt(clean, family, seed, update):
    """All windows for one effective update are drawn before splitting into microbatches."""
    if family == "ar":
        return np.pad(clean[:, :-1], ((0, 0), (1, 0)), constant_values=STUDY["bos"]), np.full(
            clean.shape, 1 / 128, dtype=np.float32
        )
    if family not in ("masked", "block"):
        raise ValueError(family)
    unit = 128 if family == "masked" else 16
    rng = np.random.default_rng([seed, update, unit, 341])
    row = clean.reshape(-1, unit)
    k = rng.integers(1, unit + 1, (len(row), 1))
    # Independent row permutations give each k-subset probability 1/binomial(unit,k).
    ranks = rng.permuted(np.broadcast_to(np.arange(unit), row.shape), axis=1)
    selected = ranks < k
    noisy = np.where(selected, STUDY["mask"], row).reshape(clean.shape)
    weight = ((unit / 128) * selected / k).astype(np.float32).reshape(clean.shape)
    return (np.concatenate([noisy, clean], 1) if family == "block" else noisy), weight


def loss(logits, labels, weights):
    """Mean over tokens inside a unit first, then over blocks and windows. No extra time factor."""
    ce = F.cross_entropy(logits.float().flatten(0, 1), labels.flatten(), reduction="none")
    return (ce * weights.flatten()).sum() / labels.shape[0]
