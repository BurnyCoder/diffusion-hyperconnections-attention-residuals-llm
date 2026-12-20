# Study summary

**1 of 45 trained · 0 evaluated on held-out data.** 44 training runs remain. First unfinished run is T37. The [pilot](../results/pilot/P01/timing.json) measured 166.2 ms at the 90th percentile. The [locked schedule](../results/schedule.json) uses 16,384 updates and 134,217,728 source tokens per run. Initial projection including overhead is 108.05 hours. 

The primary comparison is unresolved. It requires masked and autoregressive standard and hybrid checkpoints for all three seeds.

| Model | Seed | Family | Residuals | Update | Val. NLL ↓ | Val. acc. ↑ | Test NLL ↓ | Web NLL ↓ | Recall pair ↑ | Deduction pair ↑ | Source tok/s | Peak GiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | 17 | Masked | Direct hybrid | 16384 | 2.0030 | 52.5% | — | — | — | — | 53732 | 1.23 |

[Paper](paper.pdf) · [Hypotheses and limits](preregistration.md) · [Evidence](../results/)
