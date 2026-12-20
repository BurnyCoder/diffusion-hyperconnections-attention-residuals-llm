"""Small 4x4 Sinkhorn GPU implementation with exact unrolled-normalization derivatives.

Reduction idioms: https://triton-lang.org/main/getting-started/tutorials/02-fused-softmax.html
Custom autograd: https://docs.pytorch.org/docs/stable/notes/extending.html
"""

import os

os.environ.setdefault("TRITON_DEFAULT_FP_FUSION", "1")

import torch
import triton
import triton.language as tl


@triton.jit
def _balance(S, Out, Tape, N, RECORD: tl.constexpr, TILE: tl.constexpr):
    """Process several complete independent 4x4 matrices per warp."""
    j = tl.program_id(0) * TILE * 16 + tl.arange(0, TILE * 16)
    valid = j < N
    raw = tl.load(S + j, valid, other=0.0).reshape(TILE, 4, 4)
    a = tl.exp(raw - tl.max(raw, 1, keep_dims=True))
    for k in range(20):
        a = tl.div_rn(a, tl.broadcast_to(tl.sum(a, 1, keep_dims=True), (TILE, 4, 4)))
        if RECORD:
            tl.store(Tape + 2 * k * N + j, a.reshape(TILE * 16), valid)
        a = tl.div_rn(a, tl.broadcast_to(tl.sum(a, 2, keep_dims=True), (TILE, 4, 4)))
        if RECORD:
            tl.store(Tape + (2 * k + 1) * N + j, a.reshape(TILE * 16), valid)
    tl.store(Out + j, a.reshape(TILE * 16), valid)


@triton.jit
def _reverse(Upstream, Out, Tape, Grad, N, TILE: tl.constexpr):
    """For log-normalization, backpropagate g - normalized * sum(g) along the same axis."""
    j = tl.program_id(0) * TILE * 16 + tl.arange(0, TILE * 16)
    valid = j < N
    out = tl.load(Out + j, valid, other=0.0)
    grad = (out * tl.load(Upstream + j, valid, other=0.0)).reshape(TILE, 4, 4)
    for k in range(20):
        row = tl.load(Tape + (39 - 2 * k) * N + j, valid, other=0.0).reshape(TILE, 4, 4)
        col = tl.load(Tape + (38 - 2 * k) * N + j, valid, other=0.0).reshape(TILE, 4, 4)
        grad = grad - row * tl.sum(grad, 2, keep_dims=True)
        grad = grad - col * tl.sum(grad, 1, keep_dims=True)
    tl.store(Grad + j, grad.reshape(TILE * 16), valid)


class _Sinkhorn(torch.autograd.Function):
    """Avoid saving 40 normalized matrices per token during inference."""

    @staticmethod
    def forward(ctx, scores, record):
        n = scores.numel()
        out = torch.empty_like(scores)
        tape = scores.new_empty((40, n)) if record else out
        _balance[(triton.cdiv(n, 128),)](scores, out, tape, n, record, 8, num_warps=1)
        if record:
            ctx.save_for_backward(out, tape)
        return out

    @staticmethod
    def backward(ctx, upstream):
        out, tape = ctx.saved_tensors
        grad = torch.empty_like(out)
        n = out.numel()
        _reverse[(triton.cdiv(n, 128),)](upstream.contiguous(), out, tape, grad, n, 8, num_warps=1)
        return grad, None


def sinkhorn(scores):
    """FP32 only. Fall back to the reference at model construction on other devices."""
    if scores.dtype != torch.float32 or scores.shape[-2:] != (4, 4):
        raise ValueError("The kernel expects FP32 arrays of 4x4 matrices")
    return _Sinkhorn.apply(scores.contiguous(), torch.is_grad_enabled() and scores.requires_grad)
