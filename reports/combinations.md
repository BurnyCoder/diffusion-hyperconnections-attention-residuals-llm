# Eight architectures and their precedents

## Diffusion LLM + mHC + Attention Residuals

Can we improve text prediction by combining all three? Earlier work reports gains for two pairs, one using mHC-lite. For diffusion with depth attention, we found a related model but no controlled held-out gain.

Diffusion switches between full-sequence masked diffusion (Yes) and autoregressive next-token prediction (AR, No). mHC means manifold-constrained hyper-connections. AttnRes means Block Attention Residuals.

| Diffusion LM | mHC | AttnRes | Architecture | Earlier evidence · lower loss is better | Our runs |
| :---: | :---: | :---: | --- | --- | --- |
| No | No | No | AR baseline | Pile loss 1.898. [Qin](https://arxiv.org/html/2610.13630v1#S4.SS4) | T02, T14, T26 |
| **Yes** | No | No | Masked diffusion | FineWeb-Edu validation reconstruction loss 3.6055. [Alimaskina](https://arxiv.org/html/2610.18407v1#A2) | T03, T15, T27 |
| No | **Yes** | No | AR + mHC | Pile loss 1.871 vs 1.898 for standard residuals. [Qin](https://arxiv.org/html/2610.13630v1#S4.SS4) | T06, T18, T30 |
| No | No | **Yes** | AR + AttnRes | Pile loss 1.867 vs 1.898 for standard residuals. [Qin](https://arxiv.org/html/2610.13630v1#S4.SS4) | T04, T16, T28 |
| No | **Yes** | **Yes** | mHC + AttnRes | Direct sum achieved 1.861 Pile loss vs 1.867 for AttnRes alone. [Qin](https://arxiv.org/html/2610.13630v1#S4.SS4) | T08, T20, T32 |
| **Yes** | **Yes** | No | Diffusion + mHC | Four-stream mHC-lite reduced reconstruction loss from 3.6055 to 3.5422. The mixer differs. [Alimaskina](https://arxiv.org/html/2610.18407v1#A2) | T07, T19, T31 |
| **Yes** | No | **Yes** | Diffusion + AttnRes | A related denoiser reached 0.386 training loss at all three block sizes. No held-out gain was established. [Kairos](https://arxiv.org/html/2610.12495v1#S5.SS1) | T05, T17, T29 |
| **Yes** | **Yes** | **Yes** | **All three** | Our search found no verified text diffusion experiment combining both residual methods. This is our main test. [Review](https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm/blob/main/reports/literature-review.md) | **T01, T13, T25** |

Compare numbers only within a source and metric. The earlier losses come from different corpora, scales and objectives. Run IDs follow seeds 17, 29 and 43. Block diffusion and Multi-Stream Attention Residuals (MSAR) are separate extensions.

**What we test.** Does adding both residual methods lower continuation loss more in masked diffusion than in autoregression? We also test whether the joint gain exceeds the sum of the individual gains.

## Evidence boundaries

For the four autoregressive cells see [Qin et al., Table 2](https://arxiv.org/html/2610.13630v1#S4.SS4). The direct sum and MSAR are separate rows in that paper. Earlier Pile scores apply to a 10B mixture-of-experts setting. They cannot forecast the effect size here.

The diffusion baseline and four-stream reconstruction losses come from [Alimaskina et al., Appendix B, Table 4](https://arxiv.org/html/2610.18407v1#A2). Their [mHC-lite mixer](https://github.com/brain-lab-research/diffusion-residual-streams/blob/bbe673d65b939bd1904de740d21e1b20860b0c32/textdiffusion/models/mhc_lite.py#L51-L119) uses a mixture of permutations. Our four-stream method uses iterative Sinkhorn normalization.

[Kairos, Table 4](https://arxiv.org/html/2610.12495v1#S5.SS1) tested block sizes of 4, 8, 16 in a four-layer model. Each size gave the same grouping. This did not compare the presence and absence of depth attention. A [related released checkpoint](https://huggingface.co/ffurfaro/kairos/blob/5b3d67cef3bc54003c0846a417ae9feaa4da3d73/README.md#L36-L47) documents training without a validation split.

The search covers papers and released text models through 2026-12-20. It cannot rule out unpublished work, different terminology or missed results. [Search notes](literature-review.md) · [Numeric source values](../results/literature/pairings.json) · [Preregistration](preregistration.md) · [Current scores](summary.md) · [All runs](../README.md#ordered-run-matrix)
