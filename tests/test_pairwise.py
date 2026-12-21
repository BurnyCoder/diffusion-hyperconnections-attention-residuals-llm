"""Reproduce the three-versus-two comparisons without using rendered summary scores."""

import itertools
from math import fsum, sqrt
from statistics import stdev

import mpmath as mp
import numpy as np
import pytest

from residual_lab.context import RESULTS, ROOT, STUDY, read


def test_holm_handles_ties_monotonicity_reordering_and_caps():
    """The multiplicity correction must use all panels before restoring the original row order."""
    from residual_lab.pairwise import holm

    p = [0.08, 0.02, 0.01, 0.02, 0.95, 0.99]
    np.testing.assert_allclose(holm(p), [0.24, 0.10, 0.06, 0.10, 1, 1])
    with pytest.raises(ValueError):
        holm([0.01, np.nan])


def test_sign_test_drops_exact_ties_and_cannot_reject_with_three_seeds():
    """Even a unanimous result occurs in two of the eight equally likely direction patterns."""
    from residual_lab.pairwise import sign_test

    assert sign_test([1, 1, 1]) == (3, 3, 0.25)
    assert sign_test([-1, -3, -9]) == (0, 3, 0.25)
    assert sign_test([1, -1, 1]) == (2, 3, 1)
    assert sign_test([1, 0, 1]) == (2, 2, 0.5)
    assert sign_test([0, 0, 0]) == (0, 0, None)


def test_reproduction_and_multiplicity_from_paired_vectors():
    """Verify pairing, inference units and post hoc AR gaps independently of the reporting code."""
    from residual_lab.pairwise import compare

    data = read(ROOT / "docs/study.json")
    record = compare(data)
    seeds = [str(seed) for seed in STUDY["seed_order"]]
    scores = {
        (r["family"], r["residual"], r["seed"]): read(RESULTS / r["id"] / "evaluation.json")
        for r in data["runs"]
    }
    keys, probabilities = [], []
    for row in record["rows"]:
        panel, family, pair = row["panel"], row["family"], row["pair"]
        keys.append((panel, family, pair))
        control = ("ar", "hybrid") if pair == "ar" else (family, pair)
        # Reduce each paired document exactly once, including all matched seeds.
        delta = np.stack(
            [
                np.subtract(
                    scores[*control, s][panel]["per_document"],
                    scores[family, "hybrid", s][panel]["per_document"],
                )
                for s in seeds
            ]
        )
        docs = delta.mean(0)
        np.testing.assert_allclose(list(row["by_seed"].values()), delta.mean(1), atol=1e-12)
        assert list(row["by_seed"]) == seeds
        assert row["mean"] == pytest.approx(fsum(docs) / len(docs), abs=1e-12)
        assert row["documents"] == len(docs) == STUDY[panel]
        # Check both tails without using the study's SciPy routine, even below float64 range.
        # https://stat.ethz.ch/R-manual/R-patched/library/stats/html/TDist.html
        nu = len(docs) - 1
        t = fsum(docs) / (sqrt(len(docs)) * stdev(docs))
        with mp.workdps(50):
            x = nu / (nu + mp.mpf(t) ** 2)
            p = mp.betainc(nu / 2, 0.5, 0, x, regularized=True)
        assert row["df"] == nu
        assert row["t"] == pytest.approx(t)
        assert row["upper_bound"] == (p < record["p_floor"])
        assert row["raw_p"] == pytest.approx(float(max(p, record["p_floor"])), rel=1e-9, abs=0)
        probabilities.append(row["raw_p"])
        wins = sum(delta.mean(1) > 0)
        counts = [sum(bits) for bits in itertools.product([0, 1], repeat=len(seeds))]
        assert row["wins"] == wins
        center = len(seeds) / 2
        assert row["seed_p"] == sum(abs(c - center) >= abs(wins - center) for c in counts) / len(counts)
        if pair == "ar":
            # This contrast has no entry in the original registered results.
            from residual_lab.numeric_checks import check_interval

            check_interval(docs, row["ci"])
        else:
            name = "M-J" if pair == "mhc" else "A-J"
            original = data["analysis"][panel][family + "." + name]
            assert row["ci"] == original["ci"]
            assert row["by_seed"] == original["by_seed"]
    assert keys == list(
        itertools.product(("test", "transfer"), ("masked", "block"), ("mhc", "attnres", "ar"))
    )
    saved = read(RESULTS / "pairwise.json")
    for row, published in zip(record["rows"], saved["rows"], strict=True):
        for field in ("panel", "family", "pair", "wins", "non_ties", "documents", "upper_bound"):
            assert row[field] == published[field]
        for field in ("mean", "ci", "by_seed", "t", "seed_p", "raw_p", "holm_p"):
            assert row[field] == pytest.approx(published[field], rel=1e-9, abs=0)
    # Holm is the maximum of the Bonferroni products up to each row in sorted order.
    for row in record["rows"]:
        expected = max(p * sum(q >= p for q in probabilities) for p in probabilities if p <= row["raw_p"])
        assert row["holm_p"] == pytest.approx(min(expected, 1), rel=1e-12, abs=0)


def test_incomplete_or_conflicting_analysis_cannot_receive_a_final_verdict():
    """A first-wave snapshot or altered registered contrast must not produce a final answer."""
    from residual_lab.pairwise import compare

    data = read(ROOT / "docs/study.json")
    data["runs"][-1]["stage"] = "trained"
    assert not compare(data)
    data["runs"][-1]["stage"] = "evaluated"
    data["analysis"]["test"]["masked.M-J"]["mean"] += 0.01
    with pytest.raises(ValueError, match="registered"):
        compare(data)


def test_direct_comparisons_are_prominent_and_consistent():
    """Keep the original baseline result distinct from comparisons with the pairs."""
    from residual_lab.pair_report import presentation
    from residual_lab.paper import html_table
    from residual_lab.publish import model_card
    from residual_lab.reports import table

    data = read(ROOT / "docs/study.json")
    record = read(RESULTS / "pairwise.json")
    info = presentation(record, data["analysis"]["test"])
    assert data["pairwise"] == info
    grid = table(info["rows"], info["columns"])
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert readme.index(grid) < readme.index("Validation gain")
    for text in [
        readme,
        model_card(data, "example"),
        (ROOT / "reports/summary.md").read_text(encoding="utf-8"),
    ]:
        assert text.count(grid) == 1
        assert info["answer"] in text and info["seeds"] in text
    html = (ROOT / "reports/paper.html").read_text(encoding="utf-8")
    pages = html.split("</section>")
    assert info["answer"] in pages[0] and "significant" in pages[0]
    for panel in info["panels"]:
        assert html_table(info["headings"], panel["rows"]) in pages[1]
    assert info["seeds"] in pages[1]
    for r in record["rows"]:
        assert r["holm_p"] > 0 and r["seed_p"] >= 0.25
        assert (r["holm_p"] < 0.05) == (
            r["pair"] == "ar"
            or (r["pair"] == "attnres" if r["panel"] == "test" else r["family"] == "masked")
        )
