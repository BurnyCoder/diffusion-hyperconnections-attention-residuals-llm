"""Independent references for the five residual choices and cache visibility rules."""

import math

import pytest
import torch

from residual_lab.model import Cache, Transformer, attention_mask
from residual_lab.residuals import Augment, DepthFusion, depth_read, sinkhorn_reference

DESIGNS = ("standard", "attnres", "mhc", "hybrid", "msar")
torch.set_num_threads(2)


def small(style):
    """Two depth groups and enough positions to test long taps at a block boundary."""
    torch.manual_seed(9)
    net = Transformer(style, 17, layers=4, width=16, heads=2, ffn=32, vocab=43, block=4)
    if style == "msar":
        for transform in net.writers:
            for filt in transform.taps:
                torch.nn.init.normal_(filt, std=0.24)
        for reader in net.readers:
            torch.nn.init.normal_(reader.query, std=0.22)
    return net


def test_counts_pairing_and_head():
    """Compare every shared embedding, normalization and linear weight under a common seed."""
    base = Transformer("standard", 17)
    assert sum(p.numel() for p in base.parameters()) == 6099648
    for style, n in {"mhc": 6542664, "attnres": 6104448, "hybrid": 6547464, "msar": 6298675}.items():
        net = Transformer(style, 17)
        assert sum(p.numel() for p in net.parameters()) == n
        for key, p in base.named_parameters():
            assert torch.equal(net.get_parameter(key), p)
        assert net(torch.full((1, 4), 4095), "masked").shape == (1, 4, 4094)
    assert not torch.equal(Transformer("standard", 29).embed.weight, base.embed.weight)


def test_mask_definition():
    """Explicitly enumerate all four allowed/forbidden query-key combinations."""
    allow = attention_mask(32, 4, "block", "cpu")
    for i in range(32):
        for j in range(32):
            a, b = (i % 16) // 4, (j % 16) // 4
            if i < 16:
                expected = a == b if j < 16 else b < a
            else:
                expected = j >= 16 and b <= a
            assert bool(allow[i, j]) == expected


def test_sinkhorn_order_and_mass():
    """Finite column-first iteration must match literal FP64 normalization."""
    x = torch.randn(4, 4, 4, requires_grad=True)
    y = x.double().exp()
    for _ in range(20):
        y = y / y.sum(-2, keepdim=True)
        y = y / y.sum(-1, keepdim=True)
    result = sinkhorn_reference(x)
    torch.testing.assert_close(result, y.float(), rtol=2e-5, atol=1e-6)
    assert result.min() >= 0
    torch.testing.assert_close(result.sum(-1), torch.ones(4, 4))
    torch.testing.assert_close(result.sum(-2), torch.ones(4, 4), atol=1e-4, rtol=0)


def test_taps_match_lag_sums_and_visible_gradients():
    """An asymmetric lag oracle catches reversed kernels and forbidden clean targets."""
    conv = Augment(3)
    raw = torch.randn(2, 32, 3, requires_grad=True)
    for kernel in conv.taps:
        torch.nn.init.normal_(kernel)
    got = conv(raw, "block", 4)
    oracle = torch.zeros_like(got)
    oracle[:, :, 0] = raw
    for t in range(32):
        for view, filt in enumerate(conv.taps, 1):
            for lag in range(filt.shape[-1]):
                j = t % 16 - lag
                if j >= 0:
                    src = j + (16 if t >= 16 or j // 4 < t // 4 else 0)
                    oracle[:, t, view] += raw[:, src] * filt[:, 0, -lag - 1]
    torch.testing.assert_close(got, oracle)
    got[0, 5].sum().backward()
    assert raw.grad[0, 16:20].abs().sum() > 0
    assert raw.grad[0, 20:].abs().sum() == raw.grad[1].abs().sum() == 0


def test_msar_parity_with_explicit_equations():
    """Check independent query softmax, safe zero RMS, and learned sigmoid fusion."""
    reader = DepthFusion(16)
    torch.nn.init.normal_(reader.query)
    for count in range(1, 8):
        x = torch.randn(count, 2, 8, 4, 16, requires_grad=True)
        norm = torch.sqrt(x.square().mean(-1) + 1e-6)
        weights = (torch.einsum("sbtkd,kd->sbtk", x, reader.query) / norm).softmax(0)
        values = (weights[..., None] * x).sum(0)
        raw = values.flatten(-2)
        gates = torch.sigmoid(
            (raw @ reader.proj_pre) / raw.square().mean(-1, True).sqrt() * reader.alpha_pre
            + reader.bias_pre
        )
        expected = (values * gates.unsqueeze(-1)).sum(-2)
        actual = reader(list(x.unbind(0)), "intact")
        torch.testing.assert_close(actual, expected)
        grad1 = torch.autograd.grad(actual.sum(), x, retain_graph=True)[0]
        grad2 = torch.autograd.grad(expected.sum(), x)[0]
        torch.testing.assert_close(grad1, grad2, atol=1e-5, rtol=1e-4)
    x = torch.zeros(1, 2, 4, 16, requires_grad=True)
    reader([x], "intact").sum().backward()
    assert torch.isfinite(x.grad).all()


def test_depth_history():
    """Zero queries average raw values, with one additional final read."""
    values = [torch.randn(3, 5, 16) for _ in range(6)]
    torch.testing.assert_close(depth_read(values, torch.zeros(16)), torch.stack(values).mean(0))
    for style in ("attnres", "hybrid", "msar"):
        trace = {}
        small(style)(torch.ones((1, 4), dtype=torch.long), "ar", trace=trace)
        expected = [1 + math.ceil(i / 4) for i in range(9)]
        assert trace["sources"] == (expected[1:-1] if style == "msar" else expected)


@pytest.mark.parametrize("style", DESIGNS)
def test_block_logits_and_gradients(style):
    """Packed training versus separate legal prefix plus noisy-current-block passes."""
    net = small(style)
    noisy, clean = torch.randint(0, 43, (2, 2, 16))
    joined = net(torch.cat([noisy, clean], dim=1), "block")[:, :16]
    individual = []
    for i in range(0, 16, 4):
        legal = torch.cat([clean[:, :i], noisy[:, i : i + 4]], dim=1)
        individual.append(net(legal, "prefix")[:, -4:])
    reference = torch.cat(individual, dim=1)
    torch.testing.assert_close(joined, reference, rtol=3e-4, atol=1e-5)
    probe = torch.randn_like(reference) / reference.numel() ** 0.5
    parameters = tuple(net.parameters())
    got = torch.autograd.grad((joined * probe).sum(), parameters)
    want = torch.autograd.grad((reference * probe).sum(), parameters)
    for g, w in zip(got, want, strict=True):
        assert torch.isfinite(g).all()
        torch.testing.assert_close(g, w, atol=1e-5, rtol=4e-4)


@pytest.mark.parametrize("style", DESIGNS)
@torch.no_grad()
def test_visibility_and_caches(style):
    """Use nonzero filters and source perturbations. Check accepted as well as forbidden edges."""
    net = small(style).eval()
    noisy, clean = torch.randint(0, 43, (2, 2, 16))
    both = torch.cat([noisy, clean], 1)
    logits = net(both, "block")
    test = both.clone()
    test[1] = 2
    test[0, :4] = test[0, 8:16] = test[0, 20:] = 3
    torch.testing.assert_close(net(test, "block")[0, 4:8], logits[0, 4:8])
    test[0, 16:20] = 4
    assert not torch.allclose(net(test, "block")[0, 4:8], logits[0, 4:8])
    state = Cache(net, 2)
    for i in range(0, 16, 4):
        block = noisy[:, i : i + 4]
        net(block.flip(1), "prefix", cache=state)
        out = net(block, "prefix", cache=state)
        torch.testing.assert_close(out, logits[:, i : i + 4], atol=1e-5, rtol=2e-4)
        net(clean[:, i : i + 4], "prefix", cache=state, commit=True)
        assert state.position.item() == i + 4
    state = Cache(net, 2)
    whole = net(clean, "ar")
    alt = clean.clone()
    alt[:, 9:] = 0
    torch.testing.assert_close(whole[:, :9], net(alt, "ar")[:, :9])
    chunks = [net(clean[:, :8], "ar", cache=state, commit=True)]
    for i in range(8, 16):
        chunks.append(net(clean[:, i : i + 1], "ar", cache=state, commit=True))
    torch.testing.assert_close(whole, torch.cat(chunks, 1), atol=1e-5, rtol=2e-4)
