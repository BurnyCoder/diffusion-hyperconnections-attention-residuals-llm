"""Independent FP32 comparisons for memory-efficient MSAR operators on the target device."""

import pytest
import torch

from residual_lab.residuals import Augment, depth_read

pytestmark = pytest.mark.skipif(not torch.cuda.is_available(), reason="CUDA required")


def compare(actual, expected, params, atol=2e-5):
    """Check all vector-Jacobian products as well as activations."""
    torch.testing.assert_close(actual, expected, rtol=3e-5, atol=atol)
    probe = torch.randn_like(actual) * 0.17
    g1 = torch.autograd.grad(actual, params, probe)
    g2 = torch.autograd.grad(expected, params, probe)
    for a, b in zip(g1, g2, strict=True):
        assert torch.isfinite(a).all()
        torch.testing.assert_close(a, b, rtol=2e-4, atol=atol * 2)


@pytest.mark.parametrize("count", range(2, 8))
def test_four_view_depth(count):
    """Every block boundary, including zero and very small sources, must have finite derivatives."""
    from residual_lab.msar_gpu import read_views

    torch.manual_seed(100 + count)
    sources = [torch.randn(3, 17, 4, 192, device="cuda") for _ in range(count)]
    sources[0][:, :, 1] = 0
    sources[-1][:, :, 2] *= 0.001
    sources = [x.requires_grad_() for x in sources]
    query = (0.025 * torch.randn(4, 192, device="cuda")).requires_grad_()
    expected = depth_read(sources, query, eps=1e-6)
    compare(read_views(sources, query), expected, [query, *sources], atol=3e-5)


@pytest.mark.parametrize("mode,length", [("masked", 128), ("ar", 39), ("block", 256), ("prefix", 16)])
def test_taps(mode, length):
    """Backpropagate through all permitted clean tails and current noisy blocks."""
    from residual_lab.msar_gpu import temporal

    torch.manual_seed(702)
    layer = Augment(192).cuda()
    for weights in layer.taps:
        torch.nn.init.normal_(weights, std=0.08)
    x = torch.randn(2, length, 192, device="cuda", requires_grad=True)
    with torch.backends.cudnn.flags(enabled=True, benchmark=False, deterministic=True, allow_tf32=False):
        expected = layer(x, mode, 16)
    actual = temporal(x, layer.taps, mode == "block")
    compare(actual, expected, [x, *layer.taps])


def test_nonzero_forbidden_edges():
    """Specifically catch a backward kernel routing a noisy gradient to the matching clean target."""
    from residual_lab.msar_gpu import temporal

    conv = Augment(192).cuda()
    for weight in conv.taps:
        torch.nn.init.constant_(weight, 0.25)
    x = torch.randn(2, 256, 192, device="cuda", requires_grad=True)
    out = temporal(x, conv.taps, True)
    out[0, 17].sum().backward()
    assert x.grad[0, 16:18].abs().sum() > 0 and x.grad[0, 134:144].abs().sum() > 0
    for part in [x.grad[0, :16], x.grad[0, 18:134], x.grad[0, 144:], x.grad[1]]:
        assert torch.count_nonzero(part) == 0


def test_inference_history():
    """A single-token call sees its last eleven raw source values, with fresh identities."""
    from residual_lab.msar_gpu import temporal

    layer = Augment(192).cuda()
    for weight in layer.taps:
        torch.nn.init.uniform_(weight, -0.2, 0.2)
    x = torch.randn(8, 12, 192, device="cuda")
    expected = layer(x, "ar", 16)[:, -1:]
    actual = temporal(x, layer.taps, False)[:, -1:]
    torch.testing.assert_close(actual, expected, rtol=2e-5, atol=2e-5)


def initialized_model():
    """Zero-initialized filters would be blind to a shifted token or incorrect source pointer."""
    from residual_lab.model import Transformer

    torch.manual_seed(617)
    net = Transformer("msar", 17, layers=3, width=64, heads=1, ffn=128, vocab=83).cuda()
    for writer in net.writers:
        for weight in writer.taps:
            torch.nn.init.normal_(weight, std=0.1)
    for reader in net.readers:
        torch.nn.init.normal_(reader.query, std=0.02)
    return net


@pytest.mark.parametrize("family,length", [("masked", 128), ("ar", 128), ("block", 256)])
def test_msar_optimized_model(family, length):
    """Cross a depth boundary and compare the gradient of every trained parameter."""
    net = initialized_model()
    ids = torch.randint(0, 83, (2, length), device="cuda")
    with torch.backends.cudnn.flags(enabled=True, benchmark=False, deterministic=True, allow_tf32=False):
        baseline = net(ids, family, select=slice(0, 128))
        net.fast = True
        accelerated = net(ids, family, select=slice(0, 128))
        compare(accelerated, baseline, list(net.parameters()), atol=5e-5)


@pytest.mark.parametrize("family", ["ar", "block"])
@torch.no_grad()
def test_msar_accelerated_cache(family):
    """Compare committed and provisional reads against recomputing the full legal history."""
    from residual_lab.model import Cache

    net = initialized_model().eval()
    mode = "prefix" if family == "block" else "ar"
    ids = torch.randint(0, 83, (2, 128), device="cuda")
    unit = 16 if family == "block" else 1
    with torch.backends.cudnn.flags(enabled=True, benchmark=False, deterministic=True, allow_tf32=False):
        cache = Cache(net, 2)
        net.fast = True
        net(ids[:, :96], mode, cache=cache, commit=True)
        for pos in range(96, 128, unit):
            if family == "block":
                # Repeated noisy queries cannot write into the next clean block's history.
                prior = cache.history.clone()
                net(torch.full_like(ids[:, pos : pos + unit], 84), mode, cache=cache)
                assert torch.equal(prior, cache.history)
            actual = net(ids[:, pos : pos + unit], mode, cache=cache, commit=True)
            net.fast = False
            expected = net(ids[:, : pos + unit], mode)[:, -unit:]
            net.fast = True
            torch.testing.assert_close(actual, expected, rtol=2e-4, atol=4e-5)
