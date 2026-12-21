# Independent Adversarial Scientific Review (NeurIPS Standard)

- **Date:** 21 December 2026
- **Review ID:** `42-independent-audit`
- **Independence Protocol:** Conducted completely independently from raw code (`src/residual_lab/`), frozen evaluation archives (`results/T*/evaluation.json`, `*.jsonl.zst`, `balance.json`, `updates.jsonl.zst`), configuration & data manifests (`config/`, `results/data/`), primary external literature, manuscript (`reports/paper.html`, `reports/paper.pdf`), posters (`reports/poster.pdf`, `docs/figures/social.png`, `poster.png`, `conference.png`), figures (`docs/figures/*.svg`), dashboard/chat UI (`docs/index.html`, `docs/chat.html`), Hugging Face card (`src/residual_lab/publish.py`), and `README.md`. **No prior review files (`reports/reviews/01-*.md` through `41-*.md`) were read before or during this audit.**
- **Machine-Generated Verification Record:** Every new quantitative diagnostic cited below is computed directly from frozen archives by [`src/residual_lab/audit_sensitivity.py`](../../src/residual_lab/audit_sensitivity.py), stored in [`results/audit-sensitivity.json`](../../results/audit-sensitivity.json), and tabulated in [`reports/audit-sensitivity.md`](../audit-sensitivity.md).

---

## 1. Executive Summary & Overall Verdict

The study asks whether combining [manifold-constrained hyper-connections (mHC)](https://arxiv.org/abs/2512.24880) with [Block Attention Residuals (AttnRes)](https://arxiv.org/abs/2603.15031) lowers continuation negative log-likelihood more in discrete text diffusion ([MDLM](https://arxiv.org/abs/2406.07524) and [BD3-LMs block diffusion](https://arxiv.org/abs/2503.09573)) than in autoregressive language modeling (AR), and compares this direct hybrid against [Multi-Stream Attention Residuals (MSAR)](https://arxiv.org/abs/2610.13630), each single-path control, and plain residuals across a complete 3-objective × 5-design × 3-seed factorial matrix (45 models, 6.10M–6.55M parameters, TinyStories + FineWeb-Edu transfer + synthetic reasoning probes + timed generation).

**Forensic Integrity Verdict: Sound (No Reward Hacking, No Fabrication, No Target Leakage).**
Independent recomputation from compressed per-token log-probabilities (`test.jsonl.zst`, `transfer.jsonl.zst`) reproduces every scalar in `results/T*/evaluation.json` across all 45 runs to within `≤ 1e-12` (zero mismatches). All 45 Hugging Face Hub replay records (`hub-replay.json`) match exactly; `target-overlap.json` confirms `0` exact 32-token continuation suffix matches across `305M` training positions; the discrete ELBO weighting, staircase block-diffusion attention mask, block-aware causal convolutions, Triton 4×4 Sinkhorn adjoint backward pass, and DUEL left-to-right likelihood evaluation are mathematically faithful to the cited papers.

**Scientific Soundness Verdict: Borderline Accept / Major Revisions Required for Statistical Calibration, Confounder Disclosure, and Visual Precision.**
While no bug invalidates the raw measurements, **five substantive methodological, statistical, and presentation issues** significantly weaken or distort several headline interpretations in the pre-audit manuscript, posters, and `README.md`:

1. **Primary contrast `D` (`masked.G − ar.G`) exhibits severe seed heterogeneity masked by fixed-weights document intervals and an asymmetric framing relative to `masked.M-J`.**
2. **FineWeb-Edu transfer headlines are heavily confounded by untrained byte classes (`182 / 256` bytes never seen during TinyStories training; `953 / 1,024` docs affected), flipping seed-level signs and masking a genuine reversal in Block diffusion.**
3. **20-cycle Sinkhorn–Knopp normalization severely fails to maintain doubly-stochasticity in `mHC` alone (column-sum errors up to `0.999998`, affecting up to `12.90%` of evaluated matrices per model), partially reverting `mHC` alone toward unconstrained Hyper-Connections and confounding the `mHC` vs. `Hybrid` comparison.**
4. **Reasoning probe failure on both-location deduction (`deduction_container`) reflects `84.4%–97.7%` constant-choice invariance across counterfactual flips, compounded by a masked-diffusion prompt-length mismatch (`prefix + 16` vs. `128`-token training length).**
5. **Visual and reporting defects—including occluded `0–8.92` validation loss curves (`< 1 px` separation), an unannotated `micro = 8` vs. `micro = 16` VRAM comparison for Block MSAR (`T43`–`T45`), missing per-seed CIs on `seed-gains.svg`, a stale `"Latest validation · T30"` spotlight on final posters, and a protocol wording mismatch (`bottom-k` vs. exact prefix filtering)—require correction.**

---

## 2. Strengths

1. **Full Factorial Design with Complete Archival Provenance:** All 45 runs (`T01`–`T45`) are trained, frozen, evaluated, and backed by compressed per-token log-probabilities (`*.jsonl.zst`), weight SHA-256 hashes, Hub replay receipts (`hub-replay.json`), and `238` Python + `4` JS automated tests (all passing).
2. **Exact Mathematical & Kernel Fidelity to Primary Literature:**
   - Discrete positive-count masking ELBO weighting `(unit / 128) * selected / k` in [`src/residual_lab/objective.py`](../../src/residual_lab/objective.py) matches [Zheng et al. (2024, Prop. 3.1 / Eqs. 7 & 79)](https://arxiv.org/abs/2409.02908) exactly for both full masked (`unit = 128`) and block (`unit = 16`) denoising.
   - Left-to-right deterministic unmasking likelihood in [`src/residual_lab/score.py`](../../src/residual_lab/score.py) aligns with [DUEL (2026)](https://arxiv.org/abs/2603.01367), and categorical draws use double-precision Gumbel/CDF sampling as recommended by [Zheng et al. (2024)](https://arxiv.org/abs/2409.02908).
   - mHC pre/post gating (`sigmoid`, `2 * sigmoid`) and 20-cycle Sinkhorn-Knopp (`kernels.py`), Block AttnRes (`residuals.py`), and MSAR multi-view causal filters (`4, 8, 12` taps, `msar_gpu.py`) match [DeepSeek-AI (2025)](https://arxiv.org/abs/2512.24880), [Moonshot / Kimi (2026)](https://arxiv.org/abs/2603.15031), and [Qin et al. (2026)](https://arxiv.org/abs/2610.13630). Triton forward/backward kernels agree with reference PyTorch paths (`kernel_max_abs ≤ 4.4e-7`).
   - Block-diffusion packed `[noisy, clean]` staircase attention (`model.py`) and block-aware causal convolutions (`residuals.py`, `msar_gpu.py`) strictly prevent clean-target or future-block leakage (verified by perturbation tests).
3. **Strong Negative-Result Transparency & Disclosure of Wave-2 Panel Reuse:** Unlike typical ML papers, the study reports negative outcomes prominently (hybrid failing to beat `mHC` alone in diffusion, sub-additivity `S < 0`, reasoning shortcut collapse, `3.6×–4.4×` wall-time overhead) and explicitly discloses that wave-2 continuation runs (`T20`–`T45` beyond the first freeze) reused the public test panels.
4. **Robust Non-Parametric Agreement on Document Averages:** Document-level paired differences exhibit low skewness (`−0.35` to `+0.46`) and excess kurtosis (`0.0` to `1.6`), and two-sided Wilcoxon signed-rank $p$-values agree closely with paired $t$-tests across all 21 core contrasts ([`reports/audit-sensitivity.md`](../audit-sensitivity.md#1-per-seed-intervals-3-seed-t-tests-and-two-way-variance-decomposition-tinystories-test)).

---

## 3. Major Methodological & Statistical Concerns

### Concern 1 (CRITICAL): Primary Contrast `D` Is Dominated by Seed 17, Fails 3-Seed Significance, and Suffers Asymmetric Framing vs. `masked.M-J`
- **Evidence ([`results/audit-sensitivity.json`](../../results/audit-sensitivity.json)):**
  - Across the 3 seeds on TinyStories test (`2,048` stories), primary contrast `D = masked.G − ar.G` averages **`+0.01148`** (`SD = 0.01500`), with preregistered fixed-weights 95% document CI `[+0.00700, +0.01609]` (`SE_doc = 0.00237`).
  - However, decomposing `D` per seed reveals extreme Wave-1 vs. Wave-2 drop-off:
    - **Seed 17** (Wave 1—the *only* seed with AR evaluated before unsealing): **`+0.02849`**, 95% doc CI `[+0.02092, +0.03618]`, $p_{\text{doc}} = 4.14 \times 10^{-13}$. Seed 17 alone accounts for **82.8%** of the 3-seed sum.
    - **Seed 29** (Wave 2 continuation): **`+0.00575`**, 95% doc CI **`[−0.00205, +0.01369]`** (spans zero), $p_{\text{doc}} = 0.151$.
    - **Seed 43** (Wave 2 continuation): **`+0.00019`**, 95% doc CI **`[−0.00754, +0.00775]`** (spans zero), $p_{\text{doc}} = 0.961$ (and validation `D = −0.01404`).
  - The Wave-2 continuation average is `+0.00297` (<30% of the preregistered `ln(1.01) ≈ 0.00995` practical threshold).
  - Under a 3-seed paired $t$-test ($df = 2$), $t_2 = +1.33$, **`p_seed = 0.316`**, 95% seed CI **`[−0.02577, +0.04873]`**. Under a two-way crossed random-effects decomposition (seeds × documents; [Bouthillier et al., 2021](https://arxiv.org/abs/2103.03098)), **`SE_total = 0.00870`** is **3.67× larger** than `SE_doc = 0.00237`.
  - The same seed fragility holds for `block_D` (`+0.01356`, $p_{\text{seed}} = 0.164$, Seed 43 `+0.00435` spans zero) and `masked.A-J` (`+0.01088`, $p_{\text{seed}} = 0.127$, Seed 43 `+0.00475` spans zero).
- **Asymmetric Framing / Confirmation Bias:** Pre-audit summaries describe `D` as `"consistent positive"` (citing only the narrow fixed-weights doc CI in the Abstract and poster) while describing `masked.M-J` (`−0.00393`, unadjusted 95% doc CI `[−0.00708, −0.00071]`, Holm $p = 0.061$, $p_{\text{seed}} = 0.586$) as `"statistically inconclusive"`. Both contrasts have unadjusted fixed-weights doc CIs excluding zero AND non-significant 3-seed $t$-tests; applying two different rhetorical standards biases the takeaway.
- **Preregistration Guard Bug in `analysis.py`:** [`reports/preregistration.md`](../preregistration.md#main-hypothesis-and-decision) requires *"Claim an absolute benefit to masked diffusion only when its own mean G is positive"*, yet `src/residual_lab/analysis.py` previously evaluated `decision = "consistent positive"` for `D` without checking `masked.G > 0`. (On the observed data `masked.G = +0.03670 > 0`, so no historical decision changes, but the code must enforce the guard.)
- **Which Findings ARE Truly Seed-Robust ($p_{\text{seed}} < 0.05$ AND strong cross-seed consistency)?**
  - **Sub-additivity / redundancy of mHC + AttnRes in diffusion:** `masked.S = −0.02976` ($p_{\text{seed}} = 0.012$, 3/3 seeds sig), `three_way = −0.02394` ($p_{\text{seed}} = 0.017$, 3/3 seeds sig), `block.S = −0.01712` ($p_{\text{seed}} = 0.026$, 3/3 seeds sig).
  - **Hybrid over standard residuals within every family:** `ar.G = +0.02523` ($p_{\text{seed}} = 0.004$), `block.G = +0.03878` ($p_{\text{seed}} = 0.014$), `masked.G = +0.03670` ($p_{\text{seed}} = 0.035$).
  - **Hybrid beating `mHC` alone ONLY in AR, not diffusion:** `ar.M-J = +0.00517` ($p_{\text{seed}} = 0.011$, `SE_total / SE_doc = 1.00×`) vs. `masked.M-J = −0.00393` ($p_{\text{seed}} = 0.586$) and `block.M-J = −0.00010` ($p_{\text{seed}} = 0.987$).
  - **Hybrid over AttnRes in block & AR, and Hybrid over MSAR in block:** `block.A-J = +0.02176` ($p_{\text{seed}} = 0.016$), `ar.A-J = +0.01424` ($p_{\text{seed}} = 0.024$), `block.J-MSAR = −0.01604` ($p_{\text{seed}} = 0.028$, meaning Hybrid beats MSAR in Block diffusion on all 3 seeds).

### Concern 2 (CRITICAL): FineWeb-Edu Transfer Confounded by 182 Untrained Byte Classes
- **Evidence ([`reports/audit-sensitivity.md`](../audit-sensitivity.md#2-fineweb-edu-transfer-confounder-seen-vs-unseen-byte-tokens)):**
  - TinyStories training exposed only **`74 / 256`** byte values (`results/data/manifest.json`), leaving **`182`** single-byte output classes with zero positive training targets.
  - On FineWeb-Edu (`1,024` docs), **`953 / 1,024` (`93.1%`)** full documents contain unseen bytes—including **`218 / 289` (`75.4%`)** of the `transfer_ascii` subset (`text.isascii()` fails to exclude ASCII characters absent from TinyStories such as brackets, slashes, `%`, `@`, `~`, etc.)! Only **`71 / 1,024`** documents have `unseen == 0`.
  - Across `32,768` scored FineWeb-Edu target tokens, **`905` (`2.76%`)** in `285` windows are unseen-byte tokens with mean NLL **`14.71` nats** vs. **`5.86` nats** on the `31,863` (`97.24%`) seen-byte tokens. Because those 182 output-head logits are never trained toward positive examples, tiny weight-decay/initialization drift across architectures generates massive `±0.6` to `±1.5` nat/token gaps on those `2.76%` tokens, distorting full-panel transfer contrasts:
    - **`masked.M-J`:** Overall `+0.03327` (`2/3` seeds). On the `97.24%` seen-byte tokens, the hybrid actually beats `mHC` on **all `3/3` seeds** (`+0.02911`: `+0.04747, +0.00383, +0.03602`; clean target windows `n = 739`: `+0.02383 [+0.01373, +0.03372]`). Seed 29’s negative overall score (`−0.02248`) came entirely from a `−0.94854` nat/token artifact on the `2.76%` unseen-byte tokens.
    - **`block.M-J`:** Overall `−0.00192` (`1/3` seeds, appearing tied). On seen-byte tokens, **Block mHC outperformed Block Hybrid (`−0.02011`; clean target windows `−0.01871 [−0.02866, −0.00890]`)**, erased to `−0.00192` solely by a `+0.63857` unseen-byte artifact!
    - **`block.A-J`:** Overall `+0.01205` (hybrid ahead). On seen-byte tokens, **sign completely flips to `−0.02553` (AttnRes ahead; clean target windows `−0.02377 [−0.03581, −0.01206]`)**, driven by a `+1.33530` unseen-byte artifact!
    - **Transfer `D`:** Overall `+0.03906`, of which **85%** comes from `+1.21348` on the `2.76%` unseen bytes; on seen-byte tokens transfer `D` collapses to `+0.00570` (clean target windows `+0.00209 [−0.01726, +0.02154]`).
- **Implication:** Naive full-panel FineWeb-Edu transfer numbers mix out-of-domain linguistic generalization with untrained-byte output-logit drift. Every transfer headline must report the seen-byte token / clean-target-window decomposition alongside the preregistered full panel.

### Concern 3 (HIGH): Severe Breakdown of Doubly-Stochasticity in `mHC` Alone (20-Cycle Sinkhorn Non-Convergence)
- **Evidence ([`reports/audit-sensitivity.md`](../audit-sensitivity.md#3-finite-20-cycle-sinkhorn-non-convergence-mhc-alone-vs-direct-hybrid)):**
  - While `balance.py` rightly checked finite Sinkhorn residuals ([Yang & Gao, 2026](https://arxiv.org/abs/2601.05732)), pre-audit prose in `README.md` L107 (`"Some column errors remain"`) severely understates a striking asymmetry between `mHC` alone and Direct hybrid:
    - **`mHC` alone:** Max column error reaches **`0.999998`** (`T24`, Block s29), **`0.994117`** (`T36`, Block s43 — **`12,682` matrices / `12.90%` exceeding `0.1`!**), **`0.979185`** (`T31`, Masked s43 — `2,007` matrices / `4.08% > 0.1`), and **`0.501523`** (`T12`, Block s17 — `8,505` matrices / `8.65% > 0.1`). `4 / 9` `mHC`-alone runs exceed `0.5` column error.
    - **Direct hybrid:** Max column error is `0.488017` (`T20`), `0 / 9` runs exceed `0.5`, and at most `1.65%` of matrices exceed `0.1` (`T21`; `0.00%–0.63%` in 7 of 9 hybrid runs).
  - A column-sum error near `1.0` means a residual stream is nearly zeroed (`sum ≈ 0`) or doubled (`sum ≈ 2`), violating the Birkhoff doubly-stochastic manifold constraint of [DeepSeek-AI (2025)](https://arxiv.org/abs/2512.24880) and partially reverting `mHC` alone toward unconstrained Hyper-Connections. Because `mHC` alone experienced far larger manifold violations than the hybrid (especially in Block diffusion and Seed 43 Masked), the slight mean loss edge of `mHC` alone over Direct hybrid is confounded with unequal effective manifold regularization!

### Concern 4 (MEDIUM-HIGH): Reasoning Probe Constant-Choice Invariance & Masked Prompt-Length Mismatch
- **Constant-choice invariance (`deduction_container`):** Across all 45 checkpoints, models score `0.8%–7.8%` pair accuracy when both locations appear (far below `25%` random chance) because they select the **exact same location for both counterfactual versions `84.4%–97.7%` of the time** (mean **`91.3%`**; Masked `91.4%`, Block `93.0%`, AR `89.4%`). Reporting this invariance mechanism explains *why* pair accuracy is near zero while individual accuracy hovers near `50%`.
- **Masked evaluation length mismatch:** In [`src/residual_lab/evaluate.py`](../../src/residual_lab/evaluate.py) L129–132, masked diffusion evaluates reasoning prompts at `len(prefix) + 16` (`~48–64` tokens), shorter than its fixed `128`-token bidirectional training window (whereas causal AR and block-causal Block diffusion are invariant to right-truncation beyond the answer span).

### Concern 5 (MEDIUM): Unmatched Confounders, Hyperparameter Fragility & Partial Seed Coupling
- **Single fixed optimizer recipe (`lr = 6e-4`, `wd = 0.1`):** No per-architecture learning-rate or weight-decay sweep was performed. Masked MSAR exhibited severe optimization sensitivity: `T41` (seed 43) hit a **`49.74`** pre-clip gradient norm spike at step `270`, and `T39` (seed 29) degraded to `2.07553` test NLL (vs. `2.02860` on `T37` and `2.04881` on `T41`), accounting for `SE_total / SE_doc = 5.85×` on `masked.J-MSAR`.
- **Structural exposure/compute/parameter asymmetries:** Matching `134.2M` source tokens leaves unequal parameter counts (`+7.34%` for hybrid vs. plain), unequal per-step target supervision (`128` AR vs. `64.5` masked vs. `68` block), and `3.6×–4.4×` longer wall-clock training times for hybrids vs. plain residuals.
- **Cross-seed corpus overlap:** From [`results/data/exposure.json`](../../results/data/exposure.json), any two training seeds share **`40.6%`** of training stories and **`33.0%`** of token positions, so the 3 seeds are not independent corpus samples.

---

## 4. Visualizations, Graph-Crime & Reporting Audit

| Artifact | Defect Found | Required Fix |
| :--- | :--- | :--- |
| `docs/figures/nll-tokens.svg`, `nll-minutes.svg` | Linear y-axis `0.00–8.92` including step-0 (`8.35`) crushes all 5 converged trajectories into **`0.45–0.81 px`** under `r = 3.8 px` dots, rendering final curves illegible. | Keep full-range curves AND generate clearly labeled post-warmup zoomed companion plots (`nll-tokens-zoom.svg`, `nll-minutes-zoom.svg`, update `≥ 2,048`, explicit non-zero y-axis) linked in `README.md`, `paper.py`, and `summary.md`. |
| `docs/figures/training-efficiency.svg`, `reports/compute.md`, `templates/overview.md` L279 | Compares Block MSAR (`T43`–`T45`, `0.68–0.72 GiB`) directly beside Block Hybrid (`2.16 GiB`) and Block mHC (`1.50 GiB`) without disclosing that `T43`–`T45` used **microbatch `8 × 8`** while all 42 other runs used **`16 × 4`** (halving activation VRAM). | Mark `T43`–`T45` with `†μ=8` / `†` and a bottom footnote on `training-efficiency.svg`, add explicit disclosure to `compute.md`, `paper.py`, and `templates/overview.md`. |
| `docs/figures/seed-gains.svg` | Displays 95% doc CI only on the Mean row, hiding visually that Seeds 29 & 43 individually span zero and omitting `p_seed = 0.316` / `SE_total = 0.00870`. | Add per-seed 95% paired document CIs on Seed 17/29/43 rows and state `p_seed` and `SE_total` in the footer & caption. |
| `docs/figures/social.png`, `poster.png` (`publication.py`) | Hardcodes a stale rolling-progress artifact (`Latest validation · T30 · AR · mHC · seed 43`) on the completed 45/45 study and omits the date (`21 December 2026`). | Replace stale `T30` spotlight on completed studies with the completed-study key findings, seed/transfer caveats, and date. |
| `docs/figures/conference.png`, `reports/poster.pdf` (`conference.py`) | Omits the date (`21 December 2026`), repeats unqualified FineWeb-Edu transfer headline, and omits seed-level uncertainty on `D`. | Add date (`21 December 2026`) and concise seen-byte transfer & seed-level uncertainty disclosures. |
| `reports/preregistration.md` L85 vs. `src/residual_lab/overlap.py` | Preregistration & `standardized-methods-review.md` describe "bottom-k" filtering (`1303.5479`), whereas `overlap.py` implements exact prefix filtering ([Bouros et al., PVLDB 2012](https://www.vldb.org/pvldb/vol6/p1-bouros.pdf#page=4)). | Keep `preregistration.md` frozen; reconcile in `amendments.md` and `standardized-methods-review.md` (noting exact prefix filtering is strictly stronger). |
| `README.md`, `paper.py`, `publish.py`, `AGENTS.md` | `README.md` lacked tiered layman/plain/expert deep-dives, layman+expert jargon glossary, explicit features/technologies, and execution data-flow summary; `paper.py` AI statement credited only Codex; `AGENTS.md` absent. | Add all required `README.md` sections strictly additively (preserving 100% of existing text & visuals), update paper AI statement with joint provenance, update HF card limits, and add concise `AGENTS.md`. |

---

## 5. NeurIPS Paper Checklist Verification

| Checklist Item | Status | Independent Audit Assessment |
| :--- | :--- | :--- |
| **Claims match experimental results & scope** | Needs revision → Fixed | Abstract, poster, and `README.md` over-narrow uncertainty on `D` and FineWeb-Edu transfer; revised to disclose `p_seed = 0.316`, `SE_total = 0.00870`, unseen-byte decomposition, and mHC Sinkhorn breakdown. |
| **Limitations explicitly discussed** | Strong → Strengthened | Wave-2 panel reuse, parameter/compute/target imbalance, and synthetic corpus limits were already disclosed; expanded with unseen-byte transfer confounder, Sinkhorn breakdown, constant-choice invariance, `micro=8` VRAM caveat, and `40.6%` cross-seed overlap. |
| **Theory assumptions & math fidelity** | Verified | Prop. 3.1 discrete ELBO, staircase masks, Triton Sinkhorn/MSAR adjoint gradients, and DUEL reveal order verified against primary papers (`max_abs ≤ 4.4e-7`). |
| **Reproducibility & code/data release** | Verified | Pinned `uv.lock`, dataset commit hashes, exact Hub SHA-256 weight verification (`45/45`), `238` Python + `4` JS tests, and one-command deterministic regeneration (`uv run --frozen reslab render`). |
| **Error bars & statistical significance** | Needs revision → Fixed | Document-level CIs & Holm tests verified exact, but seed-level uncertainty was understated; fixed by adding per-seed CIs, 3-seed $t$-tests, crossed-effects `SE_total`, and Wilcoxon checks in `results/audit-sensitivity.json`. |
| **Compute resources & hardware disclosure** | Verified + Caveated | Active/wall hours, NVML GPU Wh, VRAM, RAM, and CPU logged per run; added explicit `micro = 8` annotation for `T43`–`T45`. |
| **Data leakage & contamination checks** | Verified | Exact prefix filtering (Jaccard ≥ 0.8) + 50-word span screening + training-only BPE + `0` exact 32-token suffix overlaps (`target-overlap.json`). Wave-2 test reuse disclosed. |
| **AI disclosure** | Updated | Joint provenance (Codex initial implementation/paper + Antigravity independent audit/revisions) placed solely at bottom of `paper.html` / `paper.pdf`; zero AI attribution in `README.md` or Git/PR history. |
