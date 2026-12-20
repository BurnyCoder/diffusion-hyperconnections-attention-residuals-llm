# Time and GPU energy

Snapshot 2026-12-20T20:31:03.939+00:00. The [ordered matrix](../README.md#ordered-run-matrix) retains every original job. The [scope amendment](amendments.md#evaluation-after-t24) postpones later training. Denominators, remaining time and energy here exclude postponed jobs. The [live monitor](http://127.0.0.1:8765/#monitor) may be ahead of this record.

### Remaining training by seed

| Seed | Trained | Tested | Postponed | Saved updates | Train min left | Training h left |
| --- | --- | --- | --- | --- | --- | --- |
| 17 | 15/15 | 5/15 | 0 | 245,760 | 0.0 | 0.00 |
| 29 | 10/10 | 0/10 | 5 | 163,840 | 0.0 | 0.00 |
| 43 | — | — | 15 | 0 | 0.0 | 0.00 |

Completed models used **17.99 active training hours**. The first estimate below gives the seed breakdown above. Include the evaluation allowance only once. Publication, restarts and review take additional time.

* **0.00 training hours remaining using observed rates.** Use the mean active time of completed runs with the same objective and design. With no such run, use the pace of a partial run once it reaches a quarter of its updates. For an unseen autoregressive design, use its masked training time. For unseen block designs, multiply that time by the mean block-to-masked ratio of matching designs (1.93× from 5 pairs of design means, using the planned multiplier if none are available). Otherwise fall back to the pilot projection.
* **0.00 training hours remaining using the pilot for unmeasured designs.** The [progress ledger](progress.md) substitutes only fully measured runs of the same objective and residual design. Both projections scale partial training by the fraction left and assume comparable load. They are scenarios, not confidence bounds.
* **22.92 hours of held-out evaluation allowance left.** This is the sum of the [planned evaluation times](../config/runs.csv) of models without completed evaluations. It includes a full allowance for any evaluation in progress. The test clock is separate from training.

The median gap between a weight export and the next training start was **2.87 minutes** over 24 consecutive pairs of completed runs (range 1.48–12.01 min). These intervals can include validation controls, publication, setup, review and other delays. We subtract the two UTC timestamps in adjacent [training records](../results/) and use the [median](https://docs.python.org/3/library/statistics.html#statistics.median) as a typical gap. 

## Measured evaluation time

Completed evaluations took 10.2 min excluding gaps. About 1060.2 min of evaluation remain using matched times for 5 of 20 jobs and planned minutes for the rest. Including typical gaps gives 18.66 h from the next start.

Each [evaluation](../src/residual_lab/evaluate.py) records elapsed [seconds](https://docs.python.org/3/library/time.html#time.monotonic) after loading weights. The [projection](../src/residual_lab/evaluation_time.py) averages observed times for the same objective and residual design over completed seeds. For each missing match it retains the original allowance. Count any current job in full. The median time between evaluation starts after subtracting the earlier evaluation's duration estimates the gap for publication, verification and setup. We include gaps only between pending jobs and exclude final release.

## What does it cost?



Local GPU, no cloud rental. Estimated whole-device energy during synchronized optimizer updates is **0.9589 kWh**, covering 25 of 25 completed models. No electricity tariff is assumed. The estimate can include unrelated GPU activity. It excludes CPU and other system power, validation, idle time, discarded updates, checkpoint I/O and publication. It cannot determine a household electricity bill or the energy attributable solely to this project.

We multiply the [duration-weighted mean power](../src/residual_lab/train.py) in watts by each completed run’s synchronized update seconds, sum, and divide by 3,600,000 to convert to [kWh](https://www.eia.gov/energyexplained/electricity/measuring-electricity.php). The [sensor](../src/residual_lab/state.py) uses [NVML device power](https://docs.nvidia.com/deploy/nvml-api/latest/api/group__nvmlDeviceQueries.html), sampled at most once per second during ordinary training and reused across intervening updates. This is a sampled approximation. Missing readings do not enter the mean. Jobs without power data contribute no estimate.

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
| T24 | 29 | Block | mHC | 65.7 | 94.8 | 1.50 | 5.15 | 0.85 | 2.62 | 26.82 | 59.61 |

The [sampler](../src/residual_lab/state.py) reads [process memory](https://psutil.io/faq/) for the running queue. Summing resident set sizes can count shared pages more than once. Between models, [cleanup](../src/residual_lab/engine.py) releases unused [CUDA cache](https://docs.pytorch.org/docs/stable/notes/cuda.html#memory-management). The Python process continues across runs unless restarted. Memory measurements describe the actual run order and machine state. To estimate each design’s standalone memory requirement, a separate measurement in a fresh process would be needed.

[Per-run hardware ledger](progress.md) · [Storage and timing interruptions](amendments.md) · [Calculation](../src/residual_lab/compute.py) · [Numeric record](../results/compute.json)
