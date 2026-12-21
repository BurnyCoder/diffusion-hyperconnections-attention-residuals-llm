# Research progress

Snapshot 2026-12-21T04:04:30.158+00:00. [Local monitor](http://127.0.0.1:8765/) · [Published explorer](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/)

The [first analysis](../results/first-wave/analysis.json) was available before the researcher requested [all remaining runs](amendments.md#completing-the-registered-matrix-after-seeing-test-scores). The same panels are reused. The joint estimate is conditional on the trained checkpoints.

**2026-12-21 04:04 UTC** · **35/45 trained** · **25/45 evaluated** · 78.67% of training updates saved

First unfinished model is **T33**, block diffusion with Direct hybrid (seed 43). The saved checkpoint covers 6,554 of 16,384 updates. Estimated time remaining with typical gaps is **8.13 h** (7.40 h training and 44 min evaluation). This excludes new interruptions and final review.

| Objective | Trained | Tested | Validation gain | Story test gain |
| --- | --- | --- | --- | --- |
| Masked diffusion | 15/15 | 10/15 | +0.03598 (3) | +0.04101 (2) |
| Block diffusion | 10/15 | 10/15 | +0.03027 (2) | +0.04205 (2) |
| Autoregression | 10/15 | 5/15 | +0.01900 (2) | +0.02221 (1) |
| Masked minus autoregressive gain | — | — | +0.02256 (2) | +0.02849 (1) |

Gain is standard loss minus hybrid loss in nats per token. Positive values mean the hybrid predicted better. Parentheses count paired seeds. The last row compares the two gains on matching seeds only. Validation tracks training. The decision uses the story test.

## Progress and key results

**2026-12-21 04:04 UTC** · 35 of 45 active runs trained, 35 checked, 25 of 45 held-out evaluations complete. Saved 579,994 of 737,280 updates (78.67%). The continuation reuses the first test panels after scores became public.

**Test · In plain language** · On seed 17, combining the two paths changed masked diffusion loss from 2.08660 to 2.03590 and autoregressive loss from 1.45703 to 1.43482 nats per token. Masked diffusion improved more, but the autoregressive hybrid still predicted the story endings better.

**Held-out question** · Masked minus autoregressive hybrid gain on held-out stories was +0.02849 nats per token (paired 95% document interval +0.02092 to +0.03618). With 1 of 3 matched seeds the primary decision is unresolved.

**Test · Size of the difference** · Divide standard by hybrid perplexity in each family. Comparing those ratios for masked diffusion versus autoregression gives a relative difference of +2.89% (paired 95% document interval +2.11% to +3.68%). The preregistered practical reference is 1%.

**Test · How to read the results** · Lower loss in nats per token means more probability on the real continuation. The next comparisons use held-out TinyStories. Parentheses give paired 95% document intervals at fixed weights. A range spanning zero leaves the direction uncertain. Check the seeds for each comparison. Secondary intervals are descriptive.

**Test · Masked diffusion** · For seeds 17, 29, mean hybrid loss was 0.04101 (+0.03664 to +0.04536) lower than standard residuals, 0.00040 (−0.00347 to +0.00437) higher than mHC alone (ranking changed across seeds), 0.01395 (+0.00986 to +0.01799) lower than AttnRes alone and 0.01075 (+0.00610 to +0.01545) lower than MSAR (ranking changed across seeds). The joint gain fell short of the sum of the separate gains by 0.02747 (+0.02214 to +0.03291).

**Test · Block diffusion** · For seeds 17, 29, mean hybrid loss was 0.04205 (+0.03826 to +0.04588) lower than standard residuals, 0.00501 (+0.00168 to +0.00844) lower than mHC alone, 0.02263 (+0.01876 to +0.02652) lower than AttnRes alone and 0.01402 (+0.01007 to +0.01820) lower than MSAR. The joint gain fell short of the sum of the separate gains by 0.01441 (+0.00910 to +0.01949).

**Test · Autoregression** · For seed 17, mean hybrid loss was 0.02221 (+0.01716 to +0.02723) lower than standard residuals, 0.00611 (+0.00131 to +0.01078) lower than mHC alone, 0.01109 (+0.00571 to +0.01652) lower than AttnRes alone and 0.00815 (+0.00233 to +0.01387) higher than MSAR. The joint gain fell short of the sum of the separate gains by 0.00500 (−0.00213 to +0.01223).

**Test · Interaction** · Subtract the separate gains from the joint gain in each family, then compare these differences. A negative value means less gain beyond addition for diffusion. On seed 17, masked diffusion minus autoregression was −0.01829 (−0.02866 to −0.00789). On seed 17, block diffusion minus autoregression was −0.00827 (−0.01824 to +0.00176). The direction is uncertain.

**Test · FineWeb-Edu** · Positive favors the second design. Masked diffusion (seeds 17, 29), standard − hybrid +0.18030, mHC − hybrid +0.02245 (mean ranking reversed from stories) (ranking changed across seeds), AttnRes − hybrid +0.06182, hybrid − MSAR −0.09029. Block diffusion (seeds 17, 29), standard − hybrid +0.00843, mHC − hybrid −0.02853 (mean ranking reversed from stories), AttnRes − hybrid −0.01078 (mean ranking reversed from stories) (ranking changed across seeds), hybrid − MSAR −0.05364. Autoregression (seed 17), standard − hybrid +0.06494, mHC − hybrid −0.01076 (mean ranking reversed from stories), AttnRes − hybrid +0.03447, hybrid − MSAR +0.07995.

**Test · Fact changes** · Across 25 evaluated models, both answers were correct for 48.4% to 78.5% of recall pairs. On two-fact questions, models scored 57.8% to 84.4% when just one candidate location appeared and 0.8% to 7.8% when both appeared. The pooled deduction controls scored 21.1% with independent guesses and 0.0% with the decisive fact hidden. Mentioning only the correct candidate allows a shortcut. These prompts cannot establish general reasoning ability.

**Test · Faster generation** · At batch size one, revealing four high-confidence positions per pass produced 3.13× to 3.99× as many tokens per second as revealing one. Reference loss rose for 20 of 20 diffusion models (change +0.78848 to +0.93336 nats per token on the fixed timing subset). The main score always reveals one position at a time from left to right.

**Latest held-out scores** · T24 (block diffusion, mHC, seed 29) reached 1.83712 nats per token on TinyStories and 6.10231 on FineWeb-Edu. Both answers were correct for 78.5% of recall pairs and 35.9% of deduction pairs.

**What we see on validation** · On seeds 17, 29, 43, the masked hybrid had lower average loss on the reference continuations compared with the standard masked model. It processed 27% as many source tokens per second as that baseline during training updates. Whether it improved on mHC alone remains unclear. The combined gain fell short of adding the two separate gains.

**Published weights** · Replayed 35 of 35 trained checkpoints from Hugging Face. First-batch validation scores, top predictions and sampled text matched exactly for 35 of 35 replays.

**Training overlap** · A post hoc check found 0 exact matches for 3,328 complete 32-token endings from validation, story test and web text across 305,135,616 eligible training positions (seeds 17, 29, 43). Shorter phrases and paraphrases can still overlap.

**First unfinished training run** · T33 (block diffusion, Direct hybrid, seed 43) has 6,554 saved updates. At update 6,554, validation loss was 2.10866 and token accuracy was 50.63%. Estimated training left for this run is 57.0 minutes. Updates averaged 97.7% GPU use and 0.74 CPU cores. Peaks in GiB were 2.16 for GPU tensors, 6.33 for the whole GPU, 0.62 for process RAM and 26.89 for system RAM. Next in order is T45 (block diffusion, MSAR, seed 43).

**Last completed training** · T31 (masked diffusion, mHC, seed 43) reached 2.00322 validation loss and 51.94% token accuracy in 31.8 active minutes. Updates averaged 90.1% GPU use and 0.87 CPU cores. Peaks in GiB were 0.87 for GPU tensors, 4.98 for the whole GPU, 0.56 for process RAM and 25.48 for system RAM.

**Time and cost** · 22.99 active hours across completed runs. Local GPU, $0 cloud rental. GPU energy during completed runs’ updates was about 1.224 kWh. Partial runs add about 0.034 kWh through their saved steps. Matched runs suggest about 0.377 kWh for remaining updates. Timed generation took 21.14 min within the evaluations and used an estimated 12.55 GPU Wh. This excludes scoring and warmups.

**Held-out timing** · Completed evaluations took 39.6 min excluding gaps. About 24.1 min of evaluation remain using matched times for 20 of 20 jobs and planned minutes for the rest. With typical gaps this is 0.73 h from the next evaluation start.

**Time remaining** · About 7.0 h of active training remain. Including the median 2.8 min between runs gives about 7.4 h to the last training export. The original evaluation allowance is 16.7 h. Do not add it to the matched forecast. Final review takes additional time.

**How to read validation** · Lower loss in nats per token is better. Parentheses give paired 95% intervals across repeatedly monitored stories. An interval spanning zero leaves the direction uncertain. These intervals exclude retraining uncertainty.

**Masked diffusion** · For seeds 17, 29, 43, mean hybrid loss was 0.03598 (+0.02508 to +0.04682) lower than standard residuals, 0.00504 (−0.00368 to +0.01339) higher than mHC alone (ranking changed across seeds), 0.01430 (+0.00514 to +0.02363) lower than AttnRes alone and 0.00550 (−0.00467 to +0.01582) lower than MSAR (ranking changed across seeds). The joint gain fell short of the sum of the separate gains by 0.02673 (+0.01370 to +0.03953).

**Block diffusion** · For seeds 17, 29, mean hybrid loss was 0.03027 (+0.01922 to +0.04149) lower than standard residuals, 0.00674 (−0.00253 to +0.01599) higher than mHC alone (ranking changed across seeds), 0.01115 (+0.00103 to +0.02110) lower than AttnRes alone and 0.00937 (−0.00138 to +0.01992) lower than MSAR (ranking changed across seeds). The joint gain fell short of the sum of the separate gains by 0.02587 (+0.01156 to +0.04054).

**Autoregression** · For seeds 17, 29, mean hybrid loss was 0.01900 (+0.00971 to +0.02811) lower than standard residuals, 0.00185 (−0.00741 to +0.01112) higher than mHC alone (ranking changed across seeds), 0.01600 (+0.00593 to +0.02653) lower than AttnRes alone and 0.00266 (−0.00811 to +0.01351) higher than MSAR (ranking changed across seeds). The joint gain fell short of the sum of the separate gains by 0.00485 (−0.00921 to +0.01884). The interaction changed sign across seeds.

**AttnRes alone** · Standard loss minus AttnRes loss on validation. Positive favors AttnRes. Masked diffusion (seeds 17, 29, 43) +0.02168 (+0.01089 to +0.03237). Block diffusion (seeds 17, 29) +0.01912 (+0.00721 to +0.03115). Autoregression (seeds 17, 29) +0.00300 (−0.00739 to +0.01362) (changed sign across seeds).

**Gain by objective** · On seeds 17, 29, the masked gain minus the autoregressive gain was +0.02256 (+0.00687 to +0.03841) on validation. The document interval is above zero.

**Block comparison** · On seeds 17, 29, the block gain minus the autoregressive gain was +0.01127 (−0.00337 to +0.02604) on validation. The direction is uncertain. The difference changed sign across seeds.

**Three-way interaction** · On seeds 17, 29, the masked interaction minus the autoregressive interaction was −0.01962 (−0.04041 to +0.00140) on validation. The direction is uncertain.

**Block interaction** · On seeds 17, 29, the block interaction minus the autoregressive interaction was −0.02102 (−0.04154 to −0.00095) on validation. The document interval is below zero.

[Progress and hardware](progress.md) · [Model sizes](parameters.md) · [Time assumptions](compute.md) · [Paired validation scores](validation-effects.md) · [All held-out results](endpoints.md) · [Training overlap](training-exposure.md) · [Evaluation amendment](amendments.md) · [Held-out review](reviews/36-held-out-evidence.md)

### Held-out gains by objective

Values are mean held-out loss differences in nats per token. Parentheses count matched training seeds. Positive differences favor the second design. B is standard, M is mHC, A is AttnRes and J is the hybrid. S is the joint gain minus the sum of the two separate gains. The ASCII subset reuses web documents. Dashes mark missing comparisons. [Per-seed effects, 95% document intervals and controls](endpoints.md)

| Panel | Objective | B − J | M − J | A − J | S | J − MSAR | A − MSAR |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TinyStories | Masked | +0.04101 (2) | −0.00040 (2) | +0.01395 (2) | −0.02747 (2) | −0.01075 (2) | +0.00320 (2) |
| TinyStories | Block | +0.04205 (2) | +0.00501 (2) | +0.02263 (2) | −0.01441 (2) | −0.01402 (2) | +0.00861 (2) |
| TinyStories | AR | +0.02221 (1) | +0.00611 (1) | +0.01109 (1) | −0.00500 (1) | +0.00815 (1) | +0.01924 (1) |
| FineWeb-Edu | Masked | +0.18030 (2) | +0.02245 (2) | +0.06182 (2) | −0.09604 (2) | −0.09029 (2) | −0.02847 (2) |
| FineWeb-Edu | Block | +0.00843 (2) | −0.02853 (2) | −0.01078 (2) | −0.04774 (2) | −0.05364 (2) | −0.06442 (2) |
| FineWeb-Edu | AR | +0.06494 (1) | −0.01076 (1) | +0.03447 (1) | −0.04123 (1) | +0.07995 (1) | +0.11443 (1) |
| FineWeb-Edu · ASCII | Masked | +0.13592 (2) | +0.00506 (2) | +0.03666 (2) | −0.09420 (2) | −0.06251 (2) | −0.02585 (2) |
| FineWeb-Edu · ASCII | Block | −0.02032 (2) | −0.06088 (2) | −0.02581 (2) | −0.06637 (2) | −0.01460 (2) | −0.04042 (2) |
| FineWeb-Edu · ASCII | AR | +0.10371 (1) | −0.02555 (1) | +0.01797 (1) | −0.11129 (1) | +0.10750 (1) | +0.12547 (1) |

![Held-out TinyStories differences by matched seed set with paired 95% document intervals](../docs/figures/held-out.svg)

### Fact changes and generation speed

![Accuracy on both questions when the location or container changes, with generation speed ratios and loss differences](../docs/figures/paired-controls.svg)

[All controls, paired intervals and generation settings](endpoints.md) · [Why one subset permits a shortcut](reviews/06-reasoning-cues.md)

### Remaining training by seed

| Seed | Trained | Tested | Postponed | Saved updates | Train min left | Training h left |
| --- | --- | --- | --- | --- | --- | --- |
| 17 | 15/15 | 15/15 | 0 | 245,760 | 0.0 | 0.00 |
| 29 | 15/15 | 10/15 | 0 | 245,760 | 0.0 | 0.00 |
| 43 | 5/15 | 0/15 | 0 | 88,474 | 419.3 | 6.99 |

## Model sizes

A parameter is a number the model can learn. Each row gives the count for **one model**. The same design has the same size across masked diffusion, block diffusion, autoregression and all seeds. Each run trains its own weights.

| Residual design | Parameters | Extra vs. standard | Increase |
| --- | --- | --- | --- |
| Standard | 6,099,648 | 0 | Baseline |
| AttnRes | 6,104,448 | +4,800 | +0.08% |
| MSAR | 6,298,675 | +199,027 | +3.26% |
| mHC | 6,542,664 | +443,016 | +7.26% |
| Direct hybrid | 6,547,464 | +447,816 | +7.34% |

The hybrid has more parameters than the standard model, so a gain could reflect the extra capacity as well as how the model uses it. [How we counted tied weights](parameters.md) · [Run order](runs.md)

## Scheduling assumptions

The [pilot](../results/pilot/P01/timing.json) measured 166.2 ms at the 90th percentile. The [locked schedule](../results/schedule.json) uses 16,384 updates and 134,217,728 source tokens per run. The initial projection including overhead was 108.05 hours.

Using observed active time for completed runs of the same family and residual design when available, the remaining training estimate is **419.3 minutes (6.99 h)**. Other rows retain the pilot estimate. This scales partial rows by their remaining update fraction. Add a separate allowance of 1000.0 minutes (16.67 h) for evaluations still pending. Publication, restarts and review take additional time. No run count or token budget is changed by this estimate.

The sum of planning allowances for unfinished training and evaluations is 1794.1 minutes (29.90 hours), excluding shared work. This is a scenario, with complete allowances retained for partially finished rows. The runner proceeds after checkpoint and publication checks. The local dashboard refreshes every four seconds.

One local GPU. Cloud rental is $0. Electricity and network costs are unmeasured. Device activity, memory, temperature and power include other processes. Allocation measures live tensors and reservation includes the PyTorch cache. Memory columns are measured peaks. CPU reports process-tree logical cores. RSS is resident system memory. See [method notes](standardized-methods-review.md) and [raw records](../results/).

### Estimates for unfinished training runs

The table uses completed runs of the same objective and design as a guide. Training minutes cover remaining updates. Evaluation minutes cover the whole model. Hardware columns give mean GPU utilization and CPU cores, and the highest observed memory use in GiB among the listed runs. The device and system columns include other processes. These are historical readings. A dash means no matching measurement.

| Run | Seed | Family | Design | Earlier runs | Train min left | Eval min | GPU % | Tensor VRAM | Device VRAM | CPU cores | Process RAM | System RAM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T33 | 43 | Block | Direct hybrid | T09, T21 | 57.0 | 2.1 | 97.2 | 2.16 | 6.62 | 0.76 | 2.53 | 25.42 |
| T45 | 43 | Block | MSAR | T43, T44 | 76.7 | 1.8 | 95.8 | 0.72 | 4.90 | 0.79 | 2.58 | 25.94 |
| T34 | 43 | Block | Standard | T10, T22 | 21.8 | 1.2 | 88.5 | 0.60 | 4.87 | 0.95 | 2.61 | 27.01 |
| T35 | 43 | Block | AttnRes | T11, T23 | 48.1 | 1.4 | 94.7 | 1.25 | 6.05 | 0.94 | 2.61 | 27.70 |
| T36 | 43 | Block | mHC | T12, T24 | 65.8 | 1.8 | 94.6 | 1.50 | 5.95 | 0.83 | 2.62 | 27.31 |
| T32 | 43 | AR | Direct hybrid | T08, T20 | 45.1 | 0.7 | 90.5 | 1.18 | 5.42 | 0.78 | 2.03 | 26.66 |
| T42 | 43 | AR | MSAR | T38, T40 | 37.7 | 0.7 | 92.7 | 0.72 | 4.36 | 0.96 | 2.54 | 25.21 |
| T26 | 43 | AR | Standard | T02, T14 | 12.3 | 0.4 | 83.2 | 0.40 | 4.06 | 0.95 | 2.17 | 24.99 |
| T28 | 43 | AR | AttnRes | T04, T16 | 23.7 | 0.5 | 89.2 | 0.72 | 4.48 | 0.95 | 2.19 | 25.15 |
| T30 | 43 | AR | mHC | T06, T18 | 31.0 | 0.6 | 90.8 | 0.87 | 4.68 | 0.93 | 2.18 | 27.04 |

## Processed examples and elapsed time

Update time covers synchronized optimizer steps. Active time includes validation and checkpoint intervals on the retained trajectory. Wall time runs from the initial training state to final weight export, including interruptions. It excludes initial construction, final archiving, diagnostics and publication. Block diffusion processes clean and noisy copies of the same source. Only corrupted positions supply diffusion targets. See [interruption records](amendments.md).

| Run | Parameters | Source tokens | Processed tokens | Prediction targets | Update min | Active min | Wall min |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | 6,547,464 | 134217728 | 134217728 | 67577983 | 41.63 | 47.77 | 52.31 |
| T37 | 6,298,675 | 134217728 | 134217728 | 67577983 | 36.05 | 40.16 | 40.35 |
| T03 | 6,099,648 | 134217728 | 134217728 | 67577983 | 11.35 | 13.30 | 13.33 |
| T05 | 6,104,448 | 134217728 | 134217728 | 67577983 | 21.94 | 24.95 | 25.01 |
| T07 | 6,542,664 | 134217728 | 134217728 | 67577983 | 28.72 | 32.37 | 32.43 |
| T09 | 6,547,464 | 134217728 | 268435456 | 71312329 | 89.99 | 96.04 | 96.13 |
| T43 | 6,298,675 | 134217728 | 268435456 | 71312329 | 69.82 | 77.50 | 85.80 |
| T10 | 6,099,648 | 134217728 | 268435456 | 71312329 | 19.68 | 22.10 | 22.12 |
| T11 | 6,104,448 | 134217728 | 268435456 | 71312329 | 44.45 | 48.17 | 48.21 |
| T12 | 6,542,664 | 134217728 | 268435456 | 71312329 | 61.14 | 65.94 | 66.03 |
| T08 | 6,547,464 | 134217728 | 134217728 | 134217728 | 43.06 | 46.61 | 46.67 |
| T38 | 6,298,675 | 134217728 | 134217728 | 134217728 | 34.93 | 37.52 | 37.57 |
| T02 | 6,099,648 | 134217728 | 134217728 | 134217728 | 11.31 | 12.49 | 12.53 |
| T04 | 6,104,448 | 134217728 | 134217728 | 134217728 | 22.43 | 24.13 | 24.17 |
| T06 | 6,542,664 | 134217728 | 134217728 | 134217728 | 29.08 | 31.16 | 31.23 |
| T13 | 6,547,464 | 134217728 | 134217728 | 67649759 | 40.90 | 45.60 | 45.67 |
| T39 | 6,298,675 | 134217728 | 134217728 | 67649759 | 35.38 | 39.26 | 39.32 |
| T15 | 6,099,648 | 134217728 | 134217728 | 67649759 | 11.06 | 12.84 | 12.88 |
| T17 | 6,104,448 | 134217728 | 134217728 | 67649759 | 21.44 | 24.28 | 24.32 |
| T19 | 6,542,664 | 134217728 | 134217728 | 67649759 | 28.62 | 32.07 | 32.11 |
| T21 | 6,547,464 | 134217728 | 268435456 | 71316186 | 87.86 | 94.11 | 94.15 |
| T44 | 6,298,675 | 134217728 | 268435456 | 71316186 | 71.13 | 75.94 | 75.98 |
| T22 | 6,099,648 | 134217728 | 268435456 | 71316186 | 19.60 | 21.54 | 21.56 |
| T23 | 6,104,448 | 134217728 | 268435456 | 71316186 | 44.62 | 48.00 | 48.02 |
| T24 | 6,542,664 | 134217728 | 268435456 | 71316186 | 61.08 | 65.70 | 65.73 |
| T20 | 6,547,464 | 134217728 | 134217728 | 134217728 | 40.80 | 43.62 | 43.68 |
| T40 | 6,298,675 | 134217728 | 134217728 | 134217728 | 35.38 | 37.96 | 38.05 |
| T14 | 6,099,648 | 134217728 | 134217728 | 134217728 | 10.88 | 12.10 | 12.11 |
| T16 | 6,104,448 | 134217728 | 134217728 | 134217728 | 21.39 | 23.21 | 23.23 |
| T18 | 6,542,664 | 134217728 | 134217728 | 134217728 | 28.56 | 30.85 | 30.87 |
| T25 | 6,547,464 | 134217728 | 134217728 | 67609047 | 40.64 | 45.10 | 45.12 |
| T41 | 6,298,675 | 134217728 | 134217728 | 67609047 | 34.73 | 38.39 | 38.42 |
| T27 | 6,099,648 | 134217728 | 134217728 | 67609047 | 10.87 | 12.53 | 12.54 |
| T29 | 6,104,448 | 134217728 | 134217728 | 67609047 | 21.51 | 24.13 | 24.15 |
| T31 | 6,542,664 | 134217728 | 134217728 | 67609047 | 28.43 | 31.79 | 31.82 |

## Resources per run

### What did the hybrid gain and cost?

Arrows go from standard (B) to hybrid (J). Positive B − J means lower TinyStories test loss in nats per token. Active minutes include validation and checkpointing. Batch rates are total tokens/s for left-to-right GPU generation. Browser chat runs on the CPU. Timing depends on implementation, order and machine load.

| Family | Seed | B → J | Loss B | Loss J | Gain | Train min | Batch 1 | Batch 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Masked | 17 | T03 → T01 | 2.08660 | 2.03590 | +0.05070 | 13.3 → 47.8 | 1271.4 → 516.5 | 4781.4 → 1471.9 |
| Masked | 29 | T15 → T13 | 2.07806 | 2.04674 | +0.03132 | 12.8 → 45.6 | 1284.7 → 516.2 | 4759.6 → 1476.4 |
| Block | 17 | T10 → T09 | 1.87074 | 1.82291 | +0.04783 | 22.1 → 96.0 | 771.6 → 445.5 | 5465.6 → 2925.3 |
| Block | 29 | T22 → T21 | 1.87079 | 1.83451 | +0.03628 | 21.5 → 94.1 | 804.2 → 455.1 | 5643.5 → 2937.1 |
| AR | 17 | T02 → T08 | 1.45703 | 1.43482 | +0.02221 | 12.5 → 46.6 | 972.5 → 598.9 | 6300.2 → 3705.2 |

System RAM covers all processes. GPU Wh estimates whole-device energy during synchronized optimizer updates. [Time and energy calculations](compute.md) separate partial runs from completed ones.

| Run | Status | Wall h | Active h | Tok/s | GPU % | Peak allocated GiB | Reserved GiB | Device GiB | CPU cores | Peak RSS GiB | System RAM GiB | GPU Wh | Peak °C | Mean W | Controls s | Final eval s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | evaluated | 0.872 | 0.796 | 53732 | 92.2 | 1.23 | 1.41 | 4.96 | 0.78 | 1.88 | 23.76 | 40.12 | 75 | 57.8 | 33.4 | 176.2 |
| T37 | evaluated | 0.673 | 0.669 | 62060 | 93.2 | 0.72 | 0.99 | 4.53 | 0.95 | 1.98 | 25.52 | 35.06 | 76 | 58.4 | 15.6 | 132.5 |
| T03 | evaluated | 0.222 | 0.222 | 197146 | 85.1 | 0.40 | 0.60 | 4.22 | 0.94 | 0.84 | 24.55 | 10.76 | 75 | 56.9 | 0.2 | 67.0 |
| T05 | evaluated | 0.417 | 0.416 | 101975 | 90.8 | 0.72 | 0.97 | 4.39 | 0.95 | 1.65 | 25.69 | 21.15 | 73 | 57.8 | 2.6 | 100.7 |
| T07 | evaluated | 0.541 | 0.539 | 77878 | 91.9 | 0.87 | 1.09 | 5.02 | 0.91 | 1.88 | 25.55 | 27.71 | 74 | 57.9 | 7.8 | 133.9 |
| T09 | evaluated | 1.602 | 1.601 | 24859 | 97.3 | 2.16 | 2.55 | 6.62 | 0.75 | 2.04 | 25.42 | 88.20 | 75 | 58.8 | 11.3 | 126.7 |
| T43 | evaluated | 1.430 | 1.292 | 32040 | 95.3 | 0.72 | 1.07 | 4.90 | 0.77 | 2.23 | 25.94 | 67.82 | 75 | 58.3 | 6.8 | 112.3 |
| T10 | evaluated | 0.369 | 0.368 | 113654 | 87.1 | 0.60 | 0.90 | 4.87 | 0.94 | 0.96 | 27.01 | 18.63 | 75 | 56.8 | 0.2 | 72.9 |
| T11 | evaluated | 0.803 | 0.803 | 50326 | 93.9 | 1.25 | 1.62 | 6.05 | 0.91 | 1.86 | 27.70 | 43.01 | 76 | 58.1 | 2.3 | 85.1 |
| T12 | evaluated | 1.101 | 1.099 | 36589 | 94.3 | 1.50 | 1.88 | 5.95 | 0.81 | 2.03 | 27.31 | 59.51 | 76 | 58.4 | 3.4 | 108.0 |
| T08 | evaluated | 0.778 | 0.777 | 51952 | 86.7 | 1.18 | 1.59 | 5.42 | 0.78 | 2.03 | 26.66 | 41.29 | 75 | 57.5 | 3.9 | 45.0 |
| T38 | evaluated | 0.626 | 0.625 | 64038 | 91.9 | 0.72 | 1.17 | 4.36 | 0.97 | 2.54 | 23.77 | 33.93 | 74 | 58.3 | 2.1 | 41.2 |
| T02 | evaluated | 0.209 | 0.208 | 197831 | 80.6 | 0.40 | 0.75 | 4.06 | 0.97 | 1.84 | 23.65 | 10.86 | 74 | 57.6 | 0.3 | 22.9 |
| T04 | evaluated | 0.403 | 0.402 | 99716 | 85.9 | 0.72 | 1.12 | 4.48 | 0.97 | 1.92 | 24.47 | 21.79 | 75 | 58.3 | 0.7 | 27.4 |
| T06 | evaluated | 0.521 | 0.519 | 76929 | 89.5 | 0.87 | 1.28 | 4.48 | 0.95 | 2.02 | 25.10 | 28.16 | 75 | 58.1 | 1.4 | 35.2 |
| T13 | evaluated | 0.761 | 0.760 | 54691 | 93.4 | 1.18 | 1.41 | 4.05 | 0.82 | 1.83 | 21.62 | 39.80 | 74 | 58.4 | 27.1 | 173.6 |
| T39 | evaluated | 0.655 | 0.654 | 63235 | 93.2 | 0.72 | 0.99 | 3.64 | 0.96 | 2.51 | 22.19 | 34.47 | 74 | 58.5 | 15.0 | 126.6 |
| T15 | evaluated | 0.215 | 0.214 | 202200 | 83.1 | 0.40 | 0.60 | 3.24 | 0.96 | 2.52 | 22.20 | 10.60 | 74 | 57.5 | 0.3 | 65.7 |
| T17 | evaluated | 0.405 | 0.405 | 104317 | 90.6 | 0.72 | 0.97 | 3.61 | 0.96 | 1.65 | 21.10 | 20.80 | 74 | 58.2 | 2.7 | 99.0 |
| T19 | evaluated | 0.535 | 0.534 | 78156 | 91.4 | 0.87 | 1.09 | 3.73 | 0.95 | 1.90 | 21.54 | 27.71 | 74 | 58.1 | 7.4 | 131.6 |
| T21 | evaluated | 1.569 | 1.569 | 25461 | 97.0 | 2.16 | 2.55 | 5.21 | 0.77 | 2.53 | 23.33 | 85.94 | 74 | 58.7 | 11.4 | 124.1 |
| T44 | evaluated | 1.266 | 1.266 | 31449 | 96.2 | 0.68 | 1.07 | 3.72 | 0.80 | 2.58 | 23.50 | 69.44 | 74 | 58.6 | 7.3 | 104.0 |
| T22 | evaluated | 0.359 | 0.359 | 114137 | 89.9 | 0.60 | 0.90 | 3.54 | 0.97 | 2.61 | 23.30 | 18.91 | 74 | 57.9 | 0.3 | 71.7 |
| T23 | evaluated | 0.800 | 0.800 | 50131 | 95.4 | 1.25 | 1.62 | 4.24 | 0.97 | 2.61 | 23.28 | 43.56 | 74 | 58.6 | 2.0 | 82.7 |
| T24 | evaluated | 1.095 | 1.095 | 36621 | 94.8 | 1.50 | 1.88 | 5.15 | 0.85 | 2.62 | 26.82 | 59.61 | 74 | 58.6 | 3.4 | 107.7 |
| T20 | trained | 0.728 | 0.727 | 54822 | 94.4 | 1.18 | 1.59 | 4.22 | 0.78 | 2.03 | 24.85 | 39.67 | 74 | 58.3 | 3.8 | — |
| T40 | trained | 0.634 | 0.633 | 63232 | 93.5 | 0.72 | 1.17 | 3.79 | 0.94 | 2.16 | 25.21 | 34.44 | 74 | 58.4 | 2.5 | — |
| T14 | trained | 0.202 | 0.202 | 205531 | 85.8 | 0.40 | 0.75 | 3.38 | 0.93 | 2.17 | 24.99 | 10.44 | 74 | 57.5 | 0.3 | — |
| T16 | trained | 0.387 | 0.387 | 104578 | 92.5 | 0.72 | 1.12 | 3.75 | 0.93 | 2.19 | 25.15 | 20.75 | 74 | 58.2 | 0.9 | — |
| T18 | trained | 0.515 | 0.514 | 78319 | 92.1 | 0.87 | 1.28 | 4.68 | 0.90 | 2.18 | 27.04 | 27.56 | 75 | 57.9 | 1.1 | — |
| T25 | trained | 0.752 | 0.752 | 55040 | 93.0 | 1.18 | 1.41 | 4.68 | 0.78 | 2.47 | 25.79 | 39.57 | 74 | 58.4 | 24.8 | — |
| T41 | trained | 0.640 | 0.640 | 64416 | 93.9 | 0.72 | 0.99 | 4.49 | 0.95 | 0.67 | 24.30 | 33.87 | 75 | 58.5 | 14.8 | — |
| T27 | trained | 0.209 | 0.209 | 205719 | 84.7 | 0.40 | 0.60 | 4.11 | 0.94 | 0.55 | 24.15 | 10.45 | 75 | 57.7 | 0.3 | — |
| T29 | trained | 0.402 | 0.402 | 103999 | 91.0 | 0.72 | 0.97 | 5.05 | 0.95 | 0.56 | 24.28 | 20.92 | 75 | 58.4 | 2.5 | — |
| T31 | trained | 0.530 | 0.530 | 78687 | 90.1 | 0.87 | 1.09 | 4.98 | 0.87 | 0.56 | 25.48 | 27.45 | 75 | 57.9 | 7.0 | — |
| T33 | partial | — | 0.625 | 25461 | 97.7 | 2.16 | 2.55 | 6.33 | 0.74 | 0.62 | 26.89 | 34.43 | 75 | 58.8 | — | — |
| T45 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T34 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T35 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T36 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T32 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T42 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T26 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T28 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T30 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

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

[Timings and hardware for each reveal rule and batch size](compute.md#generation-by-policy-and-batch-size)

[Ordered training and evaluation matrix](../README.md#ordered-run-matrix) · [Original timing assumptions](runs.md) · [Study ledger](experiments/experiments.md)
