# T15 · Masked · Standard · seed 29

Status **trained** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T15/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.28834 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34171 | 4195.269 | 0.0% | 0.03 |
| 820 | 3.83693 | 46.383 | 28.8% | 0.66 |
| 1639 | 3.24314 | 25.614 | 34.4% | 1.30 |
| 2458 | 2.97644 | 19.618 | 37.0% | 1.94 |
| 3277 | 2.76894 | 15.942 | 40.1% | 2.58 |
| 4096 | 2.64285 | 14.053 | 41.5% | 3.22 |
| 4916 | 2.54348 | 12.724 | 43.6% | 3.87 |
| 5735 | 2.49733 | 12.150 | 44.1% | 4.51 |
| 6554 | 2.40160 | 11.041 | 45.6% | 5.15 |
| 7373 | 2.33890 | 10.370 | 46.8% | 5.79 |
| 8192 | 2.31975 | 10.173 | 47.3% | 6.43 |
| 9012 | 2.27069 | 9.686 | 48.0% | 7.07 |
| 9831 | 2.23302 | 9.328 | 48.9% | 7.71 |
| 10650 | 2.19644 | 8.993 | 49.4% | 8.35 |
| 11469 | 2.16502 | 8.715 | 49.5% | 8.99 |
| 12288 | 2.14382 | 8.532 | 50.0% | 9.63 |
| 13108 | 2.11260 | 8.270 | 50.2% | 10.28 |
| 13927 | 2.08893 | 8.076 | 50.9% | 10.92 |
| 14746 | 2.07997 | 8.004 | 51.1% | 11.56 |
| 15565 | 2.06418 | 7.879 | 51.4% | 12.20 |
| 16384 | 2.05337 | 7.794 | 51.4% | 12.84 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they couldn&#x27;t catch the drum anymore. Tim was very relaxed and the bird

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T15) · [Recomputed validation and update counts](../../../results/T15/integrity.json) · [First-batch replay, exact match](../../../results/T15/hub-replay.json) · [Experiment index](../experiments.md).
