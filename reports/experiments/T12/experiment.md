# T12 · Block · mHC · seed 17

Status **trained** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T12/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.56930 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +1.33153.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.36275 | 4284.474 | 0.0% | 0.04 |
| 820 | 3.49147 | 32.834 | 33.0% | 3.19 |
| 1639 | 2.86611 | 17.568 | 39.2% | 6.32 |
| 2458 | 2.56311 | 12.976 | 43.3% | 9.45 |
| 3277 | 2.39149 | 10.930 | 46.1% | 12.61 |
| 4096 | 2.26886 | 9.668 | 48.1% | 15.83 |
| 4916 | 2.17744 | 8.824 | 49.9% | 19.13 |
| 5735 | 2.14689 | 8.558 | 50.3% | 22.49 |
| 6554 | 2.08920 | 8.078 | 51.1% | 25.88 |
| 7373 | 2.04970 | 7.766 | 51.9% | 29.25 |
| 8192 | 2.01085 | 7.470 | 52.3% | 32.61 |
| 9012 | 1.96970 | 7.169 | 52.9% | 35.93 |
| 9831 | 1.94500 | 6.994 | 53.9% | 39.26 |
| 10650 | 1.91230 | 6.769 | 54.2% | 42.48 |
| 11469 | 1.88202 | 6.567 | 54.9% | 45.77 |
| 12288 | 1.85834 | 6.413 | 54.8% | 49.03 |
| 13108 | 1.83949 | 6.293 | 55.3% | 52.31 |
| 13927 | 1.82391 | 6.196 | 55.2% | 55.59 |
| 14746 | 1.80608 | 6.087 | 55.5% | 58.95 |
| 15565 | 1.79503 | 6.020 | 55.9% | 62.45 |
| 16384 | 1.79345 | 6.010 | 56.2% | 65.94 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum every day. He forgot the sound and ran back down.
Tim and the bird played together and took turns not to be careless. They had lots of

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T12) · [Recomputed validation and update counts](../../../results/T12/integrity.json) · [First-batch replay, exact match](../../../results/T12/hub-replay.json) · [Experiment index](../experiments.md).
