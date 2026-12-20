"""Rebuild the public validation table without calling the analysis or rendering code.

Use only the public compressed validation records and their audit manifests. No model or
private panel is needed. See reports/validation-effects.md and reports/preregistration.md.
"""

from collections import deque

import numpy as np
import pytest

from residual_lab.context import RESULTS, ROOT, RUNS, STUDY, digest, read
from residual_lab.integrity import records
from residual_lab.numeric_checks import check_interval


def released_vectors(report):
    """Align the last scheduled token scores by architecture, seed and story."""
    seeds = STUDY["seed_order"]
    styles = ("standard", "mhc", "attnres", "hybrid", "msar")
    # NaN propagates through a contrast when one required run has not yet finished.
    shape = len(styles), len(seeds), STUDY["validation"]
    values = {family: np.full(shape, np.nan) for family in ("ar", "masked", "block")}
    panel = read(RESULTS / "data/manifest.json")["artifacts"]["validation.npy"]
    for row in RUNS:
        folder = RESULTS / row["id"]
        if not (folder / "train.json").exists():
            continue
        audit = read(folder / "integrity.json")
        assert audit["final"] and audit["run"] == row["id"] and audit["validation_sha256"] == panel
        archive = folder / "validation.jsonl.zst"
        assert digest(archive) == audit["archives"][archive.name]
        point = deque(records(archive), maxlen=1).pop()
        assert point["step"] == report["updates"] == audit["ledger"]["steps"]
        score = np.array(point["logp"])
        assert score.shape == (STUDY["validation"], STUDY["context"] - STUDY["prefix"])
        assert np.isfinite(score).all() and (score <= 0).all()
        dest = values[row["family"]][styles.index(row["residual"]), seeds.index(int(row["seed"]))]
        assert np.isnan(dest).all()
        dest[:] = -score.mean(axis=1)
    return values


def test_trajectory_table_against_every_archived_token_score():
    """Reconstruct scheduled gains and first matches directly from the raw validation scores."""
    data = read(RESULTS / "trajectories.json")
    assert data["split"] == "validation"
    assert data["tokens_per_update"] == STUDY["windows_per_update"] * STUDY["context"]
    expected = {}
    for row in RUNS:
        if (RESULTS / row["id"] / "train.json").exists():
            expected.setdefault((row["seed"], row["family"]), {})[row["residual"]] = row["id"]
    matched = {key: items for key, items in expected.items() if "standard" in items and len(items) > 1}
    for group in data["groups"]:
        methods = matched.pop((str(group["seed"]), group["family"]))
        assert {k: v["id"] for k, v in group["methods"].items()} == methods
        series = {}
        for style, name in methods.items():
            archive = list(records(RESULTS / name / "validation.jsonl.zst"))
            assert [item["step"] for item in archive] == group["steps"]
            series[style] = np.array([-np.mean(item["logp"], dtype=np.float64) for item in archive])
        target = series["standard"][-1]
        assert group["target"] == pytest.approx(target, abs=1e-10)
        for style, vector in series.items():
            method = group["methods"][style]
            np.testing.assert_allclose(method["gain"], series["standard"] - vector, atol=1e-10, rtol=0)
            meets = np.flatnonzero(vector <= target)
            if meets.size:
                assert method["first"] == meets[0]
                panels = read(RESULTS / method["id"] / "train.json")["validation"]
                assert method["elapsed"] == panels[meets[0]]["elapsed"]
            else:
                assert method["first"] is None and method["elapsed"] is None
    assert not matched


def differences(values):
    """Compare the incremental gain from adding depth attention with and without mHC."""
    delta = {}
    for family, (base, mhc, attn, joint, msar) in values.items():
        delta[f"{family}.G"] = base - joint
        delta[f"{family}.B-M"] = base - mhc
        delta[f"{family}.B-A"] = base - attn
        delta[f"{family}.B-MSAR"] = base - msar
        delta[f"{family}.M-J"] = mhc - joint
        delta[f"{family}.A-J"] = attn - joint
        delta[f"{family}.S"] = (mhc - joint) - (base - attn)
        delta[f"{family}.J-MSAR"] = joint - msar
        delta[f"{family}.A-MSAR"] = attn - msar
    for family, prefix in [("masked", ""), ("block", "block_")]:
        for label, term in [("D", "G"), ("three_way", "S"), ("msar_difference", "J-MSAR")]:
            delta[prefix + label] = delta[f"{family}.{term}"] - delta[f"ar.{term}"]
    return delta


def test_released_validation_table():
    """Recover every available seed, mean, spread and paired interval from the archived token scores."""
    report = read(RESULTS / "validation-effects.json")
    assert report["split"] == "validation"
    # The browser must use the same paired intervals as the audited paper inputs.
    snapshot = read(ROOT / "docs/study.json")
    assert snapshot["updates"] == report["updates"]
    assert snapshot["validation_effects"] == report["effects"]
    assert "validation" not in snapshot["analysis"]
    observed = report["effects"].copy()
    for name, changes in differences(released_vectors(report)).items():
        available = np.isfinite(changes).all(axis=1)
        if not available.any():
            continue
        target = observed.pop(name)
        matched = changes[available]
        seeds = np.asarray(STUDY["seed_order"])[available].astype(str)
        means = matched.mean(axis=1)
        assert "decision" not in target
        assert target["documents"] == STUDY["validation"]
        assert target["by_seed"] == pytest.approx(dict(zip(seeds, means, strict=True)), abs=1e-10)
        assert target["mean"] == pytest.approx(means.mean(), abs=1e-10)
        assert target["range"] == pytest.approx([means.min(), means.max()], abs=1e-10)
        if len(means) > 1:
            assert target["sd"] == pytest.approx(means.std(ddof=1), abs=1e-10)
        else:
            assert target["sd"] is None
        check_interval(matched.mean(axis=0), target["ci"])
    assert not observed
