"""Check sign, availability and pairing without model execution or held-out labels."""

import numpy as np
import pytest

from residual_lab.validation_effects import comparative, report


def mock_data():
    rows, values = [], {}
    for family, shift in [("masked", 0.0), ("ar", 1.0)]:
        for i, (residual, delta) in enumerate([("hybrid", 0.0), ("msar", 0.5), ("standard", 2.0)]):
            run = f"{family}{i}"
            vector = np.arange(4, dtype=float) + 1 + delta - shift * (residual == "standard")
            rows.append(
                dict(
                    id=run,
                    family=family,
                    residual=residual,
                    seed="17",
                    stage="trained",
                    validation=[dict(step=8, nll=vector.mean())],
                )
            )
            values[run] = vector
    return dict(runs=rows, updates=8), values


def test_descriptive_paired_seed_order():
    data, values = mock_data()
    table = comparative(data, values)
    assert table["masked.J-MSAR"]["mean"] == -0.5
    assert table["D"]["ci"] == [1.0, 1.0]
    assert set(table["D"]["by_seed"]) == {17}
    assert "decision" not in table["D"]
    assert "three_way" not in table
    assert "−" in report(table) and "−0.50000" in report(table)
    data["runs"][-1]["stage"] = "partial"
    assert "D" not in comparative(data, values)


def test_refuse_shifted_trajectory():
    data, values = mock_data()
    with pytest.raises(ValueError):
        comparative({**data, "updates": 9}, values)
    with pytest.raises(ValueError):
        comparative(data, {**values, "ar0": np.zeros(4)})
    with pytest.raises(ValueError):
        comparative(data, {**values, "ar0": np.full(6, values["ar0"].mean())})
    assert "pending" in report({})
