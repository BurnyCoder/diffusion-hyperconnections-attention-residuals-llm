"""Common Transformer shell with explicit token access and residual pathways.

RoPE https://arxiv.org/abs/2104.09864, SwiGLU https://arxiv.org/abs/2002.05202
Attention mask https://github.com/kuleshov-group/bd3lms/blob/1c3e8f43d88dfbcee5ff2aa6932a9e74b31ae1d7/models/dit.py
"""

import math

import torch
from torch import nn
from torch.nn import functional as F

from .residuals import Augment, DepthFusion, StreamMixer, depth_read


def attention_mask(length, block, mode, device):
    """PyTorch SDPA treats True as allowed. The clean view is second in the packed batch."""
    if mode in ("masked", "ar"):
        return None
    t = torch.arange(length, device=device)
    if mode == "prefix":
        return t[:, None] // block >= t[None, :] // block
    if mode != "block" or length % (2 * block):
        raise ValueError(f"Bad layout {mode}/{length}")
    clean = t >= length // 2
    index = (t % (length // 2)) // block
    own = index[:, None] == index[None, :]
    earlier = index[:, None] > index[None, :]
    return (own & (clean[:, None] == clean[None, :])) | (earlier & clean[None, :])


class Cache:
    """Fixed-capacity inference state. Uncommitted slots are overwritten on every attempt."""

    def __init__(self, net, batch):
        device = net.embed.weight.device
        dtype = torch.bfloat16 if net.amp else torch.float32
        self.position = torch.zeros((), dtype=torch.long, device=device)
        self.kv = torch.zeros(
            net.layers, 2, batch, net.heads, 128, net.width // net.heads, device=device, dtype=dtype
        )
        self.history = torch.zeros(len(net.writers), batch, 11, net.width, device=device)

    def reset(self):
        """Clear histories at every document boundary. Invalid KV slots are always masked."""
        self.position.zero_()
        self.history.zero_()


def rotary(x, cos, sin):
    """Rotate adjacent features in each attention head with a shared positional phase."""
    a, b = x.unflatten(-1, (-1, 2)).unbind(-1)
    return torch.stack([a * cos - b * sin, b * cos + a * sin], -1).flatten(-2)


class Layer(nn.Module):
    """Shared pre-norm attention and feed-forward branches, without residual logic."""

    def __init__(self, width, heads, ffn):
        super().__init__()
        self.heads = heads
        self.attn_norm = nn.RMSNorm(width, eps=1e-5)
        self.ff_norm = nn.RMSNorm(width, eps=1e-5)
        self.qkv = nn.Linear(width, width * 3, bias=False)
        self.out = nn.Linear(width, width, bias=False)
        self.up = nn.Linear(width, ffn * 2, bias=False)
        self.down = nn.Linear(ffn, width, bias=False)

    def attention(self, x, phase, mask, causal, kv, pos):
        """https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html"""
        B, T, D = x.shape
        qkv = self.qkv(self.attn_norm(x)).reshape(B, T, 3, self.heads, D // self.heads)
        q, k, v = qkv.permute(2, 0, 3, 1, 4).unbind(0)
        cos, sin = phase
        q = rotary(q, cos, sin)
        k = rotary(k, cos, sin)
        if kv is not None:
            kv[0].index_copy_(2, pos, k)
            kv[1].index_copy_(2, pos, v)
            k, v = kv.unbind(0)
        out = F.scaled_dot_product_attention(q, k, v, attn_mask=mask, is_causal=causal)
        return self.out(out.transpose(1, 2).reshape(B, T, D))

    def mlp(self, x):
        """SwiGLU with a single packed gate / value projection."""
        gate, value = self.up(self.ff_norm(x)).chunk(2, -1)
        return self.down(F.silu(gate) * value)


def combine(a, b, control, trace):
    """Each read removal applies to both the internal sublayers and the language head."""
    if a is None:
        return b
    if b is None:
        return a
    if trace is not None:
        with torch.no_grad():
            trace.setdefault("reads", []).append(
                torch.stack(
                    [a.norm(dim=-1).mean(), b.norm(dim=-1).mean(), F.cosine_similarity(a, b, dim=-1).mean()]
                )
            )
    if control == "no_stream":
        return b
    if control == "no_depth":
        return a
    return a + b


class Transformer(nn.Module):
    """One initialization per seed for all shared parameters, independent auxiliary RNG."""

    def __init__(self, style, seed, layers=12, width=192, heads=3, ffn=512, vocab=4094, block=16):
        super().__init__()
        if style not in ("hybrid", "mhc", "attnres", "msar", "standard"):
            raise ValueError(style)
        self.style, self.width, self.heads, self.layers = style, width, heads, layers
        self.vocab, self.block = vocab, block
        self.fast = self.amp = False
        with torch.random.fork_rng(devices=[]):
            torch.random.default_generator.manual_seed(seed)
            self.embed = nn.Embedding(vocab + 2, width)
            self.blocks = nn.ModuleList([Layer(width, heads, ffn) for _ in range(layers)])
            self.norm = nn.RMSNorm(width, eps=1e-5)
            nn.init.normal_(self.embed.weight, std=0.02)
            for layer in self.blocks:
                for proj in (layer.qkv, layer.up, layer.out, layer.down):
                    std = 0.02 if proj in (layer.qkv, layer.up) else 0.02 / math.sqrt(2 * layers)
                    nn.init.normal_(proj.weight, std=std)
            torch.random.default_generator.manual_seed(seed + 1000003)
            count = 2 * layers
            self.mixers = nn.ModuleList()
            self.writers = nn.ModuleList()
            self.readers = nn.ModuleList()
            self.queries = None
            if style in ("hybrid", "mhc"):
                self.mixers.extend(StreamMixer(width) for _ in range(count))
            if style in ("hybrid", "attnres"):
                self.queries = nn.Parameter(torch.zeros(count + 1, width))
            if style == "msar":
                self.writers.extend(Augment(width) for _ in range(count))
                self.readers.extend(DepthFusion(width) for _ in range(count - 1))
        dim = width // heads
        positions = torch.arange(128)
        phase = positions.outer(1 / (10000 ** (torch.arange(0, dim, 2) / dim)))
        self.register_buffer("phases", torch.stack([phase.cos(), phase.sin()]), persistent=False)
        self.register_buffer("positions", positions, persistent=False)
        self.register_buffer("packed", attention_mask(256, block, "block", "cpu"), persistent=False)

    def layout(self, ids, mode, cache):
        """Masked diffusion has no cache. Block denoising reuses only committed clean positions."""
        t = ids.shape[1]
        if cache is not None:
            if mode not in ("prefix", "ar") or torch.is_grad_enabled():
                raise ValueError("Cache requires an inference pass with a causal or clean prefix")
            pos = self.positions[:t] + cache.position
            visible = self.positions[None, :]
            mask = (
                pos[:, None] >= visible
                if mode == "ar"
                else (pos[:, None] // self.block >= visible // self.block)
            )
            phase = self.phases.index_select(1, pos)
        else:
            pos = None
            mask = (
                self.packed
                if mode == "block" and t == 256
                else attention_mask(t, self.block, mode, ids.device)
            )
            phase = self.phases[:, : t // 2].repeat(1, 2, 1) if mode == "block" else self.phases[:, :t]
        return phase.to(torch.bfloat16 if self.amp else torch.float32).unbind(0), mask, pos

    def forward(
        self,
        ids,
        mode,
        *,
        cache=None,
        commit=False,
        control="intact",
        gates=None,
        trace=None,
        select=None,
        hidden_only=False,
    ):
        """Rebuild residual state on each pass. Select positions before the vocabulary projection."""
        phase, mask, pos = self.layout(ids, mode, cache)
        causal = mode == "ar" and cache is None
        h = self.embed(ids)
        multi = self.style == "msar"
        depth = self.queries is not None
        streams = h.unsqueeze(2).expand(-1, -1, 4, -1) if self.mixers else None
        partial = raw = None

        def augment(step, source):
            """Reuse only that writer's committed history in the current document."""
            history = None if cache is None else cache.history[step]
            return self.writers[step](source, mode, self.block, history, commit, control, fast=self.fast)

        completed = [augment(0, h) if multi else h]
        for step in range(2 * self.layers):
            layer = self.blocks[step // 2]
            sources = completed if partial is None else completed + [partial]
            if trace is not None and (depth or (multi and step)):
                trace.setdefault("sources", []).append(len(sources))
            if multi and step:
                h = self.readers[step - 1](sources, control, fast=self.fast)
            elif not multi and self.style != "standard":
                a = b = None
                if streams is not None:
                    replace = None if gates is None else gates[step]
                    a, matrix, write = self.mixers[step](streams, control, replace, trace, self.fast)
                if depth:
                    b = depth_read(sources, self.queries[step], control == "uniform")
                h = combine(a, b, control, trace)
            with torch.autocast(device_type=ids.device.type, dtype=torch.bfloat16, enabled=self.amp):
                if step % 2:
                    delta = layer.mlp(h)
                else:
                    kv = None if cache is None else cache.kv[step // 2]
                    delta = layer.attention(h, phase, mask, causal, kv, pos)
            delta = delta.float()
            if self.style == "standard" or (multi and step == 2 * self.layers - 1):
                h = h + delta
                continue
            if streams is not None:
                streams = matrix @ streams + write.unsqueeze(-1) * delta.unsqueeze(-2)
            if depth or multi:
                raw = delta if raw is None else raw + delta
                partial = augment(step + 1, raw) if multi else raw
                if (step + 1) % 4 == 0:
                    completed.append(partial)
                    raw = partial = None
        if streams is not None or depth:
            sources = completed if partial is None else completed + [partial]
            if trace is not None and depth:
                trace.setdefault("sources", []).append(len(sources))
            a = streams.mean(-2) if streams is not None else None
            b = depth_read(sources, self.queries[-1], control == "uniform") if depth else None
            h = combine(a, b, control, trace)
        if cache is not None and commit:
            cache.position.add_(ids.shape[1])
        if hidden_only:
            return h
        if select is not None:
            h = (
                h[:, select]
                if isinstance(select, slice)
                else h.gather(1, select[..., None].expand(-1, -1, self.width))
            )
        with torch.autocast(device_type=ids.device.type, dtype=torch.bfloat16, enabled=self.amp):
            return F.linear(self.norm(h), self.embed.weight[: self.vocab]).float()
