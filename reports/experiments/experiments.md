# Experiment index

## Progress and key results

**2026-12-20 19:28 UTC** · 24 of 45 trained, 21 training runs left. Validation checks on frozen weights finished for 24 models. 0 of 45 held-out evaluations complete. Saved updates cover 401,408 of 737,280 (54.44%). 335,872 training updates remain (45.56%).

**What we see on validation** · On seeds 17, 29, the masked hybrid had lower average loss on the reference continuations compared with the standard masked model. It processed 27% as many source tokens per second as that baseline during training updates. Whether it improved on mHC alone remains unclear. The combined gain fell short of adding the two separate gains.

**Published weights** · Replayed 24 of 24 trained checkpoints from Hugging Face. First-batch validation scores, top predictions and sampled text matched exactly for 24 of 24 replays.

**First unfinished training run** · T24 (block diffusion, mHC, seed 29) has 8,192 saved updates. At update 8,192, validation loss was 2.00088 and token accuracy was 52.81%. Estimated training left for this run is 33.0 minutes. Updates averaged 95.9% GPU use and 0.86 CPU cores. Peaks in GiB were 1.50 for GPU tensors, 4.55 for the whole GPU, 2.62 for process RAM and 23.73 for system RAM. Next in order is T20 (autoregression, Direct hybrid, seed 29).

**Last completed training** · T23 (block diffusion, AttnRes, seed 29) reached 1.82421 validation loss and 55.32% token accuracy in 48.0 active minutes. Updates averaged 95.4% GPU use and 0.97 CPU cores. Peaks in GiB were 1.25 for GPU tensors, 4.24 for the whole GPU, 2.61 for process RAM and 23.28 for system RAM.

**Time and cost** · 16.90 active hours across completed runs. Local GPU, $0 cloud rental. GPU energy during completed runs’ updates was about 0.899 kWh. Partial runs add about 0.030 kWh through their saved steps. Matched runs suggest about 0.713 kWh for remaining updates.

**Time remaining** · About 13.3 h of active training remain. Including the median 2.9 min between runs gives about 14.3 h to the last training export. Held-out evaluation has a separate 45.0 h allowance. Final review and publication take additional time.

**Held-out question** · The primary comparison is unresolved. It requires masked and autoregressive standard and hybrid checkpoints for all three seeds.

**How to read validation** · Lower loss in nats per token is better. Parentheses give paired 95% intervals across repeatedly monitored stories. An interval spanning zero leaves the direction uncertain. These intervals exclude retraining uncertainty.

**Masked diffusion** · For seeds 17, 29, mean hybrid loss was 0.04156 (+0.02850 to +0.05457) lower than standard residuals, 0.00163 (−0.00926 to +0.01292) lower than mHC alone, 0.01547 (+0.00417 to +0.02700) lower than AttnRes alone and 0.01183 (−0.00020 to +0.02403) lower than MSAR (ranking changed across seeds). The joint gain fell short of the sum of the separate gains by 0.02446 (+0.00938 to +0.03923).

**Block diffusion** · For seeds 17, 29, mean hybrid loss was 0.03027 (+0.01922 to +0.04149) lower than standard residuals, 0.01115 (+0.00103 to +0.02110) lower than AttnRes alone and 0.00937 (−0.00138 to +0.01992) lower than MSAR (ranking changed across seeds). For seed 17, mean hybrid loss was 0.00315 (−0.00938 to +0.01551) lower than mHC alone. The joint gain fell short of the sum of the separate gains by 0.02615 (+0.00663 to +0.04580).

**Autoregression** · For seed 17, mean hybrid loss was 0.01749 (+0.00555 to +0.02953) lower than standard residuals, 0.00370 (−0.00973 to +0.01711) lower than mHC alone, 0.01930 (+0.00565 to +0.03318) lower than AttnRes alone and 0.00603 (−0.00847 to +0.02056) higher than MSAR. The joint gain exceeded the sum of the separate gains by 0.00551 (−0.01355 to +0.02445).

**AttnRes alone** · Standard loss minus AttnRes loss on validation. Positive favors AttnRes. Masked diffusion (seeds 17, 29) +0.02610 (+0.01388 to +0.03816). Block diffusion (seeds 17, 29) +0.01912 (+0.00721 to +0.03115). Autoregression (seed 17) −0.00181 (−0.01615 to +0.01239).

**Gain by objective** · On seed 17, the masked gain minus the autoregressive gain was +0.01840 (−0.00159 to +0.03883) on validation. The direction is uncertain.

**Block comparison** · On seed 17, the block gain minus the autoregressive gain was +0.02668 (+0.00776 to +0.04521) on validation. The document interval is above zero.

**Three-way interaction** · On seed 17, the masked interaction minus the autoregressive interaction was −0.02505 (−0.05276 to +0.00325) on validation. The direction is uncertain.

**Block interaction** · On seed 17, the block interaction minus the autoregressive interaction was −0.03166 (−0.05974 to −0.00470) on validation. The document interval is below zero.

[Progress and hardware](../progress.md) · [Model sizes](../parameters.md) · [Time assumptions](../compute.md) · [Paired validation scores](../validation-effects.md) · [All held-out results](../endpoints.md)

### Remaining training by seed

| Seed | Trained | Tested | Saved updates | Training min left | Training h left |
| --- | --- | --- | --- | --- | --- |
| 17 | 15/15 | 0/15 | 245,760 | 0.0 | 0.00 |
| 29 | 9/15 | 0/15 | 155,648 | 184.9 | 3.08 |
| 43 | 0/15 | 0/15 | 0 | 615.9 | 10.26 |

### Measured training time, hardware and energy

Minutes include validation and checkpointing during active training. An asterisk marks a saved partial run. GPU use and CPU cores are time averages during updates. Memory columns are peaks in GiB. VRAM covers allocated tensors and Device covers the whole GPU. RSS sums resident memory for the training process and its children. The process can retain memory from earlier runs, so RSS cannot isolate the RAM required by a model. RAM covers the whole computer. GPU Wh estimates whole-device watt-hours during optimizer updates. It includes other GPU work and excludes CPU power, validation and idle time. A dash means no reading.

| Run | Seed | Family | Design | Min | GPU % | VRAM | Device | Cores | RSS | RAM | GPU Wh |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | 17 | Masked | Direct hybrid | 47.8 | 92.2 | 1.23 | 4.96 | 0.78 | 1.88 | 23.76 | 40.12 |
| T37 | 17 | Masked | MSAR | 40.2 | 93.2 | 0.72 | 4.53 | 0.95 | 1.98 | 25.52 | 35.06 |
| T03 | 17 | Masked | Standard | 13.3 | 85.1 | 0.40 | 4.22 | 0.94 | 0.84 | 24.55 | 10.76 |
| T05 | 17 | Masked | AttnRes | 25.0 | 90.8 | 0.72 | 4.39 | 0.95 | 1.65 | 25.69 | 21.15 |
| T07 | 17 | Masked | mHC | 32.4 | 91.9 | 0.87 | 5.02 | 0.91 | 1.88 | 25.55 | 27.71 |
| T09 | 17 | Block | Direct hybrid | 96.0 | 97.3 | 2.16 | 6.62 | 0.75 | 2.04 | 25.42 | 88.20 |
| T43 | 17 | Block | MSAR | 77.5 | 95.3 | 0.72 | 4.90 | 0.77 | 2.23 | 25.94 | 67.82 |
| T10 | 17 | Block | Standard | 22.1 | 87.1 | 0.60 | 4.87 | 0.94 | 0.96 | 27.01 | 18.63 |
| T11 | 17 | Block | AttnRes | 48.2 | 93.9 | 1.25 | 6.05 | 0.91 | 1.86 | 27.70 | 43.01 |
| T12 | 17 | Block | mHC | 65.9 | 94.3 | 1.50 | 5.95 | 0.81 | 2.03 | 27.31 | 59.51 |
| T08 | 17 | AR | Direct hybrid | 46.6 | 86.7 | 1.18 | 5.42 | 0.78 | 2.03 | 26.66 | 41.29 |
| T38 | 17 | AR | MSAR | 37.5 | 91.9 | 0.72 | 4.36 | 0.97 | 2.54 | 23.77 | 33.93 |
| T02 | 17 | AR | Standard | 12.5 | 80.6 | 0.40 | 4.06 | 0.97 | 1.84 | 23.65 | 10.86 |
| T04 | 17 | AR | AttnRes | 24.1 | 85.9 | 0.72 | 4.48 | 0.97 | 1.92 | 24.47 | 21.79 |
| T06 | 17 | AR | mHC | 31.2 | 89.5 | 0.87 | 4.48 | 0.95 | 2.02 | 25.10 | 28.16 |
| T13 | 29 | Masked | Direct hybrid | 45.6 | 93.4 | 1.18 | 4.05 | 0.82 | 1.83 | 21.62 | 39.80 |
| T39 | 29 | Masked | MSAR | 39.3 | 93.2 | 0.72 | 3.64 | 0.96 | 2.51 | 22.19 | 34.47 |
| T15 | 29 | Masked | Standard | 12.8 | 83.1 | 0.40 | 3.24 | 0.96 | 2.52 | 22.20 | 10.60 |
| T17 | 29 | Masked | AttnRes | 24.3 | 90.6 | 0.72 | 3.61 | 0.96 | 1.65 | 21.10 | 20.80 |
| T19 | 29 | Masked | mHC | 32.1 | 91.4 | 0.87 | 3.73 | 0.95 | 1.90 | 21.54 | 27.71 |
| T21 | 29 | Block | Direct hybrid | 94.1 | 97.0 | 2.16 | 5.21 | 0.77 | 2.53 | 23.33 | 85.94 |
| T44 | 29 | Block | MSAR | 75.9 | 96.2 | 0.68 | 3.72 | 0.80 | 2.58 | 23.50 | 69.44 |
| T22 | 29 | Block | Standard | 21.5 | 89.9 | 0.60 | 3.54 | 0.97 | 2.61 | 23.30 | 18.91 |
| T23 | 29 | Block | AttnRes | 48.0 | 95.4 | 1.25 | 4.24 | 0.97 | 2.61 | 23.28 | 43.56 |
| T24* | 29 | Block | mHC | 32.5 | 95.9 | 1.50 | 4.55 | 0.86 | 2.62 | 23.73 | 30.00 |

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
| T06 | 17 | AR | mHC | 6,542,664 | 16384 | 1.3980 | 63.3% | — | — | — | — | 76929 | 0.87 |
| T13 | 29 | Masked | Direct hybrid | 6,547,464 | 16384 | 2.0061 | 52.6% | — | — | — | — | 54691 | 1.18 |
| T39 | 29 | Masked | MSAR | 6,298,675 | 16384 | 2.0402 | 51.4% | — | — | — | — | 63235 | 0.72 |
| T15 | 29 | Masked | Standard | 6,099,648 | 16384 | 2.0534 | 51.4% | — | — | — | — | 202200 | 0.40 |
| T17 | 29 | Masked | AttnRes | 6,104,448 | 16384 | 2.0221 | 52.4% | — | — | — | — | 104317 | 0.72 |
| T19 | 29 | Masked | mHC | 6,542,664 | 16384 | 2.0080 | 52.3% | — | — | — | — | 78156 | 0.87 |
| T21 | 29 | Block | Direct hybrid | 6,547,464 | 16384 | 1.8168 | 55.7% | — | — | — | — | 25461 | 2.16 |
| T44 | 29 | Block | MSAR | 6,298,675 | 16384 | 1.8161 | 55.8% | — | — | — | — | 31449 | 0.68 |
| T22 | 29 | Block | Standard | 6,099,648 | 16384 | 1.8331 | 55.4% | — | — | — | — | 114137 | 0.60 |
| T23 | 29 | Block | AttnRes | 6,104,448 | 16384 | 1.8242 | 55.3% | — | — | — | — | 50131 | 1.25 |
| T24 | 29 | Block | mHC | 6,542,664 | 8192 | 2.0009 | 52.8% | — | — | — | — | 36657 | 1.50 |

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
- [T06 · AR · mHC · seed 17](T06/experiment.md) · [Observations](T06/learnings.md)
- [T13 · Masked · Direct hybrid · seed 29](T13/experiment.md) · [Observations](T13/learnings.md)
- [T39 · Masked · MSAR · seed 29](T39/experiment.md) · [Observations](T39/learnings.md)
- [T15 · Masked · Standard · seed 29](T15/experiment.md) · [Observations](T15/learnings.md)
- [T17 · Masked · AttnRes · seed 29](T17/experiment.md) · [Observations](T17/learnings.md)
- [T19 · Masked · mHC · seed 29](T19/experiment.md) · [Observations](T19/learnings.md)
- [T21 · Block · Direct hybrid · seed 29](T21/experiment.md) · [Observations](T21/learnings.md)
- [T44 · Block · MSAR · seed 29](T44/experiment.md) · [Observations](T44/learnings.md)
- [T22 · Block · Standard · seed 29](T22/experiment.md) · [Observations](T22/learnings.md)
- [T23 · Block · AttnRes · seed 29](T23/experiment.md) · [Observations](T23/learnings.md)
- [T24 · Block · mHC · seed 29](T24/experiment.md) · [Observations](T24/learnings.md)

[Eight core combinations](../combinations.md) · [Schedule](../runs.md) · [Hyperparameters and objectives](../architecture.md) · [Data](../../results/data/manifest.json)
