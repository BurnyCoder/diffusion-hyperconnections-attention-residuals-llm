# Independent Audit Sensitivity & Confounder Diagnostics

All numbers below are computed directly from frozen archives (`results/T*/evaluation.json`, `*.jsonl.zst`, `balance.json`, `results/data/manifest.json`, `results/data/transfer.json`, `results/data/exposure.json`) by [`src/residual_lab/audit_sensitivity.py`](../src/residual_lab/audit_sensitivity.py) and stored in [`results/audit-sensitivity.json`](../results/audit-sensitivity.json). See the full adversarial review in [`reports/reviews/42-independent-audit.md`](reviews/42-independent-audit.md).

## 1. Per-Seed Intervals, 3-Seed t-Tests, and Two-Way Variance Decomposition (TinyStories Test)

The preregistered intervals in [`results/analysis.json`](../results/analysis.json) resample paired documents with trained weights held fixed (`SE_doc`). Following [Bouthillier et al. (2021)](https://arxiv.org/abs/2103.03098), combining training-seed and document variance via a crossed random-effects decomposition (`SE_total`) shows how sharply uncertainty expands when seed heterogeneity is large.

- **Primary contrast `D` (`masked.G − ar.G`):** Mean `+0.01148` (`SD = 0.01500`). Seed 17 (the only wave-1 seed with AR scored before unsealing) contributes **82.8%** of the 3-seed sum (`+0.02849`, 95% doc CI `[+0.02092, +0.03618]`). Both wave-2 continuation seeds individually span zero: Seed 29 `+0.00575` (`[−0.00205, +0.01369]`, `p = 0.151`) and Seed 43 `+0.00019` (`[−0.00754, +0.00775]`, `p = 0.961`). Across 3 seeds (`df = 2`), `t = +1.33`, `p_seed = 0.316`, seed 95% CI `[−0.02577, +0.04873]`, and `SE_total = 0.00870` is **3.67×** larger than `SE_doc = 0.00237`.
- **Seed-robust contrasts (`p_seed < 0.05` AND 3/3 seeds individually significant):** Sub-additivity `masked.S` (`−0.02976`, `p_seed = 0.012`), `three_way` (`−0.02394`, `p_seed = 0.017`), `block.S` (`−0.01712`, `p_seed = 0.026`), `ar.M-J` (`+0.00517`, `p_seed = 0.011`), `block.A-J` (`+0.02176`, `p_seed = 0.016`), and `ar.A-J` (`+0.01424`, `p_seed = 0.024`).

| Contrast | Seed 17 (doc CI) | Seed 29 (doc CI) | Seed 43 (doc CI) | Mean | SE_doc | SE_total (ratio) | Seed p (t₂) | Seed 95% CI | Wilcoxon p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `D` | +0.02849 (sig) | +0.00575 (ns) | +0.00019 (ns) | +0.01148 | 0.00237 | 0.00870 (3.67×) | 0.316 | −0.02577 to +0.04873 | <0.001 |
| `block_D` | +0.02562 (sig) | +0.01071 (sig) | +0.00435 (ns) | +0.01356 | 0.00221 | 0.00633 (2.86×) | 0.164 | −0.01356 to +0.04068 | <0.001 |
| `three_way` | −0.01829 (sig) | −0.02431 (sig) | −0.02922 (sig) | −0.02394 | 0.00319 | 0.00330 (1.04×) | 0.017 | −0.03754 to −0.01034 | <0.001 |
| `block_three_way` | −0.00827 (ns) | −0.00822 (ns) | −0.01744 (sig) | −0.01131 | 0.00310 | 0.00324 (1.05×) | 0.066 | −0.02449 to +0.00187 | 0.002 |
| `msar_difference` | −0.00085 (ns) | −0.02842 (sig) | +0.00411 (ns) | −0.00839 | 0.00255 | 0.01014 (3.98×) | 0.494 | −0.05192 to +0.03515 | 0.005 |
| `block_msar_difference` | −0.02534 (sig) | −0.01049 (sig) | −0.01931 (sig) | −0.01838 | 0.00242 | 0.00439 (1.81×) | 0.051 | −0.03693 to +0.00018 | <0.001 |
| `masked.G` | +0.05070 (sig) | +0.03132 (sig) | +0.02809 (sig) | +0.03670 | 0.00186 | 0.00711 (3.81×) | 0.035 | +0.00632 to +0.06708 | <0.001 |
| `masked.M-J` | +0.00823 (sig) | −0.00904 (sig) | −0.01099 (sig) | −0.00393 | 0.00162 | 0.00612 (3.78×) | 0.586 | −0.03022 to +0.02235 | 0.010 |
| `masked.A-J` | +0.01917 (sig) | +0.00872 (sig) | +0.00475 (ns) | +0.01088 | 0.00170 | 0.00430 (2.54×) | 0.127 | −0.00763 to +0.02939 | <0.001 |
| `masked.S` | −0.02330 (sig) | −0.03164 (sig) | −0.03433 (sig) | −0.02976 | 0.00231 | 0.00333 (1.44×) | 0.012 | −0.04405 to −0.01546 | <0.001 |
| `masked.J-MSAR` | +0.00730 (sig) | −0.02879 (sig) | +0.00336 (ns) | −0.00604 | 0.00196 | 0.01145 (5.85×) | 0.650 | −0.05523 to +0.04314 | 0.007 |
| `block.G` | +0.04783 (sig) | +0.03628 (sig) | +0.03225 (sig) | +0.03878 | 0.00163 | 0.00468 (2.87×) | 0.014 | +0.01870 to +0.05887 | <0.001 |
| `block.M-J` | +0.00740 (sig) | +0.00261 (ns) | −0.01031 (sig) | −0.00010 | 0.00144 | 0.00529 (3.67×) | 0.987 | −0.02286 to +0.02266 | 0.753 |
| `block.A-J` | +0.02715 (sig) | +0.01812 (sig) | +0.02001 (sig) | +0.02176 | 0.00172 | 0.00280 (1.63×) | 0.016 | +0.00994 to +0.03359 | <0.001 |
| `block.S` | −0.01328 (sig) | −0.01555 (sig) | −0.02254 (sig) | −0.01712 | 0.00231 | 0.00293 (1.27×) | 0.026 | −0.02912 to −0.00512 | <0.001 |
| `block.J-MSAR` | −0.01719 (sig) | −0.01086 (sig) | −0.02006 (sig) | −0.01604 | 0.00176 | 0.00279 (1.58×) | 0.028 | −0.02772 to −0.00435 | <0.001 |
| `ar.G` | +0.02221 (sig) | +0.02557 (sig) | +0.02790 (sig) | +0.02523 | 0.00163 | 0.00180 (1.10×) | 0.004 | +0.01812 to +0.03233 | <0.001 |
| `ar.M-J` | +0.00611 (sig) | +0.00517 (sig) | +0.00423 (ns) | +0.00517 | 0.00143 | 0.00143 (1.00×) | 0.011 | +0.00283 to +0.00751 | <0.001 |
| `ar.A-J` | +0.01109 (sig) | +0.01308 (sig) | +0.01856 (sig) | +0.01424 | 0.00157 | 0.00226 (1.44×) | 0.024 | +0.00463 to +0.02385 | <0.001 |
| `ar.S` | −0.00500 (ns) | −0.00733 (sig) | −0.00511 (ns) | −0.00581 | 0.00214 | 0.00214 (1.00×) | 0.017 | −0.00907 to −0.00255 | 0.029 |
| `ar.J-MSAR` | +0.00815 (sig) | −0.00037 (ns) | −0.00075 (ns) | +0.00234 | 0.00168 | 0.00297 (1.77×) | 0.505 | −0.01016 to +0.01485 | 0.197 |

## 2. FineWeb-Edu Transfer Confounder: Seen vs. Unseen Byte Tokens

TinyStories training exposed only **74 of 256** byte values (`182` single-byte output classes never received positive training targets). In FineWeb-Edu (`1,024` documents), **`953 / 1,024` (`93.1%`)** contain unseen bytes somewhere in the full document—including **`218 / 289`** documents in the `transfer_ascii` subset (`45` with unseen bytes inside the 32 scored target tokens). Across all `32,768` scored target tokens, **`905` (`2.76%`)** in `285` windows are unseen-byte tokens with mean NLL **`14.71`** nats vs. **`5.86`** nats on seen-byte tokens (max exact reconstruction error `8.88e-16`).

- **Masked `mHC − Hybrid` (`masked.M-J`):** On the `97.24%` seen-byte tokens, the hybrid beats mHC on **all 3/3 seeds** (`+0.02911`: `+0.04747`, `+0.00383`, `+0.03602`). Seed 29’s negative total (`−0.02248`) was flipped solely by `−0.94854` nats/token on the `2.76%` unseen-byte tokens.
- **Block `mHC − Hybrid` (`block.M-J`):** On seen-byte tokens, Block mHC actually outperformed Block Hybrid (`−0.02011`: `−0.05110`, `−0.05263`, `+0.04339`), which was erased to `−0.00192` solely by a `+0.63857` unseen-byte artifact.

| Transfer contrast | Overall (pos/3) | Seen-byte tokens 97.24% | Unseen-byte tokens 2.76% | Clean target windows (n=739) | Clean full docs (n=71) |
| --- | --- | --- | --- | --- | --- |
| `masked.M-J` | +0.03327 (2/3) | +0.02911 (3/3) | +0.17971 (2/3) | +0.02383 [+0.01373, +0.03372] | +0.01701 [−0.01583, +0.04929] |
| `masked.A-J` | +0.08671 (3/3) | +0.04703 (2/3) | +1.48353 (2/3) | +0.05438 [+0.04375, +0.06474] | +0.06386 [+0.02769, +0.09836] |
| `masked.G` | +0.16196 (3/3) | +0.12860 (3/3) | +1.33658 (3/3) | +0.12492 [+0.11324, +0.13666] | +0.11280 [+0.07755, +0.14680] |
| `block.M-J` | −0.00192 (1/3) | −0.02011 (1/3) | +0.63857 (3/3) | −0.01871 [−0.02866, −0.00890] | +0.01276 [−0.01735, +0.04337] |
| `block.A-J` | +0.01205 (2/3) | −0.02553 (1/3) | +1.33530 (3/3) | −0.02377 [−0.03581, −0.01206] | +0.02311 [−0.01318, +0.05920] |
| `block.G` | +0.04656 (3/3) | +0.01591 (2/3) | +1.12570 (3/3) | +0.01931 [+0.00776, +0.03060] | +0.04650 [+0.01590, +0.07687] |
| `ar.M-J` | +0.00229 (1/3) | +0.00581 (1/3) | −0.12165 (1/3) | +0.01521 [+0.00211, +0.02812] | −0.06610 [−0.10128, −0.02925] |
| `ar.A-J` | +0.06469 (3/3) | +0.03728 (3/3) | +1.02973 (2/3) | +0.03773 [+0.02337, +0.05227] | −0.00613 [−0.05457, +0.04210] |
| `ar.G` | +0.12290 (3/3) | +0.12289 (3/3) | +0.12310 (2/3) | +0.12283 [+0.10694, +0.13862] | +0.06403 [+0.01978, +0.11053] |
| `D` | +0.03906 (2/3) | +0.00570 (2/3) | +1.21348 (3/3) | +0.00209 [−0.01726, +0.02154] | +0.04877 [−0.00169, +0.09950] |
| `block_D` | −0.07634 (1/3) | −0.10698 (0/3) | +1.00260 (2/3) | −0.10352 [−0.12241, −0.08453] | −0.01753 [−0.06894, +0.03329] |

## 3. Finite 20-Cycle Sinkhorn Non-Convergence (`mHC` Alone vs. Direct Hybrid)

Across the 18 checkpoints using 20-cycle Sinkhorn–Knopp projection ([DeepSeek-AI, 2025](https://arxiv.org/abs/2512.24880); [Yang & Gao, 2026](https://arxiv.org/abs/2601.05732)), **`mHC` alone exhibits severe doubly-stochasticity violations** (max column error **`0.999998`** in `T24`; `4/9` runs exceed `0.5`; up to **`12,682` matrices / `12.90%`** exceeding `0.1` in `T36`), compared with Direct hybrid (max **`0.488017`** in `T20`, `0/9` runs exceeding `0.5`, max `1.65%` over `0.1`). Column errors near `1.0` imply streams approaching sum `0` (dropped) or `2` (doubled), partially reverting `mHC` alone toward unconstrained Hyper-Connections.

| Run | Seed | Family | Design | Max col err (20) | p95 col err | Matrices > 0.1 (%) | FP64 400-cycle max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T24 | 29 | Block | mHC | 0.999998 | 0.2167 | 7,123 (7.25%) | 0.003876 |
| T36 | 43 | Block | mHC | 0.994117 | 0.2314 | 12,682 (12.90%) | 0.003906 |
| T31 | 43 | Masked | mHC | 0.979185 | 0.0826 | 2,007 (4.08%) | 0.003480 |
| T12 | 17 | Block | mHC | 0.501523 | 0.1751 | 8,505 (8.65%) | 0.003853 |
| T06 | 17 | AR | mHC | 0.499968 | 0.0437 | 557 (1.13%) | 0.003731 |
| T18 | 29 | AR | mHC | 0.499799 | 0.0364 | 328 (0.67%) | 0.003370 |
| T20 | 29 | AR | Direct hybrid | 0.488017 | 0.0350 | 146 (0.30%) | 0.003516 |
| T21 | 29 | Block | Direct hybrid | 0.402310 | 0.0644 | 1,625 (1.65%) | 0.003796 |
| T07 | 17 | Masked | mHC | 0.391075 | 0.0428 | 340 (0.69%) | 0.003525 |
| T19 | 29 | Masked | mHC | 0.184202 | 0.0596 | 503 (1.02%) | 0.002946 |
| T01 | 17 | Masked | Direct hybrid | 0.155385 | 0.0625 | 310 (0.63%) | 0.003772 |
| T08 | 17 | AR | Direct hybrid | 0.144858 | 0.0268 | 33 (0.07%) | 0.003351 |
| T33 | 43 | Block | Direct hybrid | 0.130323 | 0.0470 | 94 (0.10%) | 0.003522 |
| T25 | 43 | Masked | Direct hybrid | 0.107065 | 0.0467 | 3 (0.01%) | 0.003429 |
| T30 | 43 | AR | mHC | 0.105180 | 0.0328 | 3 (0.01%) | 0.002942 |
| T09 | 17 | Block | Direct hybrid | 0.091826 | 0.0360 | 0 (0.00%) | 0.002664 |
| T13 | 29 | Masked | Direct hybrid | 0.080873 | 0.0441 | 0 (0.00%) | 0.002857 |
| T32 | 43 | AR | Direct hybrid | 0.063118 | 0.0250 | 0 (0.00%) | 0.002682 |

## 4. Reasoning Probe Constant-Choice Invariance (`deduction_container`)

When both candidate locations appear in the story (`deduction_container`), pair accuracy falls far below `25%` random chance because models output the **exact same candidate location for both counterfactual versions `84.4%` to `97.7%` of the time** (mean `91.3%` across all 45 checkpoints). Additionally, evaluate.py scores masked diffusion reasoning prompts at sequence length prefix + 16 (~48-64 tokens) rather than its fixed 128-token training window.

| Family | Runs | Constant-choice rate range | Mean constant-choice rate | Pair accuracy range |
| --- | --- | --- | --- | --- |
| Masked | 15 | 84.4% to 97.7% | 91.4% | 1.6% to 7.8% |
| Block | 15 | 86.7% to 96.9% | 93.0% | 0.8% to 4.7% |
| AR | 15 | 84.4% to 94.5% | 89.4% | 1.6% to 6.2% |

## 5. Microbatch Asymmetry, Optimization Stability & Cross-Seed Overlap

- **Microbatch asymmetry:** `T43, T44, T45` (Block MSAR) trained with microbatch **`8 × 8`** gradient accumulation (same 64-crop effective batch), while all `42` other runs (`T01`–`T42`) trained with microbatch **`16 × 4`**. Because peak activation tensor memory scales linearly with microbatch size, Block MSAR’s `0.68–0.72 GiB` peak VRAM is not directly comparable on an equal-batch basis against Block Hybrid (`2.16 GiB`) or Block mHC (`1.50 GiB`).
- **Optimization sensitivity under single fixed recipe (`lr = 6e-4`, `wd = 0.1`):** Highest pre-clip gradient norm occurred in `T41` (`Masked MSAR`, seed `43`, peak **`49.74`** at step `270`). Masked MSAR also showed seed-29 degradation (`T39` test NLL `2.07553` vs. `T37` `2.02860` and `T41` `2.04881`).
- **Cross-seed training overlap:** From [`results/data/exposure.json`](../results/data/exposure.json), seed pairs share **`40.6%`** of training stories and **`33.0%`** of individual token positions, so the three seeds are partially coupled draws from the same corpus.

| Run | Seed | Family | Design | Micro × Acc | Peak grad norm | Step | Test NLL |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T41 | 43 | Masked | MSAR | 16 × 4 | 49.74 | 270 | 2.04881 |
| T37 | 17 | Masked | MSAR | 16 × 4 | 21.61 | 239 | 2.02860 |
| T01 | 17 | Masked | Direct hybrid | 16 × 4 | 17.68 | 224 | 2.03590 |
| T43 | 17 | Block | MSAR | 8 × 8 | 16.47 | 225 | 1.84010 |
| T05 | 17 | Masked | AttnRes | 16 × 4 | 15.90 | 245 | 2.05507 |
