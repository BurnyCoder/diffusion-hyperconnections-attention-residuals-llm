"""Check exact token runs, including boundary positions and duplicate targets, against brute force."""

import numpy as np


def test_compared_all_offsets_without_crossing_a_crop():
    from residual_lab.target_overlap import hits

    rng = np.random.default_rng(2026)
    train = rng.integers(0, 60, (14, 128), dtype=np.uint16)
    queries = np.stack(
        [
            train[0, :32],
            train[0, -32:],
            train[3, 5:37],
            np.concatenate([train[0, -16:], train[1, :16]]),
            train[3, 5:37],
            train[0, :32],
        ]
    )
    queries[-1, 16] += 1
    train[-1, 62:94] = queries[1]
    expected = sorted(
        (i, j, k)
        for i, row in enumerate(train)
        for j in range(97)
        for k, query in enumerate(queries)
        if np.array_equal(query, row[j : j + 32])
    )
    assert sorted(hits(train, queries)) == expected
    assert {k for i, j, k in expected} == {0, 1, 2, 4}
    assert (0, 96, 1) in expected and (13, 62, 1) in expected


def test_every_hit_is_recorded_even_when_repeated_inside_one_crop():
    from residual_lab.target_overlap import hits

    query = np.ones((2, 32), dtype=np.uint16)
    assert len(list(hits(np.ones((1, 128), dtype=np.uint16), query))) == 2 * 97
    assert not list(hits(np.zeros((1, 128), dtype=np.uint16), query))


def test_report_rejects_missing_panels_and_inconsistent_hit_counts():
    import pytest

    from residual_lab.context import read
    from residual_lab.target_overlap import RECORD, describe

    if not RECORD.exists():
        return
    record = read(RECORD)
    sentence, text = describe(record)
    assert "post hoc" in sentence.lower() and "TinyStories" in text
    with pytest.raises(ValueError):
        describe({**record, "rows": record["rows"][1:]})
    record["rows"][0]["occurrences"] += 1
    with pytest.raises(ValueError):
        describe(record)
