"""First-order FP32 depth reads and causal filter views without stacked source replicas.

The PyTorch equations in residuals.py remain the reference. These kernels are written for
the study's FP32 routing and for two views of a token sequence in packed block diffusion.
Reduction patterns: https://triton-lang.org/main/getting-started/tutorials/05-layer-norm.html
Softmax adjoint: https://triton-lang.org/main/getting-started/tutorials/06-fused-attention.html
"""

import torch
import triton
import triton.language as tl
from torch.autograd.function import once_differentiable


@triton.jit
def _read(
    Sources,
    Query,
    Values,
    Record,
    Rows,
    N: tl.constexpr,
    D: tl.constexpr,
    W: tl.constexpr,
    SAVE: tl.constexpr,
):
    """One warp reads one token and one view, reducing its channels locally."""
    row = tl.program_id(0)
    d = tl.arange(0, W)
    i = row * D + d
    q = tl.load(Query + (row % 4) * D + d, d < D, other=0.0)
    logits = ()
    xs = ()
    peak = -float("inf")
    for j in tl.static_range(N):
        x = tl.load(Sources[j] + i, d < D, other=0.0)
        scale = tl.rsqrt(tl.sum(x * x, axis=0) / D + 1e-6)
        score = tl.sum((x * scale) * q, axis=0)
        if SAVE:
            tl.store(Record + (2 * j) * Rows + row, scale)
        peak = tl.maximum(peak, score)
        logits += (score,)
        xs += (x,)
    weights = ()
    total = 0.0
    for j in tl.static_range(N):
        w = tl.exp(logits[j] - peak)
        total += w
        weights += (w,)
    value = tl.full((W,), 0.0, tl.float32)
    for j in tl.static_range(N):
        normalized = weights[j] / total
        if SAVE:
            tl.store(Record + (2 * j + 1) * Rows + row, normalized)
        value += xs[j] * normalized
    tl.store(Values + i, value, d < D)


@triton.jit
def _read_backward(
    Sources, Query, Values, Record, Grad, DX, DQ, Rows, N: tl.constexpr, D: tl.constexpr, W: tl.constexpr
):
    """Accumulate the local query gradient and propagate through both raw values and normalized keys."""
    row = tl.program_id(0)
    d = tl.arange(0, W)
    idx = row * D + d
    q = tl.load(Query + (row % 4) * D + d, d < D, other=0.0)
    y = tl.load(Values + idx, d < D, other=0.0)
    dy = tl.load(Grad + idx, d < D, other=0.0)
    dq = tl.full((W,), 0.0, tl.float32)
    for j in tl.static_range(N):
        x = tl.load(Sources[j] + idx, d < D, other=0.0)
        r = tl.load(Record + (2 * j) * Rows + row)
        w = tl.load(Record + (2 * j + 1) * Rows + row)
        key = x * r
        # The softmax score derivative is w_j times dy dot (x_j - y).
        ds = w * tl.sum(dy * (x - y), axis=0)
        dq += ds * key
        proj = tl.sum(q * key, axis=0) / D
        dx = w * dy + ds * r * (q - key * proj)
        tl.store(DX[j] + idx, dx, d < D)
    tl.store(DQ + idx, dq, d < D)


class _Views(torch.autograd.Function):
    """Store only two scalars per source and view in addition to the required input and output."""

    @staticmethod
    def forward(ctx, save, query, *sources):
        first = sources[0]
        d = first.shape[-1]
        rows = first.numel() // d
        n = len(sources)
        values = torch.empty_like(first)
        record = first.new_empty((2 * n, rows)) if save else values
        _read[(rows,)](
            sources, query, values, record, rows, n, d, triton.next_power_of_2(d), save, num_warps=1
        )
        if save:
            ctx.save_for_backward(query, values, record, *sources)
        return values

    @staticmethod
    @once_differentiable
    def backward(ctx, grad):
        query, values, record, *sources = ctx.saved_tensors
        d = values.shape[-1]
        rows = values.numel() // d
        dx = tuple(torch.empty_like(x) for x in sources)
        dq = torch.empty_like(values)
        _read_backward[(rows,)](
            tuple(sources),
            query,
            values,
            record,
            grad.contiguous(),
            dx,
            dq,
            rows,
            len(sources),
            d,
            triton.next_power_of_2(d),
            num_warps=1,
        )
        return None, dq.sum((0, 1)), *dx


def read_views(sources, query):
    """The source tuple matches the logical PyTorch stack along the depth axis."""
    if query.dtype != torch.float32 or query.shape != (4, sources[0].shape[-1]):
        raise ValueError("Four FP32 queries required")
    if any(x.dtype != torch.float32 or x.shape != sources[0].shape or x.shape[-2] != 4 for x in sources):
        raise ValueError("Incompatible source views")
    return _Views.apply(torch.is_grad_enabled(), query.contiguous(), *(x.contiguous() for x in sources))


@triton.jit
def _temporal(
    X,
    W4,
    W8,
    W12,
    Y,
    T: tl.constexpr,
    D: tl.constexpr,
    PACKED: tl.constexpr,
    BT: tl.constexpr,
    BD: tl.constexpr,
):
    """Compute each causal lag once, then apply its three possible channel-specific coefficients."""
    pos = tl.program_id(0) * BT + tl.arange(0, BT)
    batch = tl.program_id(1)
    d = tl.program_id(2) * BD + tl.arange(0, BD)
    valid = (pos[:, None] < T) & (d[None, :] < D)
    output = (batch * T + pos[:, None]) * 4 * D + d[None, :]
    plain = tl.load(X + (batch * T + pos[:, None]) * D + d[None, :], valid, other=0.0)
    tl.store(Y + output, plain, valid)
    y4 = tl.full((BT, BD), 0.0, tl.float32)
    y8 = tl.full((BT, BD), 0.0, tl.float32)
    y12 = tl.full((BT, BD), 0.0, tl.float32)
    for lag in tl.static_range(12):
        if PACKED:
            local = pos % (T // 2)
            before = local - lag
            clean = (pos >= T // 2) | (before < local - local % 16)
            source = before + tl.where(clean, T // 2, 0)
        else:
            before = pos - lag
            source = before
        x = tl.load(
            X + (batch * T + source[:, None]) * D + d[None, :], valid & (before[:, None] >= 0), other=0.0
        )
        if lag < 4:
            y4 += x * tl.load(W4 + d * 4 + 3 - lag, d < D, other=0.0)[None, :]
        if lag < 8:
            y8 += x * tl.load(W8 + d * 8 + 7 - lag, d < D, other=0.0)[None, :]
        y12 += x * tl.load(W12 + d * 12 + 11 - lag, d < D, other=0.0)[None, :]
    tl.store(Y + output + D, y4, valid)
    tl.store(Y + output + 2 * D, y8, valid)
    tl.store(Y + output + 3 * D, y12, valid)


@triton.jit
def _adjacent_grad(G, OFFSET, VALID, EXTRA, EXTRA_VALID, PACKED: tl.constexpr):
    """A clean source can feed its own clean history and the next noisy block."""
    dy = tl.load(G + OFFSET, VALID, other=0.0)
    if PACKED:
        dy += tl.load(G + EXTRA, EXTRA_VALID, other=0.0)
    return dy


@triton.jit
def _temporal_backward(
    X,
    W4,
    W8,
    W12,
    G,
    DX,
    Part,
    T: tl.constexpr,
    D: tl.constexpr,
    PACKED: tl.constexpr,
    BT: tl.constexpr,
    BD: tl.constexpr,
):
    """Gather reverse edges per source. Split tap-gradient reductions over time and batch."""
    pos = tl.program_id(0) * BT + tl.arange(0, BT)
    batch = tl.program_id(1)
    d = tl.program_id(2) * BD + tl.arange(0, BD)
    valid = (pos[:, None] < T) & (d[None, :] < D)
    idx = (batch * T + pos[:, None]) * D + d[None, :]
    x = tl.load(X + idx, valid, other=0.0)
    origin = (batch * T + pos[:, None]) * 4 * D + d[None, :]
    dx = tl.load(G + origin, valid, other=0.0)
    dw = Part + (batch * tl.num_programs(0) + tl.program_id(0)) * 24 * D + d
    for lag in tl.static_range(12):
        target = pos + lag
        if PACKED:
            # Noisy source edges end at its block boundary. A clean edge crossing a
            # boundary has a second consumer in the earlier half of the packed tensor.
            within = (pos % 16 + lag) < 16
            keep = valid & ((target < T) & ((pos >= T // 2) | within))[:, None]
            extra_valid = valid & ((pos >= T // 2) & (target < T) & (~within))[:, None]
        else:
            keep = valid & (target[:, None] < T)
            extra_valid = keep
        off = origin + lag * 4 * D
        extra = off - (T // 2) * 4 * D
        if lag < 4:
            dy = _adjacent_grad(G, off + D, keep, extra + D, extra_valid, PACKED)
            dx += dy * tl.load(W4 + d * 4 + 3 - lag, d < D, other=0.0)[None, :]
            tl.store(dw + (3 - lag) * D, tl.sum(x * dy, axis=0), d < D)
        if lag < 8:
            dy = _adjacent_grad(G, off + 2 * D, keep, extra + 2 * D, extra_valid, PACKED)
            dx += dy * tl.load(W8 + d * 8 + 7 - lag, d < D, other=0.0)[None, :]
            tl.store(dw + (11 - lag) * D, tl.sum(x * dy, axis=0), d < D)
        dy = _adjacent_grad(G, off + 3 * D, keep, extra + 3 * D, extra_valid, PACKED)
        dx += dy * tl.load(W12 + d * 12 + 11 - lag, d < D, other=0.0)[None, :]
        tl.store(dw + (23 - lag) * D, tl.sum(x * dy, axis=0), d < D)
    tl.store(DX + idx, dx, valid)


class _Temporal(torch.autograd.Function):
    """All arrays are contiguous with channels last. The raw view is the identity derivative."""

    @staticmethod
    def forward(ctx, packed, x, w4, w8, w12):
        b, t, d = x.shape
        y = x.new_empty((b, t, 4, d))
        grid = (triton.cdiv(t, 16), b, triton.cdiv(d, 32))
        _temporal[grid](x, w4, w8, w12, y, t, d, packed, 16, 32, num_warps=2)
        ctx.save_for_backward(x, w4, w8, w12)
        ctx.packed = packed
        return y

    @staticmethod
    @once_differentiable
    def backward(ctx, grad):
        x, w4, w8, w12 = ctx.saved_tensors
        b, t, d = x.shape
        dx = torch.empty_like(x)
        grid = (triton.cdiv(t, 32), b, triton.cdiv(d, 32))
        part = x.new_empty((grid[0] * b, 24, d))
        _temporal_backward[grid](
            x, w4, w8, w12, grad.contiguous(), dx, part, t, d, ctx.packed, 32, 32, num_warps=4
        )
        dw = part.sum(0).transpose(0, 1).unsqueeze(1)
        return None, dx, *dw.split((4, 8, 12), dim=-1)


def temporal(raw, taps, packed):
    """Packed mode is specialized for the registered sixteen-token blocks."""
    if raw.dtype != torch.float32 or (packed and raw.shape[1] % 32):
        raise ValueError("Expected FP32 and a whole number of paired blocks")
    if [tuple(p.shape) for p in taps] != [(raw.shape[-1], 1, n) for n in (4, 8, 12)]:
        raise ValueError("Unexpected filter shapes")
    return _Temporal.apply(packed, raw.contiguous(), *taps)
