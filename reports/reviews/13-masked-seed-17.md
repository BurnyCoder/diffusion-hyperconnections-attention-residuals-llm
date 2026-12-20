# What the first complete masked comparison establishes

[Matched scores and continuations](../validation.md) · [Paired loss changes](../validation-effects.md) · [Intervention evidence](../interventions.md) · [Hardware ledger](../progress.md) · [Prespecified decisions](../preregistration.md)

## Claim under review

The motivating question asks whether a text denoiser benefits from using both residual designs. There are several distinct ways to answer it. The first complete masked group at the same seed provides these preliminary observations on repeatedly monitored stories.

* **Compared with ordinary residuals**, the direct hybrid assigned more probability to the actual continuations on average. Its paired validation interval for G is above zero.
* **Compared with individual methods**, the point estimate favors the direct hybrid over both components. The interval for the improvement over plain depth attention is just above zero. The much smaller improvement over mHC is compatible with effects of either sign. Top-one accuracy was slightly higher for mHC than for the hybrid. The hybrid has not clearly improved on the stronger individual method.
* **Compared with adding the individual gains**, the estimate for S is negative. The conditional interval extends slightly above zero. These observations provide little support for a larger-than-additive gain. They do not prove a negative interaction. In particular, declaring the two pathways redundant would require stronger evidence.
* **Compared with MSAR**, the hybrid had a higher average loss and slower synchronized training. The loss interval spans zero. MSAR combines temporary convolution views, a different depth read and fusion. Its score cannot isolate the effect of replacing persistent streams alone.
* **Compared with autoregression**, the question remains unresolved at this stage. The primary result is a difference of two gains, not a ranking of the masked checkpoints. The separate interaction of all three binary choices compares S between the two objectives. [The later block-diffusion rows](../runs.md) are an extension.

## Challenges to the interpretation

The [screened inputs](../training-exposure.md) and [training schedules](../../results/schedule.json) agree within this seed. The code uses shared backbone initialization, ordered windows, per-update corruption and source-token counts. [The archive check](../../tests/test_validation_archive.py) reconstructs all paired validation contrasts and their uncertainty. Pairing controls the data and evaluation positions. It leaves differences in parameter count and compute. Standard residuals had the highest training throughput and lowest tensor allocation. The initial hybrid also had an [interruption](../amendments.md). Wall-clock comparisons have extra uncertainty from the order, thermal and system-load conditions.

The conclusions concern negative log probability for left-to-right revelation of fixed-length continuations. A single free sample tests a different behavior. In the [preselected drum example](../validation.md), all five models started with the same word and then diverged. The sampled endings include repetition, a new character absent from the prefix and awkward grammar. Neither correspondence to this one story nor a conditional loss improvement establishes broad reasoning ability.

The [downloaded mHC checkpoint](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/16b840b3805f77d7cd9abed22bd44c2a535b2059) reproduced the [first validation batch](../../results/T07/hub-replay.json) exactly, including its sampled continuations. The initial transfer returned a Windows device error in Xet. Retrying the pinned revision with [Xet disabled](https://huggingface.co/docs/huggingface_hub/en/package_reference/environment_variables#hfhubdisablexet) succeeded. The replay verifies the transferred weights on this machine. It uses the original scoring code and is not an independent replication of training.

The [earlier direct comparison](https://arxiv.org/html/2610.13630v1#S4.SS4) also gave a smaller gain than the sum of the component gains in a different setting. That is a qualitative agreement of point estimates only. It cannot establish replication of a Pile result with a different scale, objective and corpus. [The denoising precedent](https://arxiv.org/html/2610.18407v1#A2) used mHC-lite and reconstruction loss. [The depth-attention precedent](https://arxiv.org/html/2610.12495v1#S5.SS1) lacked the matched held-out comparison. These distinctions still apply after seeing our first validation panel.

## What changed when routing was disrupted?

Replacing the learned stream transport with the identity matrix damaged [mHC alone](../../results/T07/diagnostics.json) much more than [the hybrid](../../results/T01/diagnostics.json) in continuation scoring. On a separate reconstruction task, swapping the visible and masked gate averages was worse than matching them in both models. The increase was larger for mHC alone. Even the correctly matched averages performed worse than the original token-specific gates. The role calibration documents were disjoint from the scored documents. The reported uncertainty excludes variation of the fitted averages.

It is possible that the hybrid's depth pathway makes it less sensitive to a change in stream routing. These are distinct trained networks with different input scales and learned mixtures. Removing a path or replacing learned weights creates inputs the network has not been trained to handle. The interventions are useful evidence of reliance within a checkpoint. Comparing their magnitudes across models does not isolate a causal compensatory mechanism.

The [T07 matrix audit](../../results/T07/balance.json) shows that the largest column error was even larger than [in T01](../../results/T01/balance.json). Double precision at the same iteration count reproduces it. [The finite normalization analysis](09-finite-normalization.md) explains why this study cannot claim exact double stochasticity or an exact stability guarantee.

**Decision.** Continue in the registered order, retaining every model and both the positive and negative changes. No change to training, evaluation or sample selection is justified by this panel.
