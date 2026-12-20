"""Audit the finite balancing operation with matrices that amplify order or precision mistakes."""

import pytest
import torch

from residual_lab.balance import audit_matrices, compose, error_summary
from residual_lab.residuals import sinkhorn_reference


def test_order_of_transport():
    """The next sublayer acts on the left. A symmetric or commuting fixture would miss this."""
    a = torch.eye(4)[[1, 0, 2, 3]]
    b = torch.eye(4)[[2, 1, 0, 3]]
    assert torch.equal(compose(torch.stack([a, b])), b @ a)
    assert not torch.equal(a @ b, b @ a)
    assert error_summary(b @ a)["column_max"] == 0


def test_almost_singular():
    """A positive matrix can still have sizeable column error at twenty iterations.

    Four-stream analogue of the example in https://arxiv.org/html/2601.05732v1#S1.
    """
    s = torch.tensor(
        [[0, -49, -49, -49], [0, -49, -49, -49], [-49, 0, 0, 0], [-49, 0, 0, 0]], dtype=torch.float32
    )
    scores = s.expand(2, 3, 5, -1, -1).clone()
    out = sinkhorn_reference(scores)
    measure = audit_matrices(scores, out)
    assert measure["count"] == 30
    assert measure["reference"]["20"]["column_max"] > 0.1
    assert measure["reference"]["400"]["column_max"] < 1e-8
    assert measure["kernel_max_abs"] < 1e-6
    with pytest.raises(AssertionError):
        audit_matrices(scores, out.transpose(-2, -1))


def test_balanced_known_map():
    """A uniform mixer is already exact after one cycle, including every composed product."""
    scores = torch.zeros(4, 2, 4, 4, 4)
    data = audit_matrices(scores, torch.full_like(scores, 0.25))
    assert data["actual"]["column_max"] == data["product"]["row_max"] == 0
    assert data["score_range_max"] == 0
    assert data["actual"]["over_0.01"] == 0
