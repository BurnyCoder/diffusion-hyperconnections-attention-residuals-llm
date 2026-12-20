# Research progress

Snapshot 2026-12-20T06:53:09.880+00:00. [Local monitor](http://127.0.0.1:8765/) · [Published explorer](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/)

**8 of 45 trained · 0 evaluated on held-out data.** 37 training runs remain. First unfinished run is T11. Saved updates cover 131,072 of 737,280 (17.78%). The [pilot](../results/pilot/P01/timing.json) measured 166.2 ms at the 90th percentile. The [locked schedule](../results/schedule.json) uses 16,384 updates and 134,217,728 source tokens per run. Initial projection including overhead is 108.05 hours.

The primary comparison is unresolved. It requires masked and autoregressive standard and hybrid checkpoints for all three seeds.

The first unfinished training row is **T11**, Block with AttnRes at seed 17. It has 0 durable updates. The local view can be ahead of this snapshot.

Using observed active time for completed runs of the same family and residual design when available, the remaining training estimate is **2069.6 minutes (34.49 h)**. Other rows retain the pilot estimate. This scales partial rows by their remaining update fraction. Add a separate allowance of 2700.0 minutes (45.00 h) for evaluations still pending. Publication, restarts and review take additional time. No run count or token budget is changed by this estimate.

The sum of planning allowances for unfinished training and evaluations is 5195.6 minutes (86.59 hours), excluding shared work. This is a scenario, with complete allowances retained for partially finished rows. The runner proceeds as soon as the preceding checkpoint and publication checks finish. It checks for a pause after every update. The local dashboard refreshes every four seconds.

One local GPU. Cloud rental is $0. Electricity and network costs are unmeasured. Device activity, memory, temperature and power include other processes. Allocation measures live tensors and reservation includes the PyTorch cache. Memory columns are measured peaks. CPU reports process-tree logical cores. RSS is resident system memory. See [method notes](standardized-methods-review.md) and [raw records](../results/).

## Processed examples and elapsed time

Update time covers synchronized optimizer steps. Active time includes validation and checkpoint intervals on the retained trajectory. Wall time runs from the initial training state to final weight export, including interruptions. It excludes initial construction, final archiving, diagnostics and publication. Block diffusion processes clean and noisy copies of the same source. Only corrupted positions supply diffusion targets. See [interruption records](amendments.md).

| Run | Parameters | Source tokens | Processed tokens | Prediction targets | Update min | Active min | Wall min |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | 6547464 | 134217728 | 134217728 | 67577983 | 41.63 | 47.77 | 52.31 |
| T37 | 6298675 | 134217728 | 134217728 | 67577983 | 36.05 | 40.16 | 40.35 |
| T03 | 6099648 | 134217728 | 134217728 | 67577983 | 11.35 | 13.30 | 13.33 |
| T05 | 6104448 | 134217728 | 134217728 | 67577983 | 21.94 | 24.95 | 25.01 |
| T07 | 6542664 | 134217728 | 134217728 | 67577983 | 28.72 | 32.37 | 32.43 |
| T09 | 6547464 | 134217728 | 268435456 | 71312329 | 89.99 | 96.04 | 96.13 |
| T43 | 6298675 | 134217728 | 268435456 | 71312329 | 69.82 | 77.50 | 85.80 |
| T10 | 6099648 | 134217728 | 268435456 | 71312329 | 19.68 | 22.10 | 22.12 |

## Resources per run

| Run | Status | Wall h | Active h | Tok/s | GPU % | Peak allocated GiB | Reserved GiB | Device GiB | CPU cores | Peak RSS GiB | Peak °C | Mean W | Controls s | Final eval s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | trained | 0.872 | 0.796 | 53732 | 92.2 | 1.23 | 1.41 | 4.96 | 0.78 | 1.88 | 75 | 57.8 | 33.4 | — |
| T37 | trained | 0.673 | 0.669 | 62060 | 93.2 | 0.72 | 0.99 | 4.53 | 0.95 | 1.98 | 76 | 58.4 | 15.6 | — |
| T03 | trained | 0.222 | 0.222 | 197146 | 85.1 | 0.40 | 0.60 | 4.22 | 0.94 | 0.84 | 75 | 56.9 | 0.2 | — |
| T05 | trained | 0.417 | 0.416 | 101975 | 90.8 | 0.72 | 0.97 | 4.39 | 0.95 | 1.65 | 73 | 57.8 | 2.6 | — |
| T07 | trained | 0.541 | 0.539 | 77878 | 91.9 | 0.87 | 1.09 | 5.02 | 0.91 | 1.88 | 74 | 57.9 | 7.8 | — |
| T09 | trained | 1.602 | 1.601 | 24859 | 97.3 | 2.16 | 2.55 | 6.62 | 0.75 | 2.04 | 75 | 58.8 | 11.3 | — |
| T43 | trained | 1.430 | 1.292 | 32040 | 95.3 | 0.72 | 1.07 | 4.90 | 0.77 | 2.23 | 75 | 58.3 | 6.8 | — |
| T10 | trained | 0.369 | 0.368 | 113654 | 87.1 | 0.60 | 0.90 | 4.87 | 0.94 | 0.96 | 75 | 56.8 | 0.2 | — |
| T11 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T12 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T08 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T38 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T02 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T04 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T06 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T13 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T39 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T15 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T17 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T19 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T21 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T44 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T22 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T23 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T24 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T20 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T40 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T14 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T16 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T18 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T25 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T41 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T27 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T29 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T31 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T33 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T45 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T34 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T35 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T36 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T32 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T42 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T26 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T28 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |
| T30 | planned | — | — | — | — | — | — | — | — | — | — | — | — | — |

[Ordered training and evaluation matrix](../README.md#ordered-run-matrix) · [Original timing assumptions](runs.md) · [Study ledger](experiments/experiments.md)
