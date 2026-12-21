# Study plan • 20 December 2026

> **Current execution.** The [first freeze](../results/frozen-checkpoints.json) through T24 and [its results](../results/first-wave/analysis.json) remain intact. The researcher then requested [completion of the remaining jobs](amendments.md#completing-the-registered-matrix-after-seeing-test-scores) in the original order. These comparisons reuse known test panels. See the [fixed list](../config/continuation.json), [progress](progress.md) and [first assessment](reviews/36-held-out-evidence.md). The original plan follows unchanged.

> The text below preserves the design and resource scenarios from before training. The [live study record](progress.md) and [ordered matrix](runs.md) track actual progress. The [locked schedule](../results/schedule.json) fixes the selected tier. See [measurements and forecasts](compute.md), [paired validation results](validation-effects.md), [held-out analyses](endpoints.md) and the [paired token replay](token-replay.md).

Does combining manifold-constrained hyper-connections (mHC) with Attention Residuals (AttnRes) improve prediction on unseen stories more for masked diffusion than for autoregressive models? This is the primary analysis. Also check block diffusion and transfer to educational web text.

**Execution order for all 45 runs.** Complete all 15 configurations for seed 17 first, then all 15 for seed 29, then all 15 for seed 43. Within each seed, run masked diffusion, block diffusion and autoregression in that order. Each family starts with the mHC + AttnRes hybrid, then MSAR, standard residuals, AttnRes alone and mHC alone. Follow the Order column in the matrix and keep the original run IDs.

The project has 15 configurations, including the MSAR extension. [One ordered matrix](runs.md) covers every scheduled checkpoint. The [preregistration](preregistration.md) fixes the analysis and timing decision. The [architecture](architecture.md) specifies all five residual designs.

- Use the published direct sum of mHC and Block AttnRes. Measure whether it beats each component separately and whether the joint gain exceeds the sum of their individual gains.

**Two kinds of blocks.** Block diffusion groups neighboring tokens and processes groups from left to right. Block AttnRes groups layers by depth. The layer grouping can stay identical across all three model families.

**Prevent leakage.** In [block diffusion training](https://arxiv.org/html/2503.09573v3#S3.SS2), a noisy block can see its own corrupted tokens and clean earlier blocks. Keep residual histories separate for clean and noisy copies of a token. Test that changing hidden clean targets or future blocks leaves current predictions unchanged.

## What prior work establishes

[Qin et al., Multi-Stream Attention Residuals, Table 2 and §4.4](https://arxiv.org/html/2610.13630v1#S4.SS4) report a direct comparison on a 10B mixture-of-experts language model. These are the paper’s results on the Pile. The proposed diffusion experiments have yet to run.

| Residual method | Reported Pile loss ↓ |
| --- | --- |
| Standard residuals | 1.898 |
| mHC | 1.871 |
| Block AttnRes | 1.867 |
| **mHC + Block AttnRes (direct sum)** | 1.861 |
| MSAR (separate method) | 1.847 |

The direct sum lowered loss by 0.006 relative to AttnRes alone. Its improvement over standard residuals was 0.037, less than the 0.058 sum of the separate gains. Table 2 gives no uncertainty interval for the difference.

**How strong is the precedent?** The direct sum has a published result. The search found related versions of the other two pairings and no verified test of all three together in a text denoiser. The contribution we can defend is the controlled comparison. Priority remains uncertain.

[Alimaskina et al.](https://arxiv.org/html/2610.18407v1#A2) tested mHC-lite in masked text diffusion. A [Kairos checkpoint](https://huggingface.co/ffurfaro/kairos/blob/5b3d67cef3bc54003c0846a417ae9feaa4da3d73/README.md#L36-L47) supports a trained variant of attention across layers with denoising. Its [architecture](https://huggingface.co/ffurfaro/kairos/blob/5b3d67cef3bc54003c0846a417ae9feaa4da3d73/modeling.py#L251-L328) and [ablations](https://arxiv.org/html/2610.12495v1#S5.SS3) leave the held-out benefit of canonical Block AttnRes unresolved.

## Evaluation priorities

**Primary outcome.** Measure language modeling quality on unseen TinyStories passages. Give every configuration the same prefixes and continuations. Report transfer to unfamiliar educational web text separately.

**Secondary outcomes.** Measure reasoning accuracy on tasks with verifiable answers. Report training cost, generation speed, and peak memory. Measure quality alongside throughput when diffusion generates several tokens in parallel.

**Common scoring rule.** Given 96 tokens, score the next 32 from left to right, each before revealing its true value. Compare mean negative log probability per token. Lower is better. [DUEL](https://arxiv.org/html/2603.01367v3#S4.SS2) gives exact likelihood for both diffusion families under that one-token decoding rule. Evaluate parallel generation separately.

## How to combine mHC and Attention Residuals

**Follow the published direct sum.** The closest precedent is [Qin et al., Table 2, row 4](https://arxiv.org/html/2610.13630v1#S4.SS4). Use the same rule in all three families. At each token, [mHC](https://arxiv.org/html/2512.24880v2#S4.SS2) reads from four persistent streams. [Block AttnRes](https://arxiv.org/pdf/2603.15031#page=5) selects from the embedding, completed groups of four residual sublayers and any partial group. Add the two vectors to form the input to the next sublayer. Four sublayers correspond to two ordinary Transformer layers.

**Distinguish related methods.** The authors’ [main MSAR method](https://arxiv.org/html/2610.13630v1#S3.SS2) builds temporary views of previous layers with convolutions and combines them with learned weights. [Dual Attention Residuals](https://arxiv.org/html/2607.18730v1) uses one stream to select information from the other. Neither implements the direct sum of mHC and Block AttnRes.

**Adaptation for this study.** Use the same sublayer output for both histories. At the output head, sum the average of the mHC streams and the final AttnRes read before normalization. The [authors’ repository](https://github.com/jianke0604/MSAR) and [code release discussion](https://github.com/jianke0604/MSAR/issues/2) leave this part of the hybrid unspecified.

**Contribution checks.** Compare vector magnitudes and directions at each layer. Disable each read separately in frozen checkpoints. Following [the diffusion routing study](https://arxiv.org/html/2610.18407v1#S5), also test whether swapping the average read weights of masked and visible tokens hurts reconstruction. These interventions measure sensitivity. The trained single-component models show how each method works on its own.

## Model size and timing

The proposed backbone has 12 layers, width 192, three attention heads and a 4,096-entry embedding table. Estimated parameter counts range from 6.10M for standard residuals to 6.55M for the hybrid. Match the source text and updates. Report extra parameters, prediction targets, processing of clean and noisy copies, and measured cost separately.

**One-week limit.** The local RTX 5070 Laptop GPU has about 8 GiB of video memory. Target up to 134.2M source tokens per run. Use the first hybrid’s timing measurements to choose a common tier before comparing results. Reserve 120 hours for training and 48 for evaluation, review, publication and recovery. Fit the first model and early checks into 12 hours where feasible. Runtime remains unmeasured.

**Fallback.** Reduce tokens for every configuration according to the same timing rule. If even the smallest tier is too slow, try the smaller eight-layer backbone across the entire matrix. Preserve all three seeds. Report any incomplete cells and keep resumable checkpoints.

## Training and transfer data

**TinyStories.** Follow the [cleaned dataset’s document splits](https://huggingface.co/datasets/karpathy/tinystories-gpt4-clean/blob/0397e27157956705a0260709da3095bb9c43d6a7/README.md). Train on screened stories and use separate validation and test stories. [Eldan and Li](https://arxiv.org/abs/2305.07759) found that small language models could learn this domain.

**Test transfer on FineWeb-Edu.** Freeze a sample of [educational web pages](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/tree/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/sample/10BT) for evaluation only. Keep it out of training, vocabulary fitting, checkpoint selection, and tuning. Compare architectures within each corpus. A benefit on stories alone supports a claim about stories.

**Protect the test set.** [Screen for exact and near duplicates](https://aclanthology.org/2022.acl-long.577/) across splits and corpora before training. Freeze the resulting documents and test windows. Keep final scores sealed until all training choices and stopping rules are fixed.

**Handle unfamiliar text.** The cleaned stories contain only ASCII characters. Train one [byte-level tokenizer](https://huggingface.co/docs/transformers/tokenizer_summary#byte-level-bpe) on the training stories with all 256 byte values available. Test that decoding restores the original text exactly. Report bytes per token, the incidence of bytes unseen during training, and a separate check on ASCII-only web passages.

## How to interpret the results

**Primary comparison.** In each family, subtract hybrid loss from standard loss. For each seed, subtract the autoregressive gain from the masked diffusion gain. A positive mean favors the prediction that masked diffusion gains more. A zero or negative mean misses it. Report both gains to reveal cases where both families got worse.

**Uncertainty.** Show all three seed differences and a paired 95% bootstrap interval over test documents. With three seeds, even three wins give a minimum two-sided exact sign-test probability of 0.25. Treat the results as preliminary across training seeds. Report differences from each component, gain beyond addition, and the block diffusion extension separately.

**Reasoning example.** Adapt [EWoK’s paired contexts](https://aclanthology.org/2025.tacl-1.57/) and [bAbI’s distinction between recall and deduction](https://arxiv.org/pdf/1502.05698#page=3). Change a single fact so the right continuation flips. Require both versions to be correct, balance the candidate answers, and repeat without the key context.

| Illustrative context | Continuation to complete | Correct answer |
| --- | --- | --- |
| The bag was in the hall. The box was in the shed. Jo left the key in the **bag**. | The key was in the … | hall |
| The bag was in the hall. The box was in the shed. Jo left the key in the **box**. | The key was in the … | shed |

Use distractors and vary sentence order in the full test to check for shortcuts such as copying the last location. Report simple recall and two-fact deductions separately.

## Implementation and verification

**1. Publish the design first.** After approval, create the project repository and local uv environment. Refresh the three source reviews in `reports/literature-review.md`, `reports/state-of-the-art-review.md` and `reports/standardized-methods-review.md`. Record pinned revisions, equations, licensing, reuse and adaptations. Publish the preregistration, plan, run matrix and README before any results. Independently review and correct the design before implementation. Keep credentials outside version control.

**2. Build the reproducible pipeline.** Write tests before the modular data, model, training, scoring and reporting code. Use feature branches and merged pull requests. Publish the code before initial tests. Before any model execution, publish the initial paper, reports, website and pending-results materials to GitHub and the project’s Hugging Face collection.

**3. Verify and calibrate.** Check hand-computable losses, gradients, attention masks, residual routing, token round trips, cache parity and interrupted-run recovery. Verify that changing hidden targets leaves predictions unchanged. Start synthetic timing with the masked diffusion hybrid. Freeze the shared budget using its measured resource costs and publish the selected configuration.

**4. Train and monitor.** Follow the same five-run order for each family and seed, starting with the masked diffusion hybrid and masked diffusion MSAR. Save timestamped logs, full sample inputs and outputs, metrics and resource use. Provide a local live dashboard and restartable checkpoints with model, optimizer, schedule, data position and random states. Verify recovery against an uninterrupted reference.

**5. Publish each milestone.** After each training and evaluation milestone, update the README, reports, draft paper, experiment records, GitHub Pages explorer and Hugging Face model cards with examples. Use validation data for progress. Keep pending cells explicit and retain failed runs. Verify links, rendered figures and uploaded artifacts.

**6. Evaluate and review.** Once decisions and available checkpoints are locked, score the frozen tests. Independently audit the implementation, evidence and claims against the [NeurIPS checklist](https://neurips.cc/public/guides/PaperChecklist). Check for leakage, inconsistent denominators, missing outcomes and hidden changes in the budget. Archive reviews and explain departures from the preregistration.

## Completion criteria

Report all 45 planned outcomes or explicitly mark missing or failed cells. Preserve raw results, checkpoints, data manifests and environment versions. One command must reproduce tables and figures from saved results. Confirm that gains, failures and limitations agree across the paper, summary, docs, reports, model cards and live explorer.

Include the architecture and data-flow diagrams, matched examples, training curves, accuracy and efficiency plots, and requested posters. Follow the project’s authorship and disclosure instructions for the paper. A well-supported negative or inconclusive result is a valid outcome.

## MSAR extension

**What this tests.** The original hybrid maintains four persistent mHC streams alongside a history of layer outputs. MSAR stores layer summaries and constructs four local views of each summary when reading it. The comparison asks whether those views give better predictions than maintaining both histories.

**Why include it.** [Qin et al., Table 2, rows 3–5](https://arxiv.org/html/2610.13630v1#S4.SS4) report Pile loss of 1.867 for Block AttnRes, 1.861 for the direct hybrid and 1.847 for Block MSAR in their 10B mixture-of-experts experiment. The 0.014 advantage over the hybrid motivates this test. It gives no reliable estimate for a small diffusion model on TinyStories.

Keep T01–T36 as specified. T01 remains the first training run. For each seed, run masked diffusion, block diffusion and autoregression in that order. In each family, run the direct hybrid first, MSAR second, then standard residuals, AttnRes alone and mHC alone. Finish all 15 runs for seed 17 before starting seed 29, then finish seed 29 before starting seed 43. Order gives the position in the full 45-run schedule. Keep the final test panels sealed until all scheduled training decisions and checkpoints are locked.

**Matching.** Reuse the same backbone weights at initialization, tokenizer, TinyStories training windows, corruption draws within each diffusion family, optimizer, effective batch and scheduled endpoint. The original matrix and calculator describe the 36-run study alone. Apply the same selected tier to all 45 runs when executing this extension.

**Evaluation.** Apply the original validation, story likelihood, FineWeb-Edu transfer, paired reasoning and generation panels to all nine checkpoints. Apply both confidence-based scoring rules to the six diffusion checkpoints. Include the cost of the convolution histories during generation. The original mHC interventions remain confined to the models that contain mHC.

**Primary decision stays unchanged.** The original comparison still tests how much the direct hybrid improves over standard residuals in masked diffusion versus autoregression. MSAR is a separate secondary comparator. Exclude it from the original factorial interaction calculation.

**Secondary prediction.** On the same held-out stories, subtract MSAR loss from direct hybrid loss within each family and seed. A positive value favors MSAR. A zero or negative mean in masked diffusion misses the prediction that its advantage transfers. Separately subtract MSAR loss from AttnRes loss to measure the gain from the complete MSAR design over plain depth attention.

Report each paired seed difference, the mean, and the original paired document bootstrap intervals conditional on those checkpoints. Report the masked-minus-autoregressive difference of the MSAR advantages and the block results separately. Mixed signs, incomplete seeds and intervals spanning zero limit the conclusion. Do not select the best residual design after inspecting the test scores.

**Mechanism checks.** On each frozen MSAR checkpoint, compare intact validation loss with three interventions applied separately. Make depth weights uniform within each view, replace the three convolution views by copies of the original source, or average the four retrieved vectors equally. Reuse the same 256 validation examples and report the change from intact. These are sensitivity tests with no extra training.

## One-week schedule for 45 runs

**Budget impact.** At the earlier illustrative 400 ms update time, keeping 16,384 updates for all 45 runs would take 179.88 hours. That exceeds the week by 11.88 hours. The proposed solution uses the existing common-tier rule before training and counts the extra nine jobs in the total. At this example speed, 8,192 updates fit, giving 67,108,864 source tokens per run. Actual timing determines the tier.

All estimates use one local GPU. The cost ratio scales the MSAR training times only. The published paper’s estimated arithmetic overhead cannot establish the laptop’s wall time, as the [release discussion](https://github.com/jianke0604/MSAR/issues/2) explains.

| Scenario at 400 ms | Original training | MSAR training | Eval + shared | Total hours |
| --- | --- | --- | --- | --- |
| 16,384 updates | 98.30 h | 24.58 h | 57 h | 179.88 |
| 8,192 updates | 49.15 h | 12.29 h | 57 h | 118.44 |

**Time accounting.** In the 8,192-update example, the nine additions take 737.3 minutes (12.29 hours) for training and 540 minutes (9 hours) for evaluation. All 45 runs take 61.44 training hours, 45 evaluation hours and 12 hours for shared work, totaling 118.44 hours. Additional checks or publication overhead would reduce the remaining 49.56 hours.

**Tier calculation.** Let t be the original measured 90th percentile seconds per full masked hybrid update, N the common updates and r the assumed MSAR training cost relative to each family allowance. The original 36 cost 54 × N × t seconds. The nine MSAR runs add 13.5 × N × t × r seconds. Reuse the 2.5 multiplier for block diffusion. Show the sensitivity to r and begin with r = 1 for the planning example.

Choose the largest existing tier that satisfies the original 120-hour training ceiling and the 168-hour total including all 45 runs, the original 48-hour reserve and the nine extra evaluation hours. With r = 1 and no extra shared costs the top tier requires t ≤ 361.33 ms, rounded. Use the unrounded formula for decisions. Freeze the tier before comparative training. Recheck actual cost without selecting runs by performance.

Use the original fallback and reporting rules if feasibility fails. Preserve matched endpoints, document missing cells and keep resumable checkpoints. Apply the review, publication, checkpoint and logging requirements to every additional model. The expanded run tracker must show 45 statuses. No cloud rental is assumed.

## Hardware and memory

Plan for one RTX 5070 Laptop GPU, 1–3 logical CPU equivalents (about 6–19% of the host) and 3–5 GiB of extra system RAM per active trainer. Keep the 50%, 70% and 90% GPU activity scenarios. At the example tier those give about 6.14, 8.60 and 11.06 kernel-active hours for the nine extra training jobs. Actual utilization and memory peaks require measurement.

| MSAR jobs | Microbatch | Accumulation | Tensor subtotal | VRAM allowance |
| --- | --- | --- | --- | --- |
| T37–T42 · Masked and autoregressive | 16 | 4 | 1,676 MiB | 4.50 GiB |
| T37–T42 · Smaller batch | 8 | 8 | 886 MiB | 2.75 GiB |
| T43–T45 · Block | 16 | 4 | 3,314 MiB | 7.50 GiB |
| T43–T45 · Smaller batch | 8 | 8 | 1,705 MiB | 4.50 GiB |

**Block diffusion is the tightest fit.** The 7.50 GiB planning allowance at microbatch 16 exceeds the previously observed 5.33 GiB free. If that still holds, use the existing fallback to microbatch 8 with eight accumulation steps and recheck memory and time. All runs keep 64 examples per optimizer update. Never count the clean training copy as additional source data.

**Assumptions.** These figures use the original matrix’s conservative allowance of twice the estimated training tensors plus 1 GiB, rounded up to 0.25 GiB. Model a simple implementation that retains separate FP32 key and value stacks across 101 source slots, four views per slot and four retrieved vectors at each of 23 reads. At microbatch 16 and length 128 these add 1,350 MiB. Double the activation terms for the paired block view. An optimized two-phase read changes this storage, so log both allocated and reserved peaks.

## Completion record · 21 December 2026

The [ordered matrix](runs.md) has finished. The [first](../results/frozen-checkpoints.json) and [resumed](../results/continuation-checkpoints.json) checkpoint sets cover the full schedule. All checkpoints have held-out scores, validation diagnostics, [weight replay and browser checks](browser-chat.md). The [progress ledger](progress.md) and [cost breakdown](compute.md#cost-of-completing-the-matrix) give measured times and resource use. The [paired estimates](endpoints.md#paired-effects) and [completed review](reviews/38-completed-matrix.md) report both the positive primary comparison and the lack of a consistent advantage over mHC alone. The [amendment](amendments.md#completing-the-registered-matrix-after-seeing-test-scores) records that the decision to resume came after the first held-out results were available. No further run is scheduled.
