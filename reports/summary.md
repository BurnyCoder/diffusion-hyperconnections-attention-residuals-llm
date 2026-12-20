# Study summary

## Progress and key results

**2026-12-20 11:09 UTC** · 14 of 45 trained, 31 training runs left. Validation checks on frozen weights finished for 14 models. 0 of 45 held-out evaluations complete. Saved updates cover 229,376 of 737,280 (31.11%).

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

[Progress and hardware](progress.md) · [Model sizes](parameters.md) · [Time assumptions](compute.md) · [Paired validation scores](validation-effects.md) · [All held-out results](endpoints.md)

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

Each row compares the same validation stories, seed and number of training updates. Lower loss in nats per target token is better. A positive difference favors the method on the right of the subtraction sign. A dash means the comparison is pending. These descriptive validation results cannot settle the held-out hypothesis.

| Seed | Objective | Standard | mHC | AttnRes | Direct hybrid | MSAR | Standard − hybrid | Hybrid − MSAR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 17 | Masked | 2.03888 | 2.00439 | 2.01795 | 2.00299 | 1.99263 | +0.03589 | +0.01036 |
| 17 | Block | 1.83447 | 1.79345 | 1.80517 | 1.79030 | 1.80970 | +0.04417 | -0.01940 |
| 17 | AR | 1.41181 | — | 1.41362 | 1.39433 | 1.38830 | +0.01749 | +0.00603 |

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

[Paper](paper.pdf) · [Hypotheses and limits](preregistration.md) · [Evidence](../results/)
