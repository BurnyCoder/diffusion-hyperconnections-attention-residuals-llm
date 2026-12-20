"""Numerical checks shared by the validation and held-out evidence readers.

https://numpy.org/doc/stable/reference/generated/numpy.quantile.html
"""

import math

import numpy as np

from .context import STUDY


def require(value, message):
    """Preserve integrity checks even if Python is run with assertions disabled."""
    if not value:
        raise ValueError(message)


def same(measured, claimed, label):
    """Catch nonfinite scalars and changes greater than a double-precision reduction tolerance."""
    require(
        math.isfinite(measured) and math.isclose(measured, claimed, abs_tol=1e-10, rel_tol=1e-10),
        f"{label} mismatch, recomputed {measured} but report gives {claimed}",
    )


def check_interval(data, expected):
    """Reconstruct the original whole-document draw sequence independently of the batched analysis."""
    rng = np.random.default_rng(STUDY["seeds_for_bootstrap"])
    indices = rng.integers(len(data), size=(STUDY["draws"], len(data)), dtype=np.int32)
    limits = np.quantile(np.take(data, indices).mean(1), [0.025, 0.975])
    for boundary, value in zip(limits, expected, strict=True):
        same(boundary, value, "Paired interval")
