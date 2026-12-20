"""Residual operations. FP32 coefficient arithmetic stays outside Transformer AMP.

Sources: https://arxiv.org/abs/2512.24880, https://arxiv.org/abs/2603.15031,
https://github.com/Interactive-Active-AI/NextTransformer/tree/92e6f1c08b0f2a747b7de2a5886671bef685f438/nexttransformer/methods/msar
MSAR reader and tap bank adapted under the license in NOTICE.
"""

import torch
from torch import nn
from torch.nn import functional as F


def sinkhorn_reference(scores):
    """Output-by-input convention. The first column softmax includes stable exponentiation."""
    matrix = scores.softmax(-2)
    for cycle in range(20):
        if cycle:
            matrix = matrix / matrix.sum(-2, True)
        matrix = matrix / matrix.sum(-1, True)
    return matrix


class StreamMixer(nn.Module):
    """Four streams, four read and write gates, and a token-local 4x4 residual map."""

    def __init__(self, width):
        super().__init__()
        self.proj = nn.Parameter(torch.empty(24, 4 * width))
        nn.init.xavier_uniform_(self.proj)
        self.scales = nn.Parameter(torch.full((3,), 0.01))
        self.bias = nn.Parameter(torch.zeros(24))

    def forward(self, streams, control, replace, trace, fast):
        """Read before transforming. Return the transport and write gates for the shared delta."""
        flat = streams.flatten(-2)
        raw = F.linear(F.rms_norm(flat, (flat.shape[-1],), eps=1e-5), self.proj)
        a, b, c = self.scales.unbind()
        read = (raw[..., :4] * a + self.bias[:4]).sigmoid()
        write = (raw[..., 4:8] * b + self.bias[4:8]).sigmoid() * 2
        scores = (raw[..., 8:] * c + self.bias[8:]).unflatten(-1, (4, 4))
        if control == "identity":
            transport = torch.eye(4, device=flat.device).expand_as(scores)
        elif fast:
            from .kernels import sinkhorn

            transport = sinkhorn(scores)
        else:
            transport = sinkhorn_reference(scores)
        if replace is not None:
            read = replace.expand_as(read)
        if trace is not None:
            trace.setdefault("gates", []).append(read.detach())
            trace.setdefault("errors", []).append(
                torch.stack(
                    [(transport.sum(-1) - 1).abs().amax(), (transport.sum(-2) - 1).abs().amax()]
                ).detach()
            )
            trace.setdefault("spread", []).append(
                (streams - streams.mean(-2, True)).square().mean().sqrt().detach()
            )
        return (read.unsqueeze(-1) * streams).sum(-2), transport, write


def depth_read(values, query, uniform=False, eps=1e-5):
    """Use one unscaled query per view, unnormalized values and a depth-only softmax."""
    if len(values) == 1 and not query.requires_grad:
        return values[0]
    sources = torch.stack(values, 0)
    if uniform:
        return sources.mean(0)
    keys = F.rms_norm(sources, (sources.shape[-1],), eps=eps)
    logits = (keys * query).sum(-1)
    return (sources * logits.softmax(0).unsqueeze(-1)).sum(0)


class Augment(nn.Module):
    """Raw source plus three causal depthwise filters. Store taps in Conv1d order."""

    def __init__(self, width):
        super().__init__()
        self.taps = nn.ParameterList([nn.Parameter(torch.zeros(width, 1, k)) for k in (4, 8, 12)])

    def forward(self, raw, mode, block, history=None, commit=False, control="intact", fast=False):
        """Left context comes from earlier clean blocks, never a current clean target."""
        batch, time, dim = raw.shape
        if control == "copies":
            return raw.unsqueeze(-2).expand(-1, -1, 4, -1)
        if fast and raw.is_cuda and block == 16:
            from .msar_gpu import temporal

            if history is None:
                return temporal(raw, self.taps, mode == "block")
            # Only prefix and AR calls carry history. Provisional noisy queries must leave it untouched.
            padded = torch.cat([history, raw], 1)
            if commit:
                history.copy_(padded[:, -11:])
            return temporal(padded, self.taps, False)[:, -time:].contiguous()
        if mode == "block":
            length = time // 2
            noisy, clean = raw.chunk(2, 1)
            # [B, blocks, 11, D]. Prepend the clean tail before each current noisy block.
            padded = F.pad(clean, (0, 0, 11, 0))
            tails = padded[:, : length + 10].unfold(1, 11, block).transpose(-1, -2)
            contexts = torch.cat([tails, noisy.unflatten(1, (-1, block))], dim=2).flatten(0, 1)
        else:
            padded = F.pad(raw, (0, 0, 11, 0)) if history is None else torch.cat([history, raw], 1)
            if history is not None and commit:
                history.copy_(padded[:, -11:])
        outputs = [raw]
        for kernel in self.taps:
            offset = 12 - kernel.shape[-1]
            clean_out = F.conv1d(padded[:, offset:].transpose(1, 2), kernel, groups=dim).transpose(1, 2)
            if mode == "block":
                noisy_out = F.conv1d(contexts[:, offset:].transpose(1, 2), kernel, groups=dim)
                noisy_out = noisy_out.transpose(1, 2).reshape(batch, length, dim)
                clean_out = torch.cat([noisy_out, clean_out], 1)
            outputs.append(clean_out)
        return torch.stack(outputs, dim=-2)


class DepthFusion(nn.Module):
    """View-wise softmax followed by unnormalized sigmoid fusion as in Qin et al."""

    def __init__(self, width):
        super().__init__()
        self.query = nn.Parameter(torch.zeros(4, width))
        self.proj_pre = nn.Parameter(torch.empty(4 * width, 4))
        nn.init.normal_(self.proj_pre, std=0.006)
        self.alpha_pre = nn.Parameter(torch.full((1,), 0.01))
        self.bias_pre = nn.Parameter(torch.zeros(4))

    def forward(self, sources, control, fast=False):
        """Handle zero fusion norm before rsqrt to avoid infinite derivatives at zero."""
        if fast and self.query.is_cuda and control != "uniform":
            from .msar_gpu import read_views

            values = read_views(sources, self.query)
        else:
            values = depth_read(sources, self.query, control == "uniform", eps=1e-6)
        if control == "average":
            return values.mean(-2)
        flat = values.flatten(-2)
        square = flat.square().mean(-1, True)
        safe = torch.where(square > 0, square, torch.ones_like(square))
        logits = (flat @ self.proj_pre) * safe.rsqrt()
        gates = (logits * self.alpha_pre + self.bias_pre).sigmoid()
        return (gates.unsqueeze(-1) * values).sum(-2)
