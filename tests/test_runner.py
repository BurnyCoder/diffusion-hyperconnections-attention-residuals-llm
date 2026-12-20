"""Restart, microbatch equivalence, schedule lock and inference policy tests."""

import numpy as np
import pytest
import torch

from residual_lab.engine import Stepper, tier
from residual_lab.model import Transformer
from residual_lab.objective import optimizer
from residual_lab.state import Checkpoint


def test_tier_boundaries():
    """Both the compute limit and the 57-hour overhead must fit."""
    for seconds, expected in ((0.1, 16384), (0.4, 8192), (0.8, 4096), (2, 2048), (3, None)):
        assert tier(seconds) == expected
    assert tier(0.36, remaining_hours=155) == 8192


def run_steps(net, opt, micro, start, end, graph=False):
    """Fixed sample coordinates permit repartitioning without resampling."""
    runner = Stepper(net, opt, "masked", 17, 100, micro, graph=graph)
    for update in range(start, end):
        ids = np.random.default_rng(update).integers(0, 4094, (64, 128), dtype=np.int32)
        row = runner.update(ids, update)
        assert np.isfinite(row["objective"]) and row["grad_norm"] > 0
    return runner


def test_resume_and_integrity(tmp_path):
    """Compare every parameter and reject a changed source, corpus or payload."""

    def instance():
        model = Transformer("hybrid", 17, layers=1, width=8, heads=1, ffn=16)
        return model, optimizer(model)

    net, opt = instance()
    run_steps(net, opt, 16, 1, 2)
    store = Checkpoint(tmp_path, "id-A")
    store.save(net, opt, {"step": 1})
    run_steps(net, opt, 16, 2, 3)
    clone, opt2 = instance()
    assert store.load(clone, opt2)["step"] == 1
    run_steps(clone, opt2, 16, 2, 3)
    for a, b in zip(net.parameters(), clone.parameters(), strict=True):
        assert torch.equal(a, b)
    with pytest.raises(ValueError):
        Checkpoint(tmp_path, "id-B").load(clone, opt2)
    store.file().write_bytes(b"corrupt")
    with pytest.raises(ValueError):
        store.load(clone, opt2)


@pytest.mark.skipif(not torch.cuda.is_available(), reason="CUDA graph gate")
@pytest.mark.parametrize("style", ["hybrid", "msar"])
def test_graph_replay(style):
    """Replay with changing inputs, AdamW parameters and preallocated additive gradients."""
    torch.manual_seed(31)
    left, right = [Transformer(style, 17, layers=1, width=64, heads=1, ffn=96).cuda() for _ in range(2)]
    for net in (left, right):
        net.amp = net.fast = True
    run_steps(left, optimizer(left), 16, 1, 4, graph=True)
    run_steps(right, optimizer(right), 16, 1, 4, graph=False)
    for a, b in zip(left.parameters(), right.parameters(), strict=True):
        torch.testing.assert_close(a, b, rtol=1e-4, atol=2e-5)
