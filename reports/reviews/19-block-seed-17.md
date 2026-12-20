# What the first complete block diffusion comparison establishes

[Scheduled runs](../runs.md) · [Matched scores and samples](../validation.md) · [Paired loss differences](../validation-effects.md) · [Measurement checks](../../results/T12/integrity.json)

## Does adding the second mechanism help?

The [block hybrid](../../results/T09/train.json) assigned the greatest average log probability to the validation continuations among the five block models. Its paired advantage over [standard residuals](../../results/T10/train.json), [Block AttnRes](../../results/T11/train.json) and [MSAR](../../results/T43/train.json) was positive throughout each document interval. The comparison with [mHC](../../results/T12/train.json) spans both signs. The hybrid and mHC also changed order close to the endpoint. We retain the planned final comparison.

On this seed the joint loss reduction fell short of adding the two separate gains. The [block interaction interval](../validation-effects.md) stays below zero. The corresponding masked interval crosses zero. A negative interaction can coexist with the lowest average loss. It does not show why the improvements overlap. We monitored these stories throughout training, compared multiple related contrasts and have only one training seed per model so far. The [primary question](../preregistration.md) needs the held-out comparison to autoregression and additional seeds.

## What else changed?

The [weight inventory](../parameters.md) verifies that the hybrid adds the query matrix of AttnRes to the full mHC model. This makes mHC a close comparison in parameter count. All models use the same backbone, yet their total sizes, operations and speeds differ. These comparisons cannot separate extra capacity from the effect of routing. The [time to the standard endpoint](../trajectories.md) was longer for every alternative, even though each first reached that loss after seeing fewer source tokens. Scheduled observations only bound the time of crossing. [Storage recovery](../amendments.md) and concurrent reporting further limit timing claims.

## Is transport necessary? How well does the constraint hold?

With the weights frozen, replacing the learned stream transport with the identity raised loss much more for [mHC](../../results/T12/diagnostics.json) than for the [direct hybrid](../../results/T09/diagnostics.json). This repeats the direction observed in masked diffusion. The [controls](../interventions.md) measure sensitivity to an intervention. They cannot establish compensation by depth attention or predict the result of training with identity transport.

The [mHC transport audit](../../results/T12/balance.json) shows substantial deviations from unit column sums in the upper tail. The [hybrid](../../results/T09/balance.json) also has deviations. The [independent log-domain calculation](../../src/residual_lab/balance.py) reproduced the worst mHC deviation at the training iteration count in double precision. More normalization cycles reduced the error on these same logits. This checks finite [Sinkhorn normalization](https://arxiv.org/html/2601.05732v1#S4.SS3) on one batch. The product of transport matrices omits nonlinear branches. The diagnostic gives no language score for a network trained with tighter normalization. Keep the registered iteration count fixed and describe the constraint as approximate.

## Can the record be reproduced?

The [Hub checkpoint](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/373c4701512840b17dbe5f0b11b366e6df8d226b/checkpoints/T12) matched the export digest. On the original GPU the [replay](../../results/T12/hub-replay.json) reproduced every archived token score, top prediction and sampled continuation of the first validation batch with the same scorer. The [sample](../experiments/T12/experiment.md) continues the drum story but introduces unexplained actions. A favorable teacher-forced loss does not guarantee coherent generation.

For the next comparison, the [training objective](../../src/residual_lab/objective.py) shifts the text and prepends a start token. The [autoregressive scorer](../../src/residual_lab/score.py) scores the same suffix positions with that shift and causal attention. The [prefix checks](../../tests/test_score.py) reconstruct each permitted prefix explicitly. Matching source text still leaves different counts of prediction targets. No data split, learning schedule, stopping rule or hypothesis has changed.
