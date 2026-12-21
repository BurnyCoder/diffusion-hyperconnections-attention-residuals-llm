"""Sign conventions, missing cells and paired intervals must match the registration."""

import numpy as np
import pytest

from residual_lab.analysis import analyze, interval, pair_summary


def test_conditional_document_resampling():
    """A fixed offset has no document uncertainty even if baselines vary."""
    assert interval(np.ones(7)) == [1, 1]
    result = pair_summary(np.array([[True, False], [True, True], [False, False], [False, True]]))
    assert result["individual"] == 0.5 and result["both"] == 0.25


def test_three_way_is_separate():
    """Identify missing cells and negative interaction despite positive relative benefit."""
    example = {}
    for family, b in [("masked", 1.898), ("ar", 1.87)]:
        for seed in [17, 29, 43]:
            for style, value in [
                ("standard", b),
                ("mhc", 1.871),
                ("attnres", 1.867),
                ("hybrid", 1.861),
                ("msar", 1.847),
            ]:
                example[(family, style, seed)] = np.linspace(0, 1, 16) + value
    stats = analyze(example)
    assert stats["D"]["mean"] == pytest.approx(0.028)
    assert stats["masked.S"]["mean"] == pytest.approx(-0.021)
    assert stats["three_way"]["mean"] == pytest.approx(-0.028)
    assert stats["masked.J-MSAR"]["mean"] == pytest.approx(0.014)
    assert stats["D"]["decision"] == "consistent positive"
    example.pop(("ar", "standard", 29))
    assert analyze(example)["D"]["decision"] == "incomplete"


def test_reversal_and_no_absolute_improvement():
    """Distinguish relative and absolute hypotheses."""
    samples = {
        (family, style, seed): np.full(5, value)
        for family, style, value in [
            ("masked", "standard", 0.8),
            ("masked", "hybrid", 1.1),
            ("ar", "standard", 0.9),
            ("ar", "hybrid", 1.0),
        ]
        for seed in [17, 29, 43]
    }
    stats = analyze(samples)
    assert stats["D"]["decision"] == "consistent reversal"
    assert stats["masked.G"]["mean"] < 0


def test_primary_positive_decision_requires_absolute_masked_benefit():
    """Preregistration forbids claiming an absolute benefit when masked.G <= 0 even if D > 0."""
    samples = {
        (family, style, seed): np.full(8, value)
        for family, style, value in [
            ("masked", "standard", 1.00),
            ("masked", "hybrid", 1.05),  # masked.G = -0.05 (degraded!)
            ("ar", "standard", 1.00),
            ("ar", "hybrid", 1.20),  # ar.G = -0.20 (degraded even more)
        ]
        for seed in [17, 29, 43]
    }
    stats = analyze(samples)
    assert stats["D"]["mean"] == pytest.approx(0.15)
    assert stats["masked.G"]["mean"] < 0
    assert stats["D"]["decision"] == "mixed or uncertain"
