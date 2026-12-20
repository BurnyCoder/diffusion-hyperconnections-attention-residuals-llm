# What does the complete second masked comparison add?

[Validation table and document intervals](../validation-effects.md) · [Per-run curves](../trajectories.md) · [Controls](../interventions.md) · [Registered hypotheses](../preregistration.md)

## Two different claims about combining components

The direct hybrid improved on standard masked diffusion and on depth attention alone on both completed training seeds. Its advantage over mHC alone was small on both. The paired interval for that last comparison includes a disadvantage as well as an advantage. The data do not establish equivalence. Adding a depth read to the multi-stream design had little measured effect at this budget, even though removing the depth read **after training** hurt each hybrid.

The [interaction on the loss scale](../../results/validation-effects.json) is negative on each seed. The conditional document interval for the mean now lies below zero. This asks whether the joint gain exceeds the *sum* of the two individual gains. The observed shortfall can coexist with a gain over standard residuals. It does not identify a cause such as redundant information paths. It also leaves open whether the interaction differs between diffusion and autoregressive prediction.

The [MSAR comparison](28-masked-msar-seeds.md) is a useful check on generalization across training seeds. Both masked MSAR checkpoints beat standard residuals on the monitored stories. Their ordering relative to both the hybrid and AttnRes alone changes with seed. Reporting just the better seed would change the interpretation.

## Do the controls isolate the proposed explanation?

In [T19](../../results/T19/diagnostics.json) as in [T07](../../results/T07/diagnostics.json), assigning masked positions the read gates for visible positions and vice versa raised reconstruction loss relative to assigning each position its own role average. This matches the predicted direction. It also occurred in [T13](../../results/T13/diagnostics.json) and [T01](../../results/T01/diagnostics.json). Role sensitivity therefore occurs without depth attention. These replacements intervene on a fitted model and rely on one corruption level. Their effect sizes cannot establish that the hybrid learned a better gate or that the mechanism caused the between-model difference.

The [second mHC transport audit](../../results/T19/balance.json) again found departures from exact column normalization. Compare the [finite-iteration analysis](09-finite-normalization.md). The study tests the implemented, approximate transport under one recipe.

## What was independently checked?

I reconstructed document means from the last compressed log-probability record of every completed masked run. The records had a common validation manifest, equal within-seed source and target budgets, and the same number of updates. I formed the interaction as the joint reduction minus both individual reductions, then recomputed every masked contrast, its seed standard deviation and its percentile interval by resampling paired documents. They agreed with the [reported estimates](../../results/validation-effects.json). The [T17](../../results/T17/hub-replay.json) and [T19](../../results/T19/hub-replay.json) pinned GPU replays agreed on all scores, top predictions and sampled continuations in the first validation batch.

Standard residuals took less training time than the alternatives, including when asking how long each alternative took to first reach standard’s final [monitored loss](../trajectories.md). Exposures are matched. Parameter counts, processing costs, host memory history and the number of predictions per update across different objectives require separate accounting. The validation panel is repeatedly observed. The final masked seed, the paired autoregressive comparison and the held-out results were incomplete at this review.
