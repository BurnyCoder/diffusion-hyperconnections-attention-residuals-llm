# Experiment index

## Progress and key results

**2026-12-20 11:07 UTC** · 14 of 45 trained, 31 training runs left. Validation checks on frozen weights finished for 13 models. 0 of 45 held-out evaluations complete. Saved updates cover 229,376 of 737,280 (31.11%).

**What we see on validation** · On seed 17, the masked hybrid had lower average loss on the reference continuations compared with the standard masked model. It processed 27% as many source tokens per second as that baseline during training updates. Whether it improved on mHC alone remains unclear.

**First unfinished training run** · T06 (autoregression, mHC, seed 17). Next in order is T13 (masked diffusion, Direct hybrid, seed 29).

**Last completed training** · T04 (autoregression, AttnRes, seed 17) reached 1.41362 validation loss and 62.56% token accuracy in 24.1 active minutes. Mean GPU use was 85.9% and mean CPU use was 0.97 cores. Peak tensor allocation was 0.72 GiB and peak process RAM was 1.92 GiB.

**Time and cost** · 9.82 active hours across completed runs. Local GPU, $0 cloud rental. Sampled GPU energy during recorded updates was about 0.520 kWh. Estimated training left is 21.3 h using observed rates and 21.9 h using pilot times for unmeasured designs. Allow another 45.0 h for evaluation, plus review and publication.

**Held-out question** · The primary comparison is unresolved. It requires masked and autoregressive standard and hybrid checkpoints for all three seeds.

**How to read validation** · Lower loss in nats per token is better. Parentheses give paired 95% intervals across repeatedly monitored stories. An interval spanning zero leaves the direction uncertain. These intervals exclude retraining uncertainty.

**Masked diffusion** · For seed 17, hybrid loss was 0.03589 (+0.02010 to +0.05194) lower than standard residuals, 0.00140 (−0.01235 to +0.01553) lower than mHC alone, 0.01495 (+0.00105 to +0.02910) lower than AttnRes alone and 0.01036 (−0.00592 to +0.02621) higher than MSAR. The joint gain fell short of the sum of the separate gains by 0.01954 (−0.00025 to +0.03903).

**Block diffusion** · For seed 17, hybrid loss was 0.04417 (+0.03026 to +0.05842) lower than standard residuals, 0.00315 (−0.00938 to +0.01551) lower than mHC alone, 0.01487 (+0.00063 to +0.02888) lower than AttnRes alone and 0.01940 (+0.00486 to +0.03402) lower than MSAR. The joint gain fell short of the sum of the separate gains by 0.02615 (+0.00663 to +0.04580).

**Autoregression** · For seed 17, hybrid loss was 0.01749 (+0.00555 to +0.02953) lower than standard residuals, 0.01930 (+0.00565 to +0.03318) lower than AttnRes alone and 0.00603 (−0.00847 to +0.02056) higher than MSAR.

**Gain by objective** · On seed 17, the masked gain minus the autoregressive gain was +0.01840 (−0.00159 to +0.03883) on validation. Positive values favor masked diffusion.

[Progress and hardware](../progress.md) · [Model sizes](../parameters.md) · [Time assumptions](../compute.md) · [Paired validation scores](../validation-effects.md) · [All held-out results](../endpoints.md)

Loss is the mean negative log probability of the hidden reference tokens. A pair counts as correct only when both answers follow the changed fact. A dash means unmeasured.

| Model | Seed | Family | Residuals | Parameters | Update | Val. NLL ↓ | Val. acc. ↑ | Test NLL ↓ | Web NLL ↓ | Recall pair ↑ | Deduction pair ↑ | Source tok/s | Peak GiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | 17 | Masked | Direct hybrid | 6,547,464 | 16384 | 2.0030 | 52.5% | — | — | — | — | 53732 | 1.23 |
| T37 | 17 | Masked | MSAR | 6,298,675 | 16384 | 1.9926 | 52.9% | — | — | — | — | 62060 | 0.72 |
| T03 | 17 | Masked | Standard | 6,099,648 | 16384 | 2.0389 | 52.3% | — | — | — | — | 197146 | 0.40 |
| T05 | 17 | Masked | AttnRes | 6,104,448 | 16384 | 2.0179 | 52.0% | — | — | — | — | 101975 | 0.72 |
| T07 | 17 | Masked | mHC | 6,542,664 | 16384 | 2.0044 | 52.5% | — | — | — | — | 77878 | 0.87 |
| T09 | 17 | Block | Direct hybrid | 6,547,464 | 16384 | 1.7903 | 56.4% | — | — | — | — | 24859 | 2.16 |
| T43 | 17 | Block | MSAR | 6,298,675 | 16384 | 1.8097 | 56.1% | — | — | — | — | 32040 | 0.72 |
| T10 | 17 | Block | Standard | 6,099,648 | 16384 | 1.8345 | 55.4% | — | — | — | — | 113654 | 0.60 |
| T11 | 17 | Block | AttnRes | 6,104,448 | 16384 | 1.8052 | 55.5% | — | — | — | — | 50326 | 1.25 |
| T12 | 17 | Block | mHC | 6,542,664 | 16384 | 1.7935 | 56.2% | — | — | — | — | 36589 | 1.50 |
| T08 | 17 | AR | Direct hybrid | 6,547,464 | 16384 | 1.3943 | 63.5% | — | — | — | — | 51952 | 1.18 |
| T38 | 17 | AR | MSAR | 6,298,675 | 16384 | 1.3883 | 63.6% | — | — | — | — | 64038 | 0.72 |
| T02 | 17 | AR | Standard | 6,099,648 | 16384 | 1.4118 | 63.3% | — | — | — | — | 197831 | 0.40 |
| T04 | 17 | AR | AttnRes | 6,104,448 | 16384 | 1.4136 | 62.6% | — | — | — | — | 99716 | 0.72 |

- [T01 · Masked · Direct hybrid · seed 17](T01/experiment.md) · [Observations](T01/learnings.md)
- [T37 · Masked · MSAR · seed 17](T37/experiment.md) · [Observations](T37/learnings.md)
- [T03 · Masked · Standard · seed 17](T03/experiment.md) · [Observations](T03/learnings.md)
- [T05 · Masked · AttnRes · seed 17](T05/experiment.md) · [Observations](T05/learnings.md)
- [T07 · Masked · mHC · seed 17](T07/experiment.md) · [Observations](T07/learnings.md)
- [T09 · Block · Direct hybrid · seed 17](T09/experiment.md) · [Observations](T09/learnings.md)
- [T43 · Block · MSAR · seed 17](T43/experiment.md) · [Observations](T43/learnings.md)
- [T10 · Block · Standard · seed 17](T10/experiment.md) · [Observations](T10/learnings.md)
- [T11 · Block · AttnRes · seed 17](T11/experiment.md) · [Observations](T11/learnings.md)
- [T12 · Block · mHC · seed 17](T12/experiment.md) · [Observations](T12/learnings.md)
- [T08 · AR · Direct hybrid · seed 17](T08/experiment.md) · [Observations](T08/learnings.md)
- [T38 · AR · MSAR · seed 17](T38/experiment.md) · [Observations](T38/learnings.md)
- [T02 · AR · Standard · seed 17](T02/experiment.md) · [Observations](T02/learnings.md)
- [T04 · AR · AttnRes · seed 17](T04/experiment.md) · [Observations](T04/learnings.md)

[Eight core combinations](../combinations.md) · [Schedule](../runs.md) · [Hyperparameters and objectives](../architecture.md) · [Data](../../results/data/manifest.json)
