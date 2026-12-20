"""Verify the exact count-mixture objective independently of the Transformer."""

import numpy as np
import pytest
import torch

from residual_lab.model import Transformer
from residual_lab.objective import corrupt, learning_rate, loss, optimizer, panels


@pytest.mark.parametrize("family,n", [("ar", 128), ("masked", 128), ("block", 16)])
def test_corrupt(family, n):
    """Check shifts, paired draws, legal targets and equal unit weights."""
    ids = np.arange(64 * 128).reshape(64, 128) % 4094
    data, w = corrupt(ids, family, 17, 81)
    assert np.array_equal(data, corrupt(ids, family, 17, 81)[0])
    if family == "ar":
        assert (data[:, 0] == 4094).all()
        assert np.array_equal(data[:, 1:], ids[:, :-1])
        assert (w == 1 / 128).all()
    else:
        mask = data[:, :128] == 4095
        assert np.array_equal(mask, w > 0) and np.array_equal(data[:, :128][~mask], ids[~mask])
        if family == "block":
            assert np.array_equal(data[:, 128:], ids)
        assert not np.array_equal(data, corrupt(ids, family, 29, 81)[0])
        indicators = mask.reshape(-1, n)
        expected = (indicators / indicators.sum(1, keepdims=True)) * (n / 128)
        np.testing.assert_array_equal(w.reshape(-1, n), expected.astype(np.float32))
    # Accumulate in double precision to avoid layout-dependent roundoff in the test oracle.
    # https://numpy.org/doc/stable/reference/generated/numpy.sum.html#notes
    mass = w.reshape(-1, n).sum(-1, dtype=np.float64)
    np.testing.assert_allclose(mass, n / 128, rtol=6e-8)
    pred = torch.randn(64, 128, 4094)
    want = torch.log_softmax(pred, -1).gather(-1, torch.tensor(ids)[..., None]).squeeze(-1)
    torch.testing.assert_close(
        loss(pred, torch.tensor(ids), torch.tensor(w)), -(want * torch.tensor(w)).sum() / 64
    )


def test_tiers_and_optimizer_groups():
    """Only dense backbone matrices decay. The final update is one tenth peak LR."""
    net = Transformer("hybrid", 17, layers=2, width=16, heads=2, ffn=32)
    opt = optimizer(net)
    for group in opt.param_groups:
        assert group["betas"] == (0.9, 0.95)
        for p in group["params"]:
            name = next(k for k, v in net.named_parameters() if v is p)
            assert group["weight_decay"] == (0.1 if name.startswith("blocks.") and p.ndim == 2 else 0)
    assert len(panels(2048)) == 21 and panels(2048)[1] == 103
    assert learning_rate(103, 2048) == pytest.approx(0.0006)
    assert learning_rate(2048, 2048) == pytest.approx(0.00006)
