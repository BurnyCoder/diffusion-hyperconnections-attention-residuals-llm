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
| [T03](../results/T03/evaluation.json) | TinyStories | 2048 | 2.08660 | 2.060 to 2.113 | 8.057 | 50.9% |
| [T03](../results/T03/evaluation.json) | FineWeb-Edu | 1024 | 6.48015 | 6.419 to 6.541 | 652.068 | 10.7% |
| [T03](../results/T03/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.25892 | 6.162 to 6.355 | 522.654 | — |
| [T05](../results/T05/evaluation.json) | TinyStories | 2048 | 2.05507 | 2.028 to 2.081 | 7.807 | 51.3% |
| [T05](../results/T05/evaluation.json) | FineWeb-Edu | 1024 | 6.35663 | 6.297 to 6.417 | 576.303 | 11.0% |
| [T05](../results/T05/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.13959 | 6.049 to 6.231 | 463.864 | — |

## Paired effects

Use standard B, mHC M, AttnRes A and hybrid J. G = B − J. S = M + A − B − J measures gain above addition. D subtracts AR gain from masked gain. The three-way contrast subtracts AR S from masked S. J−MSAR and A−MSAR favor MSAR when positive. The MSAR difference compares J−MSAR in masked and AR models. The block prefix substitutes block diffusion for masked diffusion. Missing seeds are never imputed. The primary decision applies to TinyStories D alone. Secondary comparisons are descriptive.

For each contrast average matching document differences across available seeds, then resample the documents. The sample standard deviation and range instead describe variation across observed training seeds. [Contrast definitions](../src/residual_lab/analysis.py) · [Estimates](../results/analysis.json)

### TinyStories

| Effect | Documents | 17 | 29 | 43 | Mean | SD | Seed range | 95% interval |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| masked.G | 2048 | 0.05070 | — | — | 0.05070 | — | 0.05070 to 0.05070 | 0.04483 to 0.05668 |
| masked.A-J | 2048 | 0.01917 | — | — | 0.01917 | — | 0.01917 to 0.01917 | 0.01355 to 0.02482 |
| masked.J-MSAR | 2048 | 0.00730 | — | — | 0.00730 | — | 0.00730 to 0.00730 | 0.00108 to 0.01340 |
| masked.A-MSAR | 2048 | 0.02647 | — | — | 0.02647 | — | 0.02647 to 0.02647 | 0.02032 to 0.03251 |

### FineWeb-Edu

| Effect | Documents | 17 | 29 | 43 | Mean | SD | Seed range | 95% interval |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| masked.G | 1024 | 0.20701 | — | — | 0.20701 | — | 0.20701 to 0.20701 | 0.18776 to 0.22669 |
| masked.A-J | 1024 | 0.08349 | — | — | 0.08349 | — | 0.08349 to 0.08349 | 0.06440 to 0.10303 |
| masked.J-MSAR | 1024 | -0.11315 | — | — | -0.11315 | — | -0.11315 to -0.11315 | -0.13404 to -0.09272 |
| masked.A-MSAR | 1024 | -0.02965 | — | — | -0.02965 | — | -0.02965 to -0.02965 | -0.04535 to -0.01424 |

### FineWeb-Edu · ASCII

| Effect | Documents | 17 | 29 | 43 | Mean | SD | Seed range | 95% interval |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| masked.G | 289 | 0.14999 | — | — | 0.14999 | — | 0.14999 to 0.14999 | 0.11742 to 0.18255 |
| masked.A-J | 289 | 0.03067 | — | — | 0.03067 | — | 0.03067 to 0.03067 | -0.00026 to 0.06068 |
| masked.J-MSAR | 289 | -0.06887 | — | — | -0.06887 | — | -0.06887 to -0.06887 | -0.10184 to -0.03458 |
| masked.A-MSAR | 289 | -0.03820 | — | — | -0.03820 | — | -0.03820 to -0.03820 | -0.06741 to -0.00881 |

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
| [T03](../results/T03/evaluation.json) | recall | intact | 256 | 78.7% | 75.8% to 81.6% | 57.4% | 51.6% to 63.3% |
| [T03](../results/T03/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T03](../results/T03/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T03](../results/T03/evaluation.json) | deduction | intact | 256 | 67.0% | 64.1% to 69.9% | 34.4% | 28.5% to 40.2% |
| [T03](../results/T03/evaluation.json) | deduction_location | intact | 128 | 83.6% | 79.7% to 87.5% | 67.2% | 59.4% to 75.0% |
| [T03](../results/T03/evaluation.json) | deduction_container | intact | 128 | 50.4% | 49.2% to 52.0% | 1.6% | 0.0% to 3.9% |
| [T03](../results/T03/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T03](../results/T03/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T03](../results/T03/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T03](../results/T03/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T03](../results/T03/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T03](../results/T03/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T05](../results/T05/evaluation.json) | recall | intact | 256 | 77.7% | 74.6% to 80.9% | 55.5% | 49.2% to 61.7% |
| [T05](../results/T05/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T05](../results/T05/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T05](../results/T05/evaluation.json) | deduction | intact | 256 | 66.2% | 63.3% to 69.1% | 33.6% | 27.7% to 39.5% |
| [T05](../results/T05/evaluation.json) | deduction_location | intact | 128 | 82.4% | 78.1% to 86.3% | 64.8% | 56.2% to 72.7% |
| [T05](../results/T05/evaluation.json) | deduction_container | intact | 128 | 50.0% | 48.0% to 52.0% | 2.3% | 0.0% to 5.5% |
| [T05](../results/T05/evaluation.json) | deduction | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T05](../results/T05/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T05](../results/T05/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T05](../results/T05/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T05](../results/T05/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T05](../results/T05/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |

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
| [T03](../results/T03/evaluation.json) | Left to right | 1 | 128 | 2.02789 | 1.923 to 2.132 | 384 | 25.0 | 26.4 | 1271.4 | 0.2% | 0.026 | 0.107 |
| [T03](../results/T03/evaluation.json) | Left to right | 8 | 128 | 2.02789 | 1.923 to 2.132 | 384 | 53.0 | 56.1 | 4781.4 | 0.1% | 0.031 | 0.102 |
| [T03](../results/T03/evaluation.json) | Confidence × 1 | 1 | 128 | 2.05002 | 1.943 to 2.154 | 384 | 35.7 | 39.2 | 885.0 | 0.1% | 0.027 | 0.109 |
| [T03](../results/T03/evaluation.json) | Confidence × 1 | 8 | 128 | 2.05002 | 1.943 to 2.154 | 384 | 63.9 | 67.2 | 4005.9 | 0.1% | 0.034 | 0.102 |
| [T03](../results/T03/evaluation.json) | Confidence × 4 | 1 | 128 | 2.88163 | 2.765 to 2.993 | 384 | 9.3 | 10.9 | 3384.1 | 0.0% | 0.027 | 0.109 |
| [T03](../results/T03/evaluation.json) | Confidence × 4 | 8 | 128 | 2.88163 | 2.765 to 2.993 | 384 | 16.3 | 17.7 | 15593.6 | 0.0% | 0.034 | 0.104 |
| [T05](../results/T05/evaluation.json) | Left to right | 1 | 128 | 2.00856 | 1.904 to 2.112 | 384 | 34.0 | 35.3 | 933.9 | 0.2% | 0.026 | 0.109 |
| [T05](../results/T05/evaluation.json) | Left to right | 8 | 128 | 2.00856 | 1.904 to 2.112 | 384 | 91.7 | 101.3 | 2738.1 | 0.1% | 0.031 | 0.107 |
| [T05](../results/T05/evaluation.json) | Confidence × 1 | 1 | 128 | 2.04489 | 1.943 to 2.146 | 384 | 44.4 | 47.1 | 720.3 | 0.2% | 0.027 | 0.111 |
| [T05](../results/T05/evaluation.json) | Confidence × 1 | 8 | 128 | 2.04489 | 1.943 to 2.146 | 384 | 100.9 | 108.6 | 2499.0 | 0.1% | 0.034 | 0.107 |
| [T05](../results/T05/evaluation.json) | Confidence × 4 | 1 | 128 | 2.86733 | 2.754 to 2.983 | 384 | 11.7 | 13.8 | 2697.0 | 0.0% | 0.027 | 0.111 |
| [T05](../results/T05/evaluation.json) | Confidence × 4 | 8 | 128 | 2.86733 | 2.754 to 2.983 | 384 | 26.6 | 29.4 | 9526.9 | 0.0% | 0.034 | 0.109 |

[Timing protocol](preregistration.md#reasoning-and-efficiency) · [Raw scores and samples](../results/) · [Evaluation code](../src/residual_lab/evaluate.py)
