"""Check that the public reader separates generated samples and teacher-forced predictions."""

import numpy as np
import pytest

from residual_lab.examples import example_views, intervals


def test_example_rows_keep_the_prompt_and_the_two_prediction_modes_separate():
    """A high-scoring prediction can differ from a stochastic sample."""
    rows = [dict(prompt="A", reference=" B.", output=" OTHER.", prompt_ids=[1], reference_ids=[2, 3])]
    truth, output = example_views(rows, np.array([[-0.2, -1.7], [-0.1, -0.5]]), np.array([[2, 1], [1, 1]]))
    assert truth[0]["reference_ids"] == [2, 3]
    assert output[0]["predicted"] == [2, 1]
    assert output[0]["generated"] == " OTHER."
    assert output[0]["logp"] == [-0.2, -1.7]
    assert len(output) == len(truth) == 1
    for p, q in (([[0, 0]], [[1, 2, 3]]), ([[0]], [[1]]), ([[1, 0]], [[1, 2]]), ([], [])):
        with pytest.raises(ValueError):
            example_views(rows, np.array(p), np.array(q))


def test_intervals_remain_paired_by_intervention():
    """Swapped and matched gates belong to a different outcome with different document counts."""

    def effect(n):
        return dict(ci=[-0.1, 0.2], per_document=[0.0] * n, mean=0.0)

    d = dict(controls={"identity": {"delta": effect(256)}}, routing={"swap_minus_match": effect(128)})
    assert intervals(d) == {
        "identity": {"ci": [-0.1, 0.2], "n": 256},
        "swap": {"ci": [-0.1, 0.2], "n": 128},
    }
    assert intervals({}) == {}
