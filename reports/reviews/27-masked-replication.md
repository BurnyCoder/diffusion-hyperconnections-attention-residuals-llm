# What replicated in the second masked hybrid?

[Training and validation by seed](../validation.md) · [Frozen interventions and intervals](../interventions.md) · [Decision rule](../preregistration.md) · [Checkpoint replay](../../results/T13/hub-replay.json)

## Does the trained model use both inputs?

With the weights fixed, suppressing the stream read or the depth read increased continuation loss on both [T01](../../results/T01/diagnostics.json) and [T13](../../results/T13/diagnostics.json). Equal weighting of the depth sources also raised loss. Substituting identity for the learned stream transport had a much smaller cost than omitting the whole stream read. The identity control preserves other components of the [stream calculation](../../src/residual_lab/residuals.py). Each comparison uses the unaltered version of its own checkpoint.

The [hybrid adds both reads](../../src/residual_lab/model.py). Removing a term changes the distribution of subsequent inputs, including their scale. A large change under removal can occur even if a model trained without that input learns to compensate. For the engineering question, use the [from-scratch comparisons](../validation-effects.md) with standard residuals, mHC alone and AttnRes alone. The fixed-weight effects cannot establish an advantage of the combined training procedure.

## Are the gates sensitive to whether a token is visible?

The [role intervention](../../src/residual_lab/diagnose.py) averages gates on separate calibration stories. It assigns each input either the mean for its own visibility status or the opposite mean. Swapping the means increased masked reconstruction loss on both hybrids, as the preregistered mechanism prediction anticipated. Even the matching means incurred a loss relative to the original gates. Matching visibility alone therefore did not recover the performance of token-dependent routing in these runs.

This test uses a fixed level of corruption. Its loss is per masked token. The continuation experiment reveals the correct ending one token at a time and uses a different conditioning context. The two effects have different interpretations. The [matrix measurements](../../results/T13/balance.json) also show residual deviations from unit column sums. The transport is approximate.

## How far does the evidence go?

I independently recovered the continuation differences from the final archived validation and control log probabilities, then recomputed the role differences from the stored document losses. The per-document differences, their means and the paired percentile limits agreed with both reports. The [audit code](../../src/residual_lab/integrity.py) documents the expected archive structure. The [pinned T13 weights](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/251ed27bded921dc0f428e32c85b9ef49dc082ba) also reproduced the first validation batch on the study GPU, including the sampled text.

Changing the training seed left these directions intact on the same repeatedly observed stories. The document intervals condition on the trained weights and gate calibration. The experiments share the validation panel, and no held-out outcomes were available at this review. A change of seed provides a check on retraining sensitivity. It does not supply independent test documents or settle the primary comparison.
