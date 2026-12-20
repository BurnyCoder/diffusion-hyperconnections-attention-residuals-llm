# Held-out language modeling, reasoning and generation

The [amendment before evaluation](amendments.md#evaluation-after-t24) freezes the ordered set through T24. Only seed 17 can supply the cross-objective contrast. The registered decision remains unresolved. The [registered continuation metric](preregistration.md#primary-endpoint) averages the negative natural log probability of each reference token. Lower loss and perplexity are better. Higher accuracy and generated tokens per second are better. All 95% intervals condition on the trained checkpoints. Whole documents or complete question pairs are the resampling units.

## Language modeling

Each document supplies one continuation. Accuracy uses the most probable token at each teacher-forced step. The ASCII sensitivity analysis reports only losses, intervals and perplexity. It is a subset of the web panel.

| Run | Panel | Documents | Loss | 95% interval | Perplexity | Accuracy |
| --- | --- | --- | --- | --- | --- | --- |
| [T01](../results/T01/evaluation.json) | TinyStories | 2048 | 2.03590 | 2.010 to 2.061 | 7.659 | 51.6% |
| [T01](../results/T01/evaluation.json) | FineWeb-Edu | 1024 | 6.27314 | 6.219 to 6.327 | 530.140 | 11.4% |
| [T01](../results/T01/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.10892 | 6.017 to 6.203 | 449.855 | — |
| [T37](../results/T37/evaluation.json) | TinyStories | 2048 | 2.02860 | 2.002 to 2.055 | 7.603 | 51.9% |
| [T37](../results/T37/evaluation.json) | FineWeb-Edu | 1024 | 6.38629 | 6.326 to 6.447 | 593.648 | 10.8% |
| [T37](../results/T37/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.17780 | 6.086 to 6.271 | 481.929 | — |

## Paired effects

Use standard B, mHC M, AttnRes A and hybrid J. G = B − J. S = M + A − B − J measures gain above addition. D subtracts AR gain from masked gain. The three-way contrast subtracts AR S from masked S. J−MSAR and A−MSAR favor MSAR when positive. The MSAR difference compares J−MSAR in masked and AR models. The block prefix substitutes block diffusion for masked diffusion. Missing seeds are never imputed. The primary decision applies to TinyStories D alone. Secondary comparisons are descriptive.

For each contrast average matching document differences across available seeds, then resample the documents. The sample standard deviation and range instead describe variation across observed training seeds. [Contrast definitions](../src/residual_lab/analysis.py) · [Estimates](../results/analysis.json)

### TinyStories

| Effect | Documents | 17 | 29 | 43 | Mean | SD | Seed range | 95% interval |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| masked.J-MSAR | 2048 | 0.00730 | — | — | 0.00730 | — | 0.00730 to 0.00730 | 0.00108 to 0.01340 |

### FineWeb-Edu

| Effect | Documents | 17 | 29 | 43 | Mean | SD | Seed range | 95% interval |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| masked.J-MSAR | 1024 | -0.11315 | — | — | -0.11315 | — | -0.11315 to -0.11315 | -0.13404 to -0.09272 |

### FineWeb-Edu · ASCII

| Effect | Documents | 17 | 29 | 43 | Mean | SD | Seed range | 95% interval |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| masked.J-MSAR | 289 | -0.06887 | — | — | -0.06887 | — | -0.06887 to -0.06887 | -0.10184 to -0.03458 |

## Reasoning controls

Recall asks for one stated fact. Deduction asks about two linked facts. The combined deduction score remains the registered measure. The additional deduction_location and deduction_container subsets separate prompts mentioning only the correct candidate from prompts mentioning both. See the [shortcut analysis](reviews/06-reasoning-cues.md). Individual accuracy counts correct prompts. Pair accuracy requires strict wins on both versions. Removed uses identical context for opposite labels. The independent fair coin has expected individual accuracy of one half and expected pair accuracy of one quarter. The coin rows show realized draws shared across checkpoints. The synthetic templates limit generalization.

| Run | Task | Condition | Pairs | Individual | 95% interval | Both | 95% interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [T01](../results/T01/evaluation.json) | recall | intact | 256 | 77.3% | 74.2% to 80.5% | 54.7% | 48.4% to 60.9% |
| [T01](../results/T01/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T01](../results/T01/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T01](../results/T01/evaluation.json) | deduction | intact | 256 | 66.4% | 63.1% to 69.7% | 36.7% | 30.9% to 42.6% |
| [T01](../results/T01/evaluation.json) | deduction_location | intact | 128 | 85.2% | 81.2% to 89.1% | 70.3% | 62.5% to 78.1% |
| [T01](../results/T01/evaluation.json) | deduction_container | intact | 128 | 47.7% | 44.9% to 50.4% | 3.1% | 0.8% to 6.2% |
| [T01](../results/T01/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T01](../results/T01/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T01](../results/T01/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T01](../results/T01/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T01](../results/T01/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T01](../results/T01/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T37](../results/T37/evaluation.json) | recall | intact | 256 | 85.5% | 82.8% to 88.3% | 71.1% | 65.6% to 76.6% |
| [T37](../results/T37/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T37](../results/T37/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T37](../results/T37/evaluation.json) | deduction | intact | 256 | 70.9% | 67.8% to 74.0% | 43.4% | 37.5% to 49.6% |
| [T37](../results/T37/evaluation.json) | deduction_location | intact | 128 | 91.8% | 88.7% to 94.9% | 83.6% | 77.3% to 89.8% |
| [T37](../results/T37/evaluation.json) | deduction_container | intact | 128 | 50.0% | 47.7% to 52.0% | 3.1% | 0.8% to 6.2% |
| [T37](../results/T37/evaluation.json) | deduction | removed | 256 | 49.4% | 48.6% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T37](../results/T37/evaluation.json) | deduction_location | removed | 128 | 49.2% | 48.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T37](../results/T37/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T37](../results/T37/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T37](../results/T37/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T37](../results/T37/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |

## Generation and reveal policies

Reference loss uses the same fixed subset for all policies. Samples come from untruncated categorical draws. Confidence chooses positions by highest model probability in groups of one or four. Batch latency covers the whole continuation, including prefix computation. Throughput uses the sum of synchronized durations across three full repeats, excluding warmup and logging. Repetition measures the share of four-token spans already seen in the same continuation. Memory includes live model weights.

| Run | Rule | Batch | Prefixes | Loss | 95% interval | Samples | p50 ms | p90 ms | Tokens/s | Repeat | Allocated GiB | Reserved GiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [T01](../results/T01/evaluation.json) | Left to right | 1 | 128 | 1.99076 | 1.885 to 2.092 | 384 | 61.9 | 62.8 | 516.5 | 0.2% | 0.028 | 0.113 |
| [T01](../results/T01/evaluation.json) | Left to right | 8 | 128 | 1.99076 | 1.885 to 2.092 | 384 | 169.2 | 187.6 | 1471.9 | 0.2% | 0.033 | 0.111 |
| [T01](../results/T01/evaluation.json) | Confidence × 1 | 1 | 128 | 2.02627 | 1.919 to 2.132 | 384 | 74.5 | 77.6 | 428.9 | 0.2% | 0.029 | 0.113 |
| [T01](../results/T01/evaluation.json) | Confidence × 1 | 8 | 128 | 2.02627 | 1.919 to 2.132 | 384 | 180.2 | 198.7 | 1394.2 | 0.2% | 0.036 | 0.111 |
| [T01](../results/T01/evaluation.json) | Confidence × 4 | 1 | 128 | 2.88944 | 2.780 to 3.002 | 384 | 19.0 | 20.9 | 1667.6 | 0.0% | 0.029 | 0.113 |
| [T01](../results/T01/evaluation.json) | Confidence × 4 | 8 | 128 | 2.88944 | 2.780 to 3.002 | 384 | 46.1 | 49.7 | 5518.1 | 0.0% | 0.036 | 0.113 |
| [T37](../results/T37/evaluation.json) | Left to right | 1 | 128 | 1.99077 | 1.885 to 2.093 | 384 | 44.5 | 45.8 | 716.8 | 0.1% | 0.027 | 0.113 |
| [T37](../results/T37/evaluation.json) | Left to right | 8 | 128 | 1.99077 | 1.885 to 2.093 | 384 | 111.4 | 123.7 | 2246.2 | 0.1% | 0.031 | 0.133 |
| [T37](../results/T37/evaluation.json) | Confidence × 1 | 1 | 128 | 2.03439 | 1.927 to 2.139 | 384 | 56.1 | 59.4 | 567.4 | 0.2% | 0.028 | 0.113 |
| [T37](../results/T37/evaluation.json) | Confidence × 1 | 8 | 128 | 2.03439 | 1.927 to 2.139 | 384 | 123.9 | 133.0 | 2041.7 | 0.1% | 0.035 | 0.133 |
| [T37](../results/T37/evaluation.json) | Confidence × 4 | 1 | 128 | 2.84607 | 2.735 to 2.957 | 384 | 14.4 | 15.8 | 2215.8 | 0.0% | 0.028 | 0.113 |
| [T37](../results/T37/evaluation.json) | Confidence × 4 | 8 | 128 | 2.84607 | 2.735 to 2.957 | 384 | 32.4 | 34.5 | 7899.0 | 0.0% | 0.035 | 0.137 |

[Timing protocol](preregistration.md#reasoning-and-efficiency) · [Raw scores and samples](../results/) · [Evaluation code](../src/residual_lab/evaluate.py)
