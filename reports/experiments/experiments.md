# Experiment index

Loss is the mean negative log probability of the hidden reference tokens. A pair counts as correct only when both answers follow the changed fact. A dash means unmeasured.

| Model | Seed | Family | Residuals | Update | Val. NLL ↓ | Val. acc. ↑ | Test NLL ↓ | Web NLL ↓ | Recall pair ↑ | Deduction pair ↑ | Source tok/s | Peak GiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | 17 | Masked | Direct hybrid | 16384 | 2.0030 | 52.5% | — | — | — | — | 53732 | 1.23 |
| T37 | 17 | Masked | MSAR | 16384 | 1.9926 | 52.9% | — | — | — | — | 62060 | 0.72 |
| T03 | 17 | Masked | Standard | 16384 | 2.0389 | 52.3% | — | — | — | — | 197146 | 0.40 |
| T05 | 17 | Masked | AttnRes | 16384 | 2.0179 | 52.0% | — | — | — | — | 101975 | 0.72 |
| T07 | 17 | Masked | mHC | 16384 | 2.0044 | 52.5% | — | — | — | — | 77878 | 0.87 |
| T09 | 17 | Block | Direct hybrid | 16384 | 1.7903 | 56.4% | — | — | — | — | 24859 | 2.16 |
| T43 | 17 | Block | MSAR | 16384 | 1.8097 | 56.1% | — | — | — | — | 32040 | 0.72 |
| T10 | 17 | Block | Standard | 16384 | 1.8345 | 55.4% | — | — | — | — | 113654 | 0.60 |

- [T01 · Masked · Direct hybrid · seed 17](T01/experiment.md) · [Observations](T01/learnings.md)
- [T37 · Masked · MSAR · seed 17](T37/experiment.md) · [Observations](T37/learnings.md)
- [T03 · Masked · Standard · seed 17](T03/experiment.md) · [Observations](T03/learnings.md)
- [T05 · Masked · AttnRes · seed 17](T05/experiment.md) · [Observations](T05/learnings.md)
- [T07 · Masked · mHC · seed 17](T07/experiment.md) · [Observations](T07/learnings.md)
- [T09 · Block · Direct hybrid · seed 17](T09/experiment.md) · [Observations](T09/learnings.md)
- [T43 · Block · MSAR · seed 17](T43/experiment.md) · [Observations](T43/learnings.md)
- [T10 · Block · Standard · seed 17](T10/experiment.md) · [Observations](T10/learnings.md)

[Eight core combinations](../combinations.md) · [Schedule](../runs.md) · [Hyperparameters and objectives](../architecture.md) · [Data](../../results/data/manifest.json)
