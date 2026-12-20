"""Intervention figures keep the two tasks and the three uncertainties distinct."""

import pytest

from residual_lab.mechanisms import domain, panels


def test_axis_always_includes_zero_and_all_endpoints():
    """Never clip reversals or an interval crossing zero."""
    for lo, hi in [(0.01, 0.12), (-8, -5), (-0.2, 0.9), (-0.09, 0), (0, 0)]:
        limits = domain([("point", dict(mean=(lo + hi) / 2, ci=[lo, hi]))])
        assert limits[0] <= min(lo, 0) and limits[1] >= max(hi, 0) and limits[1] > limits[0]


def test_gate_swap_is_paired_against_match():
    """Comparing swap to intact would test a different intervention."""

    def effect(v):
        return dict(mean=v, ci=[v - 0.1, v + 0.1], per_document=[v])

    d = dict(
        controls={k: dict(delta=effect(3)) for k in ("uniform", "no_stream", "identity", "no_depth")},
        routing=dict(
            effects={"match": effect(0.1), "global": effect(0.2), "swap": effect(0.4)},
            swap_minus_match=effect(0.3),
        ),
    )
    continuation, reconstruction = panels(d)
    assert all(record["mean"] == 3 for _, record in continuation)
    assert [record["mean"] for _, record in reconstruction] == [0.2, 0.1, 0.4, 0.3]
    del d["routing"]["swap_minus_match"]
    with pytest.raises(KeyError):
        panels(d)
