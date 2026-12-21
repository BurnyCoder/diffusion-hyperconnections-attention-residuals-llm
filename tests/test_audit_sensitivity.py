"""Verify the independent audit sensitivity pipeline, graph fixes, and provenance rules."""

import math
import re
import xml.etree.ElementTree as ET

import numpy as np
import pytest
from pypdf import PdfReader

from residual_lab.audit_sensitivity import (
    AUDIT_JSON,
    AUDIT_MD,
    MASK_PATH,
    batch_intervals,
    exact_t_power,
    required_seeds_for_power,
    two_way_stats,
)
from residual_lab.analysis import interval
from residual_lab.context import RESULTS, ROOT, read
from residual_lab.publication import poster


def test_batch_intervals_matches_analysis_interval_exactly():
    """Vectorized bootstrap intervals must reproduce analysis.interval() without approximation."""
    rng = np.random.default_rng(123)
    rows = rng.normal(size=(4, 64))
    batched = batch_intervals(rows)
    for row, ci in zip(rows, batched, strict=True):
        assert ci == pytest.approx(interval(row), abs=1e-12)


def test_two_way_stats_separates_document_and_seed_variance():
    """Crossed-effects SE_total must exceed fixed-weights SE_doc when seeds disagree."""
    rng = np.random.default_rng(7)
    base = rng.normal(0.0, 0.01, size=256)
    base -= base.mean()
    seed_vecs = {
        17: base + 0.030,
        29: base + 0.005,
        43: base + 0.000,
    }
    out = two_way_stats(seed_vecs)
    assert out["se_total"] > out["se_doc"] * 2.0
    assert out["p_seed"] > 0.15
    assert out["per_seed"]["17"]["spans_zero"] is False
    assert out["per_seed"]["43"]["spans_zero"] is True


def test_saved_audit_sensitivity_matches_frozen_archives():
    """Verify key audit metrics against results/audit-sensitivity.json and results/analysis.json."""
    audit = read(AUDIT_JSON)
    analysis = read(RESULTS / "analysis.json")
    study = read(ROOT / "docs/study.json")
    assert MASK_PATH.is_file()
    assert AUDIT_MD.is_file()

    # Primary D mean matches preregistered analysis.json to 1e-12.
    d_au = audit["contrasts"]["test"]["D"]
    d_reg = analysis["test"]["D"]
    assert d_au["mean"] == pytest.approx(d_reg["mean"], abs=1e-12)
    assert d_au["doc_ci"] == pytest.approx(d_reg["ci"], abs=1e-12)
    assert d_au["se_total"] > d_au["se_doc"] * 3.0
    assert d_au["per_seed"]["17"]["spans_zero"] is False
    assert d_au["per_seed"]["29"]["spans_zero"] is True
    assert d_au["per_seed"]["43"]["spans_zero"] is True
    assert d_au["p_seed"] > 0.25
    assert 0.10 < d_au["power_at_n"] < 0.16
    assert d_au["seeds_for_80pct_power"] == 16
    assert math.isfinite(audit["contrasts"]["test"]["block.G"]["power_at_n"])
    assert audit["contrasts"]["test"]["block.G"]["power_at_n"] > 0.95
    assert audit["contrasts"]["test"]["masked.M-J"]["seeds_for_80pct_power"] == 59
    assert min(v["bh_q_seed"] for v in audit["contrasts"]["test"].values()) > 0.05

    # FineWeb-Edu seen/unseen & Clean-128 reconstruction is exact.
    tb = audit["transfer_bytes"]
    assert tb["max_reconstruction_error"] < 1e-11
    assert tb["target_tokens_seen"] + tb["target_tokens_unseen"] == tb["target_tokens_total"]
    assert tb["windows_clean_128"] + tb["windows_prefix_unseen_only"] == tb["windows_clean_target"]
    assert tb["windows_clean_128"] == 422
    assert tb["contrasts"]["masked.M-J"]["seen_byte_tokens"]["positive_seeds"] == 3
    assert tb["contrasts"]["masked.M-J"]["clean_128_windows"]["positive_seeds"] == 2
    assert tb["contrasts"]["block.M-J"]["seen_byte_tokens"]["mean"] < -0.01
    assert tb["contrasts"]["block.M-J"]["clean_128_windows"]["mean"] < -0.01

    # Sinkhorn mHC breakdown (including score_range_max) and reasoning invariance are recorded.
    assert audit["sinkhorn"]["by_design"]["mhc"]["max_column_error"] > 0.99
    assert audit["sinkhorn"]["by_design"]["mhc"]["max_score_range"] > 70.0
    assert audit["reasoning_invariance"]["prompt_tokens_min"] == 32
    assert audit["reasoning_invariance"]["masked_eval_tokens"] == 48
    assert audit["reasoning_invariance"]["overall_constant_choice_mean"] > 0.90
    assert audit["training_protocol"]["microbatch_8_runs"] == ["T43", "T44", "T45"]

    # Snapshot embeds audit summary consistently.
    snap = study["audit_sensitivity"]
    assert snap["primary_D"]["p_seed"] == pytest.approx(d_au["p_seed"], abs=1e-12)
    assert snap["primary_D"]["seeds_for_80pct_power"] == 16
    assert snap["transfer_bytes"]["windows_clean_128"] == 422
    assert snap["sinkhorn"]["mhc_max_col"] == pytest.approx(
        audit["sinkhorn"]["by_design"]["mhc"]["max_column_error"], abs=1e-12
    )


def test_exact_t_power_handles_small_and_large_effects_without_nan():
    """Quadrature t-power matches exact expectations across both tiny and large effect sizes."""
    assert exact_t_power(0.765, 3) == pytest.approx(0.128, abs=0.002)
    assert exact_t_power(4.80, 3) > 0.95
    assert required_seeds_for_power(0.765) == 16
    assert required_seeds_for_power(4.80) == 3
    assert required_seeds_for_power(0.01) is None


def test_graph_fixes_zoomed_curves_microbatch_annotation_and_completed_posters():
    """Confirm zoomed curves exist, microbatch-8 VRAM is annotated, and completed posters drop stale T30."""
    figs = ROOT / "docs/figures"
    for name in ("nll-tokens-zoom.svg", "nll-minutes-zoom.svg", "nll-tokens-zoom-17.svg"):
        path = figs / name
        assert path.is_file(), name
        svg = ET.parse(path).getroot()
        assert "non-zero" in " ".join(svg.itertext()).lower()

    eff_text = " ".join(ET.parse(figs / "training-efficiency.svg").getroot().itertext())
    assert "†μ=8" in eff_text and "microbatch 8" in eff_text.lower()

    seed_text = " ".join(ET.parse(figs / "seed-gains.svg").getroot().itertext())
    assert "SE_total" in seed_text and "p =" in seed_text

    study = read(ROOT / "docs/study.json")
    for tall in (False, True):
        html, _, _ = poster(study, tall)
        assert "Latest validation · T30" not in html
        assert "Validation T30" not in html
        if tall:
            assert "Independent audit" in html


def test_provenance_rules_and_local_links_across_markdown():
    """AI attribution appears only on the final paper page, never in README/model card/UI; links resolve."""
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    index = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    summary = (ROOT / "reports/summary.md").read_text(encoding="utf-8")
    for name, body in [("README.md", readme), ("docs/index.html", index), ("reports/summary.md", summary)]:
        assert "Antigravity" not in body and "Codex" not in body, name

    pdf = PdfReader(ROOT / "reports/paper.pdf")
    last_page = pdf.pages[-1].extract_text()
    assert "Codex" in last_page and "Antigravity" in last_page

    # No stale mid-study wording or factual typos in README/trajectories.
    assert "256-wide" not in readme
    assert "12-layer, 192-wide" in readme
    traj = (ROOT / "reports/trajectories.md").read_text(encoding="utf-8")
    assert "Postponed runs are excluded" not in traj

    # Check all relative local markdown links in README.md, audit report, reviews, and AGENTS.md.
    link_re = re.compile(r"\]\(([^)#\s]+)")
    for md_path in [
        ROOT / "README.md",
        AUDIT_MD,
        ROOT / "reports/reviews/42-independent-audit.md",
        ROOT / "reports/reviews/43-deep-scientific-audit.md",
        ROOT / "reports/amendments.md",
        ROOT / "reports/standardized-methods-review.md",
        ROOT / "docs/guide.md",
    ]:
        text = md_path.read_text(encoding="utf-8")
        for target in link_re.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md_path.parent / target).resolve()
            assert resolved.exists(), f"Broken link {target} in {md_path}"
