# Did combining all three beat the pairs?

On TinyStories, adding mHC to diffusion + AttnRes helped. Adding AttnRes to diffusion + mHC gave no statistically significant gain. Autoregressive mHC + AttnRes beat both diffusion hybrids.

Gain is pair loss minus hybrid loss in nats per token. Positive favors all three. We match the masked or block objective within diffusion. AR means autoregression.

With the trained models fixed, the gains over diffusion + AttnRes and the losses to the AR pair were statistically significant. The post hoc paired tests use 2,048 stories and a 0.05 threshold after Holm correction across all 12 story and web comparisons.

No difference was statistically significant across training seeds. With 3 matched seeds, even 3 wins out of 3 give a two-sided exact sign-test p of 0.25. This small sample cannot establish equivalence.

## TinyStories · 2,048 documents

| Hybrid | Pair | Gain | 95% document CI | Holm p | Wins | Seed p |
| --- | --- | --- | --- | --- | --- | --- |
| Masked | Diffusion + mHC | −0.00393 | −0.00708 to −0.00071 | 0.061 | 1/3 | 1.00 |
| Masked | Diffusion + AttnRes | +0.01088 | +0.00761 to +0.01415 | <0.001 | 3/3 | 0.25 |
| Masked | mHC + AttnRes (AR) | −0.61377 | −0.62315 to −0.60428 | <0.001 | 0/3 | 0.25 |
| Block | Diffusion + mHC | −0.00010 | −0.00291 to +0.00283 | 1.000 | 2/3 | 1.00 |
| Block | Diffusion + AttnRes | +0.02176 | +0.01836 to +0.02514 | <0.001 | 3/3 | 0.25 |
| Block | mHC + AttnRes (AR) | −0.40117 | −0.40931 to −0.39292 | <0.001 | 0/3 | 0.25 |

Against diffusion + mHC, the masked hybrid won on 1 of 3 seeds. Its unadjusted interval excludes zero in favor of mHC. The document p-value rises from 0.015 to 0.061 after correction.

## FineWeb-Edu · 1,024 documents

| Hybrid | Pair | Gain | 95% document CI | Holm p | Wins | Seed p |
| --- | --- | --- | --- | --- | --- | --- |
| Masked | Diffusion + mHC | +0.03327 | +0.02445 to +0.04206 | <0.001 | 2/3 | 1.00 |
| Masked | Diffusion + AttnRes | +0.08671 | +0.07611 to +0.09729 | <0.001 | 3/3 | 0.25 |
| Masked | mHC + AttnRes (AR) | −0.49761 | −0.52651 to −0.46875 | <0.001 | 0/3 | 0.25 |
| Block | Diffusion + mHC | −0.00192 | −0.01119 to +0.00704 | 1.000 | 1/3 | 1.00 |
| Block | Diffusion + AttnRes | +0.01205 | +0.00123 to +0.02302 | 0.096 | 2/3 | 1.00 |
| Block | mHC + AttnRes (AR) | −0.35348 | −0.37892 to −0.32694 | <0.001 | 0/3 | 0.25 |

On FineWeb-Edu, the masked hybrid beat both diffusion pairs, gaining +0.03327 over mHC (2/3 seeds). The block hybrid had no significant gain over either pair.

## What the tests measure

The three components are diffusion, manifold-constrained hyper-connections (mHC) and Block Attention Residuals (AttnRes). The AR comparison changes the training objective, attention pattern and supervision. All models score the same reference continuation in the [same left-to-right order](preregistration.md#primary-endpoint). These results concern that policy. They do not measure free-form generation or reasoning.

Relative to each model’s standard residual baseline, masked diffusion improved by +0.01148 nats per token more than autoregression. This registered comparison measures the size of the improvement. The AR hybrid still had lower final loss. The [three-way interaction](endpoints.md#paired-effects) instead asks how much the joint gain exceeds the sum of the individual gains in diffusion versus AR. It was negative for both diffusion objectives on the story test.

**Documents.** Average matched seed differences within each document before computing the mean. The pointwise 95% confidence intervals (CI) use 10,000 [paired percentile bootstrap draws](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html). The Holm p column uses [two-sided paired t tests](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_rel.html) of zero mean gain with a [familywise adjustment](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/p.adjust.html). The intervals are unadjusted. A pointwise interval can exclude zero even when the adjusted test is inconclusive. The tests rely on independent documents and a large-sample approximation for mean differences. Shared story templates could make uncertainty look too small. [Dror et al., §§3–5](https://aclanthology.org/P18-1128/)

**Training seeds.** Wins count positive seed means on the fixed panel. Seed p is an unadjusted [exact sign test](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/signtest.htm) of equally likely directions among independent non-tied seeds. It ignores effect sizes. The seed tests and the document tests answer different questions. Neither accounts for both sources of uncertainty at once.

**Scope.** The within-diffusion effects and their intervals were registered secondary comparisons. The direct AR gaps and significance tests are [post hoc](amendments.md#direct-comparisons-after-all-scores-were-public). The correction covers these document tests only. We resumed training after the first results were public and reused both panels. This limits independent confirmation.

## Differences by training seed

![Positive values favor the hybrid. The autoregressive pair beat both diffusion hybrids on every seed.](../docs/figures/hybrid-by-seed.svg)

With either diffusion objective, the hybrid beat AttnRes alone on every seed. Against mHC alone the result depended on the seed. In block diffusion, one loss outweighed two smaller wins.

| Panel | Hybrid | Pair | 17 | 29 | 43 | Raw document p | Holm p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TinyStories | Masked | Diffusion + mHC | +0.00823 | −0.00904 | −0.01099 | 0.015 | 0.061 |
| TinyStories | Masked | Diffusion + AttnRes | +0.01917 | +0.00872 | +0.00475 | <0.001 | <0.001 |
| TinyStories | Masked | mHC + AttnRes (AR) | −0.60108 | −0.61877 | −0.62146 | <0.001 | <0.001 |
| TinyStories | Block | Diffusion + mHC | +0.00740 | +0.00261 | −0.01031 | 0.945 | 1.000 |
| TinyStories | Block | Diffusion + AttnRes | +0.02715 | +0.01812 | +0.02001 | <0.001 | <0.001 |
| TinyStories | Block | mHC + AttnRes (AR) | −0.38809 | −0.40654 | −0.40888 | <0.001 | <0.001 |
| FineWeb-Edu | Masked | Diffusion + mHC | +0.06737 | −0.02248 | +0.05491 | <0.001 | <0.001 |
| FineWeb-Edu | Masked | Diffusion + AttnRes | +0.08349 | +0.04014 | +0.13649 | <0.001 | <0.001 |
| FineWeb-Edu | Masked | mHC + AttnRes (AR) | −0.49651 | −0.47360 | −0.52273 | <0.001 | <0.001 |
| FineWeb-Edu | Block | Diffusion + mHC | −0.04386 | −0.01320 | +0.05129 | 0.678 | 1.000 |
| FineWeb-Edu | Block | Diffusion + AttnRes | +0.02264 | −0.04420 | +0.05772 | 0.032 | 0.096 |
| FineWeb-Edu | Block | mHC + AttnRes (AR) | −0.37373 | −0.34755 | −0.33916 | <0.001 | <0.001 |

Run `uv run reslab render` from the [project root](../README.md#running-the-study). For numerical underflow, the [machine record](../results/pairwise.json) flags conservative upper bounds using a raw p floor of 1e-300. For per-seed intervals, 3-seed t-tests, crossed-effects SE_total, statistical power, and the FineWeb-Edu seen-byte / Clean-128 decomposition (where 2.76% unseen-byte targets and 317 unseen-prefix windows confound raw web means; 422 Clean-128 windows), see [audit sensitivity diagnostics](audit-sensitivity.md), the [independent audit](reviews/42-independent-audit.md), and the [deep forensic audit](reviews/43-deep-scientific-audit.md). [Calculation](../src/residual_lab/pairwise.py) · [Frozen roster](../config/runs.csv) · [Matched losses](endpoints.md) · [Independent checks](reviews/39-three-vs-two.md)
