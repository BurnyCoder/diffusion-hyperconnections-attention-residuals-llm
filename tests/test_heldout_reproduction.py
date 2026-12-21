"""Reproduce the registered comparisons from compressed token records on a clean checkout.

No study imports, network, dataset downloads, private runtime directory or model calls.
See reports/preregistration.md, config/held-out-scope.json and the NumPy percentile API
https://numpy.org/doc/stable/reference/generated/numpy.quantile.html .
"""

import csv
import hashlib
import json
import math
from collections import defaultdict
from pathlib import Path

import numpy as np
import pytest
import zstandard

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results"


def read(path):
    return json.loads(path.read_bytes())


def losses(path, size, width):
    """Use only the original ordered log probabilities. Fail on any non-left-to-right reveal."""
    records = []
    with zstandard.open(path, "rt", encoding="utf-8") as lines:
        for i, line in enumerate(lines):
            record = json.loads(line)
            assert record["i"] == i and record["order"] == list(range(width))
            assert len(record["logp"]) == width
            assert all(math.isfinite(x) and x <= 0 for x in record["logp"])
            records.append(-math.fsum(record["logp"]) / width)
    assert len(records) == size
    return np.array(records)


def paired(groups):
    """Build effects as differences of gains, with a separate intersection for each calculation."""
    results = defaultdict(dict)
    for (family, seed), g in groups.items():
        if "hybrid" in g:
            j = g["hybrid"]
            for design, key in [("standard", "G"), ("mhc", "M-J"), ("attnres", "A-J")]:
                if design in g:
                    results[family + "." + key][seed] = g[design] - j
            if {"standard", "mhc", "attnres"} <= g.keys():
                b = g["standard"]
                results[family + ".S"][seed] = (b - j) - ((b - g["mhc"]) + (b - g["attnres"]))
        if "msar" in g:
            for design, term in [("hybrid", "J-MSAR"), ("attnres", "A-MSAR")]:
                if design in g:
                    results[family + "." + term][seed] = g[design] - g["msar"]
    for family, label in [("masked", ""), ("block", "block_")]:
        for effect, term in [("G", "D"), ("S", "three_way"), ("J-MSAR", "msar_difference")]:
            a = results.get(family + "." + effect, {})
            b = results.get("ar." + effect, {})
            for seed in a.keys() & b.keys():
                results[label + term][seed] = a[seed] - b[seed]
    return results


def check_panel(groups, expected, config):
    """Use bootstrap multiplicities to reproduce the means without the study's resampling code."""
    actual = paired(groups)
    assert actual.keys() == expected.keys()
    if not actual:
        return
    estimates = []
    for key, seeds in actual.items():
        stated = expected[key]
        assert stated["by_seed"].keys() == seeds.keys()
        means = {seed: float(values.mean()) for seed, values in seeds.items()}
        assert stated["by_seed"] == pytest.approx(means, abs=1e-12)
        seed_means = list(means.values())
        assert stated["range"] == pytest.approx([min(seed_means), max(seed_means)], abs=1e-12)
        if len(means) == 1:
            assert stated["sd"] is None
        else:
            assert stated["sd"] == pytest.approx(np.std(seed_means, ddof=1), abs=1e-12)
        if len(means) < len(config["seed_order"]):
            assert stated["decision"] == "incomplete"
        point = np.mean(list(seeds.values()), axis=0)
        assert stated["documents"] == len(point)
        assert stated["mean"] == pytest.approx(point.mean(), abs=1e-12)
        estimates.append(point)
    matrix = np.column_stack(estimates)
    n = len(matrix)
    random = np.random.default_rng(config["seeds_for_bootstrap"])
    draws = np.empty((config["draws"], len(actual)))
    # Use a common vector of document counts for every contrast in the same replicate.
    for index in range(len(draws)):
        chosen = random.integers(n, size=n, dtype=np.int32)
        draws[index] = np.einsum("i,ij->j", np.bincount(chosen, minlength=n), matrix) / n
    intervals = np.quantile(draws, (0.025, 0.975), axis=0).T
    for name, bounds in zip(actual, intervals, strict=True):
        np.testing.assert_allclose(bounds, expected[name]["ci"], rtol=0, atol=1e-12, err_msg=name)
        # Check the decision against independently reconstructed effects, including mixed signs.
        values = [float(scores.mean()) for scores in actual[name].values()]
        if set(actual[name]) != set(map(str, config["seed_order"])):
            decision = "incomplete"
        elif min(values) > 0 and bounds[0] > 0:
            decision = "consistent positive"
        elif max(values) < 0 and bounds[1] < 0:
            decision = "consistent reversal"
        else:
            decision = "mixed or uncertain"
        assert expected[name]["decision"] == decision, name


def test_archived_effects_from_log_probabilities():
    """Verify provenance, complete case coverage, seed variation and all three score panels."""
    if not (OUT / "analysis.json").exists():
        assert not list(OUT.glob("T*/evaluation.json"))
        # A fresh preflight must find no orphaned scores. The project requires zero skipped tests.
        return
    config = read(ROOT / "config/study.json")
    seal = read(OUT / "frozen-checkpoints.json")
    assert hashlib.sha256((ROOT / "config/held-out-scope.json").read_bytes()).hexdigest() == seal["scope"]
    with (ROOT / "config/runs.csv").open(encoding="utf-8-sig", newline="") as stream:
        runs = list(csv.DictReader(stream))
    active = list(seal["checkpoints"])
    assert [r["id"] for r in runs] == active + [r["id"] for r in runs if r["id"] in seal["postponed"]]
    locks = {name: seal for name in active}
    if (OUT / "continuation-checkpoints.json").exists():
        second = read(OUT / "continuation-checkpoints.json")
        assert (
            second["previous"] == hashlib.sha256((OUT / "frozen-checkpoints.json").read_bytes()).hexdigest()
        )
        assert (
            second["scope"] == hashlib.sha256((ROOT / "config/continuation.json").read_bytes()).hexdigest()
        )
        assert second["plan"] == seal["plan"] and second["postponed"] == []
        active.extend(second["checkpoints"])
        assert active == [r["id"] for r in runs]
        locks.update(dict.fromkeys(second["checkpoints"], second))
    scored = {p.parent.name for p in OUT.glob("T*/evaluation.json")}
    assert scored == set(active[: len(scored)])
    panels = {name: defaultdict(dict) for name in ("test", "transfer", "transfer_ascii")}
    web = read(OUT / "data/transfer.json")
    ascii_rows = [doc["ascii"] for doc in web]
    assert len({doc["domain"] for doc in web}) == config["transfer"]
    for job in runs:
        name = job["id"]
        if name not in scored:
            continue
        folder = OUT / name
        evaluation = read(folder / "evaluation.json")
        assert evaluation["checkpoint"] == locks[name]["checkpoints"][name]
        receipt = read(folder / "score-check.json")["inputs"]
        assert receipt["scope"] == locks[name]["scope"]
        assert receipt["checkpoint"] == evaluation["checkpoint"]
        for file, digest in receipt["archives"].items():
            assert hashlib.sha256((folder / file).read_bytes()).hexdigest() == digest
        for split in ("test", "transfer"):
            score = losses(
                folder / f"{split}.jsonl.zst", config[split], config["context"] - config["prefix"]
            )
            np.testing.assert_allclose(score, evaluation[split]["per_document"], rtol=0, atol=1e-12)
            key = job["family"], job["seed"]
            design = job["residual"]
            assert design not in panels[split][key]
            panels[split][key][design] = score
            if split == "transfer":
                panels["transfer_ascii"][key][design] = score[ascii_rows]
    expected = read(OUT / "analysis.json")
    assert expected.keys() == panels.keys()
    for name, groups in panels.items():
        check_panel(groups, expected[name], config)


def test_does_not_compare_two_diffusion_seeds_against_one_ar_seed():
    """Provide an exaggerated unmatched gain that would reverse a naive pooled comparison."""
    masked = {"hybrid": np.array([4.0, 5.0]), "standard": np.array([5.0, 7.0])}
    extra = {"hybrid": np.array([10.0, 20.0]), "standard": np.array([1.0, 2.0])}
    ar = {"hybrid": np.array([1.0, 1.0]), "standard": np.array([1.5, 2.0])}
    values = paired({("masked", "17"): masked, ("masked", "29"): extra, ("ar", "17"): ar})
    assert values["D"].keys() == {"17"}
    np.testing.assert_array_equal(values["D"]["17"], [0.5, 1.0])
    assert values["masked.G"].keys() == {"17", "29"}
    assert "three_way" not in values
