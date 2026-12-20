# Review at the end of active training

[Amendment](../amendments.md#evaluation-after-t24) · [Paired validation comparisons](../validation-effects.md) · [All training runs](../runs.md) · [Frozen control comparisons](../interventions.md)

## Which findings replicated on validation?

The block hybrid improved over standard residuals and over depth attention alone on each available seed. Its gain over the standard model shrank on replication. The direct comparison with mHC alone **changed direction**. The hybrid had lower validation loss on seed 17 and higher loss on seed 29. The comparison with MSAR changed direction too. The paired document intervals for these two comparisons include zero. Neither equivalence nor superiority over every component follows. The joint gain fell short of adding the two separate gains on each available seed. This algebraic interaction does not identify which computations caused it.

Replacing the learned stream transport by identity in the trained mHC model hurt validation loss. That intervention changes the computation of a network trained with the original routing. It does not show that training the direct hybrid improves over training mHC alone. See the [archived intervention](../../results/T24/diagnostics.json) and the [trained comparison](../validation.md).

## A limitation of finite scaling

On the [last mHC checkpoint](../../results/T24/balance.json), the worst individual column-sum deviation on the diagnostic batch approached one. The [hybrid on the same seed](../../results/T21/balance.json) showed a smaller maximum. The log-space double-precision calculation reproduced both discrepancies at the study's fixed iteration count. Extending the calculation on identical scores reduced the deviations. The implementation therefore approximates a doubly stochastic matrix, sometimes poorly. The pure transport product excludes reads, writes and nonlinear layers. Its smaller errors do not establish end-to-end stability. These diagnostics did not change the checkpoints or the testing policy. [Procedure and prior work](../interventions.md#finite-normalization-in-mhc) · [Code](../../src/residual_lab/balance.py)

## Checks before opening held-out results

I recomputed the masked and block seed contrasts and document intervals from the archived final log probabilities. I also checked matched panel identities and token budgets within each objective and seed, and verified the final [published-weight replay](../../results/T24/hub-replay.json) against the training record. The original process stopped at the pause marker after T24 diagnostics. Its last automatic training and diagnostic editions still counted the full original schedule. The refreshed [progress ledger](../progress.md) applies the amended schedule. Only the complete prefix through T24 is eligible for testing. The deferred models have no scores and the primary decision remains unresolved. [Boundary review](31-evaluation-boundary.md) · [Original analysis rule](../preregistration.md#failure-and-reporting-rules)
