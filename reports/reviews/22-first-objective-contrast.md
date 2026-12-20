# Does the hybrid help a denoiser more? First matched validation comparison

[Preregistered question and practical reference](../preregistration.md#main-hypothesis-and-decision) · [Paired loss differences](../validation-effects.md) · [Scheduled measurements](../validation.md) · [Raw score checks](../../tests/test_validation_archive.py)

## Reconstruct the comparison before interpreting it

For each story, subtract the mean loss of the hybrid from that of the standard model under the same objective. Subtract the autoregressive gain from the masked gain on that same story. A positive value means the hybrid lowered loss more under masked diffusion. The [archive test](../../tests/test_validation_archive.py) reconstructs these differences from the recorded token log probabilities and checks the paired document intervals. This verifies the reporting code. Generalization requires separate test data.

The [standard masked](../../results/T03/integrity.json), [hybrid masked](../../results/T01/integrity.json), [standard autoregressive](../../results/T02/integrity.json) and [hybrid autoregressive](../../results/T08/integrity.json) ledgers share the validation panel identity and training horizon. None of the four checkpoints was chosen for its loss. The [baseline release](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/b955a50dc3628b2b88ee1883bf70eeffc1864d8a/checkpoints/T02) reproduced every archived score, top prediction and sample on the [first validation batch](../../results/T02/hub-replay.json). Standard residuals have no learned stream mixer or depth read, so the [empty intervention set](../../results/T02/diagnostics.json) is expected.

## What favors the prediction?

The hybrid improved mean validation loss within masked diffusion and autoregression. Both paired intervals are positive. The point estimate for the masked gain minus the autoregressive gain exceeds the [practical reference](../preregistration.md). Its interval includes a slight reversal, no difference and an effect above that reference. A gain in each family alone does not establish a difference between the gains. The comparison remains inconclusive.

For [block diffusion](19-block-seed-17.md), the corresponding difference from autoregression has a positive document interval. This is a separate secondary comparison. Substituting it for the primary masked contrast after seeing results would change the research question. These unadjusted intervals describe variation among the monitored stories at one fixed seed. They do not measure variation across training runs. Preserve both additional seeds and the sealed test.

## What did improved likelihood cost?

The [time comparison](../trajectories.md) shows that the autoregressive hybrid and MSAR both reached the standard model's final validation loss with fewer source tokens and more time. The [standard sample](../experiments/T02/experiment.md) also keeps the bird and drum together. This illustrates why one generated example cannot rank probability models. The [parameter inventory](../parameters.md) and [target counts](../progress.md) identify capacity and supervision differences. The causal model predicts every position during training. The denoisers predict only selected positions.
