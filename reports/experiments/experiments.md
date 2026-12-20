# Experiment index

Loss is the mean negative log probability of the hidden reference tokens. A pair counts as correct only when both answers follow the changed fact. A dash means unmeasured.

| Model | Seed | Family | Residuals | Update | Val. NLL ↓ | Val. acc. ↑ | Test NLL ↓ | Web NLL ↓ | Recall pair ↑ | Deduction pair ↑ | Source tok/s | Peak GiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | 17 | Masked | Direct hybrid | 16384 | 2.0030 | 52.5% | — | — | — | — | 53732 | 1.23 |

- [T01 · Masked · Direct hybrid · seed 17](T01/experiment.md) · [Observations](T01/learnings.md)

[Eight core combinations](../combinations.md) · [Schedule](../runs.md) · [Hyperparameters and objectives](../architecture.md) · [Data](../../results/data/manifest.json)
