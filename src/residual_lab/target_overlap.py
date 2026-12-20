"""Check exact held-out targets against the scheduled crops. This never filters scores.

Post hoc scope and limitations are in reports/amendments.md. NumPy's last-axis view
enumerates within-window offsets without allocating a dense set of substrings.
https://numpy.org/doc/stable/reference/generated/numpy.lib.stride_tricks.sliding_window_view.html
https://numpy.org/doc/stable/reference/generated/numpy.searchsorted.html
"""

import logging
from collections import defaultdict

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

from .context import CORPUS, RESULTS, RUNS, STUDY, digest, read, setup_log, write
from .corpus import text_windows
from .numeric_checks import require
from .scope import CONTINUATION_HASH

PANELS = ("validation", "test", "transfer")
RECORD = RESULTS / "data/target-overlap.json"


def hits(crops, targets):
    """Match exact uint16 tokens. The short key only filters candidates and can collide freely."""
    width = targets.shape[1]
    require(crops.dtype == targets.dtype == np.uint16 and width % 4 == 0, "Inconsistent token layout")
    # Group duplicate targets, but keep their separate panel indices in the occurrence counts.
    indices = defaultdict(list)
    for i, query in enumerate(targets):
        indices[query.tobytes()].append(i)

    def keys(array):
        words = array.view(np.uint64)
        return words[..., 0] ^ words[..., -1]

    # Equal targets always have equal bookends. Confirm the entire suffix for every possible hit.
    candidates = np.unique(keys(targets))
    parts = sliding_window_view(crops, width, axis=1)
    values = keys(parts)
    positions = np.searchsorted(candidates, values)
    selected = np.take(candidates, positions, mode="clip") == values
    for row, col in zip(*np.nonzero(selected), strict=True):
        for target in indices.get(parts[row, col].tobytes(), ()):
            yield int(row), int(col), target


def audit():
    """Use only the training schedules of included seeds. Verify all input file digests first."""
    plan = read(RESULTS / "schedule.json")
    manifest = RESULTS / "data/manifest.json"
    require(digest(manifest) == plan["corpus"], "Unrecognized training corpus")
    expected = read(manifest)["artifacts"]
    seeds = list(dict.fromkeys(r["seed"] for r in RUNS))
    files = ["starts.npy", "train.bin", "lengths.npy", "ids.npy"]
    files += [f"{name}.npy" for name in PANELS] + [f"order-{s}.npy" for s in seeds]
    for name in files:
        require(digest(CORPUS / name) == expected[name], f"Changed input {name}")
    width, prefix = STUDY["context"], STUDY["prefix"]
    n = plan["common_windows"]
    windows = np.concatenate([np.load(CORPUS / f"{p}.npy") for p in PANELS])
    lookup = [(p, index) for p in PANELS for index in range(STUDY[p])]
    require(windows.shape == (len(lookup), width), "Panel shape mismatch")
    ids = np.load(CORPUS / "ids.npy")
    lengths = np.load(CORPUS / "lengths.npy")
    rows = []
    for seed in seeds:
        order = np.load(CORPUS / f"order-{seed}.npy", mmap_mode="r")[:n]
        require(len(order) == n and order.min() >= 0, "Training coordinates")
        require(np.all(order[:, 1] + width <= lengths[order[:, 0]]), "Out-of-story crop")
        found = {p: [] for p in PANELS}
        chunk = 8192
        for start in range(0, n, chunk):
            train = text_windows(CORPUS, order[start : start + chunk])
            for i, j, k in hits(train, windows[:, prefix:]):
                panel, document = lookup[k]
                row, offset = order[start + i]
                found[panel].append(
                    dict(
                        document=document,
                        crop=start + i,
                        source_row=int(ids[row]),
                        start=int(offset),
                        position=j,
                        whole=bool(j == prefix and np.array_equal(train[i], windows[k])),
                    )
                )
            if start % (chunk * 32) == 0:
                logging.info("Seed %s · checked %s / %s scheduled crops", seed, start + len(train), n)
        for panel, entries in found.items():
            docs = len({v["document"] for v in entries})
            whole = len({v["document"] for v in entries if v["whole"]})
            rows.append(
                dict(
                    seed=seed,
                    panel=panel,
                    documents=STUDY[panel],
                    affected=docs,
                    whole=whole,
                    occurrences=len(entries),
                    coordinates=entries,
                )
            )
            logging.info("Seed %s · %s · %d affected documents, %d whole windows", seed, panel, docs, whole)
    return dict(
        corpus=plan["corpus"],
        schedule=digest(RESULTS / "schedule.json"),
        scope=CONTINUATION_HASH,
        windows=n,
        context=width,
        target=width - prefix,
        offsets=prefix + 1,
        rows=rows,
    )


def describe(record):
    """Reconcile the reporting denominators to the immutable schedule without reopening any text."""
    from .reports import table

    schedule = RESULTS / "schedule.json"
    require(record["schedule"] == digest(schedule) and record["scope"] == CONTINUATION_HASH, "Stale audit")
    require(
        record["corpus"] == digest(RESULTS / "data/manifest.json") == read(schedule)["corpus"], "Corpus"
    )
    seeds = list(dict.fromkeys(r["seed"] for r in RUNS))
    expected = [(s, panel) for s in seeds for panel in PANELS]
    require([(r["seed"], r["panel"]) for r in record["rows"]] == expected, "Missing panel")
    width = STUDY["context"] - STUDY["prefix"]
    require(record["target"] == width and record["context"] == STUDY["context"], "Target length")
    require(record["windows"] == read(schedule)["common_windows"], "Number of training crops")
    require(record["offsets"] == STUDY["prefix"] + 1, "Number of positions")
    labels = {"validation": "Story validation", "test": "TinyStories test", "transfer": "FineWeb-Edu"}
    summary = []
    for r in record["rows"]:
        matches = r["coordinates"]
        require(r["documents"] == STUDY[r["panel"]], "Panel size")
        require(r["occurrences"] == len(matches), "Match count")
        require(r["affected"] == len({hit["document"] for hit in matches}), "Affected documents")
        require(r["whole"] == len({hit["document"] for hit in matches if hit["whole"]}), "Whole matches")
        summary.append(
            [r["seed"], labels[r["panel"]], r["documents"], r["affected"], r["occurrences"], r["whole"]]
        )
    total = sum(STUDY[p] for p in PANELS)
    positions = record["windows"] * record["offsets"] * len(seeds)
    count = sum(r["occurrences"] for r in record["rows"])
    sentence = (
        f"A post hoc check found {count:,} exact matches for {total:,} complete {width}-token endings "
        f"from validation, story test and web text across {positions:,} eligible training positions "
        f"(seeds {', '.join(seeds)}). Shorter phrases and paraphrases can still overlap."
    )
    body = (
        "## Exact continuation overlap\n\n"
        + sentence
        + "\n\n"
        + table(summary, ["Seed", "Panel", "Documents", "Affected", "Occurrences", "Whole windows"])
        + "\n\nWithin a seed, each design is assigned the same crops. We scan them once per seed. "
        f"Each of the {record['windows']:,} training crops contributes {record['offsets']} candidate starts, "
        "including the first and last. A key derived from the first and last four tokens filters candidates. We verify "
        "every token of each candidate. Affected counts documents whose complete scored ending appeared "
        "anywhere inside a training crop. Occurrences counts all such hits. Whole windows counts affected "
        "documents with matching prefix and target together. The check covers the scheduled training inputs "
        "and excludes unused raw stories and separate tokenizer training. No score was filtered.\n\n"
        "[Post hoc plan](amendments.md#exact-target-overlap-after-the-first-held-out-results) · "
        "[First two seeds](../results/first-wave/target-overlap.json) · "
        "[Exact substring precedent](https://aclanthology.org/2022.acl-long.577/) · "
        "[Counts and coordinates](../results/data/target-overlap.json) · "
        "[Search](../src/residual_lab/target_overlap.py) · [Brute-force tests](../tests/test_target_overlap.py)\n\n"
        "To repeat this check with the prepared data, run `uv run python -m residual_lab.target_overlap` "
        "followed by `uv run reslab render`."
    )
    return sentence, body


if __name__ == "__main__":
    setup_log("target-overlap")
    write(RECORD, audit())
