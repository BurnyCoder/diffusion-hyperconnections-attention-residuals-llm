# Study summary

## Progress and key results

**2026-12-20 19:44 UTC** · 24 of 25 active runs trained, 24 checked, 0 of 25 held-out evaluations complete. Saved 405,504 of 409,600 active updates (99.00% active, 55.00% of the original 737,280). 20 of the original 45 runs are postponed. The researcher moved evaluation to after T24, leaving only seed 17 for the primary contrast.

**What we see on validation** · On seeds 17, 29, the masked hybrid had lower average loss on the reference continuations compared with the standard masked model. It processed 27% as many source tokens per second as that baseline during training updates. Whether it improved on mHC alone remains unclear. The combined gain fell short of adding the two separate gains.

**Published weights** · Replayed 24 of 24 trained checkpoints from Hugging Face. First-batch validation scores, top predictions and sampled text matched exactly for 24 of 24 replays.

**First unfinished training run** · T24 (block diffusion, mHC, seed 29) has 12,288 saved updates. At update 12,288, validation loss was 1.86980 and token accuracy was 54.59%. Estimated training left for this run is 16.5 minutes. Updates averaged 95.1% GPU use and 0.85 CPU cores. Peaks in GiB were 1.50 for GPU tensors, 5.15 for the whole GPU, 2.62 for process RAM and 26.82 for system RAM.

**Last completed training** · T23 (block diffusion, AttnRes, seed 29) reached 1.82421 validation loss and 55.32% token accuracy in 48.0 active minutes. Updates averaged 95.4% GPU use and 0.97 CPU cores. Peaks in GiB were 1.25 for GPU tensors, 4.24 for the whole GPU, 2.61 for process RAM and 23.28 for system RAM.

**Time and cost** · 16.90 active hours across completed runs. Local GPU, $0 cloud rental. GPU energy during completed runs’ updates was about 0.899 kWh. Partial runs add about 0.045 kWh through their saved steps. Matched runs suggest about 0.015 kWh for remaining updates.

**Time remaining** · About 0.3 h of active training remain. Held-out evaluation has a separate 28.3 h allowance. Final review and publication take additional time.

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

[Progress and hardware](progress.md) · [Model sizes](parameters.md) · [Time assumptions](compute.md) · [Paired validation scores](validation-effects.md) · [All held-out results](endpoints.md) · [Evaluation amendment](amendments.md)

### Remaining training by seed

| Seed | Trained | Tested | Postponed | Saved updates | Train min left | Training h left |
| --- | --- | --- | --- | --- | --- | --- |
| 17 | 15/15 | 0/15 | 0 | 245,760 | 0.0 | 0.00 |
| 29 | 9/10 | 0/10 | 5 | 159,744 | 16.5 | 0.27 |
| 43 | — | — | 15 | 0 | 0.0 | 0.00 |

## Model sizes

A parameter is a number the model can learn. Each row gives the count for **one model**. The same design has the same size across masked diffusion, block diffusion, autoregression and all seeds. Each run trains its own weights.

| Residual design | Parameters | Extra vs. standard | Increase |
| --- | --- | --- | --- |
| Standard | 6,099,648 | 0 | Baseline |
| AttnRes | 6,104,448 | +4,800 | +0.08% |
| MSAR | 6,298,675 | +199,027 | +3.26% |
| mHC | 6,542,664 | +443,016 | +7.26% |
| Direct hybrid | 6,547,464 | +447,816 | +7.34% |

The hybrid has more parameters than the standard model, so a gain could reflect the extra capacity as well as how the model uses it. [How we counted tied weights](parameters.md) · [Run order](runs.md)

The [pilot](../results/pilot/P01/timing.json) measured 166.2 ms at the 90th percentile. The [locked schedule](../results/schedule.json) uses 16,384 updates and 134,217,728 source tokens per run. The initial projection including overhead was 108.05 hours.

## Diffusion LLM + mHC + Attention Residuals

Can we improve text prediction by combining all three? Earlier work reports gains for two pairs, one using mHC-lite. For diffusion with depth attention, we found a related model but no controlled held-out gain.

Diffusion switches between full-sequence masked diffusion (Yes) and autoregressive next-token prediction (AR, No). mHC means manifold-constrained hyper-connections. AttnRes means Block Attention Residuals.

| Diffusion LM | mHC | AttnRes | Architecture | Earlier evidence · lower loss is better | Our runs |
| :---: | :---: | :---: | --- | --- | --- |
| No | No | No | AR baseline | Pile loss 1.898. [Qin](https://arxiv.org/html/2610.13630v1#S4.SS4) | T02, T14, T26 |
| **Yes** | No | No | Masked diffusion | FineWeb-Edu validation reconstruction loss 3.6055. [Alimaskina](https://arxiv.org/html/2610.18407v1#A2) | T03, T15, T27 |
| No | **Yes** | No | AR + mHC | Pile loss 1.871 vs 1.898 for standard residuals. [Qin](https://arxiv.org/html/2610.13630v1#S4.SS4) | T06, T18, T30 |
| No | No | **Yes** | AR + AttnRes | Pile loss 1.867 vs 1.898 for standard residuals. [Qin](https://arxiv.org/html/2610.13630v1#S4.SS4) | T04, T16, T28 |
| No | **Yes** | **Yes** | mHC + AttnRes | Direct sum achieved 1.861 Pile loss vs 1.867 for AttnRes alone. [Qin](https://arxiv.org/html/2610.13630v1#S4.SS4) | T08, T20, T32 |
| **Yes** | **Yes** | No | Diffusion + mHC | Four-stream mHC-lite reduced reconstruction loss from 3.6055 to 3.5422. The mixer differs. [Alimaskina](https://arxiv.org/html/2610.18407v1#A2) | T07, T19, T31 |
| **Yes** | No | **Yes** | Diffusion + AttnRes | A related denoiser reached 0.386 training loss at all three block sizes. No held-out gain was established. [Kairos](https://arxiv.org/html/2610.12495v1#S5.SS1) | T05, T17, T29 |
| **Yes** | **Yes** | **Yes** | **All three** | Our search found no verified text diffusion experiment combining both residual methods. This is our main test. [Review](https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm/blob/main/reports/literature-review.md) | **T01, T13, T25** |

Compare numbers only within a source and metric. The earlier losses come from different corpora, scales and objectives. Run IDs follow seeds 17, 29 and 43. Block diffusion and Multi-Stream Attention Residuals (MSAR) are separate extensions.

**What we test.** Does adding both residual methods lower continuation loss more in masked diffusion than in autoregression? We also test whether the joint gain exceeds the sum of the individual gains.

### Matched final validation loss

Each model cell shows a run ID and its final loss or training status. A percentage counts saved updates in an unfinished run. Only completed runs contribute to the two differences. Each row compares the same validation stories, seed and number of training updates. Lower loss in nats per target token is better. A positive difference favors the method on the right of the subtraction sign. A dash means the comparison is pending. These descriptive validation results cannot settle the held-out hypothesis.

| Seed<br>Objective | Standard | mHC | AttnRes | Direct hybrid | MSAR | Standard − hybrid | Hybrid − MSAR |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 17<br>Masked | T03<br>2.03888 | T07<br>2.00439 | T05<br>2.01795 | T01<br>2.00299 | T37<br>1.99263 | +0.03589 | +0.01036 |
| 17<br>Block | T10<br>1.83447 | T12<br>1.79345 | T11<br>1.80517 | T09<br>1.79030 | T43<br>1.80970 | +0.04417 | -0.01940 |
| 17<br>AR | T02<br>1.41181 | T06<br>1.39802 | T04<br>1.41362 | T08<br>1.39433 | T38<br>1.38830 | +0.01749 | +0.00603 |
| 29<br>Masked | T15<br>2.05337 | T19<br>2.00800 | T17<br>2.02212 | T13<br>2.00614 | T39<br>2.04016 | +0.04724 | -0.03402 |
| 29<br>Block | T22<br>1.83315 | T24<br>75% saved | T23<br>1.82421 | T21<br>1.81678 | T44<br>1.81613 | +0.01637 | +0.00065 |
| 29<br>AR | T14<br>Postponed | T18<br>Postponed | T16<br>Postponed | T20<br>Postponed | T40<br>Postponed | — | — |
| 43<br>Masked | T27<br>Postponed | T31<br>Postponed | T29<br>Postponed | T25<br>Postponed | T41<br>Postponed | — | — |
| 43<br>Block | T34<br>Postponed | T36<br>Postponed | T35<br>Postponed | T33<br>Postponed | T45<br>Postponed | — | — |
| 43<br>AR | T26<br>Postponed | T30<br>Postponed | T28<br>Postponed | T32<br>Postponed | T42<br>Postponed | — | — |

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
| T24* | 29 | Block | mHC | 49.2 | 95.1 | 1.50 | 5.15 | 0.85 | 2.62 | 26.82 | 44.87 |

[Matched examples](validation.md) · [Validation control intervals](interventions.md) · [All held-out outcomes](endpoints.md)

## Current measurements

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
| T24 | 29 | Block | mHC | 6,542,664 | 12288 | 1.8698 | 54.6% | — | — | — | — | 36572 | 1.50 |

[Paper](paper.pdf) · [Hypotheses and limits](preregistration.md) · [Evidence](../results/)
