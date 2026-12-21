"""Seed-aware paired analysis. The training seed, document and reasoning pair are distinct units.

See reports/preregistration.md and https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html.
"""

import numpy as np

from .context import RESULTS, RUNS, STUDY, read, write
from .scope import manifest


def interval(values):
    """Percentile interval from 10,000 paired whole-document or whole-pair resamples."""
    array = np.asarray(values, np.float64)
    if array.ndim != 1 or not array.size or not np.isfinite(array).all():
        raise ValueError("Invalid resampling units")
    rng = np.random.default_rng(STUDY["seeds_for_bootstrap"])
    draws = np.empty(STUDY["draws"])
    for start in range(0, len(draws), 250):
        part = draws[start : start + 250]
        indices = rng.integers(len(array), size=(len(part), len(array)), dtype=np.int32)
        part[:] = array[indices].mean(1)
    return np.percentile(draws, [2.5, 97.5]).tolist()


def pair_summary(correct):
    """Only two strict wins count as solving a counterfactual pair."""
    if correct.ndim != 2 or correct.shape[1] != 2:
        raise ValueError("Expected matched pairs")
    each = correct.mean(1)
    both = correct.all(1)
    return dict(
        pairs=len(correct),
        individual=float(each.mean()),
        both=float(both.mean()),
        individual_ci=interval(each),
        both_ci=interval(both),
    )


def contrast(rows, *, require_positive=None):
    """Resample after averaging seeds. Show seed spread separately from the conditional interval.

    Global context:
        Implements reports/preregistration.md#main-hypothesis-and-decision. When
        require_positive is supplied (for D and block_D), "consistent positive"
        also requires the diffusion family's own mean hybrid gain (G) to be
        strictly positive so a smaller degradation cannot register as a benefit.
    """
    data = np.stack(list(rows.values()))
    by_seed = data.mean(1)
    ci = interval(data.mean(0))
    if set(rows) != set(STUDY["seed_order"]):
        decision = "incomplete"
    elif (by_seed > 0).all() and ci[0] > 0 and (require_positive is None or require_positive > 0):
        decision = "consistent positive"
    elif (by_seed < 0).all() and ci[1] < 0:
        decision = "consistent reversal"
    else:
        decision = "mixed or uncertain"
    return dict(
        mean=float(by_seed.mean()),
        ci=ci,
        decision=decision,
        by_seed=dict(zip(rows, by_seed.tolist(), strict=True)),
        sd=float(np.std(by_seed, ddof=1)) if len(rows) > 1 else None,
        range=[float(by_seed.min()), float(by_seed.max())],
        documents=data.shape[1],
    )


def analyze(cells):
    """Compute each prespecified contrast on matched checkpoints, without imputing missing rows."""
    effects = {}
    for seed in STUDY["seed_order"]:
        for family in ("masked", "ar", "block"):
            for name, terms in {
                "G": {"standard": 1, "hybrid": -1},
                "M-J": {"mhc": 1, "hybrid": -1},
                "A-J": {"attnres": 1, "hybrid": -1},
                "S": {"mhc": 1, "attnres": 1, "standard": -1, "hybrid": -1},
                "J-MSAR": {"hybrid": 1, "msar": -1},
                "A-MSAR": {"attnres": 1, "msar": -1},
            }.items():
                if all((family, k, seed) in cells for k in terms):
                    effect = sum(sign * cells[family, k, seed] for k, sign in terms.items())
                    effects.setdefault(f"{family}.{name}", {})[seed] = effect
        for family, prefix in [("masked", ""), ("block", "block_")]:
            for name, field in [("D", "G"), ("three_way", "S"), ("msar_difference", "J-MSAR")]:
                a, b = effects.get(f"{family}.{field}", {}), effects.get(f"ar.{field}", {})
                if seed in a and seed in b:
                    effects.setdefault(prefix + name, {})[seed] = a[seed] - b[seed]
    results = {}
    for name, x in effects.items():
        guard = None
        if name == "D" and "masked.G" in effects:
            guard = float(np.stack(list(effects["masked.G"].values())).mean())
        elif name == "block_D" and "block.G" in effects:
            guard = float(np.stack(list(effects["block.G"].values())).mean())
        results[name] = contrast(x, require_positive=guard)
    return results


def frozen_cells(split):
    """Share the original checkpoint and panel checks with retrospective comparisons."""
    cells = {}
    panel = "transfer" if split == "transfer_ascii" else split
    for row in RUNS:
        path = RESULTS / row["id"] / "evaluation.json"
        if not path.exists():
            continue
        data = read(path)
        if read(RESULTS / manifest(row["id"]))["checkpoints"][row["id"]] != data["checkpoint"]:
            raise ValueError("Unfrozen checkpoint")
        observed = data[panel]
        meta = read(RESULTS / "data/manifest.json")["panels"][panel]
        if observed["manifest"] != meta["manifest"] or len(observed["per_document"]) != meta["windows"]:
            raise ValueError("Unpaired panel")
        if read(path.with_name("train.json"))["weights"]["sha256"] != data["checkpoint"]:
            raise ValueError("Mismatched weights")
        vector = np.asarray(observed["per_document"])
        if split == "transfer_ascii":
            vector = vector[[x["ascii"] for x in read(RESULTS / "data/transfer.json")]]
        if len(vector):
            cells[row["family"], row["residual"], int(row["seed"])] = vector
    return cells


def aggregate():
    """Keep the original registered results separate from any later tests."""
    all_results = {s: analyze(frozen_cells(s)) for s in ("test", "transfer", "transfer_ascii")}
    write(RESULTS / "analysis.json", all_results)
    return all_results
