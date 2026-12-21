# Experiment index

On TinyStories, **the hybrid (diffusion + mHC + AttnRes) beat plain diffusion and diffusion + AttnRes.** In both diffusion variants, **mHC alone trained faster and scored slightly better than the hybrid.** Neither loss difference against mHC alone was statistically significant after correcting for multiple comparisons.

Diffusion fills gaps in text. [Manifold-constrained hyper-connections (mHC)](https://arxiv.org/abs/2512.24880) keep several states. [Block Attention Residuals (AttnRes)](https://arxiv.org/abs/2603.15031) retrieve earlier layers. The hybrid adds both signals.

[Mean TinyStories loss](../endpoints.md) in nats per token ([training minutes](../compute.md), including validation) across 3 seeds. Lower is better. Bold marks each column minimum. AR means autoregression. MSAR means Multi-Stream Attention Residuals.

| Path | Masked loss | Block loss | AR loss |
| --- | --- | --- | --- |
| Plain | 2.0816 (12.89) | 1.8711 (21.47) | 1.4564 (12.32) |
| mHC | **2.0410** (32.07) | **1.8322** (66.15) | 1.4363 (31.19) |
| AttnRes | 2.0558 (24.46) | 1.8541 (48.31) | 1.4454 (23.57) |
| Hybrid | 2.0449 (46.16) | 1.8323 (94.48) | 1.4312 (44.89) |
| MSAR | 2.0510 (39.27) | 1.8484 (76.78) | **1.4288** (37.84) |

All 45 scheduled runs are complete. No jobs or waiting time remain. The first 25 covered all of seed 17 and both diffusion objectives on seed 29. The final 20 completed autoregression on seed 29 and all of seed 43 with the same training schedule.

The hybrid predicted unseen story endings better than standard residuals in 9 of 9 matched comparisons. Each comparison holds the training objective and seed fixed. Against mHC alone, the masked models changed rank across seeds. The masked gain exceeded the autoregressive gain on 3 of 3 matched seeds. In masked diffusion, combining the methods gave less than the sum of their separate gains on every matched seed. The autoregressive hybrid still had lower absolute loss on every matched seed. We resumed training after seeing the first test results and reused the same stories.

![Masked minus autoregressive gain on validation and test by seed, with intervals for the mean](../../docs/figures/seed-gains.svg)

The gains were closest on seed 43. Masked minus autoregressive gain was +0.00019 on the story test and −0.01404 on validation, in nats per token. The test difference varied across training seeds (sample standard deviation 0.01500). The intervals resample stories with the models held fixed. Across the three seeds, a paired t-test gives p = 0.316 (seed 95% CI −0.02577 to +0.04873), two-way SE_total = 0.00870 is 3.67× larger than fixed-weights SE_doc = 0.00237, and Seed 17 accounts for 82.8% of the three-seed sum while continuation seeds 29 and 43 individually span zero. [Checks and limitations](../reviews/38-completed-matrix.md) · [Independent audit](../reviews/42-independent-audit.md)

## Did combining all three beat the pairs?

**On TinyStories, adding mHC to diffusion + AttnRes helped. Adding AttnRes to diffusion + mHC gave no statistically significant gain. Autoregressive mHC + AttnRes beat both diffusion hybrids.**

Gain is pair loss minus hybrid loss in nats per token. Positive favors all three. We match the masked or block objective within diffusion. AR means autoregression.

| Two-component model | Masked gain | Masked p (adj.) | Block gain | Block p (adj.) |
| --- | --- | --- | --- | --- |
| Diffusion + mHC | −0.00393 | 0.061 | −0.00010 | 1.000 |
| Diffusion + AttnRes | +0.01088 | <0.001 | +0.02176 | <0.001 |
| mHC + AttnRes (AR) | −0.61377 | <0.001 | −0.40117 | <0.001 |

**Across stories.** With the trained models fixed, the gains over diffusion + AttnRes and the losses to the AR pair were statistically significant. The post hoc paired tests use 2,048 stories and a 0.05 threshold after Holm correction across all 12 story and web comparisons.

**Across seeds.** No difference was statistically significant across training seeds. With 3 matched seeds, even 3 wins out of 3 give a two-sided exact sign-test p of 0.25. This small sample cannot establish equivalence.

**Transfer.** On FineWeb-Edu, the masked hybrid beat both diffusion pairs, gaining +0.03327 over mHC (2/3 seeds). The block hybrid had no significant gain over either pair.

Relative to each model’s standard residual baseline, masked diffusion improved by +0.01148 nats per token more than autoregression. This registered comparison measures the size of the improvement. The AR hybrid still had lower final loss.

[Intervals, seed results and FineWeb-Edu](../pairwise.md) · [Registered comparison](../preregistration.md#main-hypothesis-and-decision)

![Positive values favor the hybrid. The autoregressive pair beat both diffusion hybrids on every seed.](../../docs/figures/hybrid-by-seed.svg)

With either diffusion objective, the hybrid beat AttnRes alone on every seed. Against mHC alone the result depended on the seed. In block diffusion, one loss outweighed two smaller wins.

### Completed models by objective

Run IDs follow seeds 17, 29, 43. AR means autoregression. Loss is the mean ± sample standard deviation across seeds in nats per token. Lower is better. Story uses TinyStories and web uses FineWeb-Edu. Times are averages per run. Training includes validation. Evaluation starts after loading and includes generation.

| Family | Design | Run IDs | Parameters | Story loss | Web loss | Train min | Eval min |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Masked | Standard | T03 / T15 / T27 | 6,099,648 | 2.08164 ± 0.00443 | 6.44170 ± 0.04308 | 12.89 | 1.11 |
| Masked | mHC | T07 / T19 / T31 | 6,542,664 | 2.04100 ± 0.00322 | 6.31300 ± 0.08364 | 32.07 | 2.23 |
| Masked | AttnRes | T05 / T17 / T29 | 6,104,448 | 2.05582 ± 0.00098 | 6.36645 ± 0.09006 | 24.46 | 1.68 |
| Masked | Direct hybrid | T01 / T13 / T25 | 6,547,464 | 2.04494 ± 0.00829 | 6.27974 ± 0.04188 | 46.16 | 2.91 |
| Masked | MSAR | T37 / T39 / T41 | 6,298,675 | 2.05098 ± 0.02354 | 6.32896 ± 0.05040 | 39.27 | 2.17 |
| Block | Standard | T10 / T22 / T34 | 6,099,648 | 1.87112 ± 0.00062 | 6.18217 ± 0.07375 | 21.47 | 1.18 |
| Block | mHC | T12 / T24 / T36 | 6,542,664 | 1.83224 ± 0.00426 | 6.13369 ± 0.05076 | 66.15 | 1.82 |
| Block | AttnRes | T11 / T23 / T35 | 6,104,448 | 1.85410 ± 0.00494 | 6.14766 ± 0.06736 | 48.31 | 1.40 |
| Block | Direct hybrid | T09 / T21 / T33 | 6,547,464 | 1.83234 ± 0.00855 | 6.13561 ± 0.01803 | 94.48 | 2.09 |
| Block | MSAR | T43 / T44 / T45 | 6,298,675 | 1.84837 ± 0.01011 | 6.21072 ± 0.04628 | 76.78 | 1.79 |
| AR | Standard | T02 / T14 / T26 | 6,099,648 | 1.45639 ± 0.00259 | 5.90502 ± 0.06016 | 12.32 | 0.38 |
| AR | mHC | T06 / T18 / T30 | 6,542,664 | 1.43634 ± 0.00408 | 5.78442 ± 0.06904 | 31.19 | 0.58 |
| AR | AttnRes | T04 / T16 / T28 | 6,104,448 | 1.44541 ± 0.00413 | 5.84681 ± 0.03142 | 23.57 | 0.44 |
| AR | Direct hybrid | T08 / T20 / T32 | 6,547,464 | 1.43117 ± 0.00345 | 5.78212 ± 0.01758 | 44.89 | 0.70 |
| AR | MSAR | T38 / T40 / T42 | 6,298,675 | 1.42882 ± 0.00243 | 5.68549 ± 0.02798 | 37.84 | 0.60 |

About 36.08 h elapsed from the first training start (20 Dec 2026 00:16 UTC) to the end of the last evaluation (21 Dec 2026 12:21 UTC). This includes pauses and publication between runs. It excludes preparation and the final release.

[Losses by checkpoint](../endpoints.md#language-modeling) · [Paired document intervals](../endpoints.md#paired-effects) · [Time and hardware](../compute.md#cost-of-completing-the-matrix)

## Progress and key results

**2026-12-21 17:02 UTC** · 45 of 45 active runs trained, 45 checked, 45 of 45 held-out evaluations complete. Saved 737,280 of 737,280 updates (100.00%). The active queue is complete. No further runs are scheduled. The continuation reuses the first test panels after scores became public.

**Test · In plain language** · On seeds 17, 29, 43, combining the two paths changed masked diffusion loss from 2.08164 to 2.04494 and autoregressive loss from 1.45639 to 1.43117 nats per token. Masked diffusion improved more, but the autoregressive hybrid still predicted the story endings better.

**Held-out question** · Masked minus autoregressive hybrid gain on held-out stories was +0.01148 nats per token (paired 95% document interval +0.00700 to +0.01609). The registered rule gives “consistent positive”. The masked gain alone was +0.03670. The difference was closest to zero on seed 43 (+0.00019).

**Test · Size of the difference** · Divide standard by hybrid perplexity in each family. Comparing those ratios for masked diffusion versus autoregression gives a relative difference of +1.15% (paired 95% document interval +0.70% to +1.62%). The preregistered practical reference is 1%.

**Test · How to read the results** · Lower loss in nats per token means more probability on the real continuation. The next comparisons use held-out TinyStories. Parentheses give paired 95% document intervals at fixed weights. A range spanning zero leaves the direction uncertain. Check the seeds for each comparison. Secondary intervals are descriptive.

**Test · Masked diffusion** · For seeds 17, 29, 43, mean hybrid loss was 0.03670 (+0.03306 to +0.04041) lower than standard residuals, 0.00393 (+0.00071 to +0.00708) higher than mHC alone (ranking changed across seeds), 0.01088 (+0.00761 to +0.01415) lower than AttnRes alone and 0.00604 (+0.00226 to +0.00987) lower than MSAR (ranking changed across seeds). The joint gain fell short of the sum of the separate gains by 0.02976 (+0.02535 to +0.03437).

**Test · Block diffusion** · For seeds 17, 29, 43, mean hybrid loss was 0.03878 (+0.03557 to +0.04206) lower than standard residuals, 0.00010 (−0.00283 to +0.00291) higher than mHC alone (ranking changed across seeds), 0.02176 (+0.01836 to +0.02514) lower than AttnRes alone and 0.01604 (+0.01257 to +0.01950) lower than MSAR. The joint gain fell short of the sum of the separate gains by 0.01712 (+0.01261 to +0.02158).

**Test · Autoregression** · For seeds 17, 29, 43, mean hybrid loss was 0.02523 (+0.02214 to +0.02844) lower than standard residuals, 0.00517 (+0.00230 to +0.00796) lower than mHC alone, 0.01424 (+0.01115 to +0.01735) lower than AttnRes alone and 0.00234 (−0.00095 to +0.00571) higher than MSAR (ranking changed across seeds). The joint gain fell short of the sum of the separate gains by 0.00581 (+0.00165 to +0.01005).

**Test · Interaction** · Subtract the separate gains from the joint gain in each family, then compare these differences. A negative value means less gain beyond addition for diffusion. On seeds 17, 29, 43, masked diffusion minus autoregression was −0.02394 (−0.03037 to −0.01769). On seeds 17, 29, 43, block diffusion minus autoregression was −0.01131 (−0.01734 to −0.00520).

**Test · FineWeb-Edu** · Positive favors the second design. Masked diffusion (seeds 17, 29, 43), standard − hybrid +0.16196, mHC − hybrid +0.03327 (mean ranking reversed from stories) (ranking changed across seeds), AttnRes − hybrid +0.08671, hybrid − MSAR −0.04922 (ranking changed across seeds). Block diffusion (seeds 17, 29, 43), standard − hybrid +0.04656, mHC − hybrid −0.00192 (ranking changed across seeds), AttnRes − hybrid +0.01205 (ranking changed across seeds), hybrid − MSAR −0.07511. Autoregression (seeds 17, 29, 43), standard − hybrid +0.12290, mHC − hybrid +0.00229 (ranking changed across seeds), AttnRes − hybrid +0.06469, hybrid − MSAR +0.09663.

**Test · Fact changes** · Across 45 evaluated models, both answers were correct for 48.4% to 82.8% of recall pairs. On two-fact questions, models scored 57.8% to 91.4% when just one candidate location appeared and 0.8% to 7.8% when both appeared. The pooled deduction controls scored 21.1% with independent guesses and 0.0% with the decisive fact hidden. Mentioning only the correct candidate allows a shortcut. These prompts cannot establish general reasoning ability.

**Test · Faster generation** · At batch size one, revealing four high-confidence positions per pass produced 3.13× to 3.99× as many tokens per second as revealing one. Reference loss rose for 30 of 30 diffusion models (change +0.78848 to +0.93979 nats per token on the fixed timing subset). The main score always reveals one position at a time from left to right.

**Latest held-out scores** · T30 (autoregression, mHC, seed 43) reached 1.43494 nats per token on TinyStories and 5.86083 on FineWeb-Edu. Both answers were correct for 67.6% of recall pairs and 37.9% of deduction pairs.

**What we see on validation** · On seeds 17, 29, 43, the masked hybrid had lower average loss on the reference continuations compared with the standard masked model. It processed 27% as many source tokens per second as that baseline during training updates. Whether it improved on mHC alone remains unclear. The combined gain fell short of adding the two separate gains.

**Published weights** · Replayed 45 of 45 trained checkpoints from Hugging Face. First-batch validation scores, top predictions and sampled text matched exactly for 45 of 45 replays.

**Browser verification** · Chromium and CPU PyTorch agreed on 135 of 135 top-token choices at the inspected positions. The generated tokens and reveal order matched in 45 of 45 greedy replies. This checks implementation agreement on a fixed prompt. It does not measure dialogue quality.

**Training overlap** · A post hoc check found 0 exact matches for 3,328 complete 32-token endings from validation, story test and web text across 305,135,616 eligible training positions (seeds 17, 29, 43). Shorter phrases and paraphrases can still overlap.

**Last completed training** · T30 (autoregression, mHC, seed 43) reached 1.39396 validation loss and 62.92% token accuracy in 31.6 active minutes. Updates averaged 92.3% GPU use and 0.87 CPU cores. Peaks in GiB were 0.87 for GPU tensors, 4.14 for the whole GPU, 0.93 for process RAM and 22.12 for system RAM.

**Time and cost** · 30.59 active hours across completed runs. Local GPU, $0 cloud rental. GPU energy during completed runs’ updates was about 1.638 kWh. Timed generation took 34.12 min within the evaluations and used an estimated 20.25 GPU Wh. This excludes scoring and warmups.

**Held-out timing** · Completed evaluations took 63.3 min excluding gaps.

**How to read validation** · Lower loss in nats per token is better. Parentheses give paired 95% intervals across repeatedly monitored stories. An interval spanning zero leaves the direction uncertain. These intervals exclude retraining uncertainty.

**Masked diffusion** · For seeds 17, 29, 43, mean hybrid loss was 0.03598 (+0.02508 to +0.04682) lower than standard residuals, 0.00504 (−0.00368 to +0.01339) higher than mHC alone (ranking changed across seeds), 0.01430 (+0.00514 to +0.02363) lower than AttnRes alone and 0.00550 (−0.00467 to +0.01582) lower than MSAR (ranking changed across seeds). The joint gain fell short of the sum of the separate gains by 0.02673 (+0.01370 to +0.03953).

**Block diffusion** · For seeds 17, 29, 43, mean hybrid loss was 0.02357 (+0.01413 to +0.03302) lower than standard residuals, 0.00611 (−0.00122 to +0.01356) higher than mHC alone (ranking changed across seeds), 0.01019 (+0.00141 to +0.01910) lower than AttnRes alone and 0.01532 (+0.00611 to +0.02444) lower than MSAR (ranking changed across seeds). The joint gain fell short of the sum of the separate gains by 0.01948 (+0.00740 to +0.03160).

**Autoregression** · For seeds 17, 29, 43, mean hybrid loss was 0.02562 (+0.01769 to +0.03362) lower than standard residuals, 0.00240 (−0.00531 to +0.01007) lower than mHC alone (ranking changed across seeds), 0.02187 (+0.01324 to +0.03073) lower than AttnRes alone and 0.00286 (−0.00617 to +0.01190) lower than MSAR (ranking changed across seeds). The joint gain fell short of the sum of the separate gains by 0.00135 (−0.01022 to +0.01283). The interaction changed sign across seeds.

**AttnRes alone** · Standard loss minus AttnRes loss on validation. Positive favors AttnRes. Masked diffusion (seeds 17, 29, 43) +0.02168 (+0.01089 to +0.03237). Block diffusion (seeds 17, 29, 43) +0.01337 (+0.00283 to +0.02395). Autoregression (seeds 17, 29, 43) +0.00375 (−0.00521 to +0.01262) (changed sign across seeds).

**Gain by objective** · On seeds 17, 29, 43, the masked gain minus the autoregressive gain was +0.01036 (−0.00292 to +0.02345) on validation. The direction is uncertain. The difference changed sign across seeds.

**Block comparison** · On seeds 17, 29, 43, the block gain minus the autoregressive gain was −0.00206 (−0.01462 to +0.01023) on validation. The direction is uncertain. The difference changed sign across seeds.

**Three-way interaction** · On seeds 17, 29, 43, the masked interaction minus the autoregressive interaction was −0.02538 (−0.04329 to −0.00745) on validation. The document interval is below zero.

**Block interaction** · On seeds 17, 29, 43, the block interaction minus the autoregressive interaction was −0.01813 (−0.03516 to −0.00108) on validation. The document interval is below zero.

[Progress and hardware](../progress.md) · [Model sizes](../parameters.md) · [Time assumptions](../compute.md) · [Paired validation scores](../validation-effects.md) · [All held-out results](../endpoints.md) · [Training overlap](../training-exposure.md) · [Browser verification](../browser-chat.md) · [Evaluation amendment](../amendments.md) · [First held-out review](../reviews/36-held-out-evidence.md) · [Completed matrix review](../reviews/38-completed-matrix.md) · [Independent audit](../reviews/42-independent-audit.md) · [Audit sensitivity tables](../audit-sensitivity.md)

### Held-out gains by objective

Values are mean held-out loss differences in nats per token. Parentheses count matched training seeds. Positive differences favor the second design. B is standard, M is mHC, A is AttnRes and J is the hybrid. S is the joint gain minus the sum of the two separate gains. The ASCII subset reuses web documents. Dashes mark missing comparisons. [Per-seed effects, 95% document intervals and controls](../endpoints.md)

| Panel | Objective | B − J | M − J | A − J | S | J − MSAR | A − MSAR |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TinyStories | Masked | +0.03670 (3) | −0.00393 (3) | +0.01088 (3) | −0.02976 (3) | −0.00604 (3) | +0.00484 (3) |
| TinyStories | Block | +0.03878 (3) | −0.00010 (3) | +0.02176 (3) | −0.01712 (3) | −0.01604 (3) | +0.00573 (3) |
| TinyStories | AR | +0.02523 (3) | +0.00517 (3) | +0.01424 (3) | −0.00581 (3) | +0.00234 (3) | +0.01658 (3) |
| FineWeb-Edu | Masked | +0.16196 (3) | +0.03327 (3) | +0.08671 (3) | −0.04199 (3) | −0.04922 (3) | +0.03749 (3) |
| FineWeb-Edu | Block | +0.04656 (3) | −0.00192 (3) | +0.01205 (3) | −0.03643 (3) | −0.07511 (3) | −0.06306 (3) |
| FineWeb-Edu | AR | +0.12290 (3) | +0.00229 (3) | +0.06469 (3) | −0.05592 (3) | +0.09663 (3) | +0.16131 (3) |
| FineWeb-Edu · ASCII | Masked | +0.13122 (3) | +0.01513 (3) | +0.06213 (3) | −0.05396 (3) | −0.03663 (3) | +0.02550 (3) |
| FineWeb-Edu · ASCII | Block | +0.01781 (3) | −0.02506 (3) | −0.01178 (3) | −0.05466 (3) | −0.04589 (3) | −0.05767 (3) |
| FineWeb-Edu · ASCII | AR | +0.12915 (3) | −0.01495 (3) | +0.03911 (3) | −0.10499 (3) | +0.10332 (3) | +0.14243 (3) |

![Held-out TinyStories differences by matched seed set with paired 95% document intervals](../../docs/figures/held-out.svg)

### Fact changes and generation speed

![Accuracy on both questions when the location or container changes, with generation speed ratios and loss differences](../../docs/figures/paired-controls.svg)

[All controls, paired intervals and generation settings](../endpoints.md) · [Why one subset permits a shortcut](../reviews/06-reasoning-cues.md)

### Remaining training by seed

| Seed | Trained | Tested | Postponed | Saved updates | Train min left | Training h left |
| --- | --- | --- | --- | --- | --- | --- |
| 17 | 15/15 | 15/15 | 0 | 245,760 | 0.0 | 0.00 |
| 29 | 15/15 | 15/15 | 0 | 245,760 | 0.0 | 0.00 |
| 43 | 15/15 | 15/15 | 0 | 245,760 | 0.0 | 0.00 |

### Cost of completing the matrix

| Models | Runs | Train h | Eval min | GPU % | VRAM | Device | CPU cores | RSS | RAM | GPU kWh |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| First set | 25 | 17.99 | 39.56 | 93.2 | 2.16 | 6.62 | 0.86 | 2.62 | 27.70 | 0.959 |
| Resumed | 20 | 12.60 | 23.69 | 93.8 | 2.16 | 6.33 | 0.85 | 2.47 | 27.56 | 0.679 |
| All | 45 | 30.59 | 63.25 | 93.5 | 2.16 | 6.62 | 0.85 | 2.62 | 27.70 | 1.638 |

The resumed runs completed seed 29 autoregression and all of seed 43. Training hours include validation. Evaluation starts after loading. Both exclude publication gaps. GPU use and CPU cores are averages weighted by update time. GPU energy covers updates only. Peaks in GiB cover tensors (VRAM), the whole GPU (Device), trainer memory (RSS) and system RAM.

### What did the hybrid gain and cost?

Arrows go from standard (B) to hybrid (J). Positive B − J means lower TinyStories test loss in nats per token. Active minutes include validation and checkpointing. Batch rates are total tokens/s for left-to-right GPU generation. Browser chat runs on the CPU. Timing depends on implementation, order and machine load.

| Family | Seed | B → J | Loss B | Loss J | Gain | Train min | Batch 1 | Batch 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Masked | 17 | T03 → T01 | 2.08660 | 2.03590 | +0.05070 | 13.3 → 47.8 | 1271.4 → 516.5 | 4781.4 → 1471.9 |
| Masked | 29 | T15 → T13 | 2.07806 | 2.04674 | +0.03132 | 12.8 → 45.6 | 1284.7 → 516.2 | 4759.6 → 1476.4 |
| Masked | 43 | T27 → T25 | 2.08026 | 2.05217 | +0.02809 | 12.5 → 45.1 | 1234.3 → 505.1 | 4510.9 → 1446.2 |
| Block | 17 | T10 → T09 | 1.87074 | 1.82291 | +0.04783 | 22.1 → 96.0 | 771.6 → 445.5 | 5465.6 → 2925.3 |
| Block | 29 | T22 → T21 | 1.87079 | 1.83451 | +0.03628 | 21.5 → 94.1 | 804.2 → 455.1 | 5643.5 → 2937.1 |
| Block | 43 | T34 → T33 | 1.87184 | 1.83959 | +0.03225 | 20.8 → 93.3 | 850.5 → 445.1 | 5778.8 → 2969.9 |
| AR | 17 | T02 → T08 | 1.45703 | 1.43482 | +0.02221 | 12.5 → 46.6 | 972.5 → 598.9 | 6300.2 → 3705.2 |
| AR | 29 | T14 → T20 | 1.45354 | 1.42797 | +0.02557 | 12.1 → 43.6 | 1001.7 → 596.6 | 7024.8 → 3631.4 |
| AR | 43 | T26 → T32 | 1.45861 | 1.43071 | +0.02790 | 12.4 → 44.4 | 1034.8 → 583.9 | 6517.8 → 3532.3 |

### Measured training time, hardware and energy

Minutes include validation and checkpointing during active training. An asterisk marks a saved partial run. GPU use and CPU cores are time averages during updates. Memory columns are peaks in GiB. VRAM covers allocated tensors and Device covers the whole GPU. Block MSAR runs (T43, T44, T45) trained with microbatch 8 × 8 accumulation (same 64-crop batch), whereas all other 42 runs used 16 × 4; peak VRAM scales with microbatch size and is not equal-batch comparable across those two settings. RSS sums resident memory for the training process and its children. The process can retain memory from earlier runs, so RSS cannot isolate the RAM required by a model. RAM covers the whole computer. GPU Wh estimates whole-device watt-hours during optimizer updates. It includes other GPU work and excludes CPU power, validation and idle time. A dash means no reading.

| Run | Seed | Family | Design | Min | GPU % | VRAM | Device | Cores | RSS | RAM | GPU Wh |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | 17 | Masked | Direct hybrid | 47.8 | 92.2 | 1.23 | 4.96 | 0.78 | 1.88 | 23.76 | 40.12 |
| T37 | 17 | Masked | MSAR | 40.2 | 93.2 | 0.72 | 4.53 | 0.95 | 1.98 | 25.52 | 35.06 |
| T03 | 17 | Masked | Standard | 13.3 | 85.1 | 0.40 | 4.22 | 0.94 | 0.84 | 24.55 | 10.76 |
| T05 | 17 | Masked | AttnRes | 25.0 | 90.8 | 0.72 | 4.39 | 0.95 | 1.65 | 25.69 | 21.15 |
| T07 | 17 | Masked | mHC | 32.4 | 91.9 | 0.87 | 5.02 | 0.91 | 1.88 | 25.55 | 27.71 |
| T09 | 17 | Block | Direct hybrid | 96.0 | 97.3 | 2.16 | 6.62 | 0.75 | 2.04 | 25.42 | 88.20 |
| T43 | 17 | Block | MSAR | 77.5 | 95.3 | 0.72 | 4.90 | 0.77 | 2.23 | 25.94 | 67.82 |
| T10 | 17 | Block | Standard | 22.1 | 87.1 | 0.60 | 4.87 | 0.94 | 0.96 | 27.01 | 18.63 |
| T11 | 17 | Block | AttnRes | 48.2 | 93.9 | 1.25 | 6.05 | 0.91 | 1.86 | 27.70 | 43.01 |
| T12 | 17 | Block | mHC | 65.9 | 94.3 | 1.50 | 5.95 | 0.81 | 2.03 | 27.31 | 59.51 |
| T08 | 17 | AR | Direct hybrid | 46.6 | 86.7 | 1.18 | 5.42 | 0.78 | 2.03 | 26.66 | 41.29 |
| T38 | 17 | AR | MSAR | 37.5 | 91.9 | 0.72 | 4.36 | 0.97 | 2.54 | 23.77 | 33.93 |
| T02 | 17 | AR | Standard | 12.5 | 80.6 | 0.40 | 4.06 | 0.97 | 1.84 | 23.65 | 10.86 |
| T04 | 17 | AR | AttnRes | 24.1 | 85.9 | 0.72 | 4.48 | 0.97 | 1.92 | 24.47 | 21.79 |
| T06 | 17 | AR | mHC | 31.2 | 89.5 | 0.87 | 4.48 | 0.95 | 2.02 | 25.10 | 28.16 |
| T13 | 29 | Masked | Direct hybrid | 45.6 | 93.4 | 1.18 | 4.05 | 0.82 | 1.83 | 21.62 | 39.80 |
| T39 | 29 | Masked | MSAR | 39.3 | 93.2 | 0.72 | 3.64 | 0.96 | 2.51 | 22.19 | 34.47 |
| T15 | 29 | Masked | Standard | 12.8 | 83.1 | 0.40 | 3.24 | 0.96 | 2.52 | 22.20 | 10.60 |
| T17 | 29 | Masked | AttnRes | 24.3 | 90.6 | 0.72 | 3.61 | 0.96 | 1.65 | 21.10 | 20.80 |
| T19 | 29 | Masked | mHC | 32.1 | 91.4 | 0.87 | 3.73 | 0.95 | 1.90 | 21.54 | 27.71 |
| T21 | 29 | Block | Direct hybrid | 94.1 | 97.0 | 2.16 | 5.21 | 0.77 | 2.53 | 23.33 | 85.94 |
| T44 | 29 | Block | MSAR | 75.9 | 96.2 | 0.68 | 3.72 | 0.80 | 2.58 | 23.50 | 69.44 |
| T22 | 29 | Block | Standard | 21.5 | 89.9 | 0.60 | 3.54 | 0.97 | 2.61 | 23.30 | 18.91 |
| T23 | 29 | Block | AttnRes | 48.0 | 95.4 | 1.25 | 4.24 | 0.97 | 2.61 | 23.28 | 43.56 |
| T24 | 29 | Block | mHC | 65.7 | 94.8 | 1.50 | 5.15 | 0.85 | 2.62 | 26.82 | 59.61 |
| T20 | 29 | AR | Direct hybrid | 43.6 | 94.4 | 1.18 | 4.22 | 0.78 | 2.03 | 24.85 | 39.67 |
| T40 | 29 | AR | MSAR | 38.0 | 93.5 | 0.72 | 3.79 | 0.94 | 2.16 | 25.21 | 34.44 |
| T14 | 29 | AR | Standard | 12.1 | 85.8 | 0.40 | 3.38 | 0.93 | 2.17 | 24.99 | 10.44 |
| T16 | 29 | AR | AttnRes | 23.2 | 92.5 | 0.72 | 3.75 | 0.93 | 2.19 | 25.15 | 20.75 |
| T18 | 29 | AR | mHC | 30.8 | 92.1 | 0.87 | 4.68 | 0.90 | 2.18 | 27.04 | 27.56 |
| T25 | 43 | Masked | Direct hybrid | 45.1 | 93.0 | 1.18 | 4.68 | 0.78 | 2.47 | 25.79 | 39.57 |
| T41 | 43 | Masked | MSAR | 38.4 | 93.9 | 0.72 | 4.49 | 0.95 | 0.67 | 24.30 | 33.87 |
| T27 | 43 | Masked | Standard | 12.5 | 84.7 | 0.40 | 4.11 | 0.94 | 0.55 | 24.15 | 10.45 |
| T29 | 43 | Masked | AttnRes | 24.1 | 91.0 | 0.72 | 5.05 | 0.95 | 0.56 | 24.28 | 20.92 |
| T31 | 43 | Masked | mHC | 31.8 | 90.1 | 0.87 | 4.98 | 0.87 | 0.56 | 25.48 | 27.45 |
| T33 | 43 | Block | Direct hybrid | 93.3 | 97.2 | 2.16 | 6.33 | 0.76 | 0.62 | 27.42 | 85.28 |
| T45 | 43 | Block | MSAR | 76.9 | 96.6 | 0.68 | 4.71 | 0.78 | 2.14 | 27.56 | 70.15 |
| T34 | 43 | Block | Standard | 20.8 | 91.8 | 0.60 | 4.48 | 0.95 | 0.64 | 21.89 | 18.58 |
| T35 | 43 | Block | AttnRes | 48.8 | 95.2 | 1.25 | 4.60 | 0.91 | 0.65 | 20.03 | 44.18 |
| T36 | 43 | Block | mHC | 66.8 | 95.8 | 1.50 | 4.79 | 0.81 | 0.64 | 20.36 | 61.47 |
| T32 | 43 | AR | Direct hybrid | 44.4 | 94.3 | 1.18 | 4.56 | 0.75 | 0.89 | 21.23 | 40.35 |
| T42 | 43 | AR | MSAR | 38.0 | 93.0 | 0.72 | 4.05 | 0.91 | 0.92 | 23.37 | 34.44 |
| T26 | 43 | AR | Standard | 12.4 | 85.7 | 0.40 | 3.65 | 0.89 | 0.94 | 21.77 | 10.62 |
| T28 | 43 | AR | AttnRes | 23.4 | 92.0 | 0.72 | 4.02 | 0.89 | 0.94 | 22.00 | 20.78 |
| T30 | 43 | AR | mHC | 31.6 | 92.3 | 0.87 | 4.14 | 0.87 | 0.93 | 22.12 | 28.24 |

### Measured held-out evaluation and generation

Eval min covers evaluation after loading weights. Gen s counts only synchronized generation batches, excluding warmups. GPU use and CPU cores are batch-duration-weighted sensor readings. Memory is in GiB. VRAM and Reserved are PyTorch peaks since the start of warmups. Device, process RSS and system RAM are sampled maxima. GPU Wh estimates whole-device energy during timed generation only. The estimates exclude scoring and setup times. The sensors can also reflect other processes and activity immediately before each batch. Diffusion runs time three reveal rules and AR times only one. Compare speeds at the same rule and batch size.

| Run | Eval min | Gen s | GPU % | VRAM | Reserved | Device | Cores | RSS | RAM | GPU Wh |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | 2.94 | 79.20 | 87.9 | 0.036 | 0.113 | 2.64 | 0.92 | 1.62 | 22.46 | 1.0174 |
| T37 | 2.21 | 57.39 | 82.2 | 0.035 | 0.137 | 2.66 | 0.91 | 1.71 | 22.59 | 0.6876 |
| T03 | 1.12 | 33.61 | 74.0 | 0.034 | 0.109 | 2.64 | 0.89 | 1.77 | 22.60 | 0.3632 |
| T05 | 1.68 | 45.47 | 80.3 | 0.034 | 0.111 | 2.64 | 0.90 | 1.39 | 22.21 | 0.5475 |
| T07 | 2.23 | 65.46 | 84.8 | 0.036 | 0.111 | 2.63 | 0.91 | 1.63 | 22.41 | 0.7907 |
| T09 | 2.11 | 78.23 | 80.9 | 0.042 | 0.234 | 2.77 | 0.86 | 1.78 | 22.97 | 0.6630 |
| T43 | 1.87 | 67.08 | 75.1 | 0.043 | 0.262 | 2.79 | 0.91 | 1.88 | 22.98 | 0.5457 |
| T10 | 1.22 | 46.72 | 63.8 | 0.041 | 0.232 | 2.77 | 0.93 | 1.89 | 23.63 | 0.3532 |
| T11 | 1.42 | 52.29 | 73.1 | 0.041 | 0.240 | 2.77 | 0.92 | 1.89 | 23.03 | 0.4188 |
| T12 | 1.80 | 67.02 | 80.3 | 0.042 | 0.227 | 2.76 | 0.89 | 1.89 | 22.69 | 0.5566 |
| T08 | 0.75 | 23.83 | 88.7 | 0.037 | 0.191 | 2.78 | 0.91 | 1.60 | 22.44 | 0.1821 |
| T38 | 0.69 | 20.28 | 82.0 | 0.038 | 0.217 | 2.75 | 0.91 | 1.81 | 22.68 | 0.1527 |
| T02 | 0.38 | 14.59 | 62.5 | 0.036 | 0.197 | 2.73 | 0.94 | 1.82 | 22.72 | 0.1044 |
| T04 | 0.46 | 16.48 | 71.3 | 0.036 | 0.201 | 2.72 | 0.93 | 1.41 | 22.22 | 0.1187 |
| T06 | 0.59 | 20.68 | 83.5 | 0.037 | 0.188 | 2.71 | 0.90 | 1.65 | 22.50 | 0.1545 |
| T13 | 2.89 | 78.41 | 88.7 | 0.036 | 0.113 | 2.67 | 0.93 | 1.76 | 22.90 | 1.0121 |
| T39 | 2.11 | 57.03 | 83.7 | 0.035 | 0.137 | 2.68 | 0.91 | 1.84 | 22.88 | 0.6993 |
| T15 | 1.10 | 32.92 | 74.2 | 0.034 | 0.109 | 2.64 | 0.90 | 1.85 | 23.71 | 0.3635 |
| T17 | 1.65 | 44.96 | 79.8 | 0.034 | 0.111 | 2.63 | 0.92 | 1.85 | 22.76 | 0.5499 |
| T19 | 2.19 | 64.54 | 85.4 | 0.036 | 0.111 | 2.64 | 0.92 | 1.86 | 22.80 | 0.7874 |
| T21 | 2.07 | 76.61 | 82.2 | 0.042 | 0.234 | 2.77 | 0.85 | 1.89 | 23.15 | 0.6569 |
| T44 | 1.73 | 63.78 | 79.7 | 0.043 | 0.262 | 2.81 | 0.90 | 1.90 | 23.73 | 0.5247 |
| T22 | 1.19 | 44.58 | 66.3 | 0.041 | 0.232 | 2.77 | 0.93 | 1.90 | 22.82 | 0.3384 |
| T23 | 1.38 | 50.91 | 75.6 | 0.041 | 0.240 | 2.79 | 0.91 | 1.90 | 24.89 | 0.4162 |
| T24 | 1.79 | 66.22 | 80.2 | 0.042 | 0.227 | 2.76 | 0.89 | 1.91 | 24.10 | 0.5475 |
| T20 | 0.66 | 23.98 | 87.9 | 0.037 | 0.191 | 3.12 | 0.96 | 0.94 | 21.64 | 0.1982 |
| T40 | 0.55 | 19.39 | 82.2 | 0.038 | 0.217 | 3.07 | 0.97 | 0.94 | 21.58 | 0.1569 |
| T14 | 0.37 | 14.02 | 66.1 | 0.036 | 0.197 | 3.05 | 0.97 | 0.95 | 21.44 | 0.1073 |
| T16 | 0.43 | 15.45 | 79.1 | 0.036 | 0.201 | 3.05 | 0.97 | 0.95 | 21.48 | 0.1227 |
| T18 | 0.56 | 20.31 | 83.8 | 0.037 | 0.188 | 3.04 | 0.98 | 0.96 | 21.75 | 0.1637 |
| T25 | 2.90 | 79.43 | 88.3 | 0.036 | 0.113 | 2.97 | 0.96 | 0.96 | 21.48 | 1.0406 |
| T41 | 2.18 | 58.79 | 84.5 | 0.035 | 0.137 | 2.99 | 0.97 | 0.96 | 21.43 | 0.7254 |
| T27 | 1.12 | 33.35 | 76.0 | 0.034 | 0.109 | 2.97 | 0.96 | 0.96 | 21.44 | 0.3753 |
| T29 | 1.72 | 47.75 | 83.9 | 0.034 | 0.111 | 2.97 | 0.95 | 0.96 | 21.21 | 0.5931 |
| T31 | 2.26 | 67.37 | 83.8 | 0.036 | 0.111 | 2.98 | 0.96 | 0.96 | 21.38 | 0.8337 |
| T33 | 2.09 | 77.72 | 85.4 | 0.042 | 0.234 | 3.08 | 0.90 | 0.96 | 21.42 | 0.6905 |
| T45 | 1.77 | 64.97 | 81.8 | 0.043 | 0.262 | 3.12 | 0.96 | 0.96 | 21.31 | 0.5562 |
| T34 | 1.12 | 41.38 | 73.5 | 0.041 | 0.232 | 3.08 | 0.97 | 0.96 | 21.27 | 0.3386 |
| T35 | 1.40 | 50.95 | 79.8 | 0.041 | 0.240 | 3.09 | 0.97 | 0.96 | 21.32 | 0.4363 |
| T36 | 1.88 | 69.73 | 81.5 | 0.042 | 0.227 | 3.08 | 0.95 | 0.99 | 21.85 | 0.6019 |
| T32 | 0.68 | 24.52 | 90.7 | 0.037 | 0.191 | 3.04 | 0.95 | 0.97 | 21.36 | 0.2033 |
| T42 | 0.56 | 19.76 | 88.5 | 0.038 | 0.217 | 3.08 | 0.95 | 0.96 | 21.41 | 0.1597 |
| T26 | 0.38 | 13.76 | 72.6 | 0.036 | 0.197 | 3.04 | 0.97 | 0.96 | 21.38 | 0.1054 |
| T28 | 0.45 | 15.67 | 80.4 | 0.036 | 0.201 | 3.13 | 0.96 | 0.96 | 21.53 | 0.1236 |
| T30 | 0.59 | 20.75 | 85.7 | 0.037 | 0.188 | 3.03 | 0.96 | 0.97 | 21.37 | 0.1661 |

Loss is the mean negative log probability of the hidden reference tokens. A pair counts as correct only when both answers follow the changed fact. A dash means unmeasured.

| Model · chat | Seed | Family | Residuals | Parameters | Update | Val. NLL ↓ | Val. acc. ↑ | Test NLL ↓ | Web NLL ↓ | Recall pair ↑ | Deduction pair ↑ | Source tok/s | Peak GiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [T01](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T01) | 17 | Masked | Direct hybrid | 6,547,464 | 16384 | 2.0030 | 52.5% | 2.0359 | 6.2731 | 54.7% | 36.7% | 53732 | 1.23 |
| [T37](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T37) | 17 | Masked | MSAR | 6,298,675 | 16384 | 1.9926 | 52.9% | 2.0286 | 6.3863 | 71.1% | 43.4% | 62060 | 0.72 |
| [T03](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T03) | 17 | Masked | Standard | 6,099,648 | 16384 | 2.0389 | 52.3% | 2.0866 | 6.4801 | 57.4% | 34.4% | 197146 | 0.40 |
| [T05](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T05) | 17 | Masked | AttnRes | 6,104,448 | 16384 | 2.0179 | 52.0% | 2.0551 | 6.3566 | 55.5% | 33.6% | 101975 | 0.72 |
| [T07](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T07) | 17 | Masked | mHC | 6,542,664 | 16384 | 2.0044 | 52.5% | 2.0441 | 6.3405 | 59.8% | 39.1% | 77878 | 0.87 |
| [T09](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T09) | 17 | Block | Direct hybrid | 6,547,464 | 16384 | 1.7903 | 56.4% | 1.8229 | 6.1504 | 57.4% | 41.0% | 24859 | 2.16 |
| [T43](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T43) | 17 | Block | MSAR | 6,298,675 | 16384 | 1.8097 | 56.1% | 1.8401 | 6.1668 | 68.4% | 36.3% | 32040 | 0.72 |
| [T10](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T10) | 17 | Block | Standard | 6,099,648 | 16384 | 1.8345 | 55.4% | 1.8707 | 6.1624 | 55.1% | 30.1% | 113654 | 0.60 |
| [T11](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T11) | 17 | Block | AttnRes | 6,104,448 | 16384 | 1.8052 | 55.5% | 1.8501 | 6.1730 | 54.3% | 35.5% | 50326 | 1.25 |
| [T12](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T12) | 17 | Block | mHC | 6,542,664 | 16384 | 1.7935 | 56.2% | 1.8303 | 6.1065 | 72.7% | 37.1% | 36589 | 1.50 |
| [T08](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T08) | 17 | AR | Direct hybrid | 6,547,464 | 16384 | 1.3943 | 63.5% | 1.4348 | 5.7766 | 60.5% | 41.4% | 51952 | 1.18 |
| [T38](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T38) | 17 | AR | MSAR | 6,298,675 | 16384 | 1.3883 | 63.6% | 1.4267 | 5.6967 | 72.3% | 34.8% | 64038 | 0.72 |
| [T02](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T02) | 17 | AR | Standard | 6,099,648 | 16384 | 1.4118 | 63.3% | 1.4570 | 5.8416 | 72.3% | 43.0% | 197831 | 0.40 |
| [T04](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T04) | 17 | AR | AttnRes | 6,104,448 | 16384 | 1.4136 | 62.6% | 1.4459 | 5.8111 | 66.8% | 39.1% | 99716 | 0.72 |
| [T06](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T06) | 17 | AR | mHC | 6,542,664 | 16384 | 1.3980 | 63.3% | 1.4409 | 5.7659 | 75.4% | 44.1% | 76929 | 0.87 |
| [T13](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T13) | 29 | Masked | Direct hybrid | 6,547,464 | 16384 | 2.0061 | 52.6% | 2.0467 | 6.2415 | 72.3% | 44.1% | 54691 | 1.18 |
| [T39](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T39) | 29 | Masked | MSAR | 6,298,675 | 16384 | 2.0402 | 51.4% | 2.0755 | 6.3090 | 71.1% | 39.1% | 63235 | 0.72 |
| [T15](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T15) | 29 | Masked | Standard | 6,099,648 | 16384 | 2.0534 | 51.4% | 2.0781 | 6.3951 | 73.4% | 36.3% | 202200 | 0.40 |
| [T17](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T17) | 29 | Masked | AttnRes | 6,104,448 | 16384 | 2.0221 | 52.4% | 2.0555 | 6.2817 | 48.4% | 30.1% | 104317 | 0.72 |
| [T19](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T19) | 29 | Masked | mHC | 6,542,664 | 16384 | 2.0080 | 52.3% | 2.0377 | 6.2191 | 76.6% | 43.4% | 78156 | 0.87 |
| [T21](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T21) | 29 | Block | Direct hybrid | 6,547,464 | 16384 | 1.8168 | 55.7% | 1.8345 | 6.1155 | 68.4% | 41.0% | 25461 | 2.16 |
| [T44](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T44) | 29 | Block | MSAR | 6,298,675 | 16384 | 1.8161 | 55.8% | 1.8454 | 6.2064 | 71.9% | 37.5% | 31449 | 0.68 |
| [T22](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T22) | 29 | Block | Standard | 6,099,648 | 16384 | 1.8331 | 55.4% | 1.8708 | 6.1203 | 70.7% | 33.6% | 114137 | 0.60 |
| [T23](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T23) | 29 | Block | AttnRes | 6,104,448 | 16384 | 1.8242 | 55.3% | 1.8526 | 6.0713 | 78.5% | 40.6% | 50131 | 1.25 |
| [T24](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T24) | 29 | Block | mHC | 6,542,664 | 16384 | 1.8001 | 55.9% | 1.8371 | 6.1023 | 78.5% | 35.9% | 36621 | 1.50 |
| [T20](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T20) | 29 | AR | Direct hybrid | 6,547,464 | 16384 | 1.3942 | 63.0% | 1.4280 | 5.7680 | 76.6% | 47.3% | 54822 | 1.18 |
| [T40](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T40) | 29 | AR | MSAR | 6,298,675 | 16384 | 1.3949 | 63.2% | 1.4283 | 5.7062 | 81.6% | 40.6% | 63232 | 0.72 |
| [T14](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T14) | 29 | AR | Standard | 6,099,648 | 16384 | 1.4147 | 62.8% | 1.4535 | 5.9612 | 73.4% | 46.5% | 205531 | 0.40 |
| [T16](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T16) | 29 | AR | AttnRes | 6,104,448 | 16384 | 1.4069 | 62.6% | 1.4410 | 5.8591 | 71.9% | 43.8% | 104578 | 0.72 |
| [T18](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T18) | 29 | AR | mHC | 6,542,664 | 16384 | 1.3868 | 63.2% | 1.4331 | 5.7266 | 68.4% | 45.3% | 78319 | 0.87 |
| [T25](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T25) | 43 | Masked | Direct hybrid | 6,547,464 | 16384 | 2.0216 | 51.7% | 2.0522 | 6.3245 | 79.7% | 43.8% | 55040 | 1.18 |
| [T41](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T41) | 43 | Masked | MSAR | 6,298,675 | 16384 | 2.0145 | 51.8% | 2.0488 | 6.2916 | 66.0% | 35.5% | 64416 | 0.72 |
| [T27](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T27) | 43 | Masked | Standard | 6,099,648 | 16384 | 2.0464 | 51.3% | 2.0803 | 6.4498 | 78.9% | 44.1% | 205719 | 0.40 |
| [T29](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T29) | 43 | Masked | AttnRes | 6,104,448 | 16384 | 2.0336 | 51.5% | 2.0569 | 6.4610 | 63.7% | 37.9% | 103999 | 0.72 |
| [T31](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T31) | 43 | Masked | mHC | 6,542,664 | 16384 | 2.0032 | 51.9% | 2.0412 | 6.3794 | 72.7% | 42.6% | 78687 | 0.87 |
| [T33](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T33) | 43 | Block | Direct hybrid | 6,547,464 | 16384 | 1.8061 | 55.7% | 1.8396 | 6.1410 | 82.8% | 41.4% | 25684 | 2.16 |
| [T45](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T45) | 43 | Block | MSAR | 6,298,675 | 16384 | 1.8333 | 55.3% | 1.8596 | 6.2590 | 65.6% | 34.8% | 31145 | 0.68 |
| [T34](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T34) | 43 | Block | Standard | 6,099,648 | 16384 | 1.8162 | 56.0% | 1.8718 | 6.2638 | 67.6% | 34.4% | 116789 | 0.60 |
| [T35](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T35) | 43 | Block | AttnRes | 6,104,448 | 16384 | 1.8144 | 55.5% | 1.8596 | 6.1987 | 72.3% | 36.7% | 49368 | 1.25 |
| [T36](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T36) | 43 | Block | mHC | 6,542,664 | 16384 | 1.8012 | 56.2% | 1.8293 | 6.1922 | 66.0% | 33.2% | 35768 | 1.50 |
| [T32](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T32) | 43 | AR | Direct hybrid | 6,547,464 | 16384 | 1.3831 | 63.3% | 1.4307 | 5.8018 | 60.5% | 35.9% | 53916 | 1.18 |
| [T42](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T42) | 43 | AR | MSAR | 6,298,675 | 16384 | 1.3970 | 63.7% | 1.4315 | 5.6537 | 72.3% | 39.8% | 63229 | 0.72 |
| [T26](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T26) | 43 | AR | Standard | 6,099,648 | 16384 | 1.4219 | 62.9% | 1.4586 | 5.9123 | 58.2% | 40.6% | 202113 | 0.40 |
| [T28](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T28) | 43 | AR | AttnRes | 6,104,448 | 16384 | 1.4167 | 62.8% | 1.4493 | 5.8702 | 69.5% | 40.6% | 104224 | 0.72 |
| [T30](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T30) | 43 | AR | mHC | 6,542,664 | 16384 | 1.3940 | 62.9% | 1.4349 | 5.8608 | 67.6% | 37.9% | 76591 | 0.87 |

- [T01 · Masked · Direct hybrid · seed 17](T01/experiment.md) · [Observations](T01/learnings.md)
- [T37 · Masked · MSAR · seed 17](T37/experiment.md) · [Observations](T37/learnings.md)
- [T03 · Masked · Standard · seed 17](T03/experiment.md) · [Observations](T03/learnings.md)
- [T05 · Masked · AttnRes · seed 17](T05/experiment.md) · [Observations](T05/learnings.md)
- [T07 · Masked · mHC · seed 17](T07/experiment.md) · [Observations](T07/learnings.md)
- [T09 · Block · Direct hybrid · seed 17](T09/experiment.md) · [Observations](T09/learnings.md)
- [T43 · Block · MSAR · seed 17](T43/experiment.md) · [Observations](T43/learnings.md)
- [T10 · Block · Standard · seed 17](T10/experiment.md) · [Observations](T10/learnings.md)
- [T11 · Block · AttnRes · seed 17](T11/experiment.md) · [Observations](T11/learnings.md)
- [T12 · Block · mHC · seed 17](T12/experiment.md) · [Observations](T12/learnings.md)
- [T08 · AR · Direct hybrid · seed 17](T08/experiment.md) · [Observations](T08/learnings.md)
- [T38 · AR · MSAR · seed 17](T38/experiment.md) · [Observations](T38/learnings.md)
- [T02 · AR · Standard · seed 17](T02/experiment.md) · [Observations](T02/learnings.md)
- [T04 · AR · AttnRes · seed 17](T04/experiment.md) · [Observations](T04/learnings.md)
- [T06 · AR · mHC · seed 17](T06/experiment.md) · [Observations](T06/learnings.md)
- [T13 · Masked · Direct hybrid · seed 29](T13/experiment.md) · [Observations](T13/learnings.md)
- [T39 · Masked · MSAR · seed 29](T39/experiment.md) · [Observations](T39/learnings.md)
- [T15 · Masked · Standard · seed 29](T15/experiment.md) · [Observations](T15/learnings.md)
- [T17 · Masked · AttnRes · seed 29](T17/experiment.md) · [Observations](T17/learnings.md)
- [T19 · Masked · mHC · seed 29](T19/experiment.md) · [Observations](T19/learnings.md)
- [T21 · Block · Direct hybrid · seed 29](T21/experiment.md) · [Observations](T21/learnings.md)
- [T44 · Block · MSAR · seed 29](T44/experiment.md) · [Observations](T44/learnings.md)
- [T22 · Block · Standard · seed 29](T22/experiment.md) · [Observations](T22/learnings.md)
- [T23 · Block · AttnRes · seed 29](T23/experiment.md) · [Observations](T23/learnings.md)
- [T24 · Block · mHC · seed 29](T24/experiment.md) · [Observations](T24/learnings.md)
- [T20 · AR · Direct hybrid · seed 29](T20/experiment.md) · [Observations](T20/learnings.md)
- [T40 · AR · MSAR · seed 29](T40/experiment.md) · [Observations](T40/learnings.md)
- [T14 · AR · Standard · seed 29](T14/experiment.md) · [Observations](T14/learnings.md)
- [T16 · AR · AttnRes · seed 29](T16/experiment.md) · [Observations](T16/learnings.md)
- [T18 · AR · mHC · seed 29](T18/experiment.md) · [Observations](T18/learnings.md)
- [T25 · Masked · Direct hybrid · seed 43](T25/experiment.md) · [Observations](T25/learnings.md)
- [T41 · Masked · MSAR · seed 43](T41/experiment.md) · [Observations](T41/learnings.md)
- [T27 · Masked · Standard · seed 43](T27/experiment.md) · [Observations](T27/learnings.md)
- [T29 · Masked · AttnRes · seed 43](T29/experiment.md) · [Observations](T29/learnings.md)
- [T31 · Masked · mHC · seed 43](T31/experiment.md) · [Observations](T31/learnings.md)
- [T33 · Block · Direct hybrid · seed 43](T33/experiment.md) · [Observations](T33/learnings.md)
- [T45 · Block · MSAR · seed 43](T45/experiment.md) · [Observations](T45/learnings.md)
- [T34 · Block · Standard · seed 43](T34/experiment.md) · [Observations](T34/learnings.md)
- [T35 · Block · AttnRes · seed 43](T35/experiment.md) · [Observations](T35/learnings.md)
- [T36 · Block · mHC · seed 43](T36/experiment.md) · [Observations](T36/learnings.md)
- [T32 · AR · Direct hybrid · seed 43](T32/experiment.md) · [Observations](T32/learnings.md)
- [T42 · AR · MSAR · seed 43](T42/experiment.md) · [Observations](T42/learnings.md)
- [T26 · AR · Standard · seed 43](T26/experiment.md) · [Observations](T26/learnings.md)
- [T28 · AR · AttnRes · seed 43](T28/experiment.md) · [Observations](T28/learnings.md)
- [T30 · AR · mHC · seed 43](T30/experiment.md) · [Observations](T30/learnings.md)

[Eight core combinations](../combinations.md) · [Schedule](../runs.md) · [Hyperparameters and objectives](../architecture.md) · [Data](../../results/data/manifest.json)
