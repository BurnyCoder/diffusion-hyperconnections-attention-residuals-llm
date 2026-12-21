# Review of the direct comparisons

## What would falsify the headline?

If adding either residual path to the other helped diffusion on the primary story panel, the hybrid should lower held-out loss relative to both single-path diffusion models. Its mean loss is higher than the mHC version for both diffusion objectives. The [per-seed differences](../pairwise.md#differences-by-training-seed) also change sign against mHC. The narrower benefit from adding mHC to AttnRes is present on every story seed for both objectives. The [registered positive contrast](../preregistration.md#main-hypothesis-and-decision) measures improvement relative to standard residuals. It cannot establish that the hybrid outperforms every pair.

The third comparison keeps the two residual paths and switches between diffusion and autoregression. Identical texts, target positions, left-to-right scoring and residual design make the likelihoods comparable. The [training recipe](../architecture.md) still changes corruption, attention, the number of supervised targets and, for block diffusion, the amount of processing. The observed loss gap describes these recipes under this scoring policy. It cannot isolate a single architectural cause or rank all diffusion samplers.

## Checks against primary evidence

I reconstructed the relevant per-document losses from the original compressed log probabilities in the [run directories](../../results/), using the [independent archive reader](../../tests/test_heldout_reproduction.py). I checked ordered positions, averaged paired differences within seeds and documents separately, and reproduced the percentile limits using resampling counts. The [registered estimates](../../results/analysis.json) and new [direct comparisons](../../results/pairwise.json) agree for all shared effects.

I independently recomputed the two-sided t probabilities from the mean and sample standard deviation of document differences using the [Student distribution identity](https://stat.ethz.ch/R-manual/R-patched/library/stats/html/TDist.html) and the [regularized incomplete beta function](https://mpmath.org/doc/current/functions/gamma.html#mpmath.betainc). The two extreme story comparisons against autoregression fall below the numerical floor, as flagged in the record. The reported bounds are conservative.

Recomputing each adjusted probability from the ordered family of tests reproduced the [Holm decisions](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/p.adjust.html). Direct enumeration of equally likely seed directions agreed with the [exact binomial calculation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html). The [regression tests](../../tests/test_pairwise.py) also cover ties, unmatched schedules, labels and table placement. The [reproduction guide](../../docs/guide.md) gives the commands for checking both the original scores and the follow-up.

## How strong is the evidence?

The pointwise story interval for adding AttnRes to masked diffusion with mHC lies below zero. Its [adjusted document test](../pairwise.md#differences-by-training-seed) is inconclusive. The analogous ambiguity occurs in the positive direction for adding mHC to block diffusion with AttnRes on web text. Reporting only the unadjusted intervals would obscure that distinction. The scope was set [after the scores were known](../amendments.md#direct-comparisons-after-all-scores-were-public). Adjustment covers this set of tests only.

The seed test has too few possible directions to reach the chosen threshold, even for unanimous effects. Absence of significance cannot distinguish a small effect from a large one with so few training replicates. The matched seed outcomes and the document intervals answer different questions. Neither accounts jointly for retraining and fresh documents. A stronger claim would require independently chosen seeds, a fresh evaluation panel and an advance decision rule. No additional runs were used for this review.
