"""Numerical gates before enabling CUDA graph and custom CUDA execution."""

import pytest
import torch

from residual_lab.model import Transformer
from residual_lab.residuals import sinkhorn_reference
from residual_lab.score import Policy

pytestmark = pytest.mark.skipif(not torch.cuda.is_available(), reason="NVIDIA GPU required")


@pytest.mark.parametrize("size", [13, 2048])
def test_sinkhorn_gpu_gradients(size):
    """Match literal PyTorch on an incomplete warp tile and a full microbatch."""
    from residual_lab.kernels import sinkhorn

    torch.manual_seed(195)
    x = (torch.randn(size, 4, 4, device="cuda") * 3).requires_grad_()
    expected = sinkhorn_reference(x)
    got = sinkhorn(x)
    probe = torch.randn_like(got)
    gg = torch.autograd.grad(got, x, probe)[0]
    ge = torch.autograd.grad(expected, x, probe)[0]
    torch.testing.assert_close(got, expected, rtol=2e-5, atol=1e-6)
    torch.testing.assert_close(gg, ge, rtol=1e-4, atol=3e-6)
    with torch.inference_mode():
        torch.testing.assert_close(sinkhorn(x), expected, rtol=2e-5, atol=1e-6)


def test_hybrid_accelerated_forward_backward():
    """Catch silent errors in integration, parameter and token dimensions."""
    torch.manual_seed(10)
    net = Transformer("hybrid", 17, layers=2, width=64, heads=1, ffn=128).cuda()
    x = torch.randint(0, 4094, (2, 128), device="cuda")
    expected = net(x, "masked")
    probe = torch.randn_like(expected) / expected.numel() ** 0.5
    parameters = tuple(net.parameters())
    grads = torch.autograd.grad(expected, parameters, probe)
    net.fast = True
    result = net(x, "masked")
    actual = torch.autograd.grad(result, parameters, probe)
    torch.testing.assert_close(result, expected, rtol=1e-4, atol=1e-5)
    for a, b in zip(grads, actual, strict=True):
        torch.testing.assert_close(a, b, rtol=1e-3, atol=1e-5)


@pytest.mark.parametrize("family", ["ar", "masked", "block"])
@pytest.mark.parametrize("style", ["hybrid", "msar"])
@torch.no_grad()
def test_scoring_replay(family, style):
    """Verify BF16 graph replay for repeated documents and overwritten KV history."""
    torch.manual_seed(110)
    net = Transformer(style, 17, layers=2, width=64, heads=1, ffn=128).cuda().eval()
    if style == "msar":
        for writer in net.writers:
            for weight in writer.taps:
                torch.nn.init.normal_(weight, std=0.1)
        for reader in net.readers:
            torch.nn.init.normal_(reader.query, std=0.02)
    net.fast = net.amp = True
    direct = Policy(net, family, 2, graph=False)
    captured = Policy(net, family, 2)
    for _ in range(2):
        x = torch.randint(0, 4094, (2, 128), device="cuda")
        for a, b in zip(direct.score(x), captured.score(x), strict=True):
            torch.testing.assert_close(a, b, rtol=1e-5, atol=1e-6)
        torch.cuda.manual_seed(291)
        example = direct.generate(x[:, :96])
        torch.cuda.manual_seed(291)
        assert torch.equal(example, captured.generate(x[:, :96]))
