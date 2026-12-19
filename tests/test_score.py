"""Small exhaustive likelihood and teacher-forcing oracles, independent of the queue."""

import itertools

import pytest
import torch

from residual_lab.model import Transformer
from residual_lab.score import Policy, locations, score_windows


def test_confidence_tie_and_mask():
    """When probabilities tie, preserve leftmost unfilled position order."""
    logits = torch.zeros(1, 8, 7)
    logits[0, 6, 2] = 3
    x = torch.tensor([[7, 7, 2, 7, 7, 7, 7, 7]])
    assert locations(logits, x == 7, 4).tolist() == [[6, 0, 1, 3]]


@pytest.mark.parametrize("policy", ["left", "confidence1", "confidence4"])
@torch.no_grad()
def test_normalized_policy(policy):
    """Sum p(y | x) over all possible outputs of a binary four-token continuation."""
    net = Transformer("attnres", 17, layers=2, width=8, heads=1, ffn=16, vocab=2, block=4)
    examples = torch.tensor([[1, 0, 1, 1, *v] for v in itertools.product(range(2), repeat=4)])
    for family in ("masked", "block"):
        scorer = Policy(net, family, 16, policy, prefix=4, horizon=4)
        scores, _, order = scorer.score(examples)
        torch.testing.assert_close(scores.sum(1).exp().sum(), torch.tensor(1.0))
        assert torch.equal(order.sort(1).values, torch.arange(4).expand(16, -1))


@pytest.mark.parametrize("family", ["ar", "masked", "block"])
@torch.no_grad()
def test_policy_reference(family):
    """Explicitly reconstruct every legal prefix, and randomize an unseen suffix."""
    net = Transformer("msar", 17, layers=2, width=16, heads=2, ffn=24, vocab=17, block=4)
    for writer in net.writers:
        for tap in writer.taps:
            torch.nn.init.normal_(tap, std=0.1)
    examples = torch.randint(0, 17, (2, 16))
    policy = Policy(net, family, 2, "left", prefix=8, horizon=8)
    scores, predictions, _ = policy.score(examples)
    for i in range(8):
        if family == "ar":
            current = torch.nn.functional.pad(examples[:, : 8 + i], (1, 0), value=17)
            logits = net(current, "ar")[:, -1]
        else:
            end = 16 if family == "masked" else 12 + i // 4 * 4
            current = examples[:, :end].clone()
            current[:, 8 + i :] = 18
            logits = net(current, "masked" if family == "masked" else "prefix")[:, 8 + i]
        target = examples[:, 8 + i, None]
        values = logits.log_softmax(-1).gather(1, target)[:, 0]
        torch.testing.assert_close(scores[:, i], values)
        assert torch.equal(predictions[:, i], logits.argmax(-1))
    alt = examples.clone()
    alt[:, 12:] = 0
    assert torch.equal(policy.score(alt)[1][:, :5], predictions[:, :5])
    samples = policy.generate(examples[:, :8])
    assert samples.shape == (2, 8) and int(samples.max()) < 17


@torch.no_grad()
def test_partial_batch_panel():
    """A final short batch must not contribute padded rows."""
    model = Transformer("standard", 17, layers=1, width=8, heads=1, ffn=16, vocab=19)
    policy = Policy(model, "ar", 2)
    result = score_windows(policy, torch.randint(0, 19, (3, 128)))
    assert result["logp"].shape == (3, 32)
    assert result["accuracy"] >= 0
