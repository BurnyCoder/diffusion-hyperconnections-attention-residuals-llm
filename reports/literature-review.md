# Residual computation in text diffusion

Review completed on 20 December 2026 before any study result. The experiment is a comparison of model families on unseen text. A switch that exists in a library is weaker evidence than a trained joint model and a matched ablation.

**Research question.** Do four persistent residual streams and attention over earlier layers help masked diffusion predict unseen continuations more than they help autoregression? The literature gives a specific hybrid to test and reasons for both benefit and redundancy. I could not verify a trained text diffusion model that used both of these mechanisms together.

## What each pairing establishes

The [eight-combination table](combinations.md) links each comparison to its external evidence and all three registered seeds. The table was added during training. It uses external evidence only.

**mHC and Block AttnRes.** [Qin et al., §4.4 and Table 2, row 4](https://arxiv.org/html/2610.13630v1#S4.SS4) maintained both histories and added their readouts at the layer input, with four streams and four residual sublayers per block. The experiment used a 15-layer, 10B mixture-of-experts model. The direct sum beat the stronger individual method by 0.006 Pile loss, with no uncertainty estimate in the table.

**Possible redundancy.** Relative to standard residuals, the published gains were 0.027 for mHC and 0.031 for AttnRes. The joint gain was 0.037, or 0.021 below their sum. That is why the plan asks separately whether the hybrid wins, whether the gain is larger in diffusion and whether the two methods reinforce each other beyond addition.

**Which result applies.** [MSAR itself](https://arxiv.org/html/2610.13630v1#S3.SS2) constructs temporary views using convolutions. Its reported scaling results belong to a different architecture. The [repository snapshot](https://github.com/jianke0604/MSAR/tree/b4146055fde73cd81caddf667800f5af1af71b10) and [release discussion](https://github.com/jianke0604/MSAR/issues/2) did not supply the direct hybrid’s final head. Summing the stream mean and depth read at that point is our adaptation.

**Diffusion and multiple streams.** [Alimaskina et al., §4 and Appendix B](https://arxiv.org/html/2610.18407v1#A2) found the lowest in-domain reconstruction loss with three streams and the largest mean external improvement with two. Their [mHC-lite implementation](https://github.com/brain-lab-research/diffusion-residual-streams/blob/bbe673d65b939bd1904de740d21e1b20860b0c32/textdiffusion/models/mhc_lite.py#L51-L119) mixes permutations. Our four-stream choice follows Qin’s hybrid and uses iterative normalization. Its advantage here remains unknown.

**A testable explanation.** Their [interventions](https://arxiv.org/html/2610.18407v1#S5) suggest that masked and visible tokens draw differently on stored information. Separate averages for each role preserved more predictive accuracy than a shared average. If the role distinction also matters in our models, swapping those averages should damage reconstruction more than using the correct ones. A small or reversed difference would weaken that explanation.

**Diffusion and attention over layers.** [Kairos §3.4](https://arxiv.org/html/2610.12495v1#S3.SS4) describes a variant. The one-layer model cannot select between earlier layers, and the [four-layer block sizes](https://github.com/fabienfrfr/Kairos/blob/eb5b4ede44a2bcc733e79887d3105321e34bc09f/docs/experiments/ablations_codec_attention.md#L55-L79) yield the same grouping. The [single-sentence experiment](https://arxiv.org/html/2610.12495v1#S5.SS1) tests memorization.

The [separate four-layer checkpoint](https://huggingface.co/ffurfaro/kairos/blob/5b3d67cef3bc54003c0846a417ae9feaa4da3d73/README.md#L36-L47) reports training without a validation split. The [source](https://huggingface.co/ffurfaro/kairos/blob/5b3d67cef3bc54003c0846a417ae9feaa4da3d73/modeling.py#L251-L328) shares queries across depth and retains inner residuals. The [released weights](https://huggingface.co/ffurfaro/kairos/blob/5b3d67cef3bc54003c0846a417ae9feaa4da3d73/pytorch_model.bin) contain nonzero query vectors where the source initializes zeros.

The [contemporary trainer](https://github.com/fabienfrfr/Kairos/blob/563c96347e4fa558da457b0f4e9dfe6f99374c6f/kairos/trainer.py#L11-L43) uses random token replacement. The exact trainer revision for the checkpoint is uncertain. This supports a trained related pairing, while the benefit of canonical Block AttnRes in masked diffusion remains open.

### Related diffusion experiments in other modalities

A follow-up search during T01 found a particularly close removal experiment in [SANA-Video 2.0, §5.3.2 and Table 3a](https://arxiv.org/html/2607.21553#S5.SS3.SSS2). Continued training with the router yielded a slightly lower held-out mean squared error than removing it. The authors describe the difference as too small to support a quality advantage. Their queries are shared across layers and the task is video generation. In [image generation with Diffusion-Adaptive Routing, §4 and §5](https://arxiv.org/html/2605.20708#S4), the authors report improvements with a modified aggregation rule that incorporates the diffusion timestep. Neither comparison estimates held-out text likelihood for Block AttnRes. The eight-row table therefore keeps the denoising-language result and its limitations explicit.

## Search coverage and limits

Searches combined mHC, manifold-constrained hyper-connections, mHC-lite, AttnRes, attention residuals, depth attention, MDLM, masked diffusion, block diffusion and diffusion language models. We looked for a shared forward pass in a trained text denoiser. Separate baselines, generic support for both features and citations alone do not establish this.

The full-text review covered the ten core papers linked above on mHC, AttnRes, MSAR, diffusion residual streams, Kairos, MDLM, block diffusion, discrete masking, DUEL and TinyStories, including available appendices. For adjacent work we checked relevant sections, including [a TinyStories comparison](https://arxiv.org/html/2603.22075v1#S5.SS4), [Depth Memory](https://arxiv.org/html/2610.18809v1) and [Dual Attention Residuals](https://arxiv.org/html/2607.18730v1).

Other searches covered [GitHub implementations](https://github.com/erickfmm/frankenstein-transformer/blob/7e936f0a44065496d7fef9605893c434d13a9aa5/docs/paper/appendices/annex-17-attnres.tex#L199-L209), [small diffusion projects](https://github.com/Adityaadpandey/diffusion_llm), [Hugging Face discussions](https://discuss.huggingface.co/t/omgformer-open-source-parallel-masked-diffusion-lm-framework-v2-0-5/175799), [repository issues](https://github.com/kuleshov-group/bd3lms/issues/27) and public Kaggle TinyStories notebooks (an initially noted TinyStories-1M Kaggle notebook returned HTTP 404 on link verification, 21 Dec 2026). These are leads. The conclusions above rest on the cited papers, code and checkpoint evidence.

The search cannot rule out unpublished experiments, different terminology or unindexed releases. Code inspection was static. The contribution remains a controlled comparison even if another trained hybrid appears.

## Reproducible search and interpretation

Searches included [arXiv](https://arxiv.org/search/?query=attention+residuals&searchtype=all), [GitHub](https://github.com/search?q=%22Multi-Stream+Attention+Residuals%22&type=repositories), [Hub models](https://huggingface.co/models?search=attnres), author releases and their linked issues, dataset discussions and community examples. For each pairing we checked whether the model was actually trained, which residual operator it used, which labels were hidden, whether a control isolated that operator and what the held-out endpoint was. A final search for “Multi-Stream Attention Residuals” with “masked diffusion” and “mHC” recovered Qin et al. and related coverage. We found no verified direct triple in the inspected sources. A negative search result cannot establish priority.

We examined [Qin’s NextTransformer release](https://github.com/Interactive-Active-AI/NextTransformer/commit/92e6f1c08b0f2a747b7de2a5886671bef685f438) in addition to the report-only MSAR project. It resolves first and final reads for **MSAR**. It does not specify the terminal rule for the separate direct hybrid. For the latter we preregister the output convention explicitly. See the [architectural comparison](state-of-the-art-review.md) and [method checks](standardized-methods-review.md).

## Follow-up during block training · 20 December 2026

The additional search for “AttnRes”, “masked diffusion” and “depth routing” found a close **autoregressive** experiment in small-data training. [Wang, Tables 1–3 and §5](https://aclanthology.org/2026.babylm-main.68.pdf#page=4) reports lower held-out loss for Block AttnRes across the paired BabyLM comparisons. Updates were slower than for the residual baseline. The advantage on a grammatical minimal-pair benchmark at equal training exposure did not persist when development losses were matched within a seed. Differences on the broader suite varied. The [training code and analysis](https://github.com/YpLarryWang/attnres4babylm2026/tree/5f5acd0d0898b2414e37cb00d6ca76a79cb396a9) and [model collection](https://huggingface.co/collections/ypwhere/attnres4babylm2026-6aa30019b9b7940a86a4cbc7) accompany the paper.

[Section 6 and Appendix C](https://aclanthology.org/2026.babylm-main.68.pdf#page=7) compare removal of older depth sources with removing the same number of randomly chosen sources. The control varies across draws and does not match removed attention mass. Our uniform-weight intervention asks a different question. Neither establishes that the resulting dependence explains a gain over a separately trained baseline.

The paper separates progress per training example, compute cost and downstream behavior. We use its [equal-exposure difference](https://github.com/YpLarryWang/attnres4babylm2026/blob/5f5acd0d0898b2414e37cb00d6ca76a79cb396a9/analysis/diag_supp_analysis.py#L201-L221) as a descriptive comparison at every recorded update fraction. We have no trajectory of held-out reasoning scores and do not estimate behavior at matched development loss. The [analysis note](amendments.md) records the timing of this addition. The BabyLM experiment does not supply evidence for diffusion with depth attention.
