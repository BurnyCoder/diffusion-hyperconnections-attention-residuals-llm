# MSAR memory and arithmetic review

## Scope and advance decision

T01 uses the original direct hybrid throughout. The following candidate implementation concerns only MSAR. Its inclusion is conditional on numerical checks and a memory or speed benefit under fixed shape. No architecture, optimizer, split, masking, head, update count, family order or predeclared contrast changes. Record operator results before the first MSAR training run. If it fails, keep the [ordinary operators](../../src/residual_lab/residuals.py). Efficiency comparisons describe implementations as well as architectures.

## Why consider a separate implementation?

The [upstream GPU adapter](https://github.com/Interactive-Active-AI/NextTransformer/blob/92e6f1c08b0f2a747b7de2a5886671bef685f438/nexttransformer/methods/msar/kernels.py) accumulates retrieved values through explicit BF16 round trips. Its temporal filters address one causal sequence. Our [registered model](../architecture.md) uses FP32 residual arithmetic and splits noisy and clean trajectories in block diffusion. The [upstream reference](https://github.com/Interactive-Active-AI/NextTransformer/blob/92e6f1c08b0f2a747b7de2a5886671bef685f438/nexttransformer/methods/msar/ops.py) supplies the direct equations. We keep those operations as the test oracle. The optional [Triton implementation](../../src/residual_lab/msar_gpu.py) implements the equations with local reductions and no third-party kernel source.

A stacked implementation materializes a depth × batch × time × views × width tensor and its normalized keys at each read. A direct per-token, per-view reduction can keep the earlier sources in their original buffers. The [Triton normalization tutorial](https://triton-lang.org/main/getting-started/tutorials/05-layer-norm.html) and [fused attention tutorial](https://triton-lang.org/main/getting-started/tutorials/06-fused-attention.html) motivate channel reductions and the softmax derivative.

## Independent calculation

For source xⱼ, scale rⱼ = (mean(xⱼ²) + 10⁻⁶)⁻¹ᐟ² and key kⱼ = rⱼ xⱼ, use w = softmax(qᵀk) along depth only and return y = ∑ⱼ wⱼ xⱼ. For output adjoint g, the score adjoint is sⱼ = wⱼ gᵀ(xⱼ − y). The source adjoint is wⱼ g + sⱼ rⱼ (q − kⱼ (qᵀkⱼ)/d). Sum sⱼ kⱼ over sources and token positions for each query gradient. This is first-order reverse mode. Second derivatives are outside the study.

For each lag, a noisy source contributes only to later positions of its own noisy block, including itself for lag zero. A clean source contributes to later clean positions and, across a block boundary, to the noisy view too. The weight gradient multiplies the source by the sum of those output adjoints. Compare against differentiating the direct, explicitly padded PyTorch convolutions, with reduced-precision convolution disabled for that comparison. [The test suite](../../tests/test_msar_fast.py) covers every depth count used by the default model, asymmetric filters, zeros, small sources, all sequence layouts and forbidden gradient paths.

Use synthetic random arrays, fixed seeds and synchronized timing. Compare forward outputs and all vector-Jacobian products before accepting a candidate. Record per-call times and peak live allocation above preexisting inputs. Nothing from this engineering measurement enters the language-model endpoint or the already locked training tier.

## Candidate decision before MSAR training

The [synthetic benchmark](../../results/engineering/msar-operators.json) records output and derivative discrepancies, per-call durations and peak allocation. For the tested shapes, the optimized implementation reduced the median time of both temporal filters and the deepest depth read. It also lowered peak allocation for that read. The trial shared a device with the active hybrid run. Timing differences therefore warrant checking in the complete model. The isolated checks support proceeding to end-to-end equivalence tests before enabling these operations for MSAR. They provide no evidence about language modeling quality.
