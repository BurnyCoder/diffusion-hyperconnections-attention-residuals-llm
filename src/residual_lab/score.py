"""Continuation likelihood and generation under explicit reveal policies.

DUEL: https://arxiv.org/html/2603.01367v3#S3
Float64 categorical noise: https://arxiv.org/abs/2409.02908
Clean context replay: https://github.com/kuleshov-group/bd3lms/blob/1c3e8f43d88dfbcee5ff2aa6932a9e74b31ae1d7/diffusion.py
"""

import torch
from torch.nn import functional as F

from .model import Cache


def locations(logits, unknown, k):
    """Select high-confidence positions only from the current unknown set, ties by index."""
    confidence = logits.float().softmax(-1).amax(-1).masked_fill(~unknown, -torch.inf)
    return torch.argsort(confidence, dim=-1, descending=True, stable=True)[:, :k]


def sample(logits):
    """Gumbel-max from exponential noise in double precision, without truncation."""
    doubles = logits.double()
    return (doubles - torch.empty_like(doubles).exponential_().log()).argmax(-1)


class Replay:
    """Capture only model forward, excluding host orchestration and categorical randomness."""

    def __init__(self, func, ids, cache):
        self.input = ids.clone()
        saved = (
            None if cache is None else tuple(x.clone() for x in (cache.position, cache.kv, cache.history))
        )
        stream = torch.cuda.Stream()
        current = torch.cuda.current_stream()
        stream.wait_stream(current)
        with torch.cuda.stream(stream):
            for _ in range(2):
                func(self.input)
                if cache is not None:
                    cache.position.copy_(saved[0])
        current.wait_stream(stream)
        self.graph = torch.cuda.CUDAGraph()
        with torch.cuda.graph(self.graph, stream=stream):
            self.output = func(self.input)
        if saved is not None:
            for old, buf in zip(saved, (cache.position, cache.kv, cache.history), strict=True):
                buf.copy_(old)

    def __call__(self, ids):
        """The output buffer is valid until the next replay of this shape."""
        self.input.copy_(ids)
        self.graph.replay()
        return self.output


class Policy:
    """Independent state per batch size, control and reveal rule. Prefix positions are immutable."""

    def __init__(
        self, net, family, batch, policy="left", *, control="intact", prefix=96, horizon=32, graph=True
    ):
        if policy not in ("left", "confidence1", "confidence4") or (family == "ar" and policy != "left"):
            raise ValueError(f"{family}/{policy}")
        self.net, self.family, self.batch, self.policy = net, family, batch, policy
        self.control, self.prefix, self.horizon = control, prefix, horizon
        self.device = net.embed.weight.device
        self.graph = graph and self.device.type == "cuda"
        self.group = 4 if policy == "confidence4" else 1
        self.unit = net.block if family == "block" else horizon
        self.mask = net.vocab + 1
        if horizon % self.unit or self.unit % self.group or (family == "block" and prefix % net.block):
            raise ValueError("Invalid reveal length")
        self.cache = Cache(net, batch) if family in ("ar", "block") else None
        self.graphs = {}

    def call(self, ids, mode, *, cached=False, commit=False, tail=0, hidden_only=False):
        """Choose the exact positions needed at this step, leaving hidden text untouched."""
        cache = self.cache if cached else None
        key = (ids.shape, mode, cached, commit, tail, hidden_only)

        def run(x):
            return self.net(
                x,
                mode,
                cache=cache,
                commit=commit,
                control=self.control,
                select=slice(-tail, None) if tail else None,
                hidden_only=hidden_only,
            )

        if not self.graph:
            return run(ids)
        if key not in self.graphs:
            self.graphs[key] = Replay(run, ids, cache)
        return self.graphs[key](ids)

    def _diffuse(self, prefix, truth):
        """Score every selected position before revealing any member of its group."""
        block = self.family == "block"
        if block:
            self.cache.reset()
            self.call(prefix, "prefix", cached=True, commit=True, hidden_only=True)
        predictions = prefix.new_empty(self.batch, self.horizon)
        order = torch.empty_like(predictions)
        scores = torch.zeros_like(predictions, dtype=torch.float32)
        completed = []
        for begin in range(0, self.horizon, self.unit):
            current = prefix.new_full((self.batch, self.unit), self.mask)
            for i in range(0, self.unit, self.group):
                ids = current if block else torch.cat([prefix, current], 1)
                logits = self.call(ids, "prefix" if block else "masked", cached=block, tail=self.unit)
                if self.policy == "left":
                    positions = prefix.new_full((self.batch, 1), i)
                    selected = logits[:, i : i + 1]
                else:
                    positions = locations(logits, current == self.mask, self.group)
                    selected = logits.gather(1, positions[..., None].expand(-1, -1, self.net.vocab))
                indices = positions + begin
                if truth is not None:
                    values = truth.gather(1, indices)
                    prob = selected.float().log_softmax(-1).gather(-1, values[..., None]).squeeze(-1)
                    scores.scatter_(1, indices, prob)
                    predictions.scatter_(1, indices, selected.argmax(-1))
                    order[:, begin + i : begin + i + self.group] = indices
                else:
                    values = sample(selected)
                current.scatter_(1, positions, values)
            if block:
                self.call(current, "prefix", cached=True, commit=True, hidden_only=True)
            completed.append(current)
        if truth is None:
            return torch.cat(completed, 1)
        return scores, predictions, order

    @torch.no_grad()
    def score(self, examples):
        """Return log probabilities and teacher-forced predictions in original token order."""
        if examples.shape != (self.batch, self.prefix + self.horizon):
            raise ValueError(examples.shape)
        suffix = examples[:, self.prefix :]
        if self.family != "ar":
            return self._diffuse(examples[:, : self.prefix], suffix)
        inputs = F.pad(examples[:, :-1], (1, 0), value=self.net.vocab)
        logits = self.call(inputs, "ar", tail=self.horizon)
        logp = logits.float().log_softmax(-1).gather(-1, suffix.unsqueeze(-1)).squeeze(-1)
        order = torch.arange(self.horizon, device=self.device).expand(self.batch, -1)
        return logp, logits.argmax(-1), order

    @torch.no_grad()
    def generate(self, prefix):
        """Generate without reference tokens. AR includes one prefix and horizon-1 cached calls."""
        if prefix.shape != (self.batch, self.prefix):
            raise ValueError(prefix.shape)
        if self.family != "ar":
            return self._diffuse(prefix, None)
        self.cache.reset()
        ids = F.pad(prefix, (1, 0), value=self.net.vocab)
        outputs = []
        for _ in range(self.horizon):
            logits = self.call(ids, "ar", cached=True, commit=True, tail=1)
            ids = sample(logits)
            outputs.append(ids)
        return torch.cat(outputs, 1)


@torch.no_grad()
def score_windows(policy, examples):
    """Keep per-token evidence for document pairing. Trim synthetic padding of a short batch."""
    rows = []
    for chunk in examples.split(policy.batch):
        padded = (
            F.pad(chunk, (0, 0, 0, policy.batch - len(chunk)), value=0)
            if len(chunk) != policy.batch
            else chunk
        )
        rows.append(tuple(v[: len(chunk)] for v in policy.score(padded)))
    logp, predictions, order = [torch.cat(items) for items in zip(*rows, strict=True)]
    if not torch.isfinite(logp).all():
        raise FloatingPointError("Invalid evaluation likelihood")
    accuracy = (predictions == examples[:, policy.prefix :]).float().mean().item()
    return dict(
        nll=-logp.mean(dtype=torch.float64).item(),
        accuracy=accuracy,
        logp=logp.cpu().numpy(),
        predictions=predictions.cpu().numpy(),
        order=order.cpu().numpy(),
    )
