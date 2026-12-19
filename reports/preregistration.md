# Preregistration • residual architectures in diffusion

Registered on 20 December 2026 before any study model execution. Libor “Burny” Burian, Hypercurious Lab. The first public commit of this document fixes the analysis. Record corrections prospectively in [amendments](amendments.md). Never discard a failed attempt because it was unfavorable.

**Question.** Does adding four persistent streams and attention across depth improve continuation likelihood more for full masked diffusion than for autoregression? The mechanism prediction is that selecting different information at visible and masked positions helps the denoiser. The competing explanation is redundancy or added capacity. Fixed backbone, data and optimizer control several causes but leave target counts and compute different.

**Population and intervention.** Matched initialization, windows and corruption within each seed. The comparison is among training procedures at one compute-feasible scale. The experimental unit for training variation is a seed. Use all registered runs in the [ordered matrix](runs.md) with the [specified architecture](architecture.md). The direct hybrid is J throughout. MSAR is separate.

## Data boundaries

Pin [TinyStories GPT-4 Clean](https://huggingface.co/datasets/karpathy/tinystories-gpt4-clean/blob/0397e27157956705a0260709da3095bb9c43d6a7/README.md) at 0397e27 and [FineWeb-Edu sample-10BT](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/tree/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/sample/10BT) at 87f0914. Record full revision IDs, source hashes and document IDs. Use the story card’s test, validation and training ranges before any sampling.

**Overlap checks.** Screen normalized exact duplicates, long shared spans and near duplicates using [Lee et al.](https://aclanthology.org/2022.acl-long.577/) as a starting point. Use a normalized copy for comparisons only. Flag runs of at least 50 matching words, and verify candidate near matches with a Jaccard similarity of at least 0.8 on five-word shingles. Keep one split per duplicate cluster, giving test then validation priority over training. Discard overlapping web examples. Log counts and limitations of approximate searches.

**Tokenizer and windows.** Fit a [byte-level BPE tokenizer](https://github.com/huggingface/tokenizers/blob/v0.22.1/bindings/python/py_src/tokenizers/implementations/byte_level_bpe.py#L104-L119) on screened training stories only. Keep all byte values, inject reserved IDs after encoding, and verify exact round trips. Form one random 128-token crop per eligible story per shuffled pass. Use a fixed order and crop manifest for each seed. If needed, cycle only after exhausting eligible training stories. Report unique and repeated exposures.

**Frozen evaluation.** Select documents and crop offsets by a preregistered hash, independent of the text ending. Use one window per eligible document with at least 128 tokens. Target 256 validation stories for monitoring, 2,048 unseen test stories for the primary endpoint, and 1,024 web documents for transfer. Use at most one page per registrable domain and record domain counts. If fewer qualify, use all eligible documents and report the shortfall. No test or web scores guide development.

## Primary endpoint

Each example has a 96-token prefix and a 32-token continuation. Give each model the same text and the same valid output vocabulary. Hide the entire continuation. At each position, record the log probability of the true token and only then reveal it. Do not expose future end markers, right context or document-length cues.

| Family | How to score the same reference continuation |
| --- | --- |
| Autoregressive | Compute shifted log probabilities in one causally masked pass. Sum only the 32 target terms. |
| Full-sequence masked diffusion | Start with the prefix and 32 masks. Unmask the leftmost remaining position using the reference token at each step. |
| Block diffusion | Condition on six clean prefix blocks. Score two successive 16-token blocks from left to right. Recompute each completed block with clean tokens before committing cached keys and values. |

Use [DUEL, §3 and Appendix D](https://arxiv.org/html/2603.01367v3#S3) for exact likelihood under that deterministic position rule. Compute log probabilities over text tokens only, in FP32 at temperature 1 without truncation. Each document contributes its mean negative natural log probability per target token. Average over documents. Report nats per token and the exponential of the aggregate loss as perplexity. The comparison concerns this decoding policy. Bidirectional reconstruction and parallel generation require separate scores.

## Main hypothesis and decision

Let L be the mean test loss for a family, residual design and seed. Write B for standard, M for mHC, A for AttnRes and J for the direct sum. Define the improvement G = L(B) − L(J) for each family. Lower loss gives a positive improvement.

**Primary contrast.** Within each matched seed, compute D = G(masked diffusion) − G(autoregressive). The primary estimate is the equally weighted mean of D over the three seeds. More benefit for diffusion predicts D above zero. A zero or negative observed mean misses that prediction. Claim an absolute benefit to masked diffusion only when its own mean G is positive.

**Size and uncertainty.** Use ln(1.01) ≈ 0.00995 nats per token as a practical reference, corresponding to a 1% advantage in the ratio of baseline-to-joint perplexity ratios. This is a reporting convention for this study. Report signs and magnitudes even below that value. A positive estimate with an interval spanning zero is inconclusive.

**Conditional evidence.** Label the direction consistent on these checkpoints only when all three D values are positive and the paired 95% document interval is entirely above zero. Apply the mirror criterion for a consistent reversal. Report mixed or uncertain results otherwise. This design cannot establish population-level significance across training seeds.

**Paired analysis.** Compute each document’s contrast using the same checkpoints and average over seeds before resampling. Use [10,000 paired document bootstrap draws](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html), random seed 2026, and the 2.5th and 97.5th percentiles. Report the seed-level differences, mean, range and standard deviation separately. The interval quantifies test-document sampling for these trained models. [Training variation](https://arxiv.org/abs/2103.03098) is a separate uncertainty source.

**Secondary contrasts.** Show L(M) − L(J) and L(A) − L(J) separately. The joint model beats both components only if both are positive. Gain beyond addition is S = L(M) + L(A) − L(B) − L(J). The difference S(masked) − S(autoregressive) is the three-way interaction. Report the corresponding block diffusion contrasts and web scores separately. Keep secondary intervals descriptive and avoid declaring winners across many comparisons.

## Reasoning and efficiency

**Reasoning.** Prepare 256 matched pairs for single-fact recall and 256 for two-fact deductions, inspired by [EWoK](https://aclanthology.org/2025.tacl-1.57/) and [bAbI](https://arxiv.org/pdf/1502.05698#page=3). Balance names, locations, distractors, answer order and which fact changes. Require equal token lengths for the two candidate completions and block-aligned prefixes. Keep a full masked target block available to the diffusion models. Score only the candidate span from left to right with the unrevealed positions hidden. Use that same span and prefix for autoregression. A tie counts as a miss.

Report both individual accuracy and the fraction of pairs correct in both versions. Compare with the decisive fact removed and a uniform random choice baseline. Resample whole pairs for uncertainty. Record task-specific limits, including performance near chance and dependence on wording.

**Efficiency.** Compare peak GPU allocation and reservation, source tokens per second, scored tokens, end-to-end update time, elapsed GPU hours, CPU and RAM, hardware utilization and incremental cost. Use common device settings and record thermals. Report measured training curves against source tokens and elapsed time. State the cost of each clean block-diffusion view.

**Generation.** On 128 frozen prefixes, generate 32 tokens at batch sizes 1 and 8. Time 5 warm-up batches separately and repeat the full panel 3 times with device synchronization. Count prefix processing, denoising passes and [clean cache updates](https://github.com/kuleshov-group/bd3lms/blob/1c3e8f43d88dfbcee5ff2aa6932a9e74b31ae1d7/diffusion.py#L559-L603). Record latency, throughput, memory, repetition and examples.

Compare cached autoregression with left-to-right diffusion and deterministic highest-confidence position selection at 1 and 4 tokens per pass. Rank by maximum predicted token probability, breaking ties by position. Stay inside the current block for block diffusion. For group likelihood, score all chosen positions before revealing any in that group. For samples use [double-precision categorical draws](https://arxiv.org/pdf/2409.02908v6) at temperature 1 with no truncation or retries. Report quality and speed together as exploratory results.

**Mechanism checks.** At the frozen checkpoint, remove one read at a time in the hybrid, make depth weights uniform or substitute identity stream mixing. Include the output read in removal tests. Measure loss changes on fixed validation examples. Track read norms, cosine similarity, gradient norms and row and column errors of the mixing matrix. These interventions probe sensitivity of a trained network. The separately trained single-component models answer the retraining question.

**Masked and visible tokens.** Adapt [Alimaskina et al., §5 and Appendix A](https://arxiv.org/html/2610.18407v1#S5) to the masked diffusion mHC and hybrid checkpoints. Reserve the first 64 validation windows in the frozen order for calibration and the next 128 for this diagnostic. Mask 64 of 128 positions using identical fixed masks across models. Within each checkpoint and sublayer, estimate the mean read gate vector over all positions and separate means for visible and masked positions.

Verify that instrumentation alone preserves the logits. Replace only the read gates at all sublayers by the global mean, the matching role mean or the opposite role mean. Derive roles solely from the corrupted input. Report masked-token cross-entropy relative to intact and the paired swap-minus-match difference. A nonpositive difference fails the prediction that role matching helps. This is a validation diagnostic with no extra training or model selection.

## Failure and reporting rules

Choose the common schedule before seeing comparative scores. Use the final scheduled checkpoint for every main comparison. Log training metrics every step. Evaluate the same 256 validation windows at initialization and each 5% of the schedule. Save a resumable state at each evaluation and at least every 15 minutes. Keep periodic progress and checkpoint integrity logs. Keep test, web and reasoning results sealed until the runs finish or the resource limit fixes the available set. Use validation examples for interim publications.

On out-of-memory errors, reduce microbatch size while preserving examples and optimizer updates. Resume interrupted runs from the last verified checkpoint. Halt on nonfinite values, a failed leakage or parity test, a corrupted checkpoint, or repeated zero gradients on the shared backbone. Investigate on training and validation data. Log failures and version any corrective change before trying again.

If the first hybrid fails to improve its fixed validation loss from initialization by the quarter mark, pause for a small-batch overfit and gradient check. Keep a valid weak run. If a bug or a material protocol change requires replacement, retain the original as a pilot and rerun every affected condition under the corrected protocol. Do not replace unfavorable seeds.

If the budget expires, retain checkpoints and publish the incomplete matrix. The primary comparison requires the standard and joint models from both masked diffusion and autoregression for each of the three matched seeds. With a missing primary cell, report available paired results descriptively and leave the planned three-seed decision unresolved. Missing secondary cells limit their own conclusions.

## Additional fixed decisions

**Primary decision stays unchanged.** The original comparison still tests how much the direct hybrid improves over standard residuals in masked diffusion versus autoregression. MSAR is a separate secondary comparator. Exclude it from the original factorial interaction calculation.

**Secondary prediction.** On the same held-out stories, subtract MSAR loss from direct hybrid loss within each family and seed. A positive value favors MSAR. A zero or negative mean in masked diffusion misses the prediction that its advantage transfers. Separately subtract MSAR loss from AttnRes loss to measure the gain from the complete MSAR design over plain depth attention.

Report each paired seed difference, the mean, and the original paired document bootstrap intervals conditional on those checkpoints. Report the masked-minus-autoregressive difference of the MSAR advantages and the block results separately. Mixed signs, incomplete seeds and intervals spanning zero limit the conclusion. Do not select the best residual design after inspecting the test scores.

**Mechanism checks.** On each frozen MSAR checkpoint, compare intact validation loss with three interventions applied separately. Make depth weights uniform within each view, replace the three convolution views by copies of the original source, or average the four retrieved vectors equally. Reuse the same 256 validation examples and report the change from intact. These are sensitivity tests with no extra training.

**Sampling.** Use integer row IDs and deterministic hashes for ordering and crop offsets. Use the first shard `sample/10BT/000_00000.parquet` of the pinned web sample. Consider the first 32,768 rows, restricting article length to 512–8,192 characters for a bounded screening pool. Keep up to 4,096 distinct registrable domains in hash order before story overlap filtering. Report coverage and never treat this as a random sample of all educational web text. Select ASCII-only results within the same frozen panel and report its denominator.

**Overlap and vocabulary.** Lowercase and normalize words on a comparison copy. Compare protected stories, training rows and web candidates across splits. Verify exact shared spans at 50 words and near matches with five-word sets after bottom-k candidate filtering. Drop lower-priority copies and log removals. The screen does not certify absence of paraphrases. Fit byte BPE on the first 100,000 retained training documents in source order. The single tokenizer and fixed ID map are shared across seeds. Stories shorter than a window are ineligible for training crops.

**Reasoning details.** Use exactly two equally long candidate completions with identical framing within a pair. Target single-token alternatives under the study tokenizer. Score the same first answer position from a block-aligned prefix for all families. Require a strict win on each correct answer. Include an independent fair-coin baseline with expected accuracies 1/2 for a prompt and 1/4 for a pair. Pair intervals condition on the trained checkpoints. Use no model to curate the prompts.

**Control of randomness.** Use separate seeded streams for shared weights, auxiliary weights, shuffle, crop, corruption, synthetic tasks, validation examples and generation. Preserve the seed identifiers across architecture families. Evaluate validation at update 0 and the ceiling of each subsequent multiple of N/20. Precompute or regenerate masks by sample coordinates. No test-set-based learning-rate search or early stopping.

**Resources.** Let N denote updates and t the synchronized 90th percentile seconds of 50 full disposable masked-hybrid updates after 10 warmups. Estimate 54Nt seconds for T01–T36 and 13.5Nt for T37–T45 at the initial relative MSAR cost of 1. Keep the 2.5 block multiplier. Select the largest element of {16384, 8192, 4096, 2048} satisfying both 120 training hours and the one-week limit including 57 hours for the remaining work, increasing overhead if measurements demand it. Lock before comparative training. Use a single 12-layer default unless even the smallest tier fails, then remeasure on the specified 8-layer fallback. If that fails report feasibility. The 12-hour initial target is for the first hybrid and early checks. A shorter monitoring session is a reason to checkpoint and report partial progress, never to declare fewer seeds a successful replication.

**Audit trail.** Distinguish published design, hardware calibration, development probes, validation telemetry, frozen decisions and held-out evaluation in separate files. The job clock includes overhead. Reconcile interrupted checkpoints against hashes of data, configuration and source versions. Store per-example log scores before bootstrap. Publish pending rows with missing values, never zeros. Report native training losses separately and do not infer general reasoning ability or universal superiority.

Sources and motivation are in [literature review](literature-review.md), [state of the art](state-of-the-art-review.md) and [standardized methods](standardized-methods-review.md).
