# Dense Transformer and residual paths

The [eight core architectures](combinations.md) switch the prediction objective, manifold-constrained hyper-connections and depth attention independently. Block diffusion and MSAR extend that comparison.

The [original matrix](runs.md) specifies one dense Transformer backbone for all models, with training from scratch. The [continuation](amendments.md#completing-the-registered-matrix-after-seeing-test-scores) keeps the same architecture and schedule after the first evaluation through T24. The [progress ledger](progress.md) separates training from evaluation. The [parameter counts](parameters.md) show how much each residual design adds, down to individual weight matrices. Implementation notes identify design choices that extend published methods. Source comparisons are in [the methods review](standardized-methods-review.md).

## Shared Transformer

Use a dense, pre-normalized Transformer trained from scratch. Twelve layers give Block AttnRes six groups of two layers each. Keeping the model narrow leaves room to repeat the study across seeds.

| Component | Proposed setting |
| --- | --- |
| Backbone | 12 layers, width 192, 3 attention heads of width 64, 512 hidden units in the [SwiGLU](https://arxiv.org/abs/2002.05202) feed-forward network |
| Position and normalization | [Rotary positions](https://arxiv.org/abs/2104.09864) with base 10,000, [RMSNorm](https://arxiv.org/abs/1910.07467) before each sublayer and the output, epsilon 10⁻⁵ |
| Vocabulary | 4,094 byte-level text IDs and two input-only IDs for start and mask. Tie the text output weights to their input rows. |
| Context | 128 text tokens from one document. Use 16 tokens per diffusion block and four residual sublayers per AttnRes block. |
| Initialization | Zero biases where present, standard deviation 0.02 for shared embedding and linear weights. Scale attention output and feed-forward down projections by 1/√24. No backbone linear biases or dropout. |

**Capacity check.** The original four estimates below use affine backbone RMSNorm, parameter-free RMS normalization inside residual routing, a mean over final mHC streams and an extra AttnRes query at the output. All four and the separate MSAR estimate below agree with the [checkpoint dimensions](parameters.md). The [independent formula check](../tests/test_parameters.py) computes every count from the selected dimensions, counting each shared parameter once.

| Residual design | Estimated parameters | Added parameters |
| --- | --- | --- |
| Standard | 6,099,648 | 0 |
| mHC | 6,542,664 | 443,016 |
| Block AttnRes | 6,104,448 | 4,800 |
| Direct sum | 6,547,464 | 447,816 |

For width d, feed-forward size f and L layers, the base count is 4096d + L(4d² + 3df + 2d) + d. With four streams, [Qin et al., Appendix C](https://arxiv.org/html/2610.13630v1#A3) gives 2L(96d + 27) extra parameters for mHC and (2L + 1)d for AttnRes. The hybrid adds 7.3% at this scale. The experiment estimates the effect of replacing the residual architecture at fixed backbone size. It cannot separate that effect from added capacity.

## Four residual designs

**Standard.** For the attention and feed-forward steps, add the sublayer output to its input. Use the same transformations and normalization placements throughout.

**mHC.** Start four streams from the token embedding. Follow [Xie et al., Eqs. 8–9](https://arxiv.org/html/2512.24880v2#S4.SS2). Sigmoid gates read from the streams, twice-sigmoid gates write the new output, and a nonnegative matrix mixes the old streams. With output streams as rows, use stable exponentiation and 20 cycles of column then row normalization in FP32. Monitor errors in both sums. Finite iterations are approximate.

**Routing initialization.** For both mHC designs, use [Megatron’s Xavier uniform projection and zero routing biases](https://github.com/NVIDIA/Megatron-LM/blob/a154a1fb422931110213b06c5f339aa2beb81070/megatron/core/transformer/hyper_connection.py#L281-L348). Initialize the three learned scales to 0.01 as in [Qin et al., Appendix A](https://arxiv.org/html/2610.13630v1#A1). Read gates begin near 0.5 each and need not sum to one. Measure relative read magnitudes and check that streams can diverge.

**Block AttnRes.** Follow [Kimi’s equations](https://arxiv.org/pdf/2603.15031v1#page=5) and [reference pseudocode](https://github.com/MoonshotAI/Attention-Residuals/blob/85e22310fe5ee860b4a023de312d791de8a5a5e6/README.md#L53-L90). At each sublayer read the embedding once, all completed sums of raw outputs and the current sum if nonempty. Use unscaled dot products with normalized keys and unnormalized values. Initialize separate depth queries to zero, giving equal initial weights. Include a final depth read.

**Direct sum.** Following [the hybrid ablation](https://arxiv.org/html/2610.13630v1#S4.SS4), add the mHC and AttnRes reads. Apply the shared RMSNorm, compute one sublayer output, and use that output for both updates. At the head, add the mean of the final mHC streams to the final depth read before normalization. The final head is a study choice.

Keep token positions separate when computing residual weights. Rebuild the depth histories for each denoising pass. Never mix the clean and corrupted copies through residual routing. Only sequence attention can connect positions, under the mask for each model family.

## MSAR implementation and verification

**Reference choice.** Use [Xiaohan Qin’s NextTransformer contribution](https://github.com/Interactive-Active-AI/NextTransformer/commit/92e6f1c08b0f2a747b7de2a5886671bef685f438) for the residual operations and its [independent tests](https://github.com/Interactive-Active-AI/NextTransformer/blob/92e6f1c08b0f2a747b7de2a5886671bef685f438/tests/test_msar.py#L42-L179) for parity. The [benchmark notes](https://github.com/Interactive-Active-AI/NextTransformer/blob/92e6f1c08b0f2a747b7de2a5886671bef685f438/docs/src/content/docs/results/runs/msar.md#L11-L26) describe a different autoregressive backbone. Retain the study’s own backbone, optimizer and objectives. Check [license terms](https://github.com/Interactive-Active-AI/NextTransformer/blob/92e6f1c08b0f2a747b7de2a5886671bef685f438/LICENSE) and separate kernel notices before reuse.

**Grouping.** Use the [Table 2 configuration](https://arxiv.org/html/2610.13630v1#S4.SS4) with four views and four residual sublayers per group. That is two Transformer layers in the reference code. The six groups in the default backbone match the direct hybrid and Block AttnRes. The paper’s larger models used larger groups.

**Reads and writes.** Follow the [reference forward pass](https://github.com/Interactive-Active-AI/NextTransformer/blob/92e6f1c08b0f2a747b7de2a5886671bef685f438/nexttransformer/methods/msar/__init__.py#L29-L73). The first attention receives the embedding directly. Sum raw outputs within each depth group. Read from the embedding, completed sums and the current sum when nonempty. Use a separate convolution bank for the embedding and each nonterminal writer. The last feed-forward input plus its output goes to the shared final normalization and language head.

**Four views.** Keep the unmodified source and apply causal channel-wise convolutions with widths 4, 8 and 12. Each view attends independently over depth with normalized keys and raw values. Fuse the four retrieved vectors with input-dependent sigmoid gates. [Qin et al., Eqs. 9–17](https://arxiv.org/html/2610.13630v1#S3.SS2) give the equations. There is no persistent four-stream recurrence or Sinkhorn step in MSAR.

**Initialization and numerics.** Follow [the reference operations](https://github.com/Interactive-Active-AI/NextTransformer/blob/92e6f1c08b0f2a747b7de2a5886671bef685f438/nexttransformer/methods/msar/ops.py#L17-L73). Zero the convolution weights, depth queries and fusion biases. Initialize the fusion projection from a zero-mean normal distribution with standard deviation 0.006 and its learned scale at 0.01. Use the non-affine depth key normalization with epsilon 10⁻⁶ and handle a zero fusion vector before computing the reciprocal square root. Preserve the shared backbone’s normalization.

**Count the implemented model.** [Appendix C](https://arxiv.org/html/2610.13630v1#A3) counts a reader at each sublayer. The [executable reference](https://github.com/Interactive-Active-AI/NextTransformer/tree/92e6f1c08b0f2a747b7de2a5886671bef685f438/nexttransformer/methods/msar) skips the first. With L Transformer layers, let N = 2L be the number of residual sublayers. At width d, the model uses 24dN convolution parameters plus (20d + 5)(N − 1) reader parameters. For N = 24 and d = 192 this adds 199,027 to 6,099,648, giving [**6,298,675 parameters**](../results/T37/train.json). The unused eight-layer fallback with width 128 and feed-forward width 384 would give 2,318,027.

### Keep diffusion inputs separate

**Autoregressive.** Apply left-padded convolutions to the shifted input history. During cached generation retain the preceding 11 positions of each source before convolution. Reset history at document boundaries.

**Masked diffusion.** Apply the same directional convolutions to the corrupted sequence. Sequence attention remains bidirectional. Rebuild all source views after each reveal because the hidden states of earlier tokens can change. Keeping the original convolution direction is a study choice.

**Block diffusion.** Adapt [FLARE Appendix A.3.1, Eqs. 19–20 and Algorithm 9](https://arxiv.org/pdf/2606.01774v2#page=34) and its [reference kernel](https://github.com/yuchen-zhu-zyc/HybridDiffusion/blob/6ca547aebb72bfe897e80e0a683c776789e5f38c/torchtitan/models/qwen3_5/model/block_gated_delta_rule/block_short_conv_ops.py#L56-L95) to the [BD3 training mask](https://arxiv.org/html/2503.09573v3#S3.SS2). For each source, clean positions read clean history. A noisy position reads the noisy values inside its current block and clean history before that block. Zero-pad at the sequence start. Do not convolve across the concatenated training buffer.

**Example.** With zero-based indices, a width-four read at noisy position 17 uses clean positions 14 and 15 and noisy positions 16 and 17. Gradients through allowed clean context remain active. During denoising keep the clean cache fixed. After finishing a block, replay the clean tokens once to advance the attention cache and convolution histories.

**Tests before training.** Compare against explicit lag sums with asymmetric nonzero kernels. Zero initialization alone would hide leakage. Test every depth boundary, independent softmax sums, finite gradients at zero, gradients after the taps change, cached versus uncached logits, and vectorized block logits and gradients against separate clean-prefix plus noisy-block runs.

Perturb forbidden clean targets, other noisy blocks and other examples while holding all allowed inputs fixed. Verify that current logits stay unchanged and that changing an allowed input can change them. Keep these tests and the MSAR comparison in the preregistration, review and reporting workflow.

## Three training objectives

**Autoregressive.** Feed a start token and the first 127 text tokens to a causal Transformer. Predict all 128 source tokens, with one cross-entropy term per token.

**Full-sequence masked diffusion.** Apply [masked diffusion](https://arxiv.org/html/2406.07524v2#S3.SS4) to all 128 positions with bidirectional attention. Predict the original token at each masked position.

**Block diffusion.** Apply the [block diffusion objective](https://arxiv.org/html/2503.09573v3#S4.SS1) separately in eight 16-token blocks. A noisy query can read its own noisy block and strictly earlier clean blocks. A clean query can read only clean blocks up through its own. Reuse the same positions across views and score only the noisy view. Check against the [reference implementation](https://github.com/kuleshov-group/bd3lms/blob/1c3e8f43d88dfbcee5ff2aa6932a9e74b31ae1d7/models/dit.py#L30-L75). Compare logits and gradients with a loop over blocks, and test that changing hidden clean targets or future blocks leaves current predictions unchanged.

**Common diffusion estimator.** Use the [time-independent discrete objective, Proposition 3.1](https://arxiv.org/html/2409.02908v6#S3.SS1). For each unit of length n, draw k uniformly from 1 through n and mask k distinct positions uniformly. Average cross-entropy within these k positions, then average the equally sized units. Use no extra inverse-time weight. For block diffusion, draw k separately for each block. This study uses the unclipped objective from scratch. The [BD3 paper](https://arxiv.org/html/2503.09573v3#S5.SS3) also studies schedule tuning and warm starts.

## Optimizer and pairing

Use [AdamW](https://docs.pytorch.org/docs/stable/generated/torch.optim.AdamW.html) at peak learning rate 0.0006, betas 0.9 and 0.95, epsilon 10⁻⁸, global gradient norm limit 1.0, and weight decay 0.1 on dense attention and feed-forward matrices only. Warm up linearly over the first 5% of updates, rounded up, then cosine decay to 10% of peak. Use BF16 autocast where supported, FP32 master parameters, optimizer state, routing, and loss accumulation. Hold this recipe fixed to limit tuning bias. It may favor some families. Score the raw final weights for every model, with no exponential moving average.

Use seed IDs 17, 29 and 43. Copy the same initial shared weights for a seed. Key document order, crop offsets and corruption draws independently by seed and sample index. Match corruption across all five residual choices within each diffusion family. Keep these draws unchanged on retries and microbatch changes.

Each update uses 64 windows of 128 text tokens, or 8,192 source tokens. Try microbatches of 16 windows and halve down to one if needed. Accumulate to the same effective batch. Count masked targets, clean tokens, processed views, parameters, hardware time and memory separately. Matching source tokens does not equalize arithmetic work. Expect 128, 64.5 and 68 targets per example for autoregression, masked diffusion and block diffusion respectively. Each block diffusion example processes 256 token positions.

For the eight-layer fallback, scale the attention output and feed-forward down initialization by 1/√16. Four mHC streams remain active only inside one network call. The history in MSAR may extend across the preceding clean token blocks within a sample. Neither method shares a residual buffer between examples or across training steps. [Training and evaluation order](runs.md).
