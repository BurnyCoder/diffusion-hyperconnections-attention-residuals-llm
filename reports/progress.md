# Research progress

Snapshot 2026-12-20T01:09:17.595+00:00. [Local monitor](http://127.0.0.1:8765/) · [Published explorer](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/)

**1 of 45 trained · 0 evaluated on held-out data.** 44 training runs remain. First unfinished run is T37. The [pilot](../results/pilot/P01/timing.json) measured 166.2 ms at the 90th percentile. The [locked schedule](../results/schedule.json) uses 16,384 updates and 134,217,728 source tokens per run. Initial projection including overhead is 108.05 hours. 

The primary comparison is unresolved. It requires masked and autoregressive standard and hybrid checkpoints for all three seeds.

The sum of planning allowances for unfinished training and evaluations is 5717.4 minutes (95.29 hours), excluding shared work. This is a scenario, with complete allowances retained for partially finished rows. The runner proceeds as soon as the preceding checkpoint and publication checks finish. It checks for a pause after every update. The local dashboard refreshes every four seconds.

One local GPU. Cloud rental is $0. Electricity and network costs are unmeasured. GPU activity and device memory include other processes. Peak allocated memory measures tensors. CPU reports process-tree logical cores. RSS is resident system memory. See [method notes](standardized-methods-review.md) and [raw records](../results/).

| Run | Status | Wall h | Tok/s | GPU % | Peak allocated GiB | CPU cores | Peak RSS GiB | Controls s | Final eval s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | trained | 0.796 | 53732 | 92.2 | 1.23 | 0.78 | 1.88 | — | — |
| T37 | planned | — | — | — | — | — | — | — | — |
| T03 | planned | — | — | — | — | — | — | — | — |
| T05 | planned | — | — | — | — | — | — | — | — |
| T07 | planned | — | — | — | — | — | — | — | — |
| T09 | planned | — | — | — | — | — | — | — | — |
| T43 | planned | — | — | — | — | — | — | — | — |
| T10 | planned | — | — | — | — | — | — | — | — |
| T11 | planned | — | — | — | — | — | — | — | — |
| T12 | planned | — | — | — | — | — | — | — | — |
| T08 | planned | — | — | — | — | — | — | — | — |
| T38 | planned | — | — | — | — | — | — | — | — |
| T02 | planned | — | — | — | — | — | — | — | — |
| T04 | planned | — | — | — | — | — | — | — | — |
| T06 | planned | — | — | — | — | — | — | — | — |
| T13 | planned | — | — | — | — | — | — | — | — |
| T39 | planned | — | — | — | — | — | — | — | — |
| T15 | planned | — | — | — | — | — | — | — | — |
| T17 | planned | — | — | — | — | — | — | — | — |
| T19 | planned | — | — | — | — | — | — | — | — |
| T21 | planned | — | — | — | — | — | — | — | — |
| T44 | planned | — | — | — | — | — | — | — | — |
| T22 | planned | — | — | — | — | — | — | — | — |
| T23 | planned | — | — | — | — | — | — | — | — |
| T24 | planned | — | — | — | — | — | — | — | — |
| T20 | planned | — | — | — | — | — | — | — | — |
| T40 | planned | — | — | — | — | — | — | — | — |
| T14 | planned | — | — | — | — | — | — | — | — |
| T16 | planned | — | — | — | — | — | — | — | — |
| T18 | planned | — | — | — | — | — | — | — | — |
| T25 | planned | — | — | — | — | — | — | — | — |
| T41 | planned | — | — | — | — | — | — | — | — |
| T27 | planned | — | — | — | — | — | — | — | — |
| T29 | planned | — | — | — | — | — | — | — | — |
| T31 | planned | — | — | — | — | — | — | — | — |
| T33 | planned | — | — | — | — | — | — | — | — |
| T45 | planned | — | — | — | — | — | — | — | — |
| T34 | planned | — | — | — | — | — | — | — | — |
| T35 | planned | — | — | — | — | — | — | — | — |
| T36 | planned | — | — | — | — | — | — | — | — |
| T32 | planned | — | — | — | — | — | — | — | — |
| T42 | planned | — | — | — | — | — | — | — | — |
| T26 | planned | — | — | — | — | — | — | — | — |
| T28 | planned | — | — | — | — | — | — | — | — |
| T30 | planned | — | — | — | — | — | — | — | — |

[Ordered training and evaluation matrix](../README.md#ordered-run-matrix) · [Original timing assumptions](runs.md) · [Study ledger](experiments/experiments.md)
