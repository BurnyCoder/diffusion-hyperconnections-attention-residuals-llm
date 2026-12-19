"""Gate assignment, calibration and frozen read removal checks."""

import torch

from residual_lab.diagnose import masked_roles, role_gates, role_means
from residual_lab.model import Transformer


def test_swapped_gates_use_input_roles_only():
    """Known role means must yield the exact opposite under the swap."""
    data = masked_roles(torch.zeros((4, 128), dtype=torch.long))
    mask = data == 4095
    assert (mask.sum(-1) == 64).all()
    gates = mask.float()[None, :, :, None].expand(3, 4, 128, 4)
    means = role_means(gates, mask)
    assert (role_gates(means, mask, "global") == 0.5).all()
    assert torch.equal(role_gates(means, mask, "match"), gates)
    assert torch.equal(role_gates(means, mask, "swap"), 1 - gates)


def test_instrumentation_and_ablations():
    """Uniform is an exact null at initialization, unlike deleting the depth path."""
    model = Transformer("hybrid", 17, layers=2, width=32, heads=2, ffn=64)
    x = torch.randint(0, 4094, (2, 32))
    trace = {}
    original = model(x, "masked")
    observed = model(x, "masked", trace=trace)
    assert torch.equal(observed, original)
    torch.testing.assert_close(original, model(x, "masked", control="uniform"), rtol=1e-4, atol=1e-5)
    assert not torch.allclose(model(x, "masked", control="no_depth"), original)
    assert len(trace["reads"]) == 5 and len(trace["gates"]) == 4
