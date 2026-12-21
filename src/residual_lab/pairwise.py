"""Post hoc three-versus-two comparisons. See reports/amendments.md for the analysis scope.

Each row pairs the same documents and training seeds. Vary only one source of uncertainty
at a time. No document, token or training seed is counted as another training replicate.
"""

import numpy as np
from scipy.stats import binomtest, ttest_rel

from .analysis import frozen_cells, interval
from .context import RUNS, STUDY
from .numeric_checks import require, same

PANELS = {"test": "TinyStories", "transfer": "FineWeb-Edu"}
PAIRS = {"mhc": "M-J", "attnres": "A-J", "ar": None}
ALPHA = 0.05
# Report a conservative upper bound for very small probabilities that underflow float64.
P_FLOOR = 1e-300


def holm(probabilities):
    """Holm step-down adjustment. See https://stat.ethz.ch/R-manual/R-devel/library/stats/html/p.adjust.html."""
    p = np.asarray(probabilities, dtype=np.float64)
    require(p.ndim == 1 and len(p) and np.all((0 <= p) & (p <= 1)), "Invalid probability")
    order = np.argsort(p)
    adjusted = np.maximum.accumulate(p[order] * np.arange(len(p), 0, -1))
    return np.minimum(1, adjusted[np.argsort(order)]).tolist()


def sign_test(differences):
    """Test equal win probabilities among non-ties. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html"""
    d = np.asarray(differences, dtype=np.float64)
    require(d.ndim == 1 and np.isfinite(d).all(), "Invalid seed differences")
    wins, n = int(np.sum(d > 0)), int(np.count_nonzero(d))
    return wins, n, float(binomtest(wins, n, 0.5, alternative="two-sided").pvalue) if n else None


def _row(cells, panel, family, pair, registered):
    """Use one column per document and one row per seed, with positive gains favoring the triple."""
    seeds = STUDY["seed_order"]
    control = ("ar", "hybrid") if pair == "ar" else (family, pair)
    baseline = np.stack([cells[*control, s] for s in seeds])
    triple = np.stack([cells[family, "hybrid", s] for s in seeds])
    require(baseline.shape == triple.shape == (len(seeds), STUDY[panel]), "Invalid paired panel")
    diff = baseline - triple
    by_seed = dict(zip(map(str, seeds), diff.mean(1).tolist(), strict=True))
    mean = float(diff.mean(1).mean())
    ci = interval(diff.mean(0))
    if key := PAIRS[pair]:
        # Reproduce each secondary estimate without treating the new tests as registered.
        original = registered[f"{family}.{key}"]
        same(mean, original["mean"], "registered gain")
        require(by_seed.keys() == original["by_seed"].keys(), "Changed registered seeds")
        for seed, value in by_seed.items():
            same(value, original["by_seed"][seed], "registered seed effect")
        for value, limit in zip(ci, original["ci"], strict=True):
            same(value, limit, "registered interval")
    wins, n, seed_p = sign_test(list(by_seed.values()))
    # https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_rel.html
    test = ttest_rel(baseline.mean(0), triple.mean(0), alternative="two-sided", nan_policy="raise")
    require(np.isfinite(test.statistic) and test.df == diff.shape[1] - 1, "Invalid paired test")
    return dict(
        panel=panel,
        family=family,
        pair=pair,
        documents=diff.shape[1],
        mean=mean,
        ci=ci,
        by_seed=by_seed,
        wins=wins,
        non_ties=n,
        seed_p=seed_p,
        t=float(test.statistic),
        df=int(test.df),
        raw_p=max(float(test.pvalue), P_FLOOR),
        upper_bound=bool(test.pvalue < P_FLOOR),
    )


def compare(data):
    """Adjust one fixed family across both full panels. Withhold results on partial schedules."""
    if len(data["runs"]) != len(RUNS) or any(r["stage"] != "evaluated" for r in data["runs"]):
        return {}
    rows = []
    for split in PANELS:
        cells = frozen_cells(split)
        require(len(cells) == len(RUNS), "Incomplete frozen grid")
        for family in ("masked", "block"):
            for pair in PAIRS:
                rows.append(_row(cells, split, family, pair, data["analysis"][split]))
    for row, p in zip(rows, holm([r["raw_p"] for r in rows]), strict=True):
        row["holm_p"] = p
    return dict(
        scope="Post hoc paired comparisons. Positive means lower loss with all three.",
        document_tests="Two-sided paired t, Holm across both full panels. Pointwise bootstrap intervals.",
        seed_tests="Two-sided exact sign, unadjusted, excluding ties.",
        alpha=ALPHA,
        p_floor=P_FLOOR,
        draws=STUDY["draws"],
        rows=rows,
    )
