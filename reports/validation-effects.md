# Paired validation differences

This [post-registration display](amendments.md#20-december-2026--matched-validation-summaries) uses only completed models at the common training horizon. The same stories were repeatedly monitored. These differences cannot decide the [held-out hypotheses](preregistration.md#main-hypothesis-and-decision).

Each entry is a loss difference in natural-log units per token. For a subtraction, positive values mean that the second model assigned more probability to the actual continuation. A negative value favors the first. The mean compares matched seeds only. The standard deviation describes the seed estimates. The 95% interval resamples matched validation documents after averaging their differences over the included seeds. It excludes variation from retraining. A dash means that the required pair or variance estimate is unavailable.

## Within an objective

B denotes standard residuals, M denotes mHC, A denotes Block AttnRes and J denotes the direct hybrid. G equals B − J. Positive M−J and A−J indicate an advantage over both individual components. S equals M + A − B − J. A positive S means the joint loss reduction exceeded the sum of individual reductions. J−MSAR and A−MSAR compare the separate multi-stream alternative with the two indicated designs.

The [extra validation contrasts](amendments.md#20-december-2026--single-method-comparisons-on-validation) B−M, B−A and B−MSAR give each method's gain over standard residuals. The masked B−M and B−A rows directly test adding one residual method to a masked denoiser under this training recipe. These rows were added after seeing the first Block AttnRes result.

## Across objectives

D subtracts the autoregressive gain G from the masked diffusion gain. The three-way contrast does the same for S. The MSAR difference does it for J−MSAR. The block prefix substitutes block diffusion for masked diffusion. An advantage relative to another objective can coexist with a loss increase within either one.

| Contrast | 17 | 29 | 43 | Mean | Seed SD | 95% document interval |
| --- | --- | --- | --- | --- | --- | --- |
| masked.G | +0.03589 | +0.04724 | +0.02482 | +0.03598 | 0.01121 | +0.02508 to +0.04682 |
| masked.M-J | +0.00140 | +0.00187 | −0.01840 | −0.00504 | 0.01156 | −0.01339 to +0.00368 |
| masked.A-J | +0.01495 | +0.01598 | +0.01196 | +0.01430 | 0.00209 | +0.00514 to +0.02363 |
| masked.S | −0.01954 | −0.02939 | −0.03126 | −0.02673 | 0.00630 | −0.03953 to −0.01370 |
| masked.J-MSAR | +0.01036 | −0.03402 | +0.00715 | −0.00550 | 0.02475 | −0.01582 to +0.00467 |
| masked.A-MSAR | +0.02532 | −0.01804 | +0.01912 | +0.00880 | 0.02345 | −0.00107 to +0.01900 |
| ar.G | +0.01749 | +0.02052 | +0.03886 | +0.02562 | 0.01156 | +0.01769 to +0.03362 |
| ar.M-J | +0.00370 | −0.00739 | +0.01090 | +0.00240 | 0.00922 | −0.00531 to +0.01007 |
| ar.A-J | +0.01930 | +0.01271 | +0.03360 | +0.02187 | 0.01068 | +0.01324 to +0.03073 |
| ar.S | +0.00551 | −0.01520 | +0.00564 | −0.00135 | 0.01200 | −0.01283 to +0.01022 |
| ar.J-MSAR | +0.00603 | −0.00071 | −0.01391 | −0.00286 | 0.01014 | −0.01190 to +0.00617 |
| ar.A-MSAR | +0.02532 | +0.01200 | +0.01969 | +0.01901 | 0.00669 | +0.01017 to +0.02799 |
| block.G | +0.04417 | +0.01637 | +0.01016 | +0.02357 | 0.01811 | +0.01413 to +0.03302 |
| block.M-J | +0.00315 | −0.01664 | −0.00484 | −0.00611 | 0.00995 | −0.01356 to +0.00122 |
| block.A-J | +0.01487 | +0.00743 | +0.00828 | +0.01019 | 0.00407 | +0.00141 to +0.01910 |
| block.S | −0.02615 | −0.02558 | −0.00672 | −0.01948 | 0.01106 | −0.03160 to −0.00740 |
| block.J-MSAR | −0.01940 | +0.00065 | −0.02723 | −0.01532 | 0.01438 | −0.02444 to −0.00611 |
| block.A-MSAR | −0.00453 | +0.00808 | −0.01895 | −0.00513 | 0.01352 | −0.01540 to +0.00533 |
| D | +0.01840 | +0.02672 | −0.01404 | +0.01036 | 0.02153 | −0.00292 to +0.02345 |
| three_way | −0.02505 | −0.01418 | −0.03690 | −0.02538 | 0.01136 | −0.04329 to −0.00745 |
| msar_difference | +0.00434 | −0.03332 | +0.02106 | −0.00264 | 0.02785 | −0.01771 to +0.01231 |
| block_D | +0.02668 | −0.00415 | −0.02870 | −0.00206 | 0.02775 | −0.01462 to +0.01023 |
| block_three_way | −0.03166 | −0.01037 | −0.01236 | −0.01813 | 0.01176 | −0.03516 to −0.00108 |
| block_msar_difference | −0.02542 | +0.00136 | −0.01332 | −0.01246 | 0.01341 | −0.02503 to +0.00054 |
| masked.B-M | +0.03449 | +0.04537 | +0.04322 | +0.04103 | 0.00576 | +0.03154 to +0.05068 |
| masked.B-A | +0.02093 | +0.03126 | +0.01286 | +0.02168 | 0.00922 | +0.01089 to +0.03237 |
| masked.B-MSAR | +0.04625 | +0.01322 | +0.03198 | +0.03048 | 0.01657 | +0.01883 to +0.04220 |
| block.B-M | +0.04102 | +0.03301 | +0.01500 | +0.02968 | 0.01333 | +0.02078 to +0.03870 |
| block.B-A | +0.02930 | +0.00894 | +0.00188 | +0.01337 | 0.01424 | +0.00283 to +0.02395 |
| block.B-MSAR | +0.02477 | +0.01702 | −0.01707 | +0.00824 | 0.02226 | −0.00232 to +0.01876 |
| ar.B-M | +0.01379 | +0.02792 | +0.02796 | +0.02322 | 0.00817 | +0.01567 to +0.03096 |
| ar.B-A | −0.00181 | +0.00781 | +0.00526 | +0.00375 | 0.00498 | −0.00521 to +0.01262 |
| ar.B-MSAR | +0.02351 | +0.01981 | +0.02495 | +0.02276 | 0.00265 | +0.01385 to +0.03182 |

[Absolute scores and samples](validation.md) · [Numeric record](../results/validation-effects.json) · [Registered contrasts](../src/residual_lab/analysis.py) · [Extra comparisons](../src/residual_lab/validation_effects.py) · [Held-out results](endpoints.md)
