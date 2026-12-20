# Protocol amendments

Record date, stage, changed rule, reason, data already accessed and affected jobs. The initial register is [preregistration.md](preregistration.md). No amendments at registration.

## Exact target overlap after the first held-out results

After the seed-17 evaluations and the seed-29 masked hybrid result were visible, we added an [exact token check](../src/residual_lab/target_overlap.py). The original [screen](preregistration.md#data-boundaries) is defined on normalized documents and long word spans. This additional check asks whether a complete scored suffix occurs anywhere inside an actual training crop. It follows the exact-substring motivation of [Lee et al.](https://aclanthology.org/2022.acl-long.577/). Its unit is the model’s full continuation, which can be shorter than the preregistered word threshold.

For each active seed separately, scan every valid start in each locked source crop for the exact suffix of every validation, story test and web example. Count complete windows separately. Retain all matching coordinates, report the number of affected documents and occurrences, and keep every original example in the scores regardless of the result. No investigation of shorter fragments, re-tokenized paraphrases, raw corpus coverage or semantic overlap is implied. This is post hoc and does not change model selection, predictions, intervals or inference.

## Preserving context-removed prompts during evaluation

The [first held-out evaluation](../results/T01/evaluation.json) finished after the [checkpoint freeze](../results/frozen-checkpoints.json). The independent record check stopped publication when the archived text of the control prompt failed to match the frozen input. In the writer, the field named `removed` was reused after scoring to hold the two control decisions. Those decisions now live under `wins` with the intact and random decisions. The original prompt fields remain unchanged.

The [recovery](../src/residual_lab/question_recovery.py) checked the unchanged answers and inputs, matched the exact prompts, candidate order and floating-point scores against the [timestamped log](../results/attempts/T01-reasoning-log.txt), restored the control texts and checked all outcomes. The [original bytes](../results/attempts/T01-reasoning-original.jsonl.zst), [digests and counts](../results/attempts/T01-reasoning.json) and [full archive audit](../results/T01/score-check.json) remain available. No checkpoint, scoring rule, timing, random draw or result was replaced or rerun. [Review and reproduction](reviews/33-reasoning-records.md)

## Evaluation after T24

On 20 December 2026 at 19:31 UTC the researcher asked to start held-out evaluation after the ongoing T24 run and postpone the remaining autoregressive runs of seed 29 and all runs of seed 43. At the request, [training and validation results were public](https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm/tree/9710214e50aba47031e6bf3664642f9a5e197e96). The story test, web transfer, paired reasoning and timing panels had no model results. Earlier screening and inspection of reasoning templates are documented separately below.

**Change to the stopping rule.** The [original registration](preregistration.md#failure-and-reporting-rules) called for the full training matrix or expiry of the resource window before testing. The [amended scope](../config/held-out-scope.json) freezes the entire ordered prefix ending at T24. It includes every seed-17 checkpoint and every seed-29 masked and block checkpoint regardless of validation performance. T20, T40, T14, T16, T18 and the complete third seed remain in the [original schedule](../config/runs.csv) as postponed work. They are excluded from remaining time and energy estimates. No automatic training follows the evaluation.

**Consequences for inference.** Within each diffusion family, two seeds can inform the comparisons. Only seed 17 supplies both diffusion and autoregressive gains. For each cross-objective estimate use that matched seed alone. Never subtract an autoregressive gain on one seed from a two-seed diffusion mean. The three-seed decision stays unresolved. Intervals describe document variation conditional on available checkpoints. Training seeds, targets, controls, test windows, evaluation policies, bootstrap, hypotheses and thresholds are unchanged.

**Record before test access.** The [queue](../src/residual_lab/cli.py) checks the prefix, hashes the amendment configuration alongside the schedule and model hashes and publishes the freeze before scoring. The [test procedure](../src/residual_lab/evaluate.py) refuses a changed set. Future training would require a separately documented continuation. These test results will then be known and cannot serve as unseen evidence for choices informed by them. This is a protocol deviation, disclosed following the [Center for Open Science guidance](https://www.cos.io/initiatives/prereg) and [test-set separation guidance](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage).

## 20 December 2026 · Reporting partial held-out coverage

During T13 training, before any held-out evaluation, specify how the results will appear while the queue is incomplete. Keep all [registered contrasts](preregistration.md#main-hypothesis-and-decision). Show the number of matched seeds separately for each loss difference. Mark unavailable cells with dashes. A partial estimate for the TinyStories difference in gains leaves the primary decision unresolved. The [paired bootstrap](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html) resamples documents conditional on the observed checkpoints. Report the seed standard deviation separately, following the [NeurIPS guidance on variation](https://neurips.cc/public/guides/PaperChecklist).

Use the first prompt of the first timed repeat at batch size one for the [per-experiment generation examples](../src/residual_lab/outcomes.py). Show all measured policies for that model. Keep zero scores, removed-context and coin controls, and report the ASCII subset separately from the whole web panel. This is a presentation change. No data split, outcome, training choice, generation rule or decision threshold changes.

## 20 December 2026 · Paired token replay

Before sampling, during T06 training, extend the earlier illustration to the first seed's two direct hybrids. Use the same first monitored story from [T01](../results/T01/validation/16384.json) and [T09](../results/T09/validation/16384.json). Use the existing [confidence1 policy](../src/residual_lab/score.py) to select one position per generation pass. Reset sampling seed 65537 for each model, batch size one, CPU FP32. Keep the first continuation even if incoherent. Replay it with recording disabled. Preserve the existing four-at-a-time T01 example separately. These displays do not affect the endpoint, the training schedule or the choice of checkpoint.

Record each candidate position's maximum probability and each selected token's probability. An earlier draw stays fixed following the [masked diffusion carry-over rule](https://arxiv.org/html/2406.07524v1#S3). In [block generation, Algorithm 2](https://arxiv.org/html/2503.09573v3#S3), record the prompt and each completed block at the point it is cached. A future block is absent until its turn. The [recorder](../src/residual_lab/sampling_trace.py) must reject altered prompts or references, inconsistent choices, premature block access and any change to an already filled position. The example visualizes reverse generation, separate from [training corruption](../src/residual_lab/objective.py) and reference-based scoring.

## 20 December 2026 · Illustrative denoising example

During T11 training, before capturing the animation, choose the first already published [T01 validation prefix](../results/T01/validation/16384.json) and the existing validation sampling seed. Show one batch of size one with the [confidence4 policy](../src/residual_lab/score.py). At each step select four hidden positions by maximum token probability, then sample a token at each selected position. Use the existing CPU full-precision path for this illustration so the animation does not share the GPU with the running experiment. Check the [instrumented pass](../src/residual_lab/sampling_trace.py) against the original sampler with the same seed. Keep the first draw regardless of quality.

This is a post-registration illustration. The monitored validation samples use left-to-right revelation on the GPU. Precision, random draws, batch size and the reveal order can change the continuation. No protected data are used. Training, confirmation criteria and generation benchmarks stay unchanged. See [LLaDA's related demonstration](https://github.com/ML-GSAI/LLaDA/blob/main/generate.py) and [sampling precision in masked diffusion](https://arxiv.org/abs/2409.02908).

## 20 December 2026 · T43 storage interruption

The host reported a [volume warning](https://learn.microsoft.com/en-us/windows-hardware/drivers/storage/msft-volume) after cache-write errors and long gaps between training chunks. No new update was logged for several minutes. The request to save and pause did not complete. The process was stopped after securing the previous complete checkpoint and both of its slots, the [original segment since that checkpoint](../results/attempts/T43-discarded.jsonl.zst) and the [handover record](../results/attempts/T43-storage.json). The warning and stalled updates coincided. The precise cause is unknown.

Keep the original data, split hashes, optimizer, RNG state, schedule, microbatch and run order. Resume the registered step from the verified copy on a different local volume. Compare the repeated updates with the retained segment and count them just once. Active time includes stalls on the retained trajectory. Wall time also includes replay and recovery. Storage conditions differ across jobs. This affects timing comparisons, particularly those involving block MSAR. No protected score was accessed. The [checkpoint implementation](../src/residual_lab/state.py) and [training code](../src/residual_lab/train.py) are unchanged.

**Recovery check.** The [retained updates](../results/attempts/T43-retained.jsonl.zst) reproduced the [discarded training fields](../results/attempts/T43-discarded.jsonl.zst) exactly at stored precision. The [comparison](../results/attempts/T43-replay.json) includes the objective, both gradient norms, learning rate, targets, processed positions and microbatch. The [test](../tests/test_integrity.py) checks steps and timestamps separately and also compares against the final archive when available. Hardware readings and elapsed time differ. These checks do not compare every parameter or optimizer tensor after replay.

## 20 December 2026 · Validation trajectories at equal exposure

The first masked group had finished and the first block hybrid was training. Masked validation curves, initial block results and wall times were already visible. The new comparison is post hoc. The protected panels remain sealed. No schedule, model, intervention, decision or data split changes.

For each completed seed and objective pair of standard and alternative residuals, subtract alternative validation loss from standard validation loss at every scheduled measurement, including initialization. Use the same source tokens and updates within each pair. The sign follows [Wang, Eq. 4](https://aclanthology.org/2026.babylm-main.68.pdf#page=5). Show all measured differences, including reversals. These points reuse the same stories. Treat the curves as descriptions and keep the inference at the registered endpoint.

Separately, use each matched standard model’s final validation loss as a reference. For every completed run in that group, including standard itself, report the first logged validation measurement at or below this loss, source tokens processed and active time to that measurement. Compare timing to the standard's own first such observation. State when the reference was never reached. Use unrounded values, retain regressions and report whether the final observation still meets the reference. Do not interpolate across measurements, require monotonicity, change stopping or extrapolate. This coarse timing summary is our addition to the equal-exposure analysis. It is not a matched-loss estimate of downstream performance.

## 20 December 2026 · Single-method comparisons on validation

The [source comparison](combinations.md) asks what each method adds to standard residuals. The registered contrasts cover the hybrid's gain, its comparison with each component and the interaction. They do not directly tabulate the gain from adding each component alone. Final validation scores from T01, T37, T03 and T05 were already visible and T07 was training when this addition was specified. The story test, transfer and reasoning outcomes were still sealed.

As a descriptive addition, show standard loss minus the loss of each of mHC, Block AttnRes and MSAR. Use all training objectives, available matched seeds and the same final validation windows and paired bootstrap. Retain all signs. Treat these extra rows as exploratory. Leave the held-out analysis, training decisions and thresholds unchanged.

## 20 December 2026 · Matched validation summaries

The first masked hybrid and part of the first masked MSAR trajectory were visible when these extra displays were specified. No second final checkpoint or held-out model scores existed. This is a descriptive addition after registration. It does not change run order, training duration, checkpoint selection or any test decision.

Apply the exact [registered loss contrasts](preregistration.md#main-hypothesis-and-decision) to final validation continuations. Include a seed in a contrast only when all its contributing models have completed the locked schedule. Display all paired differences, the available-seed mean and a paired validation-document interval following the same resampling procedure. Include each negative result. Do not assign primary verdicts to these estimates. The documents are monitored repeatedly. The interval describes document variation at fixed weights and excludes variation from retraining. The separate held-out panels remain sealed.

## 20 December 2026 · Post hoc finite-iteration audit

The [first validation routing trace](../results/T01/diagnostics.json) showed larger column than row errors. This motivated a post hoc numerical check on T01 and the same check for every subsequent model with an mHC mixer. The original weights, iteration count and evaluation rules stay fixed. No held-out results were available. See [Yang and Gao, §4.3](https://arxiv.org/html/2601.05732v1#S4.SS3) for related per-token measurements.

Replay the original instrumented batch. Require identical hidden states and identical per-layer maxima to the original trace. For each token, capture the actual scores and actual FP32 matrix. Compare with [log-domain FP64 normalization](../src/residual_lab/balance.py) for 20 column-then-row cycles. Report the largest entrywise difference. Require absolute and relative tolerances of 0.000005 and 0.00002 respectively, accounting for rounding across the cycles. Also report errors for 100 and 400 cycles on the same scores and for the original matrices multiplied in model order. Report the distribution and counts above 0.01 and 0.1. These thresholds describe the observed scale, with no significance interpretation. Do not feed any rebalanced matrix back into the model. This audit cannot alter checkpoint selection or a registered endpoint.

## 20 December 2026 · MSAR implementation before the first MSAR run

The [operator measurements](../results/engineering/msar-operators.json) and [derivation](reviews/04-msar-operators.md) support evaluating the low-memory GPU implementation of the same four-view filters and depth read. The decision uses synthetic inputs and timing, with T01 training and validation available. Part of the timing work overlapped that first run on the same laptop. The study has no MSAR training or held-out scores at this decision. The first hybrid used unchanged operations. Retain its [original verification](../results/checks/before-msar.json) and source identity.

Permit the [optimized path](../src/residual_lab/msar_gpu.py) for MSAR only if the [full preflight](../results/verification.json) passes, including forward and backward parity at nonzero filters and queries, cache isolation, generation and training graph replay. Otherwise resolve numerical failures or keep the reference path before MSAR training. Record the added source digest for all later training runs. Preserve the locked schedule, seeds, token order, architectures, evaluation boundaries and analysis. Speed measurements describe the actual implementations. They do not isolate an algorithmic speed advantage.

## 20 December 2026 · T01 operational interruption

The [attempt record](../results/attempts/T01-telemetry.json) preserves the extra updates after the verified checkpoint and before a Windows replacement failure on the live dashboard file. The file writer now retries transient sharing failures. If the live display remains blocked it retains its previous snapshot. All checkpoint, evidence and configuration writes still fail on persistent errors. See [Windows sharing modes](https://learn.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfilew).

Resume at the saved optimizer state and regenerate the same sample coordinates. Retain the extra wall time separately. No parameters, data choices, objectives or analysis rules changed. Only validation, training and timing were accessible. The final panels remain sealed.

The [replay check](../results/attempts/T01-replay.json) matched the logged loss, gradient norm and learning rate on every replayed update. This checks the recorded precision of these scalars. It does not establish bitwise equality of model parameters.

## 20 December 2026 · Extra reasoning breakdown before evaluation

During T01 training we inspected the frozen synthetic prompts and their answer keys for lexical shortcuts. Training and validation observations existed. No model had scored the reasoning prompts, story test or web panel. This check is an addition after registration. It changes no prompts, answer keys, data selection, training or decision criterion.

Keep the original single-fact and combined two-fact scores. For each checkpoint additionally split the two-fact task by the already stored change field. A change to a location leaves one candidate location in the text. A change to the container leaves both candidate locations in the text. Record intact, removed and random-control performance for both subsets using the same paired intervals. The random-control rows must be subsets of the original draws. Label these breakdowns descriptive. They cannot establish a causal effect of word overlap because the templates and changed facts differ. [Motivation from prior work on shortcuts](https://aclanthology.org/P19-1334/) · [Probe generator](../src/residual_lab/probes.py)
