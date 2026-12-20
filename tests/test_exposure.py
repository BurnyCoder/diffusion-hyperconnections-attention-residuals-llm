"""Independent set counts for the frozen training schedule audit. No evaluation text is used."""

from itertools import combinations

import numpy as np
import pytest

from residual_lab.exposure import count_exposure, validate_pool


def test_overlapping_coordinates():
    """Count actual (story, token) pairs on tiny schedules, including disjoint crops of a shared story."""
    schedules = {
        17: np.array([(0, 0), (1, 0), (2, 2)]),
        29: np.array([(0, 0), (1, 2), (3, 0)]),
        43: np.array([(1, 4), (0, 1), (2, 2)]),
    }
    result = count_exposure(np.full(5, 8), schedules, 4)
    assert result["visits"] == [1, 1, 1, 2]
    assert result["windows"] == 3
    assert len(result["overlap"]) == 4
    for row, size in zip(result["overlap"], [2, 2, 2, 3], strict=True):
        seeds = row["seeds"]
        assert tuple(seeds) in combinations(schedules, size)
        docs, exact, coordinates = [], [], []
        for seed in seeds:
            crops = schedules[seed]
            docs.append(set(crops[:, 0]))
            exact.append(set(map(tuple, crops)))
            coordinates.append({(doc, start + t) for doc, start in crops for t in range(4)})
        assert row["shared_stories"] == len(set.intersection(*docs))
        assert row["identical_windows"] == len(set.intersection(*exact))
        assert row["shared_tokens"] == len(set.intersection(*coordinates))


@pytest.mark.parametrize("bad", [[(1, 1), (1, 0)], [(-1, 0)], [(4, 0)], [(1, -1)], [(1, 5)]])
def test_bad_crop(bad):
    """Refuse repeated documents, invalid indices and crops that cross a document boundary."""
    with pytest.raises(ValueError):
        count_exposure(np.full(4, 8), {17: np.array(bad)}, 4)


def test_train_membership():
    """An obsolete offset vector, protected row or rejected story must never enter a training schedule."""
    keep = np.array([False, False, True, True, False])
    args = [np.array([2, 3]), np.array([0, 5]), np.array([5, 6]), keep, 2, 11]
    validate_pool(*args)
    for ids in ([1, 2], [2, 2], [2, 4], [2, 5]):
        with pytest.raises(ValueError):
            validate_pool(np.array(ids), *args[1:])
    with pytest.raises(ValueError):
        validate_pool(args[0], np.array([0, 6]), *args[2:])
