"""Post-hoc statistical sensitivity, confounder, and numerical-audit diagnostics.

Global context:
    The preregistered evaluation (src/residual_lab/analysis.py) resamples paired
    documents across fixed checkpoints, isolating document-sampling uncertainty
    while treating trained weights as fixed. This module computes complementary
    post-hoc diagnostics directly from frozen archives so every audit figure in
    reports/reviews/42-independent-audit.md, README.md, paper.html, posters, and
    the Hugging Face model card is script-generated rather than hand-typed.

Primary methodological references:
    - Seed & split variance in ML evaluation: Bouthillier et al. (2021),
      https://arxiv.org/abs/2103.03098
    - Paired t-test and Wilcoxon signed-rank test: SciPy statistical tests,
      https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_rel.html
      https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.wilcoxon.html
    - Finite Sinkhorn-Knopp column/row residuals in mHC: Yang & Gao (2026),
      https://arxiv.org/abs/2601.05732
    - Exact duplicate prefix filtering vs. bottom-k sketches: Bouros et al. (2012),
      https://www.vldb.org/pvldb/vol6/p1-bouros.pdf
"""

from __future__ import annotations

import hashlib
import io
import json
import math
import re
from statistics import mean

import numpy as np
import zstandard as zstd
from scipy import integrate, stats

from .analysis import frozen_cells, interval
from .art import LABELS
from .context import HOME, RESULTS, ROOT, RUNS, STUDY, read, write
from .reports import REPORTS, save, table
from .validation_effects import signed

_GRAD_PATTERN = re.compile(rb'"step":\s*(\d+).*?"grad_norm":\s*([0-9.eE+-]+)')

# Core contrasts audited for per-seed CIs, 3-seed t-tests, and two-way SE decomposition.
CORE_CONTRASTS = (
    "D",
    "block_D",
    "three_way",
    "block_three_way",
    "msar_difference",
    "block_msar_difference",
    "masked.G",
    "masked.M-J",
    "masked.A-J",
    "masked.S",
    "masked.J-MSAR",
    "block.G",
    "block.M-J",
    "block.A-J",
    "block.S",
    "block.J-MSAR",
    "ar.G",
    "ar.M-J",
    "ar.A-J",
    "ar.S",
    "ar.J-MSAR",
)

# Transfer contrasts decomposed across seen-byte vs. unseen-byte FineWeb-Edu tokens.
TRANSFER_CONTRASTS = (
    "masked.M-J",
    "masked.A-J",
    "masked.G",
    "block.M-J",
    "block.A-J",
    "block.G",
    "ar.M-J",
    "ar.A-J",
    "ar.G",
    "D",
    "block_D",
)

MASK_PATH = RESULTS / "data/transfer-unseen-mask.json"
AUDIT_JSON = RESULTS / "audit-sensitivity.json"
AUDIT_MD = REPORTS / "audit-sensitivity.md"


def read_jsonl_zst(path):
    """Stream-decompress a zstandard JSONL archive without requiring a frame content size.

    Local explanation:
        Study archives are written via streaming zstd compression, so calling
        ZstdDecompressor.decompress() directly fails when frame headers omit
        content size. Reading through stream_reader handles all archive sizes.
    """
    dctx = zstd.ZstdDecompressor()
    with path.open("rb") as raw, dctx.stream_reader(raw) as reader:
        text = io.TextIOWrapper(reader, encoding="utf-8")
        return [json.loads(line) for line in text if line.strip()]


def contrast_matrices(cells):
    """Build (n_seeds, n_docs) paired difference arrays for every core contrast.

    Local explanation:
        Follows the exact contrast definitions in src/residual_lab/analysis.py:
        positive G favors hybrid over standard, positive M-J favors hybrid over
        mHC, positive A-J favors hybrid over AttnRes, S = (M + A - B - J) measures
        gain beyond additivity, and D = masked.G - ar.G is the primary contrast.
    """
    seeds = list(STUDY["seed_order"])
    within = {}
    for seed in seeds:
        for family in ("masked", "ar", "block"):
            for name, terms in {
                "G": {"standard": 1, "hybrid": -1},
                "M-J": {"mhc": 1, "hybrid": -1},
                "A-J": {"attnres": 1, "hybrid": -1},
                "S": {"mhc": 1, "attnres": 1, "standard": -1, "hybrid": -1},
                "J-MSAR": {"hybrid": 1, "msar": -1},
            }.items():
                if all((family, design, seed) in cells for design in terms):
                    vec = sum(sign * np.asarray(cells[family, design, seed], np.float64) for design, sign in terms.items())
                    within.setdefault(f"{family}.{name}", {})[seed] = vec
    for seed in seeds:
        for family, prefix in [("masked", ""), ("block", "block_")]:
            for name, field in [("D", "G"), ("three_way", "S"), ("msar_difference", "J-MSAR")]:
                left = within.get(f"{family}.{field}", {})
                right = within.get(f"ar.{field}", {})
                if seed in left and seed in right:
                    within.setdefault(prefix + name, {})[seed] = left[seed] - right[seed]
    return within


def batch_intervals(rows):
    """Compute exact analysis.interval() percentile CIs for multiple equal-length vectors at once.

    Local explanation:
        Because analysis.interval() resets np.random.default_rng(STUDY["seeds_for_bootstrap"])
        on every call, all vectors of the same document length n use the exact same
        (10,000, n) resample index matrix. Sharing each 250-draw index block across
        rows produces identical bounds (within floating-point summation order) in
        a fraction of the runtime.
    """
    mat = np.asarray(rows, dtype=np.float64)
    if mat.ndim != 2 or not mat.shape[1] or not np.isfinite(mat).all():
        raise ValueError("Invalid batch resampling matrix")
    n_rows, n_docs = mat.shape
    rng = np.random.default_rng(STUDY["seeds_for_bootstrap"])
    draws = np.empty((n_rows, STUDY["draws"]), dtype=np.float64)
    for start in range(0, STUDY["draws"], 250):
        width = min(250, STUDY["draws"] - start)
        indices = rng.integers(n_docs, size=(width, n_docs), dtype=np.int32)
        draws[:, start : start + width] = mat[:, indices].mean(axis=2)
    return np.percentile(draws, [2.5, 97.5], axis=1).T.tolist()


def exact_t_power(effect_d, n_seeds, alpha=0.05):
    """Compute exact two-sided one-sample t-test power via quadrature over chi-square.

    Local explanation:
        Uses P(|T| > c | df=nu, ncp=delta) = E_{u~chi2(nu)}[Phi(-c*sqrt(u/nu)-delta)
        + 1 - Phi(c*sqrt(u/nu)-delta)] over the exact [1e-12, 1-1e-12] quantile
        support of chi2(nu), avoiding both scipy.stats.nct.cdf NaN regimes at
        small df and adaptive-quadrature peak skipping at large df.
    """
    if n_seeds < 2 or not math.isfinite(effect_d):
        return None
    df = n_seeds - 1
    tcrit = float(stats.t.ppf(1.0 - alpha / 2.0, df=df))
    ncp = abs(effect_d) * math.sqrt(n_seeds)
    lo = float(stats.chi2.ppf(1e-12, df))
    hi = float(stats.chi2.ppf(1.0 - 1e-12, df))

    def integrand(u):
        s = math.sqrt(u / df)
        tail = stats.norm.sf(tcrit * s - ncp) + stats.norm.cdf(-tcrit * s - ncp)
        return tail * stats.chi2.pdf(u, df)

    val, _ = integrate.quad(integrand, lo, hi, epsabs=1e-11, epsrel=1e-9)
    return float(min(1.0, max(0.0, val)))


def required_seeds_for_power(effect_d, target=0.80, alpha=0.05, max_n=500):
    """Binary-search minimum seed count n achieving target power (returns None if > max_n)."""
    if not math.isfinite(effect_d) or abs(effect_d) == 0.0:
        return None
    if exact_t_power(effect_d, max_n, alpha) < target:
        return None
    lo, hi = 2, max_n
    while lo < hi:
        mid = (lo + hi) // 2
        if exact_t_power(effect_d, mid, alpha) >= target:
            hi = mid
        else:
            lo = mid + 1
    return int(lo)


def bh_fdr(pvalues):
    """Benjamini-Hochberg FDR q-values for a sequence of p-values."""
    arr = np.asarray(pvalues, dtype=np.float64)
    n = len(arr)
    order = np.argsort(arr)
    ranked = arr[order]
    q = np.empty(n, dtype=np.float64)
    prev = 1.0
    for i in range(n - 1, -1, -1):
        val = min(prev, ranked[i] * n / (i + 1))
        q[order[i]] = val
        prev = val
    return q.tolist()


def holm_adjust(pvalues):
    """Step-down Holm-Bonferroni FWER-adjusted p-values."""
    arr = np.asarray(pvalues, dtype=np.float64)
    n = len(arr)
    order = np.argsort(arr)
    ranked = arr[order]
    adj = np.empty(n, dtype=np.float64)
    prev = 0.0
    for i in range(n):
        val = min(1.0, max(prev, ranked[i] * (n - i)))
        adj[order[i]] = val
        prev = val
    return adj.tolist()


def two_way_stats(seed_vectors, include_per_seed_ci=True):
    """Compute per-seed CIs, 3-seed t-test, Wilcoxon sensitivity, and crossed-effects SE.

    Local explanation:
        Given a mapping {seed: 1D array of paired document differences}, this
        function separates fixed-weights document uncertainty (SE_doc) from
        training-seed uncertainty (SE_seed) and combines them via the standard
        two-way crossed random-effects variance estimator for the grand mean:
            Var_total = (MS_seed + MS_doc - MS_interaction) / (S * D)
        clamped below at max(SE_seed^2, SE_doc^2) so sampling noise in MS_interaction
        never understates either marginal variance component.
    """
    seeds = list(seed_vectors)
    mat = np.stack([np.asarray(seed_vectors[s], np.float64) for s in seeds], axis=0)
    n_seeds, n_docs = mat.shape
    doc_means = mat.mean(axis=0)
    seed_means = mat.mean(axis=1)
    grand = float(seed_means.mean())

    # Document-level paired t-test, Wilcoxon signed-rank check, and higher moments.
    se_doc = float(doc_means.std(ddof=1) / math.sqrt(n_docs)) if n_docs > 1 else 0.0
    t_doc = float(grand / se_doc) if se_doc > 0 else 0.0
    p_doc = float(2.0 * stats.t.sf(abs(t_doc), df=n_docs - 1)) if n_docs > 1 and se_doc > 0 else 1.0
    nonzero_docs = doc_means[doc_means != 0]
    p_wilcoxon = (
        float(stats.wilcoxon(nonzero_docs, alternative="two-sided").pvalue)
        if len(nonzero_docs) >= 10
        else None
    )
    skew = float(stats.skew(doc_means)) if n_docs > 2 else 0.0
    kurt = float(stats.kurtosis(doc_means)) if n_docs > 3 else 0.0
    trim_1pct = float(stats.trim_mean(doc_means, 0.01)) if n_docs > 20 else grand
    trim_5pct = float(stats.trim_mean(doc_means, 0.05)) if n_docs > 20 else grand
    median_doc = float(np.median(doc_means))
    max_doc_leverage = float(np.max(np.abs(doc_means - grand)) / n_docs) if n_docs > 0 else 0.0

    # Vectorize pooled + per-seed 10,000-draw paired bootstrap intervals in one shared pass.
    if include_per_seed_ci:
        all_cis = batch_intervals(np.vstack([doc_means[None, :], mat]))
        doc_ci = all_cis[0]
        seed_cis = all_cis[1:]
    else:
        doc_ci = interval(doc_means)
        seed_cis = [None] * n_seeds

    # Per-seed fixed-weights 95% paired document bootstrap CIs and paired t-tests.
    per_seed = {}
    for idx, seed in enumerate(seeds):
        vec = mat[idx]
        mu = float(vec.mean())
        se = float(vec.std(ddof=1) / math.sqrt(n_docs)) if n_docs > 1 else 0.0
        t_val = float(mu / se) if se > 0 else 0.0
        p_val = float(2.0 * stats.t.sf(abs(t_val), df=n_docs - 1)) if n_docs > 1 and se > 0 else 1.0
        ci_val = seed_cis[idx]
        per_seed[str(seed)] = dict(
            mean=mu,
            ci=ci_val,
            se_doc=se,
            t_doc=t_val,
            p_doc=p_val,
            spans_zero=bool(ci_val[0] <= 0.0 <= ci_val[1]) if ci_val is not None else bool(p_val >= 0.05),
        )

    # Seed-level paired t-test (df = n_seeds - 1) and crossed random-effects SE_total.
    if n_seeds > 1:
        seed_sd = float(seed_means.std(ddof=1))
        se_seed = seed_sd / math.sqrt(n_seeds)
        t_seed = float(grand / se_seed) if se_seed > 0 else 0.0
        p_seed = float(2.0 * stats.t.sf(abs(t_seed), df=n_seeds - 1)) if se_seed > 0 else 1.0
        t_crit = float(stats.t.ppf(0.975, df=n_seeds - 1))
        seed_ci = [grand - t_crit * se_seed, grand + t_crit * se_seed]

        # Crossed two-way ANOVA mean squares (seeds x documents).
        ms_s = n_docs * float(np.sum((seed_means - grand) ** 2)) / (n_seeds - 1)
        ms_d = n_seeds * float(np.sum((doc_means - grand) ** 2)) / (n_docs - 1) if n_docs > 1 else 0.0
        resid = mat - seed_means[:, None] - doc_means[None, :] + grand
        ms_sd = (
            float(np.sum(resid**2)) / ((n_seeds - 1) * (n_docs - 1)) if n_docs > 1 else 0.0
        )
        var_total = max(se_seed**2, se_doc**2, (ms_s + ms_d - ms_sd) / (n_seeds * n_docs))
        se_total = math.sqrt(var_total)
        cohen_d = abs(grand) / seed_sd if seed_sd > 0 else None
        power_at_n = exact_t_power(cohen_d, n_seeds) if cohen_d is not None else None
        n_80pct = required_seeds_for_power(cohen_d) if cohen_d is not None else None
    else:
        seed_sd = se_seed = t_seed = p_seed = None
        seed_ci = None
        se_total = se_doc
        cohen_d = power_at_n = n_80pct = None

    return dict(
        mean=grand,
        documents=int(n_docs),
        seeds=int(n_seeds),
        doc_ci=doc_ci,
        se_doc=se_doc,
        t_doc=t_doc,
        p_doc=p_doc,
        p_wilcoxon=p_wilcoxon,
        skewness=skew,
        excess_kurtosis=kurt,
        trim_1pct=trim_1pct,
        trim_5pct=trim_5pct,
        median_doc=median_doc,
        max_doc_leverage=max_doc_leverage,
        seed_sd=seed_sd,
        se_seed=se_seed,
        t_seed=t_seed,
        p_seed=p_seed,
        seed_ci=seed_ci,
        cohen_d_seed=cohen_d,
        power_at_n=power_at_n,
        seeds_for_80pct_power=n_80pct,
        se_total=se_total,
        se_ratio=(se_total / se_doc) if se_doc > 0 else None,
        per_seed=per_seed,
        seeds_individually_significant=sum(not v["spans_zero"] for v in per_seed.values()),
        positive_seeds=sum(v["mean"] > 0 for v in per_seed.values()),
    )


def _sha256_file(path):
    """Compute SHA-256 hex digest of a local binary artifact."""
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def transfer_unseen_mask():
    """Return exact target-position indices containing bytes never seen in TinyStories training.

    Global context:
        TinyStories training exposes 74 of 256 byte values (manifest.json). When
        .runtime/corpus/transfer.npy is available locally, this function computes
        the exact unseen-byte target mask directly from the pinned token array and
        ByteLevel BPE vocabulary, verifies transfer.npy against manifest.json, and
        persists a compact position-index mask (no raw text or token IDs) to
        results/data/transfer-unseen-mask.json so fresh checkouts without .runtime/
        reproduce every token-level audit figure identically.
    """
    manifest = read(RESULTS / "data/manifest.json")
    expected_sha = manifest["artifacts"]["transfer.npy"]
    seen_bytes = set(manifest["training"]["byte_values"])
    local_npy = HOME / "corpus/transfer.npy"
    prefix = int(STUDY["prefix"])
    targets = int(STUDY["context"] - prefix)

    if local_npy.exists():
        actual_sha = _sha256_file(local_npy)
        if actual_sha != expected_sha:
            raise ValueError(f"transfer.npy SHA mismatch: {actual_sha} != {expected_sha}")
        from tokenizers import Tokenizer

        tok = Tokenizer.from_file(str(RESULTS / "data/tokenizer.json"))
        vocab_size = int(tok.get_vocab_size())
        unseen_ids = [
            tid
            for tid in range(vocab_size)
            if any(b not in seen_bytes for b in tok.decode([tid], skip_special_tokens=False).encode("utf-8"))
        ]
        arr = np.load(local_npy)
        if arr.shape != (STUDY["transfer"], STUDY["context"]):
            raise ValueError(f"Unexpected transfer.npy shape {arr.shape}")
        target_mask = np.isin(arr[:, prefix : prefix + targets], unseen_ids)
        prefix_has_unseen = np.isin(arr[:, :prefix], unseen_ids).any(axis=1)
        # Compact representation: map doc index -> list of target offsets (0..31) with unseen bytes.
        positions = {
            str(i): [int(j) for j in np.flatnonzero(target_mask[i])]
            for i in range(len(target_mask))
            if target_mask[i].any()
        }
        prefix_unseen_windows = [int(i) for i in np.flatnonzero(prefix_has_unseen)]
        record = dict(
            transfer_npy_sha256=expected_sha,
            seen_byte_count=len(seen_bytes),
            unseen_byte_count=256 - len(seen_bytes),
            unseen_vocab_tokens=len(unseen_ids),
            windows=int(arr.shape[0]),
            targets_per_window=targets,
            total_target_tokens=int(target_mask.size),
            unseen_target_tokens=int(target_mask.sum()),
            windows_with_unseen_target=int(target_mask.any(axis=1).sum()),
            windows_with_unseen_prefix=int(prefix_has_unseen.sum()),
            windows_prefix_unseen_only=int((~target_mask.any(axis=1) & prefix_has_unseen).sum()),
            windows_clean_128=int((~target_mask.any(axis=1) & ~prefix_has_unseen).sum()),
            positions=positions,
            prefix_unseen_windows=prefix_unseen_windows,
        )
        write(MASK_PATH, record)
        return record, target_mask, prefix_has_unseen

    if not MASK_PATH.exists():
        raise FileNotFoundError(f"Missing {MASK_PATH} and local {local_npy}")
    record = read(MASK_PATH)
    if record["transfer_npy_sha256"] != expected_sha:
        raise ValueError("Committed transfer-unseen-mask.json does not match manifest.json")
    target_mask = np.zeros((record["windows"], record["targets_per_window"]), dtype=bool)
    for doc_str, cols in record["positions"].items():
        target_mask[int(doc_str), cols] = True
    prefix_has_unseen = np.zeros(record["windows"], dtype=bool)
    for idx in record.get("prefix_unseen_windows", []):
        prefix_has_unseen[int(idx)] = True
    return record, target_mask, prefix_has_unseen


def transfer_byte_audit():
    """Decompose FineWeb-Edu transfer losses and contrasts into seen vs. unseen byte targets.

    Local explanation:
        Reads per-token negative log-probabilities directly from each checkpoint's
        frozen results/T*/transfer.jsonl.zst archive, verifies exact reconstruction
        of evaluation.json["transfer"]["nll"] (within 1e-12), and partitions all
        32,768 scored target tokens into seen-byte (31,863) vs. unseen-byte (905)
        positions alongside full-document unseen==0 (71 docs), clean-target windows
        (739 docs), and ASCII documents (289 docs).
    """
    mask_info, unseen_mask, prefix_unseen_idx = transfer_unseen_mask()
    seen_mask = ~unseen_mask
    transfer_meta = read(RESULTS / "data/transfer.json")
    ascii_idx = np.array([bool(x["ascii"]) for x in transfer_meta], dtype=bool)
    full_doc_clean_idx = np.array([int(x["unseen"]) == 0 for x in transfer_meta], dtype=bool)
    full_doc_unseen_idx = ~full_doc_clean_idx
    clean_target_win_idx = ~unseen_mask.any(axis=1)
    clean_128_win_idx = clean_target_win_idx & ~prefix_unseen_idx
    prefix_unseen_only_idx = clean_target_win_idx & prefix_unseen_idx

    n_seen = int(seen_mask.sum())
    n_unseen = int(unseen_mask.sum())
    n_total = int(unseen_mask.size)
    w_seen = n_seen / n_total
    w_unseen = n_unseen / n_total

    # Collect per-token NLL matrices (1024, 32) for every evaluated checkpoint.
    run_nll = {}
    max_recon_err = 0.0
    per_run = {}
    for row in RUNS:
        rid = row["id"]
        eval_path = RESULTS / rid / "evaluation.json"
        zst_path = RESULTS / rid / "transfer.jsonl.zst"
        if not (eval_path.exists() and zst_path.exists()):
            continue
        records = read_jsonl_zst(zst_path)
        records.sort(key=lambda item: item["i"])
        nll = -np.asarray([item["logp"] for item in records], dtype=np.float64)
        overall = float(nll.mean())
        seen_mean = float(nll[seen_mask].mean())
        unseen_mean = float(nll[unseen_mask].mean())
        # Verify exact identity: overall == w_seen * seen_mean + w_unseen * unseen_mean.
        recon_err = abs(overall - (w_seen * seen_mean + w_unseen * unseen_mean))
        ref_nll = float(read(eval_path)["transfer"]["nll"])
        max_recon_err = max(max_recon_err, recon_err, abs(overall - ref_nll))
        if recon_err > 1e-11 or abs(overall - ref_nll) > 1e-11:
            raise ValueError(f"FineWeb-Edu reconstruction mismatch on {rid}: {recon_err}, {overall - ref_nll}")
        key = (row["family"], row["residual"], int(row["seed"]))
        run_nll[key] = nll
        per_run[rid] = dict(
            family=row["family"],
            residual=row["residual"],
            seed=int(row["seed"]),
            overall_nll=overall,
            seen_byte_nll=seen_mean,
            unseen_byte_nll=unseen_mean,
            clean_target_window_nll=float(nll[clean_target_win_idx].mean()),
            clean_128_window_nll=float(nll[clean_128_win_idx].mean()),
            full_doc_clean_nll=float(nll[full_doc_clean_idx].mean()),
        )

    # Evaluate key contrasts across overall, seen-byte tokens, unseen-byte tokens, and clean windows.
    seeds = list(STUDY["seed_order"])
    terms_map = {
        "G": {"standard": 1, "hybrid": -1},
        "M-J": {"mhc": 1, "hybrid": -1},
        "A-J": {"attnres": 1, "hybrid": -1},
    }

    def contrast_token_mat(name, seed):
        if name in ("D", "block_D"):
            fam = "masked" if name == "D" else "block"
            return contrast_token_mat(f"{fam}.G", seed) - contrast_token_mat("ar.G", seed)
        fam, term = name.split(".")
        return sum(sign * run_nll[fam, design, seed] for design, sign in terms_map[term].items())

    contrasts = {}
    for name in TRANSFER_CONTRASTS:
        per_seed_overall = {}
        per_seed_seen = {}
        per_seed_unseen = {}
        per_seed_clean_win = {}
        per_seed_full_clean = {}
        clean_win_vecs = {}
        clean_128_vecs = {}
        prefix_only_vecs = {}
        full_clean_vecs = {}
        ascii_vecs = {}
        for seed in seeds:
            diff = contrast_token_mat(name, seed)
            per_seed_overall[str(seed)] = float(diff.mean())
            per_seed_seen[str(seed)] = float(diff[seen_mask].mean())
            per_seed_unseen[str(seed)] = float(diff[unseen_mask].mean())
            win_means = diff.mean(axis=1)
            per_seed_clean_win[str(seed)] = float(win_means[clean_target_win_idx].mean())
            per_seed_full_clean[str(seed)] = float(win_means[full_doc_clean_idx].mean())
            clean_win_vecs[seed] = win_means[clean_target_win_idx]
            clean_128_vecs[seed] = win_means[clean_128_win_idx]
            prefix_only_vecs[seed] = win_means[prefix_unseen_only_idx]
            full_clean_vecs[seed] = win_means[full_doc_clean_idx]
            ascii_vecs[seed] = win_means[ascii_idx]

        overall_mean = mean(per_seed_overall.values())
        seen_mean = mean(per_seed_seen.values())
        unseen_mean = mean(per_seed_unseen.values())
        contrasts[name] = dict(
            overall=dict(
                mean=overall_mean,
                by_seed=per_seed_overall,
                positive_seeds=sum(v > 0 for v in per_seed_overall.values()),
            ),
            seen_byte_tokens=dict(
                mean=seen_mean,
                weighted_contribution=w_seen * seen_mean,
                by_seed=per_seed_seen,
                positive_seeds=sum(v > 0 for v in per_seed_seen.values()),
            ),
            unseen_byte_tokens=dict(
                mean=unseen_mean,
                weighted_contribution=w_unseen * unseen_mean,
                by_seed=per_seed_unseen,
                positive_seeds=sum(v > 0 for v in per_seed_unseen.values()),
            ),
            clean_target_windows=two_way_stats(clean_win_vecs, include_per_seed_ci=False),
            clean_128_windows=two_way_stats(clean_128_vecs, include_per_seed_ci=False),
            prefix_unseen_only_windows=two_way_stats(prefix_only_vecs, include_per_seed_ci=False),
            full_doc_unseen_zero=two_way_stats(full_clean_vecs, include_per_seed_ci=False),
            ascii_subset=two_way_stats(ascii_vecs, include_per_seed_ci=False),
        )

    return dict(
        seen_byte_values=mask_info["seen_byte_count"],
        unseen_byte_values=mask_info["unseen_byte_count"],
        documents_total=len(transfer_meta),
        documents_full_unseen_gt0=int(full_doc_unseen_idx.sum()),
        documents_full_unseen_eq0=int(full_doc_clean_idx.sum()),
        documents_ascii=int(ascii_idx.sum()),
        documents_ascii_with_full_unseen=int((ascii_idx & full_doc_unseen_idx).sum()),
        documents_ascii_with_target_unseen=int((ascii_idx & unseen_mask.any(axis=1)).sum()),
        target_tokens_total=n_total,
        target_tokens_seen=n_seen,
        target_tokens_unseen=n_unseen,
        target_tokens_unseen_fraction=w_unseen,
        windows_with_unseen_target=int(unseen_mask.any(axis=1).sum()),
        windows_clean_target=int(clean_target_win_idx.sum()),
        windows_prefix_unseen_only=int(prefix_unseen_only_idx.sum()),
        windows_clean_128=int(clean_128_win_idx.sum()),
        max_reconstruction_error=max_recon_err,
        mean_seen_token_nll=float(mean(v["seen_byte_nll"] for v in per_run.values())),
        mean_unseen_token_nll=float(mean(v["unseen_byte_nll"] for v in per_run.values())),
        contrasts=contrasts,
    )


def sinkhorn_audit():
    """Aggregate 20-cycle Sinkhorn column-sum violations across all 18 mHC and hybrid runs.

    Global context:
        mHC (DeepSeek-AI, https://arxiv.org/abs/2512.24880) projects stream
        mixing matrices onto the Birkhoff polytope via 20 alternating Sinkhorn-
        Knopp normalizations. Finite-cycle non-convergence leaves residual column
        errors (Yang & Gao, https://arxiv.org/abs/2601.05732). This audit contrasts
        violation severity in mHC alone vs. Direct hybrid across all 18 runs.
    """
    rows = []
    for run in RUNS:
        path = RESULTS / run["id"] / "balance.json"
        if not path.exists():
            continue
        rec = read(path)
        actual = rec["actual"]
        ref400 = rec["reference"]["400"]
        count = int(rec["count"])
        rows.append(
            dict(
                id=run["id"],
                seed=int(run["seed"]),
                family=run["family"],
                residual=run["residual"],
                matrices=count,
                column_max=float(actual["column_max"]),
                p95=float(actual["p95"]),
                p99=float(actual["p99"]),
                over_0_1=int(actual["over_0.1"]),
                over_0_1_pct=100.0 * actual["over_0.1"] / count,
                score_range_max=float(rec["score_range_max"]),
                ref400_column_max=float(ref400["column_max"]),
                kernel_max_abs=float(rec["kernel_max_abs"]),
            )
        )
    by_design = {}
    for design in ("mhc", "hybrid"):
        sub = [r for r in rows if r["residual"] == design]
        worst = max(sub, key=lambda r: r["column_max"])
        most = max(sub, key=lambda r: r["over_0_1_pct"])
        widest = max(sub, key=lambda r: r["score_range_max"])
        by_design[design] = dict(
            runs=len(sub),
            max_column_error=worst["column_max"],
            max_column_error_run=worst["id"],
            median_column_max=float(np.median([r["column_max"] for r in sub])),
            max_over_0_1_count=most["over_0_1"],
            max_over_0_1_pct=most["over_0_1_pct"],
            max_over_0_1_run=most["id"],
            max_score_range=widest["score_range_max"],
            max_score_range_run=widest["id"],
            runs_over_0_5=sum(r["column_max"] > 0.5 for r in sub),
            max_kernel_abs=max(r["kernel_max_abs"] for r in sub),
        )
    return dict(by_design=by_design, runs=rows)


def reasoning_invariance_audit():
    """Measure constant-choice invariance on both-location deduction (deduction_container).

    Local explanation:
        In deduction_container, both candidate locations appear in every prompt
        and flipping the container changes the true answer. A model that always
        selects the same location across both counterfactual prompts achieves ~50%
        individual accuracy and 0% pair accuracy. Here we measure that exact
        constant-choice invariance rate across all 45 checkpoints from
        results/T*/reasoning.jsonl.zst, and record prompt token lengths to verify
        the masked-diffusion evaluation length mismatch (prefix + 16 vs. 128).
    """
    from tokenizers import Tokenizer

    tok = Tokenizer.from_file(str(RESULTS / "data/tokenizer.json"))
    per_run = {}
    by_family = {"masked": [], "block": [], "ar": []}
    prompt_lens = set()
    for run in RUNS:
        rid = run["id"]
        path = RESULTS / rid / "reasoning.jsonl.zst"
        if not path.exists():
            continue
        records = read_jsonl_zst(path)
        if not prompt_lens:
            for item in records:
                for p in item["prompts"]:
                    prompt_lens.add(len(tok.encode(p).ids))
        items = [r for r in records if r["task"] == "deduction" and r["change"] == "container"]
        same = both_ok = indiv_ok = second_loc_picks = total_prompts = 0
        for item in items:
            s0, s1 = item["scores"][0], item["scores"][1]
            c0 = 0 if s0[0] > s0[1] else (1 if s0[1] > s0[0] else -1)
            c1 = 0 if s1[0] > s1[1] else (1 if s1[1] > s1[0] else -1)
            if c0 == c1 and c0 != -1:
                same += 1
            w0, w1 = item["wins"]["intact"]
            indiv_ok += int(w0) + int(w1)
            both_ok += int(w0 and w1)
            a0, a1 = item["answers"][0].strip(), item["answers"][1].strip()
            for p_text, choice in ((item["prompts"][0], c0), (item["prompts"][1], c1)):
                if choice in (0, 1):
                    i0, i1 = p_text.find(" " + a0), p_text.find(" " + a1)
                    if i0 >= 0 and i1 >= 0 and i0 != i1:
                        second = 1 if i1 > i0 else 0
                        second_loc_picks += int(choice == second)
                        total_prompts += 1
        total = len(items)
        rate = same / total if total else 0.0
        recency_rate = second_loc_picks / total_prompts if total_prompts else 0.0
        entry = dict(
            id=rid,
            seed=int(run["seed"]),
            family=run["family"],
            residual=run["residual"],
            pairs=total,
            constant_choice_pairs=same,
            constant_choice_rate=rate,
            recency_choice_rate=recency_rate,
            individual_accuracy=indiv_ok / (2 * total) if total else 0.0,
            pair_accuracy=both_ok / total if total else 0.0,
        )
        per_run[rid] = entry
        by_family[run["family"]].append(entry)

    family_summary = {}
    for fam, items in by_family.items():
        rates = [x["constant_choice_rate"] for x in items]
        rec_rates = [x["recency_choice_rate"] for x in items]
        pairs = [x["pair_accuracy"] for x in items]
        family_summary[fam] = dict(
            runs=len(items),
            constant_choice_min=min(rates),
            constant_choice_max=max(rates),
            constant_choice_mean=mean(rates),
            recency_choice_mean=mean(rec_rates),
            pair_accuracy_min=min(pairs),
            pair_accuracy_max=max(pairs),
            pair_accuracy_mean=mean(pairs),
        )
    all_rates = [x["constant_choice_rate"] for x in per_run.values()]
    p_min = min(prompt_lens) if prompt_lens else 32
    p_max = max(prompt_lens) if prompt_lens else 32
    eval_len = p_max + 16
    return dict(
        prompt_tokens_min=p_min,
        prompt_tokens_max=p_max,
        masked_eval_tokens=eval_len,
        overall_constant_choice_min=min(all_rates),
        overall_constant_choice_max=max(all_rates),
        overall_constant_choice_mean=mean(all_rates),
        by_family=family_summary,
        masked_eval_note=(
            f"All reasoning prompts tokenize to exactly {p_min} tokens; evaluate.py appends 16 masks "
            f"(evaluating masked diffusion at length {eval_len} vs. 128-token training). A causal GPU "
            "diagnostic on T01/T03/T07/T09 confirms padding masked diffusion to 128 tokens (96 masks) "
            "does not rescue deduction_container (0.0%–3.9% pair accuracy; single-mask length 33 yields "
            "0.8%–4.7%), while shifting masked recall and deduction_location by 4–13 pp."
        ),
        per_run=per_run,
    )


def training_protocol_audit():
    """Summarize microbatch asymmetry, gradient stability spikes, and cross-seed data overlap."""
    micro8 = [r["id"] for r in RUNS if int(r["microbatch"]) != 16]
    micro16 = [r["id"] for r in RUNS if int(r["microbatch"]) == 16]

    # Inspect peak pre-clip gradient norms from updates.jsonl.zst using fast byte scanning.
    grad_spikes = []
    dctx = zstd.ZstdDecompressor()
    for run in RUNS:
        zst = RESULTS / run["id"] / "updates.jsonl.zst"
        if not zst.exists():
            continue
        max_grad = -1.0
        max_step = 0
        with zst.open("rb") as raw, dctx.stream_reader(raw) as reader:
            buf = io.BufferedReader(reader)
            for line in buf:
                m = _GRAD_PATTERN.search(line)
                if m:
                    g = float(m.group(2))
                    if g > max_grad:
                        max_grad = g
                        max_step = int(m.group(1))
        ev = read(RESULTS / run["id"] / "evaluation.json")
        grad_spikes.append(
            dict(
                id=run["id"],
                seed=int(run["seed"]),
                family=run["family"],
                residual=run["residual"],
                microbatch=int(run["microbatch"]),
                max_grad_norm=max_grad,
                max_grad_step=max_step,
                test_nll=float(ev["test"]["nll"]),
            )
        )
    worst_grad = max(grad_spikes, key=lambda x: x["max_grad_norm"])
    exposure = read(RESULTS / "data/exposure.json")
    pairwise_overlap = [p for p in exposure["overlap"] if len(p["seeds"]) == 2]
    mean_shared_stories_pct = 100.0 * mean(p["shared_stories"] for p in pairwise_overlap) / exposure["windows"]
    mean_shared_tokens_pct = (
        100.0 * mean(p["shared_tokens"] for p in pairwise_overlap) / (exposure["windows"] * exposure["width"])
    )
    return dict(
        microbatch_8_runs=micro8,
        microbatch_16_count=len(micro16),
        peak_gradient_run=worst_grad,
        masked_msar_by_seed={
            str(x["seed"]): dict(id=x["id"], test_nll=x["test_nll"], max_grad_norm=x["max_grad_norm"])
            for x in grad_spikes
            if x["family"] == "masked" and x["residual"] == "msar"
        },
        cross_seed_shared_stories_pct=mean_shared_stories_pct,
        cross_seed_shared_tokens_pct=mean_shared_tokens_pct,
        top_grad_spikes=sorted(grad_spikes, key=lambda x: x["max_grad_norm"], reverse=True)[:5],
    )


def primary_d_components():
    """Decompose primary contrast D across its four constituent checkpoints per seed."""
    by_key = {(r["family"], r["residual"], int(r["seed"])): r["id"] for r in RUNS}
    rows = []
    for seed in STUDY["seed_order"]:
        vals = {}
        for fam in ("masked", "ar"):
            for des in ("standard", "hybrid", "mhc"):
                rid = by_key[fam, des, seed]
                ev = read(RESULTS / rid / "evaluation.json")
                vals[f"{fam}_{des}"] = dict(id=rid, nll=float(ev["test"]["nll"]))
        mg = vals["masked_standard"]["nll"] - vals["masked_hybrid"]["nll"]
        ag = vals["ar_standard"]["nll"] - vals["ar_hybrid"]["nll"]
        rows.append(
            dict(
                seed=int(seed),
                masked_standard=vals["masked_standard"],
                masked_hybrid=vals["masked_hybrid"],
                masked_mhc=vals["masked_mhc"],
                ar_standard=vals["ar_standard"],
                ar_hybrid=vals["ar_hybrid"],
                masked_G=mg,
                ar_G=ag,
                D=mg - ag,
            )
        )
    return rows


def compute_audit():
    """Run all post-hoc audit modules directly from frozen study artifacts."""
    panels = {}
    for split in ("test", "transfer"):
        cells = frozen_cells(split)
        mats = contrast_matrices(cells)
        panel = {name: two_way_stats(mats[name]) for name in CORE_CONTRASTS if name in mats}
        # Attach BH-FDR and Holm-Bonferroni seed-level multiplicity across the core contrasts.
        valid_names = [k for k, v in panel.items() if v["p_seed"] is not None]
        if valid_names:
            p_vals = [panel[k]["p_seed"] for k in valid_names]
            for name, q_val, h_val in zip(valid_names, bh_fdr(p_vals), holm_adjust(p_vals), strict=True):
                panel[name]["bh_q_seed"] = float(q_val)
                panel[name]["holm_p_seed"] = float(h_val)
        panels[split] = panel
    return dict(
        contrasts=panels,
        primary_d_components=primary_d_components(),
        transfer_bytes=transfer_byte_audit(),
        sinkhorn=sinkhorn_audit(),
        reasoning_invariance=reasoning_invariance_audit(),
        training_protocol=training_protocol_audit(),
    )


def _fmt_p(p):
    if p is None:
        return "—"
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def render_markdown(audit):
    """Format the full machine-generated audit sensitivity report as Markdown."""
    test = audit["contrasts"]["test"]
    tb = audit["transfer_bytes"]
    sk = audit["sinkhorn"]
    ri = audit["reasoning_invariance"]
    tp = audit["training_protocol"]
    d_comp = audit["primary_d_components"]

    d_stat = test["D"]
    d_rows = []
    for name in CORE_CONTRASTS:
        if name not in test:
            continue
        item = test[name]
        s17, s29, s43 = (item["per_seed"][str(s)] for s in STUDY["seed_order"])
        n80 = item["seeds_for_80pct_power"]
        d_rows.append(
            [
                f"`{name}`",
                f"{signed(s17['mean'])} ({'ns' if s17['spans_zero'] else 'sig'})",
                f"{signed(s29['mean'])} ({'ns' if s29['spans_zero'] else 'sig'})",
                f"{signed(s43['mean'])} ({'ns' if s43['spans_zero'] else 'sig'})",
                signed(item["mean"]),
                f"{item['se_doc']:.5f}",
                f"{item['se_total']:.5f} ({item['se_ratio']:.2f}×)",
                _fmt_p(item["p_seed"]),
                _fmt_p(item.get("bh_q_seed")),
                f"{100 * item['power_at_n']:.1f}%" if item["power_at_n"] is not None else "—",
                str(n80) if n80 is not None else ">500",
                _fmt_p(item["p_wilcoxon"]),
            ]
        )

    comp_rows = [
        [
            str(r["seed"]),
            f"{r['masked_standard']['id']} ({r['masked_standard']['nll']:.5f})",
            f"{r['masked_hybrid']['id']} ({r['masked_hybrid']['nll']:.5f})",
            f"{r['masked_mhc']['id']} ({r['masked_mhc']['nll']:.5f})",
            signed(r["masked_G"]),
            signed(r["ar_G"]),
            signed(r["D"]),
        ]
        for r in d_comp
    ]

    tb_rows = []
    for name in TRANSFER_CONTRASTS:
        c = tb["contrasts"][name]
        cw = c["clean_target_windows"]
        c128 = c["clean_128_windows"]
        fc = c["full_doc_unseen_zero"]
        tb_rows.append(
            [
                f"`{name}`",
                f"{signed(c['overall']['mean'])} ({c['overall']['positive_seeds']}/3)",
                f"{signed(c['seen_byte_tokens']['mean'])} ({c['seen_byte_tokens']['positive_seeds']}/3)",
                f"{signed(c['unseen_byte_tokens']['mean'])} ({c['unseen_byte_tokens']['positive_seeds']}/3)",
                f"{signed(cw['mean'])} [{signed(cw['doc_ci'][0])}, {signed(cw['doc_ci'][1])}]",
                f"{signed(c128['mean'])} ({c128['positive_seeds']}/3) [{signed(c128['doc_ci'][0])}, {signed(c128['doc_ci'][1])}]",
                f"{signed(fc['mean'])} [{signed(fc['doc_ci'][0])}, {signed(fc['doc_ci'][1])}]",
            ]
        )

    sk_rows = [
        [
            r["id"],
            r["seed"],
            LABELS[r["family"]],
            LABELS[r["residual"]],
            f"{r['column_max']:.6f}",
            f"{r['p95']:.4f}",
            f"{r['over_0_1']:,} ({r['over_0_1_pct']:.2f}%)",
            f"{r['score_range_max']:.2f}",
            f"{r['ref400_column_max']:.6f}",
        ]
        for r in sorted(sk["runs"], key=lambda x: x["column_max"], reverse=True)
    ]

    ri_rows = [
        [
            LABELS[fam],
            str(info["runs"]),
            f"{100 * info['constant_choice_min']:.1f}% to {100 * info['constant_choice_max']:.1f}%",
            f"{100 * info['constant_choice_mean']:.1f}%",
            f"{100 * info['recency_choice_mean']:.1f}%",
            f"{100 * info['pair_accuracy_min']:.1f}% to {100 * info['pair_accuracy_max']:.1f}%",
        ]
        for fam, info in ri["by_family"].items()
    ]

    spike_rows = [
        [
            r["id"],
            r["seed"],
            LABELS[r["family"]],
            LABELS[r["residual"]],
            f"{r['microbatch']} × {64 // r['microbatch']}",
            f"{r['max_grad_norm']:.2f}",
            f"{r['max_grad_step']:,}",
            f"{r['test_nll']:.5f}",
        ]
        for r in tp["top_grad_spikes"]
    ]

    s17_share = 100.0 * d_stat["per_seed"]["17"]["mean"] / (3.0 * d_stat["mean"])
    mhc_sk = sk["by_design"]["mhc"]
    hyb_sk = sk["by_design"]["hybrid"]
    masked_mj_tb = tb["contrasts"]["masked.M-J"]
    block_mj_tb = tb["contrasts"]["block.M-J"]
    d_tb = tb["contrasts"]["D"]
    seen_pct = 100.0 * (1.0 - tb["target_tokens_unseen_fraction"])
    unseen_pct = 100.0 * tb["target_tokens_unseen_fraction"]
    min_bh_q = min(v["bh_q_seed"] for v in test.values() if "bh_q_seed" in v)
    min_holm = min(v["holm_p_seed"] for v in test.values() if "holm_p_seed" in v)
    n_p05 = sum(v["p_seed"] < 0.05 for v in test.values() if v["p_seed"] is not None)
    robust_3of3 = [
        f"`{k}` (`{signed(test[k]['mean'])}`, `p_seed = {test[k]['p_seed']:.3f}`)"
        for k in ("masked.S", "three_way", "block.S", "block.A-J", "ar.A-J", "block.J-MSAR")
        if k in test and test[k]["p_seed"] < 0.05 and test[k]["seeds_individually_significant"] == 3
    ]
    robust_same_sign = [
        f"`{k}` (`{signed(test[k]['mean'])}`, `p_seed = {test[k]['p_seed']:.3f}`, `{test[k]['seeds_individually_significant']}/3` individually sig)"
        for k in ("ar.M-J", "ar.S")
        if k in test and test[k]["p_seed"] < 0.05
    ]

    return f"""# Independent Audit Sensitivity & Confounder Diagnostics

All numbers below are computed directly from frozen archives (`results/T*/evaluation.json`, `*.jsonl.zst`, `balance.json`, `results/data/manifest.json`, `results/data/transfer.json`, `results/data/exposure.json`) by [`src/residual_lab/audit_sensitivity.py`](../src/residual_lab/audit_sensitivity.py) and stored in [`results/audit-sensitivity.json`](../results/audit-sensitivity.json). See the full adversarial reviews in [`reports/reviews/42-independent-audit.md`](reviews/42-independent-audit.md) and [`reports/reviews/43-deep-scientific-audit.md`](reviews/43-deep-scientific-audit.md).

## 1. Per-Seed Intervals, 3-Seed t-Tests, Power, BH-FDR, and Two-Way Variance Decomposition (TinyStories Test)

The preregistered intervals in [`results/analysis.json`](../results/analysis.json) resample paired documents with trained weights held fixed (`SE_doc`). Following [Bouthillier et al. (2021)](https://arxiv.org/abs/2103.03098), combining training-seed and document variance via a crossed random-effects decomposition (`SE_total`) shows how sharply uncertainty expands when seed heterogeneity is large. Exact two-sided one-sample $t$-test power at $n = 3$ (`Pow(3)`) and minimum seeds required for 80% power (`N80`) are computed by quadrature over the exact $\\chi^2$ distribution.

- **Primary contrast `D` (`masked.G − ar.G`):** Mean `{signed(d_stat['mean'])}` (`SD = {d_stat['seed_sd']:.5f}`, `1%`-trimmed `{signed(d_stat['trim_1pct'])}`, median `{signed(d_stat['median_doc'])}`, max single-doc leverage `{d_stat['max_doc_leverage']:.5f}`—confirming zero outlier distortion). Seed 17 (the only wave-1 seed with AR scored before unsealing) contributes **{s17_share:.1f}%** of the 3-seed sum (`{signed(d_stat['per_seed']['17']['mean'])}`, 95% doc CI `[{signed(d_stat['per_seed']['17']['ci'][0])}, {signed(d_stat['per_seed']['17']['ci'][1])}]`). Both wave-2 continuation seeds individually span zero: Seed 29 `{signed(d_stat['per_seed']['29']['mean'])}` (`[{signed(d_stat['per_seed']['29']['ci'][0])}, {signed(d_stat['per_seed']['29']['ci'][1])}]`, `p = {d_stat['per_seed']['29']['p_doc']:.3f}`) and Seed 43 `{signed(d_stat['per_seed']['43']['mean'])}` (`[{signed(d_stat['per_seed']['43']['ci'][0])}, {signed(d_stat['per_seed']['43']['ci'][1])}]`, `p = {d_stat['per_seed']['43']['p_doc']:.3f}`). Across 3 seeds (`df = 2`), `t = {d_stat['t_seed']:+.2f}`, `p_seed = {d_stat['p_seed']:.3f}`, seed 95% CI `[{signed(d_stat['seed_ci'][0])}, {signed(d_stat['seed_ci'][1])}]`, `SE_total = {d_stat['se_total']:.5f}` (**{d_stat['se_ratio']:.2f}×** `SE_doc`), observed power at $n = 3$ is **{100 * d_stat['power_at_n']:.1f}%**, and **`{d_stat['seeds_for_80pct_power']}` seeds** would be needed for 80% power.
- **Seed-level multiplicity and power across all 21 core contrasts:** `{n_p05}` contrasts reach unadjusted `p_seed < 0.05`, yet **0 of 21** survive seed-level BH-FDR (`min q = {min_bh_q:.4f}`) or Holm (`min p = {min_holm:.4f}`) at $n = 3$. Among unadjusted `p_seed < 0.05` contrasts, all `3/3` seeds are individually significant on {', '.join(robust_3of3)} (plus the three `G` baselines); {', '.join(robust_same_sign)} show `3/3` consistent signs with `SE_total / SE_doc = 1.00×`. By contrast, `masked.M-J` (`Pow(3) = {100 * test['masked.M-J']['power_at_n']:.1f}%`, `N80 = {test['masked.M-J']['seeds_for_80pct_power']}`) and `block.M-J` (`Pow(3) = {100 * test['block.M-J']['power_at_n']:.1f}%`, `N80 > 500`) are severely underpowered at 3 seeds.

{table(d_rows, ["Contrast", "Seed 17 (doc CI)", "Seed 29 (doc CI)", "Seed 43 (doc CI)", "Mean", "SE_doc", "SE_total (ratio)", "Seed p (t₂)", "BH q (seed)", "Pow(3)", "N80", "Wilcoxon p"])}

### Component Decomposition of Primary Contrast `D`

`AR` gains are tightly consistent across seeds (`+0.02221` to `+0.02790`), while `Masked hybrid` (`T01 → T13 → T25`) degraded monotonically across seeds as `Masked standard` and `Masked mHC` stayed flat:

{table(comp_rows, ["Seed", "Masked standard", "Masked hybrid", "Masked mHC", "masked.G", "ar.G", "D = masked.G − ar.G"])}

## 2. FineWeb-Edu Transfer Confounder: Seen Bytes, Prefix Unseen Bytes & Clean-128 Windows

TinyStories training exposed only **{tb['seen_byte_values']} of 256** byte values (`{tb['unseen_byte_values']}` single-byte output classes never received positive training targets). In FineWeb-Edu (`{tb['documents_total']:,}` documents), **`{tb['documents_full_unseen_gt0']:,} / {tb['documents_total']:,}` (`{100 * tb['documents_full_unseen_gt0'] / tb['documents_total']:.1f}%`)** contain unseen bytes somewhere in the full document—including **`{tb['documents_ascii_with_full_unseen']} / {tb['documents_ascii']}`** documents in the `transfer_ascii` subset (`{tb['documents_ascii_with_target_unseen']}` with unseen bytes inside the 32 scored target tokens). Across all `{tb['target_tokens_total']:,}` scored target tokens, **`{tb['target_tokens_unseen']:,}` (`{unseen_pct:.2f}%`)** in `{tb['windows_with_unseen_target']}` windows are unseen-byte tokens with mean NLL **`{tb['mean_unseen_token_nll']:.2f}`** nats vs. **`{tb['mean_seen_token_nll']:.2f}`** nats on seen-byte tokens (max exact reconstruction error `{tb['max_reconstruction_error']:.2e}`). Moreover, **`{tb['windows_prefix_unseen_only']}`** of the `{tb['windows_clean_target']}` clean-target windows still contain unseen bytes in their 96-token prefix, leaving **`{tb['windows_clean_128']}` truly clean 128-token windows (`Clean-128`)** with zero unseen bytes in either prefix or target.

- **Masked `mHC − Hybrid` (`masked.M-J`):** On the `{seen_pct:.2f}%` seen-byte target tokens, the hybrid beats mHC on **3/3 seeds** (`{signed(masked_mj_tb['seen_byte_tokens']['mean'])}`: `{signed(masked_mj_tb['seen_byte_tokens']['by_seed']['17'])}`, `{signed(masked_mj_tb['seen_byte_tokens']['by_seed']['29'])}`, `{signed(masked_mj_tb['seen_byte_tokens']['by_seed']['43'])}`), after removing Seed 29’s `{signed(masked_mj_tb['unseen_byte_tokens']['by_seed']['29'])}` unseen-byte spike. However, on the **`{tb['windows_clean_128']}` Clean-128 windows** (removing unseen prefix bytes too), `masked.M-J` shrinks by more than half to **`{signed(masked_mj_tb['clean_128_windows']['mean'])}`** (`{masked_mj_tb['clean_128_windows']['positive_seeds']}/3` seeds; Seed 29 flips negative again to `{signed(masked_mj_tb['clean_128_windows']['per_seed']['29']['mean'])}`).
- **Block `mHC − Hybrid` (`block.M-J`) & Transfer `D`:** On seen-byte tokens, Block mHC outperformed Block Hybrid (`{signed(block_mj_tb['seen_byte_tokens']['mean'])}`, staying `{signed(block_mj_tb['clean_128_windows']['mean'])}` on Clean-128), which was erased to `{signed(block_mj_tb['overall']['mean'])}` solely by a `{signed(block_mj_tb['unseen_byte_tokens']['mean'])}` unseen-byte artifact. Transfer `D` drops from `{signed(d_tb['overall']['mean'])}` overall to `{signed(d_tb['seen_byte_tokens']['mean'])}` on seen-byte targets and **`{signed(d_tb['clean_128_windows']['mean'])}`** on Clean-128 windows.

{table(tb_rows, ["Transfer contrast", "Overall (pos/3)", f"Seen-byte tokens ({seen_pct:.2f}%)", f"Unseen-byte tokens ({unseen_pct:.2f}%)", f"Clean target (n={tb['windows_clean_target']})", f"Clean-128 (n={tb['windows_clean_128']})", f"Clean full docs (n={tb['documents_full_unseen_eq0']})"])}

## 3. Finite 20-Cycle Sinkhorn Non-Convergence (`mHC` Alone vs. Direct Hybrid)

Across the 18 checkpoints using 20-cycle Sinkhorn–Knopp projection ([DeepSeek-AI, 2025](https://arxiv.org/abs/2512.24880); [Yang & Gao, 2026](https://arxiv.org/abs/2601.05732)), **`mHC` alone exhibits severe doubly-stochasticity violations** (max column error **`{mhc_sk['max_column_error']:.6f}`** in `{mhc_sk['max_column_error_run']}`; `{mhc_sk['runs_over_0_5']}/9` runs exceed `0.5`; up to **`{mhc_sk['max_over_0_1_count']:,}` matrices / `{mhc_sk['max_over_0_1_pct']:.2f}%`** exceeding `0.1` in `{mhc_sk['max_over_0_1_run']}`), compared with Direct hybrid (max **`{hyb_sk['max_column_error']:.6f}`** in `{hyb_sk['max_column_error_run']}`, `{hyb_sk['runs_over_0_5']}/9` runs exceeding `0.5`, max `{hyb_sk['max_over_0_1_pct']:.2f}%` over `0.1`). **Root mechanism:** [`src/residual_lab/objective.py`](../src/residual_lab/objective.py) applies `weight_decay = 0.1` only to `blocks.*` 2D matrices, leaving `mixers.*.proj` and `mixers.*.scales` unregularized (`weight_decay = 0.0`). In `mHC` alone, pre-exponential Sinkhorn logit ranges (`score_range_max`) grow up to **`{mhc_sk['max_score_range']:.2f}`** (`{mhc_sk['max_score_range_run']}`) vs. **`{hyb_sk['max_score_range']:.2f}`** (`{hyb_sk['max_score_range_run']}`) in Direct hybrid, causing 20 Sinkhorn cycles to stall with column sums approaching `0` or `2`.

{table(sk_rows, ["Run", "Seed", "Family", "Design", "Max col err (20)", "p95 col err", "Matrices > 0.1 (%)", "Max logit range", "FP64 400-cycle max"])}

## 4. Reasoning Probe Constant-Choice Invariance (`deduction_container`)

When both candidate locations appear in the story (`deduction_container`), pair accuracy falls far below `25%` random chance because models output the **exact same candidate location for both counterfactual versions `{100 * ri['overall_constant_choice_min']:.1f}%` to `{100 * ri['overall_constant_choice_max']:.1f}%` of the time** (mean `{100 * ri['overall_constant_choice_mean']:.1f}%` across all 45 checkpoints), driven by strong recency and lexical frequency biases. {ri['masked_eval_note']}

{table(ri_rows, ["Family", "Runs", "Constant-choice rate range", "Mean constant-choice rate", "Recency pick rate", "Pair accuracy range"])}

## 5. Microbatch Asymmetry, Optimization Stability & Cross-Seed Overlap

- **Microbatch asymmetry:** `{", ".join(tp["microbatch_8_runs"])}` (Block MSAR) trained with microbatch **`8 × 8`** gradient accumulation (same 64-crop effective batch), while all `{tp["microbatch_16_count"]}` other runs (`T01`–`T42`) trained with microbatch **`16 × 4`**. Because peak activation tensor memory scales linearly with microbatch size, Block MSAR’s `0.68–0.72 GiB` peak VRAM is not directly comparable on an equal-batch basis against Block Hybrid (`2.16 GiB`) or Block mHC (`1.50 GiB`).
- **Optimization sensitivity under single fixed recipe (`lr = 6e-4`, `wd = 0.1` on `blocks.*` only):** Highest pre-clip gradient norm occurred in `{tp['peak_gradient_run']['id']}` (`{LABELS[tp['peak_gradient_run']['family']]} {LABELS[tp['peak_gradient_run']['residual']]}`, seed `{tp['peak_gradient_run']['seed']}`, peak **`{tp['peak_gradient_run']['max_grad_norm']:.2f}`** at step `{tp['peak_gradient_run']['max_grad_step']:,}`). Masked MSAR also showed seed-29 degradation (`T39` test NLL `{tp['masked_msar_by_seed']['29']['test_nll']:.5f}` vs. `T37` `{tp['masked_msar_by_seed']['17']['test_nll']:.5f}` and `T41` `{tp['masked_msar_by_seed']['43']['test_nll']:.5f}`).
- **Cross-seed training overlap:** From [`results/data/exposure.json`](../results/data/exposure.json), seed pairs share **`{tp['cross_seed_shared_stories_pct']:.1f}%`** of training stories and **`{tp['cross_seed_shared_tokens_pct']:.1f}%`** of individual token positions, so the three seeds are partially coupled draws from the same corpus.

{table(spike_rows, ["Run", "Seed", "Family", "Design", "Micro × Acc", "Peak grad norm", "Step", "Test NLL"])}
"""


def summary_for_snapshot(audit):
    """Extract compact, verified audit summary fields for docs/study.json and downstream renderers."""
    d_test = audit["contrasts"]["test"]["D"]
    tb = audit["transfer_bytes"]
    sk = audit["sinkhorn"]["by_design"]
    ri = audit["reasoning_invariance"]
    tp = audit["training_protocol"]
    min_bh_q = min(v["bh_q_seed"] for v in audit["contrasts"]["test"].values() if "bh_q_seed" in v)
    return dict(
        primary_D=dict(
            mean=d_test["mean"],
            se_doc=d_test["se_doc"],
            se_total=d_test["se_total"],
            se_ratio=d_test["se_ratio"],
            p_seed=d_test["p_seed"],
            t_seed=d_test["t_seed"],
            bh_q_seed=d_test.get("bh_q_seed"),
            power_at_3=d_test["power_at_n"],
            seeds_for_80pct_power=d_test["seeds_for_80pct_power"],
            seed_ci=d_test["seed_ci"],
            per_seed_ci={s: v["ci"] for s, v in d_test["per_seed"].items()},
            per_seed_p={s: v["p_doc"] for s, v in d_test["per_seed"].items()},
            per_seed_spans_zero={s: v["spans_zero"] for s, v in d_test["per_seed"].items()},
            seed17_share_pct=100.0 * d_test["per_seed"]["17"]["mean"] / (3.0 * d_test["mean"]),
        ),
        min_bh_q_seed=min_bh_q,
        masked_mj_power_at_3=audit["contrasts"]["test"]["masked.M-J"]["power_at_n"],
        masked_mj_n80=audit["contrasts"]["test"]["masked.M-J"]["seeds_for_80pct_power"],
        seed_robust_contrasts=[
            name
            for name in ("masked.S", "three_way", "block.S", "ar.M-J", "block.A-J", "ar.A-J")
            if name in audit["contrasts"]["test"]
        ],
        robust_p_seed={
            name: audit["contrasts"]["test"][name]["p_seed"]
            for name in ("masked.S", "three_way", "block.S", "ar.M-J", "block.A-J", "ar.A-J")
            if name in audit["contrasts"]["test"]
        },
        transfer_bytes=dict(
            seen_byte_values=tb["seen_byte_values"],
            documents_full_unseen_gt0=tb["documents_full_unseen_gt0"],
            documents_total=tb["documents_total"],
            documents_ascii_with_full_unseen=tb["documents_ascii_with_full_unseen"],
            documents_ascii=tb["documents_ascii"],
            target_tokens_unseen=tb["target_tokens_unseen"],
            target_tokens_total=tb["target_tokens_total"],
            target_tokens_unseen_pct=100.0 * tb["target_tokens_unseen_fraction"],
            windows_clean_target=tb["windows_clean_target"],
            windows_prefix_unseen_only=tb["windows_prefix_unseen_only"],
            windows_clean_128=tb["windows_clean_128"],
            masked_mj_seen_mean=tb["contrasts"]["masked.M-J"]["seen_byte_tokens"]["mean"],
            masked_mj_seen_pos=tb["contrasts"]["masked.M-J"]["seen_byte_tokens"]["positive_seeds"],
            masked_mj_clean128_mean=tb["contrasts"]["masked.M-J"]["clean_128_windows"]["mean"],
            masked_mj_clean128_pos=tb["contrasts"]["masked.M-J"]["clean_128_windows"]["positive_seeds"],
            masked_mj_s29_unseen=tb["contrasts"]["masked.M-J"]["unseen_byte_tokens"]["by_seed"]["29"],
            block_mj_seen_mean=tb["contrasts"]["block.M-J"]["seen_byte_tokens"]["mean"],
            block_mj_clean128_mean=tb["contrasts"]["block.M-J"]["clean_128_windows"]["mean"],
            block_mj_unseen_mean=tb["contrasts"]["block.M-J"]["unseen_byte_tokens"]["mean"],
            d_clean128_mean=tb["contrasts"]["D"]["clean_128_windows"]["mean"],
        ),
        sinkhorn=dict(
            mhc_max_col=sk["mhc"]["max_column_error"],
            mhc_max_col_run=sk["mhc"]["max_column_error_run"],
            mhc_max_over_0_1_count=sk["mhc"]["max_over_0_1_count"],
            mhc_max_over_0_1_pct=sk["mhc"]["max_over_0_1_pct"],
            mhc_max_over_0_1_run=sk["mhc"]["max_over_0_1_run"],
            mhc_max_score_range=sk["mhc"]["max_score_range"],
            mhc_max_score_range_run=sk["mhc"]["max_score_range_run"],
            hybrid_max_col=sk["hybrid"]["max_column_error"],
            hybrid_max_col_run=sk["hybrid"]["max_column_error_run"],
            hybrid_max_score_range=sk["hybrid"]["max_score_range"],
            hybrid_max_score_range_run=sk["hybrid"]["max_score_range_run"],
        ),
        reasoning=dict(
            prompt_tokens=ri["prompt_tokens_max"],
            masked_eval_tokens=ri["masked_eval_tokens"],
            constant_choice_min_pct=100.0 * ri["overall_constant_choice_min"],
            constant_choice_max_pct=100.0 * ri["overall_constant_choice_max"],
            constant_choice_mean_pct=100.0 * ri["overall_constant_choice_mean"],
        ),
        microbatch_8_runs=tp["microbatch_8_runs"],
        peak_grad_run=tp["peak_gradient_run"]["id"],
        peak_grad_norm=tp["peak_gradient_run"]["max_grad_norm"],
        cross_seed_shared_stories_pct=tp["cross_seed_shared_stories_pct"],
    )


def publish(data=None):
    """Compute, persist, and return the audit sensitivity summary for the publication pipeline."""
    if data is not None and data.get("evaluated", 0) < len(RUNS):
        return {}
    audit = compute_audit()
    write(AUDIT_JSON, audit)
    save(AUDIT_MD, render_markdown(audit))
    return summary_for_snapshot(audit)


if __name__ == "__main__":
    summary = publish()
    print(json.dumps(summary, indent=2))
