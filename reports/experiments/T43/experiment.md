# T43 · Block · MSAR · seed 17

Status **trained** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T43/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.52820 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +3.25060, copies +4.65520, average +3.18591.

The microbatch contains 8 windows, accumulated 8 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33790 | 4179.305 | 0.0% | 0.16 |
| 820 | 3.61018 | 36.973 | 31.6% | 3.96 |
| 1639 | 2.87957 | 17.807 | 39.5% | 7.76 |
| 2458 | 2.56703 | 13.027 | 44.1% | 11.56 |
| 3277 | 2.39551 | 10.974 | 46.6% | 15.43 |
| 4096 | 2.26999 | 9.679 | 48.4% | 19.70 |
| 4916 | 2.20573 | 9.077 | 49.6% | 26.04 |
| 5735 | 2.16259 | 8.694 | 49.3% | 29.83 |
| 6554 | 2.10840 | 8.235 | 51.0% | 33.57 |
| 7373 | 2.07657 | 7.977 | 51.3% | 37.29 |
| 8192 | 2.03106 | 7.622 | 51.7% | 41.02 |
| 9012 | 1.99222 | 7.332 | 52.4% | 44.76 |
| 9831 | 1.95479 | 7.062 | 53.2% | 48.43 |
| 10650 | 1.92876 | 6.881 | 53.9% | 52.07 |
| 11469 | 1.89558 | 6.656 | 54.2% | 55.71 |
| 12288 | 1.87404 | 6.515 | 54.6% | 59.36 |
| 13108 | 1.85310 | 6.380 | 54.8% | 63.11 |
| 13927 | 1.83713 | 6.279 | 55.2% | 66.84 |
| 14746 | 1.81611 | 6.148 | 55.5% | 70.40 |
| 15565 | 1.81032 | 6.112 | 55.8% | 73.96 |
| 16384 | 1.80970 | 6.109 | 56.1% | 77.50 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they always played and had fun. And from that day on, Tim always remembered

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T43) · [Recomputed validation and update counts](../../../results/T43/integrity.json) · [First-batch replay, exact match](../../../results/T43/hub-replay.json) · [Experiment index](../experiments.md).
