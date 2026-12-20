"""Audit only training coordinates. No text, model execution or held-out labels are required.

Pairing rationale: https://arxiv.org/pdf/2103.03098#page=15
Array operations: https://numpy.org/doc/stable/reference/generated/numpy.bincount.html
"""

import logging
from itertools import combinations

import numpy as np

from .context import CORPUS, RESULTS, STUDY, digest, read, setup_log, write
from .numeric_checks import require
from .reports import REPORTS, save, table

RECORD = RESULTS / "data/exposure.json"
MANIFEST = RESULTS / "data/manifest.json"
SCHEDULE = RESULTS / "schedule.json"


def validate_pool(ids, starts, lengths, keep, boundary, tokens):
    """Check that the packed training array refers only to contiguous, retained training stories."""
    require(ids.shape == starts.shape == lengths.shape and ids.ndim == 1 and len(ids), "Story index")
    require(ids[0] >= boundary and ids[-1] < len(keep) and np.all(np.diff(ids) > 0), "Split boundary")
    require(not keep[:boundary].any() and keep[ids].all(), "Rejected or protected row")
    require(starts[0] == 0 and np.all(lengths > 0), "Invalid story offsets")
    require(np.array_equal(starts[1:], np.cumsum(lengths[:-1], dtype=np.int64)), "Offset mismatch")
    require(starts[-1] + lengths[-1] == tokens, "Packed token count")


def count_exposure(lengths, schedules, width):
    """Index by story to count intersections, including partial overlap between two or more crops."""
    n = len(next(iter(schedules.values())))
    starts = {}
    for seed, pairs in schedules.items():
        require(pairs.shape == (n, 2) and np.issubdtype(pairs.dtype, np.integer), "Schedule format")
        docs, offsets = pairs.astype(np.int64).T
        require(np.all((docs >= 0) & (docs < len(lengths))), "Invalid document ID")
        require(np.all((offsets >= 0) & (offsets <= lengths[docs] - width)), "Crop crosses boundary")
        require(len(np.unique(docs)) == n, "Repeated training document within locked schedule")
        starts[seed] = np.full(len(lengths), -1, np.int32)
        starts[seed][docs] = offsets
    visits = np.bincount(sum(v >= 0 for v in starts.values()), minlength=len(starts) + 1)
    overlap = []
    for k in range(2, len(starts) + 1):
        for seeds in combinations(starts, k):
            group = np.stack([starts[s] for s in seeds])
            common = group[:, (group >= 0).all(0)]
            # For equal-length intervals the intersection is max(0, width - (last start - first)).
            gap = np.ptp(common, axis=0)
            overlap.append(
                dict(
                    seeds=seeds,
                    shared_stories=len(gap),
                    identical_windows=int((gap == 0).sum()),
                    shared_tokens=int(np.maximum(0, width - gap).sum(dtype=np.int64)),
                )
            )
    return dict(windows=n, width=width, visits=visits.tolist(), overlap=overlap)


def audit():
    """Verify the original training files against the frozen manifest before measuring exposure."""
    from .corpus import SPLIT

    plan, meta = read(SCHEDULE), read(MANIFEST)
    require(digest(MANIFEST) == plan["corpus"], "Unexpected corpus")

    def load(name):
        path = CORPUS / name
        require(digest(path) == meta["artifacts"][name], f"Changed {name}")
        return np.load(path, mmap_mode="r", allow_pickle=False)

    lengths = load("lengths.npy")
    pool = meta["training"]
    validate_pool(load("ids.npy"), load("starts.npy"), lengths, load("keep.npy"), SPLIT, pool["tokens"])
    n = plan["common_windows"]
    require(n <= len(lengths) == pool["eligible"], "The locked design must fit a single pass")
    require(n * STUDY["context"] == plan["common_tokens"], "Token denominator")
    schedules = {s: load(f"order-{s}.npy")[:n] for s in STUDY["seed_order"]}
    require(all(len(s) == n for s in schedules.values()), "Missing planned windows")
    result = count_exposure(lengths, schedules, STUDY["context"])
    return dict(manifest=plan["corpus"], schedule=digest(SCHEDULE), **result)


def publish_exposure():
    """Rebuild the public table from the small numeric record without needing private training arrays."""
    from .target_overlap import RECORD as target_record
    from .target_overlap import describe

    if not RECORD.exists():
        return
    record = read(RECORD)
    require(record["manifest"] == digest(MANIFEST), "Stale training inventory")
    require(record["schedule"] == digest(SCHEDULE), "Stale schedule")
    n, width, counts = record["windows"], record["width"], record["visits"]
    require(sum(k * x for k, x in enumerate(counts)) == n * len(STUDY["seed_order"]), "Visit totals")
    comparison = table(
        [
            [
                " + ".join(map(str, row["seeds"])),
                f"{row['shared_stories']:,}",
                f"{row['shared_stories'] / n:.2%}",
                f"{row['identical_windows']:,}",
                f"{row['shared_tokens']:,}",
                f"{row['shared_tokens'] / (n * width):.2%}",
            ]
            for row in record["overlap"]
        ],
        ["Seeds", "Shared stories", "Story share", "Same crop", "Shared token positions", "Token share"],
    )
    visits = table([[k, f"{x:,}"] for k, x in enumerate(counts)], ["Schedules containing story", "Stories"])
    note, appendix = describe(read(target_record)) if target_record.exists() else ("", "")
    save(
        REPORTS / "training-exposure.md",
        f"""# How much training text do the seeds share?

The [locked schedule](../results/schedule.json) assigns **{n:,} distinct stories per seed** from {sum(counts):,} eligible stories. Each crop contains {width} tokens. The schedules together cover {sum(counts[1:]):,} distinct stories. These counts include the original schedule for the postponed third seed. [Progress](progress.md) records execution separately.

All architectures within a seed read the same ordered [window coordinates](../src/residual_lab/train.py). Different seeds change the selected stories, their order, the starting positions, initialization and diffusion corruption. A seed difference therefore cannot be attributed to initialization alone.

{comparison}

A shared story has the same source row. A matching crop has the same row and start offset. A shared token position also allows partially overlapping crops of the same story. Both shares use the size of one complete seed schedule as denominator. The last row is the intersection of all schedules. These counts say nothing about similar phrases on different rows.

{visits}

The checks require retained source IDs in the [training split](https://huggingface.co/datasets/karpathy/tinystories-gpt4-clean/blob/0397e27157956705a0260709da3095bb9c43d6a7/README.md), consistent offsets and in-bounds windows without repetition within a seed. They compare [frozen artifact hashes](../results/data/manifest.json) before loading training coordinates. The schedule comparison uses only training coordinates. The separate target check below examines held-out endings. The [cross-split screening](../src/residual_lab/overlap.py) compares documents before training.

This descriptive audit was added during training. [Bouthillier et al., Appendix C](https://arxiv.org/pdf/2103.03098#page=15) discuss matching sources of variation across methods. Our [document intervals](preregistration.md#main-hypothesis-and-decision) condition on the trained checkpoints. Their width cannot measure uncertainty across retraining or across new corpus splits.

[Raw counts](../results/data/exposure.json) · [Calculation](../src/residual_lab/exposure.py) · [Set-intersection checks](../tests/test_exposure.py)

Run `uv run python -m residual_lab.exposure` after rebuilding the training data. Run `uv run reslab render` to regenerate this table from the published counts.

{appendix}
""",
    )
    return note


if __name__ == "__main__":
    setup_log("exposure")
    result = audit()
    write(RECORD, result)
    publish_exposure()
    logging.info("Verified training coordinates and crop intersections %s", result)
