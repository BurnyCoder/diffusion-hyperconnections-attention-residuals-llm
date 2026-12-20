# Time and GPU energy

Snapshot 2026-12-20T09:22:54.999+00:00. The [ordered matrix](../README.md#ordered-run-matrix) and [preregistered rules](preregistration.md) fix the work. Neither estimate changes the budget. The [live monitor](http://127.0.0.1:8765/#monitor) may be ahead of this record.

| Seed | Trained | Tested | Saved updates | Training min left | Training h left |
| --- | --- | --- | --- | --- | --- |
| 17 | 10/15 | 0/15 | 172,032 | 134.4 | 2.24 |
| 29 | 0/15 | 0/15 | 0 | 626.4 | 10.44 |
| 43 | 0/15 | 0/15 | 0 | 626.4 | 10.44 |

Completed models used **7.81 active training hours**. The first estimate below gives the seed breakdown above. Include the evaluation allowance only once. Publication, restarts and review take additional time.

* **23.12 training hours remaining using observed rates.** Use the mean active time of completed runs with the same objective and design. With no such run, use the pace of a partial run once it reaches a quarter of its updates. For an unseen autoregressive design, use its masked training time. For unseen block designs, multiply that time by the mean block-to-masked ratio of matching designs (1.91× from 5 pairs of design means, using the planned multiplier if none are available). Otherwise fall back to the pilot projection.
* **26.58 training hours remaining using the pilot for unmeasured designs.** The [progress ledger](progress.md) substitutes only fully measured runs of the same objective and residual design. Both projections scale partial training by the fraction left and assume comparable load. They are scenarios, not confidence bounds.
* **45.00 hours of held-out evaluation allowance left.** This is the sum of the [planned evaluation times](../config/runs.csv) of models without completed evaluations. It includes a full allowance for any evaluation in progress. The test clock is separate from training.

## What does it cost?

Local GPU, no cloud rental. Estimated whole-device energy during synchronized optimizer updates is **0.4120 kWh**, covering 10 of 10 completed models. No electricity tariff is assumed. The estimate can include unrelated GPU activity. It excludes CPU and other system power, validation, idle time, discarded updates, checkpoint I/O and publication. It cannot determine a household electricity bill or the energy attributable solely to this project.

We multiply the [duration-weighted mean power](../src/residual_lab/train.py) in watts by each completed run’s synchronized update seconds, sum, and divide by 3,600,000 to convert to [kWh](https://www.eia.gov/energyexplained/electricity/measuring-electricity.php). The [sensor](../src/residual_lab/state.py) uses [NVML device power](https://docs.nvidia.com/deploy/nvml-api/latest/api/group__nvmlDeviceQueries.html), sampled at most once per second during ordinary training and reused across intervening updates. This is a sampled approximation. Missing readings do not enter the mean. Jobs without power data contribute no estimate.

[Per-run hardware ledger](progress.md) · [Storage and timing interruptions](amendments.md) · [Calculation](../src/residual_lab/compute.py) · [Numeric record](../results/compute.json)
