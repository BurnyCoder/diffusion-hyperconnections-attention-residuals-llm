"""Rebuild the README from the same frozen results used in the paper and explorer."""

import re

from .brief import brief
from .comparison_views import HEADLINE, intervention_table, overview_table, probe_table, story_table
from .comparisons import validation_table
from .completed_models import model_table
from .compute import hardware, pace
from .context import ROOT, STUDY, read
from .highlights import markdown_summary
from .interpretation import overview
from .numeric_checks import require
from .pair_report import summary_table
from .parameters import span, summary
from .readme_media import SEED, export
from .reports import HUB, PAGES, REPO, matrix, results_table, save, schedule_note
from .scope import included
from .seed_plot import seed_markdown


from .validation_effects import signed


def audit_summary_markdown(data, reports="reports/"):
    """Format key post-hoc independent audit diagnostics from study.json with zero hand-typed numbers."""
    audit = data.get("audit_sensitivity") or {}
    if not audit:
        return ""
    pd = audit["primary_D"]
    tb = audit["transfer_bytes"]
    sk = audit["sinkhorn"]
    ri = audit["reasoning"]
    rp = audit["robust_p_seed"]
    p_rep = max(rp["masked.S"], rp["three_way"], rp["block.S"], rp["ar.M-J"])
    return (
        f"- **Seed heterogeneity on primary contrast `D` (`masked.G − ar.G`):** Mean `{signed(pd['mean'])}` "
        f"is dominated by Wave-1 Seed 17 ({pd['seed17_share_pct']:.1f}% of the 3-seed sum), whereas Wave-2 "
        f"continuation Seeds 29 and 43 individually span zero (`p_doc = {pd['per_seed_p']['29']:.3f}` and "
        f"`{pd['per_seed_p']['43']:.3f}`). Across 3 seeds, paired `t₂ p = {pd['p_seed']:.3f}` (seed 95% CI "
        f"`{signed(pd['seed_ci'][0])}` to `{signed(pd['seed_ci'][1])}`) and crossed-effects "
        f"`SE_total = {pd['se_total']:.5f}` is **{pd['se_ratio']:.2f}×** larger than fixed-weights "
        f"`SE_doc = {pd['se_doc']:.5f}`. By contrast, diffusion sub-additivity (`masked.S`, `three_way`, "
        f"`block.S`) and AR `mHC − hybrid` replicate across all 3 seeds (`p_seed ≤ {p_rep:.3f}`).\n"
        f"- **FineWeb-Edu unseen-byte confounder:** TinyStories training exposed only **{tb['seen_byte_values']}/256** "
        f"byte values; `{tb['documents_full_unseen_gt0']}/{tb['documents_total']}` FineWeb-Edu docs "
        f"(`{tb['documents_ascii_with_full_unseen']}/{tb['documents_ascii']}` in ASCII) contain unseen bytes, "
        f"and `{tb['target_tokens_unseen']}/{tb['target_tokens_total']}` (`{tb['target_tokens_unseen_pct']:.2f}%`) "
        f"scored target tokens carry untrained output-logit drift. On seen-byte tokens (`{100 - tb['target_tokens_unseen_pct']:.2f}%`), "
        f"`masked.M-J` is positive on **{tb['masked_mj_seen_pos']}/3** seeds (`{signed(tb['masked_mj_seen_mean'])}`; "
        f"Seed 29 was flipped solely by `{signed(tb['masked_mj_s29_unseen'])}` on unseen bytes), while "
        f"`block.M-J` favors mHC (`{signed(tb['block_mj_seen_mean'])}`, masked by `{signed(tb['block_mj_unseen_mean'])}` on unseen bytes).\n"
        f"- **20-cycle Sinkhorn–Knopp breakdown in `mHC` alone:** Max column-sum error reaches "
        f"**`{sk['mhc_max_col']:.6f}`** (`{sk['mhc_max_col_run']}`; up to `{sk['mhc_max_over_0_1_count']:,}` matrices / "
        f"`{sk['mhc_max_over_0_1_pct']:.2f}%` `> 0.1` in `{sk['mhc_max_over_0_1_run']}`) vs. `{sk['hybrid_max_col']:.6f}` "
        f"in hybrids (`{sk['hybrid_max_col_run']}`), confounding the `mHC` vs. hybrid comparison.\n"
        f"- **Reasoning constant-choice invariance & length mismatch:** On both-location deduction "
        f"(`deduction_container`), models pick the identical location for both counterfactual flips "
        f"**`{ri['constant_choice_min_pct']:.1f}%`–`{ri['constant_choice_max_pct']:.1f}%`** of the time "
        f"(mean `{ri['constant_choice_mean_pct']:.1f}%`), and masked reasoning scores at length `prefix + 16` "
        f"(~48–64 tokens) vs. 128-token training.\n"
        f"- **Microbatch asymmetry, optimizer sensitivity & seed overlap:** Block MSAR (`{', '.join(audit['microbatch_8_runs'])}`) "
        f"used microbatch `8 × 8` vs. `16 × 4` for all other 42 runs (halving peak activation VRAM); under the single "
        f"fixed LR (`6e-4`), `{audit['peak_grad_run']}` peaked at gradient norm `{audit['peak_grad_norm']:.2f}` and "
        f"seed pairs share `{audit['cross_seed_shared_stories_pct']:.1f}%` of training stories. "
        f"[Independent audit]({reports}reviews/42-independent-audit.md) · "
        f"[Full sensitivity tables]({reports}audit-sensitivity.md)"
    )


def render_markdown(data):
    """Assemble visible examples, the full results tables and the original run order."""
    result = overview(data)
    status = brief(data)
    if result:
        status += (
            f"\n\n**[What we found](reports/endpoints.md#paired-effects)** · {result}" + seed_markdown(data)
        )
    details = [
        model_table(data),
        markdown_summary(data["highlights"], analysis=data["analysis"]),
        validation_table(data),
        pace(data),
        summary(data),
    ]
    complete = data.get("completed_models")
    audit = data.get("audit_sensitivity") or {}
    sk = audit.get("sinkhorn", {})
    ri = audit.get("reasoning", {})
    pd = audit.get("primary_D", {})
    tb = audit.get("transfer_bytes", {})
    rp = audit.get("robust_p_seed", {})
    mhc_col_note = (
        f"[20-cycle column errors reach {sk['mhc_max_col']:.4f}; up to {sk['mhc_max_over_0_1_pct']:.1f}% > 0.1]"
        "(reports/audit-sensitivity.md#3-finite-20-cycle-sinkhorn-non-convergence-mhc-alone-vs-direct-hybrid)."
        if sk
        else "[Some column errors remain](reports/interventions.md)."
    )
    reasoning_note = (
        f" Across all {len(data['runs'])} checkpoints, models chose the identical location on both counterfactual "
        f"prompts {ri['constant_choice_min_pct']:.1f}%–{ri['constant_choice_max_pct']:.1f}% of the time "
        f"(mean {ri['constant_choice_mean_pct']:.1f}%), driving pair accuracy near zero; masked reasoning also "
        "scores at length prefix + 16 (~48–64 tokens) vs. 128-token training."
        if ri
        else ""
    )
    runs_by_id = {r["id"]: r for r in data["runs"]}
    t43_vram = runs_by_id["T43"]["vram"]
    t09_vram = runs_by_id["T09"]["vram"]
    t37_vram = runs_by_id["T37"]["vram"]
    t01_vram = runs_by_id["T01"]["vram"]
    t08_vram = runs_by_id["T08"]["vram"]
    block_msar_vram_note = (
        f"reported lower peak tensor memory (`{t43_vram:.2f} GiB` vs. `{t09_vram:.2f} GiB`)—note, however, "
        f"that Block MSAR ({', '.join(audit.get('microbatch_8_runs', ['T43', 'T44', 'T45']))}) trained with "
        "microbatch `8 × 8` accumulation whereas all other 42 runs used `16 × 4`, so its halved peak tensor "
        f"allocation is not directly equal-batch comparable (on Masked and AR at equal microbatch `16`, MSAR "
        f"used `{t37_vram:.2f} GiB` vs. `{min(t01_vram, t08_vram):.2f}–{max(t01_vram, t08_vram):.2f} GiB` for the hybrid)"
        if all(v is not None for v in (t43_vram, t09_vram, t37_vram, t01_vram, t08_vram))
        else "used less GPU memory"
    )
    expert_audit_para = (
        f"Decomposing variance via crossed random effects (`SE_total` vs. fixed-weights `SE_doc`; "
        f"[Bouthillier et al., 2021](https://arxiv.org/abs/2103.03098)) separates seed-robust mechanisms from "
        f"seed-fragile contrasts: diffusion sub-additivity (`masked.S`, `three_way`, `block.S`), `block.A-J`, "
        f"`ar.A-J`, and `ar.M-J` all reach 3-seed $t_2$ $p \\le {max(rp.values()):.3f}$, whereas primary `D` "
        f"(`p_seed = {pd['p_seed']:.3f}`, `SE_total / SE_doc = {pd['se_ratio']:.2f}×`) is dominated by "
        f"between-seed variance. Three technical confounders further qualify interpretation: (1) 20-cycle "
        f"Sinkhorn–Knopp projection exhibits severe column-sum violations in `mHC` alone (up to "
        f"`{sk['mhc_max_col']:.6f}`, up to `{sk['mhc_max_over_0_1_pct']:.2f}%` of matrices `> 0.1` in "
        f"`{sk['mhc_max_over_0_1_run']}`; cf. [Yang & Gao, 2026](https://arxiv.org/abs/2601.05732)), "
        f"partially relaxing the Birkhoff manifold constraint relative to hybrids; (2) `{256 - tb['seen_byte_values']}/256` "
        f"byte classes receive zero positive targets on TinyStories, so `{tb['target_tokens_unseen_pct']:.2f}%` "
        f"unseen-byte FineWeb-Edu targets confound raw transfer averages and erase Block mHC’s seen-byte lead "
        f"(`{signed(tb['block_mj_seen_mean'])}`); and (3) Block MSAR (`{', '.join(audit['microbatch_8_runs'])}`) "
        f"ran with `8 × 8` microbatching rather than `16 × 4`, halving peak activation VRAM. Full forensic "
        "tables appear in [reports/audit-sensitivity.md](reports/audit-sensitivity.md) and "
        "[reports/reviews/42-independent-audit.md](reports/reviews/42-independent-audit.md)."
        if audit
        else ""
    )
    unseen_pct_str = f"{tb['target_tokens_unseen_pct']:.2f}%" if tb else "unseen-byte"
    unseen_classes_str = f"{256 - tb['seen_byte_values']}/256" if tb else "unseen"
    fields = {
        "HEADLINE": HEADLINE if complete else "",
        "PAGES": PAGES,
        "SIZES": span(data["sizes"]),
        "SEEDS": str(len(STUDY["seed_order"])),
        "SEED": str(SEED),
        "PREFIX": str(STUDY["prefix"]),
        "TARGETS": str(STUDY["context"] - STUDY["prefix"]),
        "TEST": f"{STUDY['test']:,}",
        "RUNS": str(len(data["runs"])),
        "SCORES": overview_table(data),
        "PAIRWISE": summary_table(data),
        "AUDIT_SUMMARY": audit_summary_markdown(data),
        "MHC_COL_NOTE": mhc_col_note,
        "REASONING_NOTE": reasoning_note,
        "BLOCK_MSAR_VRAM_NOTE": block_msar_vram_note,
        "EXPERT_AUDIT_PARA": expert_audit_para,
        "UNSEEN_PCT": unseen_pct_str,
        "UNSEEN_CLASSES": unseen_classes_str,
        "SAMPLES": story_table(data) if complete else "",
        "PROBES": probe_table() if complete else "",
        "INTERVENTIONS": intervention_table() if complete else "",
        "OVERVIEW": status,
        "LEAD": "\n\n".join(details),
        "HARDWARE": hardware(data),
        "SCHEDULE": schedule_note(data),
        "RESULTS_TABLE": results_table(data),
        "TRAINED": "x" if data["trained"] == len(included(data["runs"])) else " ",
        "EVALUATED": "x" if data["evaluated"] == len(included(data["runs"])) else " ",
        "MATRIX": matrix(data),
    }
    doc = (ROOT / "templates/overview.md").read_text(encoding="utf-8")
    for name, value in fields.items():
        doc = doc.replace("{{" + name + "}}", value)
    require("{{" not in doc, "Unresolved README template field")
    return doc.rstrip() + "\n"


def guide(data, sha=None):
    """Share the illustrated walkthrough, examples and controls without copying their prose.

    Relative image URLs let the Hub serve the media from the same model revision. Source
    and evidence links point at the matching Git revision. In the report use local files.
    """
    if not data.get("completed_models"):
        return ""
    doc = render_markdown(data)

    def excerpt(first, following):
        start = doc.index("\n" + first + "\n") + 1
        end = doc.index("\n" + following + "\n", start)
        return doc[start:end].rstrip()

    sections = [
        excerpt("## What did we measure?", "### What would count as evidence?"),
        excerpt("### First three-way checkpoint on validation", "### Can a better prediction save time?"),
        "### Validation gains at equal training exposure\n\n"
        "Each curve compares a design with the plain baseline at the same number of training "
        "tokens. Positive values indicate lower loss. [Training record](reports/trajectories.md)\n\n"
        "![Changes in validation loss relative to plain residuals](docs/figures/validation-gains.svg)",
        excerpt("### Learning curves and training cost", "## Time, hardware and energy"),
        "## Exploring the data\n\n"
        f"[Interactive results]({PAGES}#scores) · [Training monitor]({PAGES}#monitor) · "
        "[Installation, training and replay](docs/guide.md) · [Run order](reports/runs.md)\n\n"
        "![Study dashboard with the scores for all residual paths](docs/figures/dashboard.png)",
        excerpt("### Future work", "## Detailed results"),
    ]
    base = f"{REPO}/blob/{sha}/" if sha else "../"
    if sha:
        # Keep the fragment identifiers of the original Hub card for inbound replay links.
        for heading, original in (
            ("See the predictions one token at a time", "Predicting the original ending"),
            ("Watch the model fill the gaps", "Masked and block diffusion, one token per step"),
            ("What if the model fills four blanks at once?", "Four masked positions per round"),
        ):
            sections[0] = sections[0].replace("### " + heading + "\n", "### " + original + "\n")

    def resolve(match):
        target = match[1]
        if target.startswith("#"):
            target = "README.md" + target
        if sha and target.startswith("docs/figures/"):
            if target.endswith(".mp4"):
                return f"]({HUB}/resolve/main/{target}?download=true)"
            return match[0]
        return f"]({base}{target})"

    paths = r"\]\(((?:docs/|config/|reports/|results/|src/|tests/|#)[^)]+)\)"
    return re.sub(paths, resolve, "\n\n".join(sections))


def publish_readme(data):
    """Publish the same text used for the illustrated Hub and report sections."""
    save(ROOT / "README.md", render_markdown(data))


if __name__ == "__main__":
    snapshot = read(ROOT / "docs/study.json")
    if snapshot.get("completed_models"):
        export()
    publish_readme(snapshot)
