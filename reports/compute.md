# Time and GPU energy

Snapshot 2026-12-21T17:02:39.946+00:00. The [ordered matrix](../README.md#ordered-run-matrix) includes the [continuation](amendments.md#completing-the-registered-matrix-after-seeing-test-scores) after the first held-out analysis. Forecasts include all unfinished jobs. The [live monitor](http://127.0.0.1:8765/#monitor) may be ahead of this record.

### Remaining training by seed

| Seed | Trained | Tested | Postponed | Saved updates | Train min left | Training h left |
| --- | --- | --- | --- | --- | --- | --- |
| 17 | 15/15 | 15/15 | 0 | 245,760 | 0.0 | 0.00 |
| 29 | 15/15 | 15/15 | 0 | 245,760 | 0.0 | 0.00 |
| 43 | 15/15 | 15/15 | 0 | 245,760 | 0.0 | 0.00 |

Completed models used **30.59 active training hours**. The first estimate below gives the seed breakdown above. Include the evaluation allowance only once. Publication, restarts and review take additional time.

* **0.00 training hours remaining using observed rates.** Use the mean active time of completed runs with the same objective and design. With no such run, use the pace of a partial run once it reaches a quarter of its updates. For an unseen autoregressive design, use its masked training time. For unseen block designs, multiply that time by the mean block-to-masked ratio of matching designs (1.94× from 5 pairs of design means, using the planned multiplier if none are available). Otherwise fall back to the pilot projection.
* **0.00 training hours remaining using the pilot for unmeasured designs.** The [progress ledger](progress.md) substitutes only fully measured runs of the same objective and residual design. Both projections scale partial training by the fraction left and assume comparable load. They are scenarios, not confidence bounds.
* **0.00 hours of held-out evaluation allowance left.** This is the sum of the [planned evaluation times](../config/runs.csv) of models without completed evaluations. It includes a full allowance for any evaluation in progress. The test clock is separate from training.

The median gap between a weight export and the next training start was **2.84 minutes** over 44 consecutive pairs of completed runs (range 1.48–114.93 min). These intervals can include validation controls, publication, setup, review and other delays. We subtract the two UTC timestamps in adjacent [training records](../results/) and use the [median](https://docs.python.org/3/library/statistics.html#statistics.median) as a typical gap. 

## Measured evaluation time

Completed evaluations took 63.3 min excluding gaps.

Each [evaluation](../src/residual_lab/evaluate.py) records elapsed [seconds](https://docs.python.org/3/library/time.html#time.monotonic) after loading weights. The [projection](../src/residual_lab/evaluation_time.py) averages observed times for the same objective and residual design over completed seeds. For each missing match it retains the original allowance. Count any current job in full. The median time between evaluation starts after subtracting the earlier evaluation's duration estimates the gap for publication, verification and setup. We include gaps only between pending jobs and exclude final release.

## What does it cost?



Local GPU, no cloud rental. Estimated whole-device energy during synchronized optimizer updates is **1.6381 kWh**, covering 45 of 45 completed models. No electricity tariff is assumed. The estimate can include unrelated GPU activity. It excludes CPU and other system power, validation, idle time, discarded updates, checkpoint I/O and publication. It cannot determine a household electricity bill or the energy attributable solely to this project.

We multiply the [duration-weighted mean power](../src/residual_lab/train.py) in watts by each completed run’s synchronized update seconds, sum, and divide by 3,600,000 to convert to [kWh](https://www.eia.gov/energyexplained/electricity/measuring-electricity.php). The [sensor](../src/residual_lab/state.py) uses [NVML device power](https://docs.nvidia.com/deploy/nvml-api/latest/api/group__nvmlDeviceQueries.html), sampled at most once per second during ordinary training and reused across intervening updates. This is a sampled approximation. Missing readings do not enter the mean. Jobs without power data contribute no estimate.

### Cost of completing the matrix

| Models | Runs | Train h | Eval min | GPU % | VRAM | Device | CPU cores | RSS | RAM | GPU kWh |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| First set | 25 | 17.99 | 39.56 | 93.2 | 2.16 | 6.62 | 0.86 | 2.62 | 27.70 | 0.959 |
| Resumed | 20 | 12.60 | 23.69 | 93.8 | 2.16 | 6.33 | 0.85 | 2.47 | 27.56 | 0.679 |
| All | 45 | 30.59 | 63.25 | 93.5 | 2.16 | 6.62 | 0.85 | 2.62 | 27.70 | 1.638 |

The resumed runs completed seed 29 autoregression and all of seed 43. Training hours include validation. Evaluation starts after loading. Both exclude publication gaps. GPU use and CPU cores are averages weighted by update time. GPU energy covers updates only. Peaks in GiB cover tensors (VRAM), the whole GPU (Device), trainer memory (RSS) and system RAM.

### What did the hybrid gain and cost?

Arrows go from standard (B) to hybrid (J). Positive B − J means lower TinyStories test loss in nats per token. Active minutes include validation and checkpointing. Batch rates are total tokens/s for left-to-right GPU generation. Browser chat runs on the CPU. Timing depends on implementation, order and machine load.

| Family | Seed | B → J | Loss B | Loss J | Gain | Train min | Batch 1 | Batch 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Masked | 17 | T03 → T01 | 2.08660 | 2.03590 | +0.05070 | 13.3 → 47.8 | 1271.4 → 516.5 | 4781.4 → 1471.9 |
| Masked | 29 | T15 → T13 | 2.07806 | 2.04674 | +0.03132 | 12.8 → 45.6 | 1284.7 → 516.2 | 4759.6 → 1476.4 |
| Masked | 43 | T27 → T25 | 2.08026 | 2.05217 | +0.02809 | 12.5 → 45.1 | 1234.3 → 505.1 | 4510.9 → 1446.2 |
| Block | 17 | T10 → T09 | 1.87074 | 1.82291 | +0.04783 | 22.1 → 96.0 | 771.6 → 445.5 | 5465.6 → 2925.3 |
| Block | 29 | T22 → T21 | 1.87079 | 1.83451 | +0.03628 | 21.5 → 94.1 | 804.2 → 455.1 | 5643.5 → 2937.1 |
| Block | 43 | T34 → T33 | 1.87184 | 1.83959 | +0.03225 | 20.8 → 93.3 | 850.5 → 445.1 | 5778.8 → 2969.9 |
| AR | 17 | T02 → T08 | 1.45703 | 1.43482 | +0.02221 | 12.5 → 46.6 | 972.5 → 598.9 | 6300.2 → 3705.2 |
| AR | 29 | T14 → T20 | 1.45354 | 1.42797 | +0.02557 | 12.1 → 43.6 | 1001.7 → 596.6 | 7024.8 → 3631.4 |
| AR | 43 | T26 → T32 | 1.45861 | 1.43071 | +0.02790 | 12.4 → 44.4 | 1034.8 → 583.9 | 6517.8 → 3532.3 |

### Measured training time, hardware and energy

Minutes include validation and checkpointing during active training. An asterisk marks a saved partial run. GPU use and CPU cores are time averages during updates. Memory columns are peaks in GiB. VRAM covers allocated tensors and Device covers the whole GPU. Block MSAR runs (T43, T44, T45) trained with microbatch 8 × 8 accumulation (same 64-crop batch), whereas all other 42 runs used 16 × 4; peak VRAM scales with microbatch size and is not equal-batch comparable across those two settings. RSS sums resident memory for the training process and its children. The process can retain memory from earlier runs, so RSS cannot isolate the RAM required by a model. RAM covers the whole computer. GPU Wh estimates whole-device watt-hours during optimizer updates. It includes other GPU work and excludes CPU power, validation and idle time. A dash means no reading.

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
| T24 | 29 | Block | mHC | 65.7 | 94.8 | 1.50 | 5.15 | 0.85 | 2.62 | 26.82 | 59.61 |
| T20 | 29 | AR | Direct hybrid | 43.6 | 94.4 | 1.18 | 4.22 | 0.78 | 2.03 | 24.85 | 39.67 |
| T40 | 29 | AR | MSAR | 38.0 | 93.5 | 0.72 | 3.79 | 0.94 | 2.16 | 25.21 | 34.44 |
| T14 | 29 | AR | Standard | 12.1 | 85.8 | 0.40 | 3.38 | 0.93 | 2.17 | 24.99 | 10.44 |
| T16 | 29 | AR | AttnRes | 23.2 | 92.5 | 0.72 | 3.75 | 0.93 | 2.19 | 25.15 | 20.75 |
| T18 | 29 | AR | mHC | 30.8 | 92.1 | 0.87 | 4.68 | 0.90 | 2.18 | 27.04 | 27.56 |
| T25 | 43 | Masked | Direct hybrid | 45.1 | 93.0 | 1.18 | 4.68 | 0.78 | 2.47 | 25.79 | 39.57 |
| T41 | 43 | Masked | MSAR | 38.4 | 93.9 | 0.72 | 4.49 | 0.95 | 0.67 | 24.30 | 33.87 |
| T27 | 43 | Masked | Standard | 12.5 | 84.7 | 0.40 | 4.11 | 0.94 | 0.55 | 24.15 | 10.45 |
| T29 | 43 | Masked | AttnRes | 24.1 | 91.0 | 0.72 | 5.05 | 0.95 | 0.56 | 24.28 | 20.92 |
| T31 | 43 | Masked | mHC | 31.8 | 90.1 | 0.87 | 4.98 | 0.87 | 0.56 | 25.48 | 27.45 |
| T33 | 43 | Block | Direct hybrid | 93.3 | 97.2 | 2.16 | 6.33 | 0.76 | 0.62 | 27.42 | 85.28 |
| T45 | 43 | Block | MSAR | 76.9 | 96.6 | 0.68 | 4.71 | 0.78 | 2.14 | 27.56 | 70.15 |
| T34 | 43 | Block | Standard | 20.8 | 91.8 | 0.60 | 4.48 | 0.95 | 0.64 | 21.89 | 18.58 |
| T35 | 43 | Block | AttnRes | 48.8 | 95.2 | 1.25 | 4.60 | 0.91 | 0.65 | 20.03 | 44.18 |
| T36 | 43 | Block | mHC | 66.8 | 95.8 | 1.50 | 4.79 | 0.81 | 0.64 | 20.36 | 61.47 |
| T32 | 43 | AR | Direct hybrid | 44.4 | 94.3 | 1.18 | 4.56 | 0.75 | 0.89 | 21.23 | 40.35 |
| T42 | 43 | AR | MSAR | 38.0 | 93.0 | 0.72 | 4.05 | 0.91 | 0.92 | 23.37 | 34.44 |
| T26 | 43 | AR | Standard | 12.4 | 85.7 | 0.40 | 3.65 | 0.89 | 0.94 | 21.77 | 10.62 |
| T28 | 43 | AR | AttnRes | 23.4 | 92.0 | 0.72 | 4.02 | 0.89 | 0.94 | 22.00 | 20.78 |
| T30 | 43 | AR | mHC | 31.6 | 92.3 | 0.87 | 4.14 | 0.87 | 0.93 | 22.12 | 28.24 |

### Measured held-out evaluation and generation

Eval min covers evaluation after loading weights. Gen s counts only synchronized generation batches, excluding warmups. GPU use and CPU cores are batch-duration-weighted sensor readings. Memory is in GiB. VRAM and Reserved are PyTorch peaks since the start of warmups. Device, process RSS and system RAM are sampled maxima. GPU Wh estimates whole-device energy during timed generation only. The estimates exclude scoring and setup times. The sensors can also reflect other processes and activity immediately before each batch. Diffusion runs time three reveal rules and AR times only one. Compare speeds at the same rule and batch size.

| Run | Eval min | Gen s | GPU % | VRAM | Reserved | Device | Cores | RSS | RAM | GPU Wh |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | 2.94 | 79.20 | 87.9 | 0.036 | 0.113 | 2.64 | 0.92 | 1.62 | 22.46 | 1.0174 |
| T37 | 2.21 | 57.39 | 82.2 | 0.035 | 0.137 | 2.66 | 0.91 | 1.71 | 22.59 | 0.6876 |
| T03 | 1.12 | 33.61 | 74.0 | 0.034 | 0.109 | 2.64 | 0.89 | 1.77 | 22.60 | 0.3632 |
| T05 | 1.68 | 45.47 | 80.3 | 0.034 | 0.111 | 2.64 | 0.90 | 1.39 | 22.21 | 0.5475 |
| T07 | 2.23 | 65.46 | 84.8 | 0.036 | 0.111 | 2.63 | 0.91 | 1.63 | 22.41 | 0.7907 |
| T09 | 2.11 | 78.23 | 80.9 | 0.042 | 0.234 | 2.77 | 0.86 | 1.78 | 22.97 | 0.6630 |
| T43 | 1.87 | 67.08 | 75.1 | 0.043 | 0.262 | 2.79 | 0.91 | 1.88 | 22.98 | 0.5457 |
| T10 | 1.22 | 46.72 | 63.8 | 0.041 | 0.232 | 2.77 | 0.93 | 1.89 | 23.63 | 0.3532 |
| T11 | 1.42 | 52.29 | 73.1 | 0.041 | 0.240 | 2.77 | 0.92 | 1.89 | 23.03 | 0.4188 |
| T12 | 1.80 | 67.02 | 80.3 | 0.042 | 0.227 | 2.76 | 0.89 | 1.89 | 22.69 | 0.5566 |
| T08 | 0.75 | 23.83 | 88.7 | 0.037 | 0.191 | 2.78 | 0.91 | 1.60 | 22.44 | 0.1821 |
| T38 | 0.69 | 20.28 | 82.0 | 0.038 | 0.217 | 2.75 | 0.91 | 1.81 | 22.68 | 0.1527 |
| T02 | 0.38 | 14.59 | 62.5 | 0.036 | 0.197 | 2.73 | 0.94 | 1.82 | 22.72 | 0.1044 |
| T04 | 0.46 | 16.48 | 71.3 | 0.036 | 0.201 | 2.72 | 0.93 | 1.41 | 22.22 | 0.1187 |
| T06 | 0.59 | 20.68 | 83.5 | 0.037 | 0.188 | 2.71 | 0.90 | 1.65 | 22.50 | 0.1545 |
| T13 | 2.89 | 78.41 | 88.7 | 0.036 | 0.113 | 2.67 | 0.93 | 1.76 | 22.90 | 1.0121 |
| T39 | 2.11 | 57.03 | 83.7 | 0.035 | 0.137 | 2.68 | 0.91 | 1.84 | 22.88 | 0.6993 |
| T15 | 1.10 | 32.92 | 74.2 | 0.034 | 0.109 | 2.64 | 0.90 | 1.85 | 23.71 | 0.3635 |
| T17 | 1.65 | 44.96 | 79.8 | 0.034 | 0.111 | 2.63 | 0.92 | 1.85 | 22.76 | 0.5499 |
| T19 | 2.19 | 64.54 | 85.4 | 0.036 | 0.111 | 2.64 | 0.92 | 1.86 | 22.80 | 0.7874 |
| T21 | 2.07 | 76.61 | 82.2 | 0.042 | 0.234 | 2.77 | 0.85 | 1.89 | 23.15 | 0.6569 |
| T44 | 1.73 | 63.78 | 79.7 | 0.043 | 0.262 | 2.81 | 0.90 | 1.90 | 23.73 | 0.5247 |
| T22 | 1.19 | 44.58 | 66.3 | 0.041 | 0.232 | 2.77 | 0.93 | 1.90 | 22.82 | 0.3384 |
| T23 | 1.38 | 50.91 | 75.6 | 0.041 | 0.240 | 2.79 | 0.91 | 1.90 | 24.89 | 0.4162 |
| T24 | 1.79 | 66.22 | 80.2 | 0.042 | 0.227 | 2.76 | 0.89 | 1.91 | 24.10 | 0.5475 |
| T20 | 0.66 | 23.98 | 87.9 | 0.037 | 0.191 | 3.12 | 0.96 | 0.94 | 21.64 | 0.1982 |
| T40 | 0.55 | 19.39 | 82.2 | 0.038 | 0.217 | 3.07 | 0.97 | 0.94 | 21.58 | 0.1569 |
| T14 | 0.37 | 14.02 | 66.1 | 0.036 | 0.197 | 3.05 | 0.97 | 0.95 | 21.44 | 0.1073 |
| T16 | 0.43 | 15.45 | 79.1 | 0.036 | 0.201 | 3.05 | 0.97 | 0.95 | 21.48 | 0.1227 |
| T18 | 0.56 | 20.31 | 83.8 | 0.037 | 0.188 | 3.04 | 0.98 | 0.96 | 21.75 | 0.1637 |
| T25 | 2.90 | 79.43 | 88.3 | 0.036 | 0.113 | 2.97 | 0.96 | 0.96 | 21.48 | 1.0406 |
| T41 | 2.18 | 58.79 | 84.5 | 0.035 | 0.137 | 2.99 | 0.97 | 0.96 | 21.43 | 0.7254 |
| T27 | 1.12 | 33.35 | 76.0 | 0.034 | 0.109 | 2.97 | 0.96 | 0.96 | 21.44 | 0.3753 |
| T29 | 1.72 | 47.75 | 83.9 | 0.034 | 0.111 | 2.97 | 0.95 | 0.96 | 21.21 | 0.5931 |
| T31 | 2.26 | 67.37 | 83.8 | 0.036 | 0.111 | 2.98 | 0.96 | 0.96 | 21.38 | 0.8337 |
| T33 | 2.09 | 77.72 | 85.4 | 0.042 | 0.234 | 3.08 | 0.90 | 0.96 | 21.42 | 0.6905 |
| T45 | 1.77 | 64.97 | 81.8 | 0.043 | 0.262 | 3.12 | 0.96 | 0.96 | 21.31 | 0.5562 |
| T34 | 1.12 | 41.38 | 73.5 | 0.041 | 0.232 | 3.08 | 0.97 | 0.96 | 21.27 | 0.3386 |
| T35 | 1.40 | 50.95 | 79.8 | 0.041 | 0.240 | 3.09 | 0.97 | 0.96 | 21.32 | 0.4363 |
| T36 | 1.88 | 69.73 | 81.5 | 0.042 | 0.227 | 3.08 | 0.95 | 0.99 | 21.85 | 0.6019 |
| T32 | 0.68 | 24.52 | 90.7 | 0.037 | 0.191 | 3.04 | 0.95 | 0.97 | 21.36 | 0.2033 |
| T42 | 0.56 | 19.76 | 88.5 | 0.038 | 0.217 | 3.08 | 0.95 | 0.96 | 21.41 | 0.1597 |
| T26 | 0.38 | 13.76 | 72.6 | 0.036 | 0.197 | 3.04 | 0.97 | 0.96 | 21.38 | 0.1054 |
| T28 | 0.45 | 15.67 | 80.4 | 0.036 | 0.201 | 3.13 | 0.96 | 0.96 | 21.53 | 0.1236 |
| T30 | 0.59 | 20.75 | 85.7 | 0.037 | 0.188 | 3.03 | 0.96 | 0.97 | 21.37 | 0.1661 |

### Generation by policy and batch size

Readings counts distinct sensor timestamps within each job. Several batches can share a [sensor reading](../src/residual_lab/state.py). The [device power estimate](https://docs.nvidia.com/deploy/nvml-api/latest/api/group__nvmlDeviceQueries.html) averages over roughly one second on this hardware. Short jobs can inherit samples from warmup. Multiply power by the batch duration and divide by 3,600 to estimate watt-hours. Repeated samples are not independent observations. Dashes mark unavailable readings. [Calculation](../src/residual_lab/inference_resources.py) · [Numeric record](../results/inference-resources.json) · [Synchronized speed and quality](endpoints.md)

| Run | Rule | Batch | Readings | Gen s | GPU % | VRAM | Reserved | Device | Cores | RSS | RAM | GPU Wh |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | left | 1 | 26 | 23.79 | 94.7 | 0.028 | 0.113 | 2.64 | 0.91 | 1.40 | 22.24 | 0.2966 |
| T01 | left | 8 | 9 | 8.35 | 97.9 | 0.033 | 0.111 | 2.64 | 0.95 | 1.41 | 22.25 | 0.1328 |
| T01 | confidence1 | 1 | 30 | 28.65 | 82.2 | 0.029 | 0.113 | 2.64 | 0.91 | 1.62 | 22.46 | 0.3354 |
| T01 | confidence1 | 8 | 10 | 8.81 | 91.6 | 0.036 | 0.111 | 2.63 | 0.94 | 1.62 | 22.40 | 0.1407 |
| T01 | confidence4 | 1 | 9 | 7.37 | 73.3 | 0.029 | 0.113 | 2.64 | 0.89 | 1.62 | 22.42 | 0.0820 |
| T01 | confidence4 | 8 | 4 | 2.23 | 84.5 | 0.036 | 0.113 | 2.64 | 0.99 | 1.62 | 22.41 | 0.0299 |
| T37 | left | 1 | 19 | 17.14 | 89.7 | 0.027 | 0.113 | 2.63 | 0.90 | 1.53 | 22.38 | 0.1972 |
| T37 | left | 8 | 6 | 5.47 | 96.2 | 0.031 | 0.133 | 2.65 | 0.92 | 1.53 | 22.37 | 0.0842 |
| T37 | confidence1 | 1 | 24 | 21.66 | 76.4 | 0.028 | 0.113 | 2.64 | 0.91 | 1.71 | 22.56 | 0.2368 |
| T37 | confidence1 | 8 | 7 | 6.02 | 89.2 | 0.035 | 0.133 | 2.66 | 0.94 | 1.71 | 22.59 | 0.0928 |
| T37 | confidence4 | 1 | 7 | 5.55 | 61.3 | 0.028 | 0.113 | 2.64 | 0.91 | 1.71 | 22.54 | 0.0586 |
| T37 | confidence4 | 8 | 3 | 1.56 | 79.7 | 0.035 | 0.137 | 2.66 | 0.95 | 1.71 | 22.53 | 0.0180 |
| T03 | left | 1 | 11 | 9.67 | 82.4 | 0.026 | 0.107 | 2.63 | 0.87 | 1.77 | 22.54 | 0.1040 |
| T03 | left | 8 | 4 | 2.57 | 89.3 | 0.031 | 0.102 | 2.63 | 0.91 | 1.77 | 22.60 | 0.0360 |
| T03 | confidence1 | 1 | 16 | 13.89 | 70.6 | 0.027 | 0.109 | 2.64 | 0.90 | 1.77 | 22.56 | 0.1413 |
| T03 | confidence1 | 8 | 5 | 3.07 | 77.7 | 0.034 | 0.102 | 2.63 | 0.87 | 1.77 | 22.54 | 0.0420 |
| T03 | confidence4 | 1 | 6 | 3.63 | 51.6 | 0.027 | 0.109 | 2.63 | 0.92 | 1.77 | 22.54 | 0.0322 |
| T03 | confidence4 | 8 | 2 | 0.79 | 67.5 | 0.034 | 0.104 | 2.63 | 0.88 | 1.77 | 22.52 | 0.0076 |
| T05 | left | 1 | 15 | 13.16 | 87.1 | 0.026 | 0.109 | 2.64 | 0.88 | 1.17 | 21.99 | 0.1557 |
| T05 | left | 8 | 6 | 4.49 | 93.7 | 0.031 | 0.107 | 2.63 | 0.92 | 1.18 | 21.97 | 0.0688 |
| T05 | confidence1 | 1 | 19 | 17.06 | 75.1 | 0.027 | 0.111 | 2.64 | 0.91 | 1.39 | 22.21 | 0.1897 |
| T05 | confidence1 | 8 | 6 | 4.92 | 87.6 | 0.034 | 0.107 | 2.64 | 0.91 | 1.39 | 22.15 | 0.0739 |
| T05 | confidence4 | 1 | 6 | 4.56 | 60.1 | 0.027 | 0.111 | 2.63 | 0.92 | 1.39 | 22.15 | 0.0450 |
| T05 | confidence4 | 8 | 3 | 1.29 | 77.3 | 0.034 | 0.109 | 2.63 | 0.94 | 1.39 | 22.16 | 0.0143 |
| T07 | left | 1 | 22 | 19.84 | 91.0 | 0.028 | 0.111 | 2.63 | 0.92 | 1.63 | 22.41 | 0.2312 |
| T07 | left | 8 | 7 | 6.26 | 97.2 | 0.033 | 0.105 | 2.62 | 0.96 | 1.63 | 22.40 | 0.0982 |
| T07 | confidence1 | 1 | 26 | 24.49 | 80.1 | 0.029 | 0.111 | 2.63 | 0.90 | 1.63 | 22.40 | 0.2695 |
| T07 | confidence1 | 8 | 8 | 6.82 | 89.4 | 0.036 | 0.105 | 2.63 | 0.93 | 1.63 | 22.37 | 0.1079 |
| T07 | confidence4 | 1 | 8 | 6.33 | 65.7 | 0.029 | 0.111 | 2.63 | 0.89 | 1.63 | 22.37 | 0.0636 |
| T07 | confidence4 | 8 | 3 | 1.72 | 85.1 | 0.036 | 0.107 | 2.63 | 0.95 | 1.63 | 22.35 | 0.0202 |
| T09 | left | 1 | 30 | 27.58 | 85.1 | 0.029 | 0.178 | 2.74 | 0.84 | 1.78 | 22.57 | 0.2268 |
| T09 | left | 8 | 5 | 4.20 | 88.5 | 0.040 | 0.232 | 2.77 | 0.81 | 1.78 | 22.56 | 0.0471 |
| T09 | confidence1 | 1 | 33 | 30.99 | 79.7 | 0.029 | 0.178 | 2.71 | 0.87 | 1.78 | 22.97 | 0.2516 |
| T09 | confidence1 | 8 | 6 | 4.50 | 77.1 | 0.041 | 0.232 | 2.76 | 0.81 | 1.78 | 22.52 | 0.0499 |
| T09 | confidence4 | 1 | 11 | 9.49 | 75.5 | 0.029 | 0.178 | 2.71 | 0.89 | 1.78 | 22.54 | 0.0762 |
| T09 | confidence4 | 8 | 2 | 1.48 | 51.0 | 0.042 | 0.234 | 2.76 | 0.94 | 1.78 | 22.54 | 0.0115 |
| T43 | left | 1 | 26 | 23.36 | 82.7 | 0.028 | 0.178 | 2.71 | 0.91 | 1.88 | 22.66 | 0.1838 |
| T43 | left | 8 | 5 | 3.52 | 83.0 | 0.040 | 0.258 | 2.78 | 0.89 | 1.88 | 22.69 | 0.0375 |
| T43 | confidence1 | 1 | 29 | 27.10 | 73.1 | 0.028 | 0.178 | 2.72 | 0.91 | 1.88 | 22.98 | 0.2127 |
| T43 | confidence1 | 8 | 5 | 3.78 | 57.2 | 0.042 | 0.258 | 2.79 | 0.86 | 1.88 | 22.61 | 0.0403 |
| T43 | confidence4 | 1 | 10 | 8.01 | 70.4 | 0.029 | 0.178 | 2.71 | 0.90 | 1.88 | 22.70 | 0.0624 |
| T43 | confidence4 | 8 | 2 | 1.31 | 41.9 | 0.043 | 0.262 | 2.79 | 0.95 | 1.88 | 22.91 | 0.0090 |
| T10 | left | 1 | 18 | 15.92 | 68.4 | 0.027 | 0.174 | 2.71 | 0.93 | 1.89 | 22.74 | 0.1183 |
| T10 | left | 8 | 4 | 2.25 | 61.8 | 0.038 | 0.230 | 2.76 | 0.91 | 1.89 | 23.05 | 0.0196 |
| T10 | confidence1 | 1 | 21 | 19.12 | 62.9 | 0.028 | 0.176 | 2.71 | 0.94 | 1.89 | 23.57 | 0.1438 |
| T10 | confidence1 | 8 | 4 | 2.69 | 54.6 | 0.039 | 0.230 | 2.77 | 0.90 | 1.89 | 23.63 | 0.0234 |
| T10 | confidence4 | 1 | 7 | 5.76 | 58.3 | 0.028 | 0.176 | 2.70 | 0.94 | 1.89 | 23.04 | 0.0412 |
| T10 | confidence4 | 8 | 2 | 0.99 | 70.3 | 0.041 | 0.232 | 2.77 | 0.91 | 1.89 | 23.02 | 0.0069 |
| T11 | left | 1 | 20 | 18.19 | 77.3 | 0.027 | 0.176 | 2.71 | 0.92 | 1.89 | 22.68 | 0.1426 |
| T11 | left | 8 | 4 | 2.71 | 72.6 | 0.038 | 0.238 | 2.77 | 0.85 | 1.89 | 22.64 | 0.0261 |
| T11 | confidence1 | 1 | 23 | 20.78 | 71.8 | 0.028 | 0.178 | 2.72 | 0.92 | 1.89 | 22.68 | 0.1631 |
| T11 | confidence1 | 8 | 4 | 3.08 | 79.1 | 0.039 | 0.238 | 2.77 | 0.92 | 1.89 | 22.71 | 0.0311 |
| T11 | confidence4 | 1 | 8 | 6.41 | 62.2 | 0.028 | 0.178 | 2.72 | 0.90 | 1.89 | 22.96 | 0.0481 |
| T11 | confidence4 | 8 | 3 | 1.11 | 73.6 | 0.041 | 0.240 | 2.77 | 0.96 | 1.89 | 23.03 | 0.0076 |
| T12 | left | 1 | 25 | 23.37 | 86.6 | 0.029 | 0.176 | 2.72 | 0.87 | 1.89 | 22.69 | 0.1903 |
| T12 | left | 8 | 5 | 3.65 | 78.5 | 0.040 | 0.225 | 2.75 | 0.84 | 1.89 | 22.66 | 0.0377 |
| T12 | confidence1 | 1 | 29 | 26.67 | 77.8 | 0.029 | 0.176 | 2.71 | 0.90 | 1.89 | 22.68 | 0.2135 |
| T12 | confidence1 | 8 | 5 | 3.90 | 77.5 | 0.041 | 0.225 | 2.76 | 0.92 | 1.89 | 22.67 | 0.0409 |
| T12 | confidence4 | 1 | 10 | 8.11 | 72.9 | 0.029 | 0.176 | 2.71 | 0.92 | 1.89 | 22.67 | 0.0642 |
| T12 | confidence4 | 8 | 3 | 1.32 | 76.7 | 0.042 | 0.227 | 2.75 | 0.95 | 1.89 | 22.61 | 0.0100 |
| T08 | left | 1 | 23 | 20.52 | 88.0 | 0.029 | 0.176 | 2.78 | 0.91 | 1.60 | 22.44 | 0.1548 |
| T08 | left | 8 | 4 | 3.32 | 92.9 | 0.037 | 0.191 | 2.77 | 0.87 | 1.60 | 22.41 | 0.0272 |
| T38 | left | 1 | 19 | 17.14 | 81.3 | 0.028 | 0.176 | 2.74 | 0.92 | 1.81 | 22.68 | 0.1275 |
| T38 | left | 8 | 4 | 3.14 | 86.0 | 0.038 | 0.217 | 2.75 | 0.86 | 1.81 | 22.58 | 0.0252 |
| T02 | left | 1 | 14 | 12.64 | 60.7 | 0.027 | 0.172 | 2.71 | 0.95 | 1.82 | 22.72 | 0.0896 |
| T02 | left | 8 | 3 | 1.95 | 74.4 | 0.036 | 0.197 | 2.73 | 0.93 | 1.82 | 22.68 | 0.0149 |
| T04 | left | 1 | 16 | 14.25 | 70.1 | 0.027 | 0.174 | 2.72 | 0.94 | 1.41 | 22.22 | 0.1016 |
| T04 | left | 8 | 4 | 2.23 | 78.9 | 0.036 | 0.201 | 2.72 | 0.89 | 1.41 | 22.22 | 0.0170 |
| T06 | left | 1 | 20 | 17.72 | 83.0 | 0.029 | 0.174 | 2.71 | 0.91 | 1.65 | 22.50 | 0.1317 |
| T06 | left | 8 | 4 | 2.96 | 86.5 | 0.037 | 0.188 | 2.71 | 0.89 | 1.65 | 22.46 | 0.0228 |
| T13 | left | 1 | 26 | 23.80 | 96.1 | 0.028 | 0.113 | 2.67 | 0.92 | 1.67 | 22.90 | 0.2940 |
| T13 | left | 8 | 9 | 8.32 | 97.5 | 0.033 | 0.111 | 2.64 | 0.95 | 1.67 | 22.56 | 0.1349 |
| T13 | confidence1 | 1 | 30 | 28.19 | 82.4 | 0.029 | 0.113 | 2.65 | 0.92 | 1.76 | 22.65 | 0.3295 |
| T13 | confidence1 | 8 | 9 | 8.72 | 93.7 | 0.036 | 0.111 | 2.64 | 0.95 | 1.76 | 22.61 | 0.1425 |
| T13 | confidence4 | 1 | 9 | 7.16 | 73.5 | 0.029 | 0.113 | 2.64 | 0.91 | 1.76 | 22.56 | 0.0815 |
| T13 | confidence4 | 8 | 4 | 2.21 | 84.9 | 0.036 | 0.113 | 2.63 | 0.94 | 1.76 | 22.57 | 0.0296 |
| T39 | left | 1 | 19 | 17.36 | 90.0 | 0.027 | 0.113 | 2.65 | 0.92 | 1.84 | 22.88 | 0.2048 |
| T39 | left | 8 | 6 | 5.49 | 98.1 | 0.031 | 0.133 | 2.66 | 0.96 | 1.84 | 22.88 | 0.0861 |
| T39 | confidence1 | 1 | 23 | 21.38 | 78.7 | 0.028 | 0.113 | 2.68 | 0.89 | 1.84 | 22.81 | 0.2418 |
| T39 | confidence1 | 8 | 7 | 5.93 | 87.5 | 0.035 | 0.133 | 2.67 | 0.94 | 1.84 | 22.79 | 0.0928 |
| T39 | confidence4 | 1 | 7 | 5.36 | 64.8 | 0.028 | 0.113 | 2.65 | 0.90 | 1.84 | 22.70 | 0.0558 |
| T39 | confidence4 | 8 | 3 | 1.52 | 81.9 | 0.035 | 0.137 | 2.66 | 0.97 | 1.84 | 22.69 | 0.0180 |
| T15 | left | 1 | 11 | 9.57 | 83.8 | 0.026 | 0.107 | 2.64 | 0.87 | 1.85 | 23.06 | 0.1038 |
| T15 | left | 8 | 4 | 2.58 | 89.2 | 0.031 | 0.102 | 2.64 | 0.94 | 1.85 | 23.10 | 0.0345 |
| T15 | confidence1 | 1 | 15 | 13.50 | 66.7 | 0.027 | 0.109 | 2.64 | 0.90 | 1.85 | 23.71 | 0.1406 |
| T15 | confidence1 | 8 | 4 | 3.01 | 80.4 | 0.034 | 0.102 | 2.64 | 0.96 | 1.85 | 23.10 | 0.0438 |
| T15 | confidence4 | 1 | 6 | 3.51 | 63.0 | 0.027 | 0.109 | 2.64 | 0.90 | 1.85 | 23.03 | 0.0337 |
| T15 | confidence4 | 8 | 2 | 0.75 | 65.0 | 0.034 | 0.104 | 2.64 | 0.91 | 1.85 | 23.05 | 0.0070 |
| T17 | left | 1 | 15 | 13.02 | 86.5 | 0.026 | 0.109 | 2.63 | 0.91 | 1.85 | 22.76 | 0.1555 |
| T17 | left | 8 | 5 | 4.51 | 94.6 | 0.031 | 0.107 | 2.63 | 0.94 | 1.85 | 22.74 | 0.0676 |
| T17 | confidence1 | 1 | 19 | 16.79 | 74.3 | 0.027 | 0.111 | 2.63 | 0.91 | 1.85 | 22.70 | 0.1916 |
| T17 | confidence1 | 8 | 6 | 4.91 | 87.3 | 0.034 | 0.107 | 2.63 | 0.96 | 1.85 | 22.67 | 0.0760 |
| T17 | confidence4 | 1 | 6 | 4.44 | 57.7 | 0.027 | 0.111 | 2.63 | 0.94 | 1.85 | 22.67 | 0.0449 |
| T17 | confidence4 | 8 | 3 | 1.29 | 77.5 | 0.034 | 0.109 | 2.63 | 0.91 | 1.85 | 22.68 | 0.0144 |
| T19 | left | 1 | 22 | 19.65 | 91.2 | 0.028 | 0.111 | 2.64 | 0.92 | 1.86 | 22.80 | 0.2311 |
| T19 | left | 8 | 7 | 6.26 | 94.9 | 0.033 | 0.105 | 2.64 | 0.95 | 1.86 | 22.73 | 0.0975 |
| T19 | confidence1 | 1 | 26 | 23.94 | 80.1 | 0.029 | 0.111 | 2.64 | 0.92 | 1.86 | 22.73 | 0.2685 |
| T19 | confidence1 | 8 | 8 | 6.76 | 91.1 | 0.036 | 0.105 | 2.63 | 0.96 | 1.86 | 22.72 | 0.1067 |
| T19 | confidence4 | 1 | 8 | 6.21 | 73.5 | 0.029 | 0.111 | 2.64 | 0.90 | 1.86 | 22.80 | 0.0638 |
| T19 | confidence4 | 8 | 3 | 1.71 | 79.2 | 0.036 | 0.107 | 2.64 | 0.94 | 1.85 | 22.70 | 0.0198 |
| T21 | left | 1 | 29 | 27.00 | 88.4 | 0.029 | 0.178 | 2.71 | 0.83 | 1.89 | 23.15 | 0.2247 |
| T21 | left | 8 | 5 | 4.18 | 81.2 | 0.040 | 0.232 | 2.76 | 0.83 | 1.89 | 22.71 | 0.0457 |
| T21 | confidence1 | 1 | 32 | 30.07 | 80.9 | 0.029 | 0.178 | 2.71 | 0.87 | 1.89 | 22.74 | 0.2480 |
| T21 | confidence1 | 8 | 6 | 4.52 | 75.6 | 0.041 | 0.232 | 2.77 | 0.81 | 1.89 | 22.78 | 0.0508 |
| T21 | confidence4 | 1 | 11 | 9.31 | 76.9 | 0.029 | 0.178 | 2.73 | 0.89 | 1.89 | 22.74 | 0.0764 |
| T21 | confidence4 | 8 | 2 | 1.52 | 49.4 | 0.042 | 0.234 | 2.77 | 0.90 | 1.89 | 22.71 | 0.0113 |
| T44 | left | 1 | 24 | 21.90 | 84.4 | 0.028 | 0.178 | 2.71 | 0.90 | 1.90 | 23.73 | 0.1753 |
| T44 | left | 8 | 4 | 3.39 | 81.9 | 0.040 | 0.258 | 2.79 | 0.87 | 1.90 | 23.34 | 0.0352 |
| T44 | confidence1 | 1 | 28 | 25.57 | 78.9 | 0.028 | 0.178 | 2.73 | 0.91 | 1.90 | 23.20 | 0.2048 |
| T44 | confidence1 | 8 | 5 | 3.78 | 72.4 | 0.042 | 0.258 | 2.81 | 0.88 | 1.90 | 22.81 | 0.0386 |
| T44 | confidence4 | 1 | 9 | 7.87 | 71.2 | 0.029 | 0.178 | 2.71 | 0.90 | 1.90 | 22.78 | 0.0612 |
| T44 | confidence4 | 8 | 3 | 1.27 | 83.6 | 0.043 | 0.262 | 2.80 | 0.88 | 1.90 | 22.74 | 0.0096 |
| T22 | left | 1 | 17 | 15.28 | 70.7 | 0.027 | 0.174 | 2.73 | 0.93 | 1.90 | 22.79 | 0.1151 |
| T22 | left | 8 | 3 | 2.18 | 77.6 | 0.038 | 0.230 | 2.77 | 0.92 | 1.90 | 22.76 | 0.0205 |
| T22 | confidence1 | 1 | 20 | 18.00 | 62.4 | 0.028 | 0.176 | 2.71 | 0.92 | 1.90 | 22.82 | 0.1357 |
| T22 | confidence1 | 8 | 4 | 2.52 | 72.6 | 0.039 | 0.230 | 2.76 | 0.94 | 1.90 | 22.74 | 0.0227 |
| T22 | confidence4 | 1 | 7 | 5.69 | 59.4 | 0.028 | 0.176 | 2.70 | 0.92 | 1.90 | 22.77 | 0.0390 |
| T22 | confidence4 | 8 | 2 | 0.90 | 71.7 | 0.041 | 0.232 | 2.76 | 0.98 | 1.90 | 22.76 | 0.0056 |
| T23 | left | 1 | 20 | 17.52 | 78.5 | 0.027 | 0.176 | 2.70 | 0.90 | 1.90 | 23.92 | 0.1383 |
| T23 | left | 8 | 4 | 2.75 | 81.5 | 0.038 | 0.238 | 2.76 | 0.87 | 1.90 | 23.90 | 0.0273 |
| T23 | confidence1 | 1 | 22 | 20.13 | 74.8 | 0.028 | 0.178 | 2.74 | 0.93 | 1.90 | 24.39 | 0.1622 |
| T23 | confidence1 | 8 | 4 | 3.04 | 77.3 | 0.039 | 0.238 | 2.79 | 0.92 | 1.90 | 24.44 | 0.0316 |
| T23 | confidence4 | 1 | 8 | 6.43 | 67.4 | 0.028 | 0.178 | 2.71 | 0.88 | 1.90 | 24.67 | 0.0497 |
| T23 | confidence4 | 8 | 3 | 1.03 | 74.1 | 0.041 | 0.240 | 2.77 | 0.97 | 1.90 | 24.89 | 0.0070 |
| T24 | left | 1 | 25 | 23.28 | 86.9 | 0.029 | 0.176 | 2.74 | 0.90 | 1.91 | 24.10 | 0.1886 |
| T24 | left | 8 | 5 | 3.57 | 75.6 | 0.040 | 0.225 | 2.76 | 0.82 | 1.91 | 24.02 | 0.0355 |
| T24 | confidence1 | 1 | 28 | 26.16 | 79.4 | 0.029 | 0.176 | 2.71 | 0.90 | 1.91 | 24.08 | 0.2113 |
| T24 | confidence1 | 8 | 5 | 3.94 | 76.8 | 0.041 | 0.225 | 2.76 | 0.90 | 1.91 | 24.09 | 0.0403 |
| T24 | confidence4 | 1 | 10 | 8.04 | 73.9 | 0.029 | 0.176 | 2.71 | 0.87 | 1.91 | 24.05 | 0.0635 |
| T24 | confidence4 | 8 | 2 | 1.23 | 38.5 | 0.042 | 0.227 | 2.75 | 0.87 | 1.91 | 24.04 | 0.0083 |
| T20 | left | 1 | 23 | 20.60 | 89.6 | 0.029 | 0.176 | 3.02 | 0.96 | 0.94 | 21.64 | 0.1698 |
| T20 | left | 8 | 4 | 3.38 | 77.5 | 0.037 | 0.191 | 3.12 | 0.92 | 0.94 | 21.60 | 0.0284 |
| T40 | left | 1 | 18 | 16.32 | 84.3 | 0.028 | 0.176 | 3.07 | 0.98 | 0.94 | 21.58 | 0.1311 |
| T40 | left | 8 | 4 | 3.07 | 70.9 | 0.038 | 0.217 | 3.07 | 0.96 | 0.94 | 21.58 | 0.0258 |
| T14 | left | 1 | 14 | 12.27 | 65.5 | 0.027 | 0.172 | 3.02 | 0.98 | 0.95 | 21.44 | 0.0941 |
| T14 | left | 8 | 3 | 1.75 | 70.4 | 0.036 | 0.197 | 3.05 | 0.95 | 0.95 | 21.40 | 0.0132 |
| T16 | left | 1 | 15 | 13.30 | 78.1 | 0.027 | 0.174 | 3.03 | 0.97 | 0.95 | 21.46 | 0.1050 |
| T16 | left | 8 | 4 | 2.15 | 85.4 | 0.036 | 0.201 | 3.05 | 0.98 | 0.95 | 21.48 | 0.0176 |
| T18 | left | 1 | 19 | 17.47 | 85.7 | 0.029 | 0.174 | 3.03 | 0.98 | 0.96 | 21.75 | 0.1408 |
| T18 | left | 8 | 4 | 2.84 | 71.9 | 0.037 | 0.188 | 3.04 | 0.98 | 0.96 | 21.46 | 0.0230 |
| T25 | left | 1 | 26 | 24.33 | 93.5 | 0.028 | 0.113 | 2.97 | 0.96 | 0.96 | 21.48 | 0.3054 |
| T25 | left | 8 | 9 | 8.50 | 98.0 | 0.033 | 0.111 | 2.96 | 0.97 | 0.96 | 21.47 | 0.1375 |
| T25 | confidence1 | 1 | 30 | 28.05 | 83.7 | 0.029 | 0.113 | 2.97 | 0.96 | 0.96 | 21.47 | 0.3382 |
| T25 | confidence1 | 8 | 11 | 9.09 | 90.8 | 0.036 | 0.111 | 2.97 | 0.97 | 0.96 | 21.41 | 0.1464 |
| T25 | confidence4 | 1 | 9 | 7.23 | 74.9 | 0.029 | 0.113 | 2.96 | 0.96 | 0.96 | 21.41 | 0.0840 |
| T25 | confidence4 | 8 | 4 | 2.23 | 87.5 | 0.036 | 0.113 | 2.96 | 0.98 | 0.96 | 21.41 | 0.0291 |
| T41 | left | 1 | 20 | 18.17 | 91.4 | 0.027 | 0.113 | 2.97 | 0.94 | 0.96 | 21.42 | 0.2170 |
| T41 | left | 8 | 7 | 5.75 | 90.5 | 0.031 | 0.133 | 2.99 | 0.99 | 0.96 | 21.43 | 0.0880 |
| T41 | confidence1 | 1 | 23 | 21.74 | 81.5 | 0.028 | 0.113 | 2.98 | 0.97 | 0.96 | 21.43 | 0.2494 |
| T41 | confidence1 | 8 | 7 | 6.17 | 87.7 | 0.035 | 0.133 | 2.98 | 0.98 | 0.96 | 21.42 | 0.0964 |
| T41 | confidence4 | 1 | 7 | 5.47 | 66.3 | 0.028 | 0.113 | 2.96 | 0.96 | 0.96 | 21.42 | 0.0587 |
| T41 | confidence4 | 8 | 3 | 1.49 | 75.1 | 0.035 | 0.137 | 2.98 | 0.99 | 0.96 | 21.42 | 0.0159 |
| T27 | left | 1 | 12 | 9.96 | 79.2 | 0.026 | 0.107 | 2.97 | 0.92 | 0.96 | 21.44 | 0.1088 |
| T27 | left | 8 | 4 | 2.72 | 91.8 | 0.031 | 0.102 | 2.96 | 0.99 | 0.96 | 21.44 | 0.0379 |
| T27 | confidence1 | 1 | 15 | 13.39 | 73.0 | 0.027 | 0.109 | 2.97 | 0.98 | 0.96 | 21.44 | 0.1462 |
| T27 | confidence1 | 8 | 5 | 2.98 | 85.6 | 0.034 | 0.102 | 2.95 | 0.98 | 0.96 | 21.44 | 0.0418 |
| T27 | confidence4 | 1 | 6 | 3.54 | 60.7 | 0.027 | 0.109 | 2.95 | 0.98 | 0.96 | 21.44 | 0.0334 |
| T27 | confidence4 | 8 | 2 | 0.76 | 64.0 | 0.034 | 0.104 | 2.95 | 0.97 | 0.96 | 21.43 | 0.0072 |
| T29 | left | 1 | 16 | 14.37 | 87.5 | 0.026 | 0.109 | 2.97 | 0.93 | 0.96 | 21.18 | 0.1731 |
| T29 | left | 8 | 5 | 4.76 | 95.0 | 0.031 | 0.107 | 2.96 | 0.98 | 0.96 | 21.18 | 0.0736 |
| T29 | confidence1 | 1 | 20 | 17.65 | 78.4 | 0.027 | 0.111 | 2.97 | 0.95 | 0.96 | 21.19 | 0.2069 |
| T29 | confidence1 | 8 | 6 | 5.10 | 88.3 | 0.034 | 0.107 | 2.97 | 0.97 | 0.96 | 21.21 | 0.0769 |
| T29 | confidence4 | 1 | 6 | 4.66 | 77.9 | 0.027 | 0.111 | 2.96 | 0.96 | 0.96 | 21.21 | 0.0495 |
| T29 | confidence4 | 8 | 3 | 1.21 | 81.2 | 0.034 | 0.109 | 2.97 | 0.99 | 0.96 | 21.20 | 0.0131 |
| T31 | left | 1 | 22 | 20.31 | 90.9 | 0.028 | 0.111 | 2.97 | 0.95 | 0.96 | 21.26 | 0.2431 |
| T31 | left | 8 | 8 | 6.62 | 95.7 | 0.033 | 0.105 | 2.95 | 0.99 | 0.96 | 21.26 | 0.1042 |
| T31 | confidence1 | 1 | 27 | 25.19 | 77.6 | 0.029 | 0.111 | 2.98 | 0.96 | 0.96 | 21.36 | 0.2839 |
| T31 | confidence1 | 8 | 8 | 7.10 | 87.8 | 0.036 | 0.105 | 2.96 | 0.97 | 0.96 | 21.35 | 0.1126 |
| T31 | confidence4 | 1 | 8 | 6.40 | 69.1 | 0.029 | 0.111 | 2.97 | 0.94 | 0.96 | 21.38 | 0.0680 |
| T31 | confidence4 | 8 | 3 | 1.75 | 83.1 | 0.036 | 0.107 | 2.96 | 0.97 | 0.96 | 21.37 | 0.0219 |
| T33 | left | 1 | 30 | 27.60 | 88.6 | 0.029 | 0.178 | 3.02 | 0.87 | 0.96 | 21.42 | 0.2383 |
| T33 | left | 8 | 5 | 4.14 | 84.5 | 0.040 | 0.232 | 3.08 | 0.79 | 0.96 | 21.33 | 0.0471 |
| T33 | confidence1 | 1 | 33 | 30.66 | 86.2 | 0.029 | 0.178 | 3.04 | 0.93 | 0.96 | 21.33 | 0.2638 |
| T33 | confidence1 | 8 | 6 | 4.48 | 82.8 | 0.041 | 0.232 | 3.08 | 0.82 | 0.96 | 21.30 | 0.0503 |
| T33 | confidence4 | 1 | 11 | 9.32 | 80.5 | 0.029 | 0.178 | 3.02 | 0.97 | 0.96 | 21.30 | 0.0793 |
| T33 | confidence4 | 8 | 2 | 1.52 | 53.1 | 0.042 | 0.234 | 3.08 | 0.99 | 0.96 | 21.30 | 0.0116 |
| T45 | left | 1 | 25 | 23.44 | 87.7 | 0.028 | 0.178 | 3.04 | 0.96 | 0.96 | 21.28 | 0.1947 |
| T45 | left | 8 | 4 | 3.33 | 90.3 | 0.040 | 0.258 | 3.10 | 0.91 | 0.96 | 21.28 | 0.0368 |
| T45 | confidence1 | 1 | 27 | 25.20 | 78.2 | 0.028 | 0.178 | 3.04 | 0.98 | 0.96 | 21.29 | 0.2097 |
| T45 | confidence1 | 8 | 5 | 3.66 | 82.9 | 0.042 | 0.258 | 3.11 | 0.90 | 0.96 | 21.27 | 0.0398 |
| T45 | confidence4 | 1 | 10 | 8.02 | 76.4 | 0.029 | 0.178 | 3.04 | 0.97 | 0.96 | 21.31 | 0.0655 |
| T45 | confidence4 | 8 | 2 | 1.31 | 55.2 | 0.043 | 0.262 | 3.12 | 0.95 | 0.96 | 21.30 | 0.0097 |
| T34 | left | 1 | 16 | 14.45 | 77.9 | 0.027 | 0.174 | 3.02 | 0.97 | 0.96 | 21.27 | 0.1175 |
| T34 | left | 8 | 4 | 2.13 | 84.3 | 0.038 | 0.230 | 3.08 | 0.97 | 0.96 | 21.27 | 0.0200 |
| T34 | confidence1 | 1 | 18 | 16.45 | 73.7 | 0.028 | 0.176 | 3.02 | 0.97 | 0.96 | 21.26 | 0.1352 |
| T34 | confidence1 | 8 | 4 | 2.46 | 58.8 | 0.039 | 0.230 | 3.07 | 0.96 | 0.96 | 21.27 | 0.0216 |
| T34 | confidence4 | 1 | 6 | 5.05 | 64.2 | 0.028 | 0.176 | 3.02 | 0.98 | 0.96 | 21.27 | 0.0390 |
| T34 | confidence4 | 8 | 2 | 0.85 | 67.2 | 0.041 | 0.232 | 3.08 | 0.95 | 0.96 | 21.26 | 0.0054 |
| T35 | left | 1 | 20 | 17.95 | 84.8 | 0.027 | 0.176 | 3.04 | 0.96 | 0.96 | 21.29 | 0.1497 |
| T35 | left | 8 | 4 | 2.75 | 74.0 | 0.038 | 0.238 | 3.09 | 0.99 | 0.96 | 21.28 | 0.0282 |
| T35 | confidence1 | 1 | 22 | 20.24 | 80.5 | 0.028 | 0.178 | 3.03 | 0.98 | 0.96 | 21.28 | 0.1711 |
| T35 | confidence1 | 8 | 4 | 2.97 | 67.7 | 0.039 | 0.238 | 3.08 | 0.98 | 0.96 | 21.28 | 0.0316 |
| T35 | confidence4 | 1 | 8 | 6.04 | 71.2 | 0.028 | 0.178 | 3.04 | 0.97 | 0.96 | 21.32 | 0.0493 |
| T35 | confidence4 | 8 | 3 | 1.01 | 76.5 | 0.041 | 0.240 | 3.09 | 1.00 | 0.96 | 21.31 | 0.0064 |
| T36 | left | 1 | 27 | 24.32 | 89.8 | 0.029 | 0.176 | 3.04 | 0.95 | 0.99 | 21.85 | 0.2069 |
| T36 | left | 8 | 5 | 3.86 | 81.8 | 0.040 | 0.225 | 3.08 | 0.88 | 0.99 | 21.36 | 0.0414 |
| T36 | confidence1 | 1 | 31 | 28.26 | 77.3 | 0.029 | 0.176 | 3.04 | 0.97 | 0.99 | 21.38 | 0.2366 |
| T36 | confidence1 | 8 | 5 | 3.93 | 82.9 | 0.041 | 0.225 | 3.07 | 0.93 | 0.99 | 21.38 | 0.0419 |
| T36 | confidence4 | 1 | 10 | 8.07 | 76.9 | 0.029 | 0.176 | 3.04 | 0.96 | 0.99 | 21.37 | 0.0661 |
| T36 | confidence4 | 8 | 2 | 1.29 | 41.1 | 0.042 | 0.227 | 3.07 | 0.98 | 0.99 | 21.35 | 0.0091 |
| T32 | left | 1 | 23 | 21.05 | 92.6 | 0.029 | 0.176 | 3.04 | 0.96 | 0.97 | 21.36 | 0.1727 |
| T32 | left | 8 | 5 | 3.48 | 79.2 | 0.037 | 0.191 | 3.04 | 0.89 | 0.97 | 21.35 | 0.0306 |
| T42 | left | 1 | 19 | 16.71 | 87.7 | 0.028 | 0.176 | 3.03 | 0.96 | 0.96 | 21.41 | 0.1337 |
| T42 | left | 8 | 4 | 3.04 | 92.8 | 0.038 | 0.217 | 3.08 | 0.91 | 0.96 | 21.39 | 0.0260 |
| T26 | left | 1 | 14 | 11.88 | 71.1 | 0.027 | 0.172 | 3.02 | 0.98 | 0.96 | 21.37 | 0.0914 |
| T26 | left | 8 | 3 | 1.89 | 82.1 | 0.036 | 0.197 | 3.04 | 0.95 | 0.96 | 21.38 | 0.0141 |
| T28 | left | 1 | 15 | 13.52 | 81.0 | 0.027 | 0.174 | 3.13 | 0.96 | 0.96 | 21.53 | 0.1067 |
| T28 | left | 8 | 4 | 2.15 | 76.9 | 0.036 | 0.201 | 3.06 | 0.97 | 0.96 | 21.49 | 0.0168 |
| T30 | left | 1 | 20 | 17.84 | 87.9 | 0.029 | 0.174 | 3.02 | 0.96 | 0.97 | 21.37 | 0.1424 |
| T30 | left | 8 | 4 | 2.91 | 71.8 | 0.037 | 0.188 | 3.03 | 0.96 | 0.97 | 21.37 | 0.0237 |

The [sampler](../src/residual_lab/state.py) reads [process memory](https://psutil.io/faq/) for the running queue. Summing resident set sizes can count shared pages more than once. Between models, [cleanup](../src/residual_lab/engine.py) releases unused [CUDA cache](https://docs.pytorch.org/docs/stable/notes/cuda.html#memory-management). The Python process continues across runs unless restarted. Memory measurements describe the actual run order and machine state. To estimate each design’s standalone memory requirement, a separate measurement in a fresh process would be needed.

[Per-run hardware ledger](progress.md) · [Storage and timing interruptions](amendments.md) · [Calculation](../src/residual_lab/compute.py) · [Numeric record](../results/compute.json)
