# Study summary

**0 of 45 trained · 0 evaluated on held-out data.** 45 training runs remain. First unfinished run is T01. The [pilot](../results/pilot/P01/timing.json) measured 166.2 ms at the 90th percentile. The [locked schedule](../results/schedule.json) uses 16,384 updates and 134,217,728 source tokens per run. Initial projection including overhead is 108.05 hours. 

The primary comparison is unresolved. It requires masked and autoregressive standard and hybrid checkpoints for all three seeds.

| Model | Seed | Family | Residuals | Update | Val. NLL ↓ | Val. acc. ↑ | Test NLL ↓ | Web NLL ↓ | Recall pair ↑ | Deduction pair ↑ | Source tok/s | Peak GiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | 17 | Masked | Direct hybrid | 1639 | 3.1569 | 34.7% | — | — | — | — | — | — |

[Paper](paper.pdf) · [Hypotheses and limits](preregistration.md) · [Evidence](../results/)
