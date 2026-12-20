# T03 · Masked · Standard · seed 17

Status **trained** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T03/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.29911 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33798 | 4179.657 | 0.0% | 0.03 |
| 820 | 3.80562 | 44.953 | 28.7% | 0.69 |
| 1639 | 3.23908 | 25.510 | 33.8% | 1.36 |
| 2458 | 2.93850 | 18.888 | 38.0% | 2.04 |
| 3277 | 2.77605 | 16.056 | 39.9% | 2.71 |
| 4096 | 2.63539 | 13.949 | 42.5% | 3.39 |
| 4916 | 2.52932 | 12.545 | 44.1% | 4.06 |
| 5735 | 2.46634 | 11.779 | 44.6% | 4.72 |
| 6554 | 2.41098 | 11.145 | 45.7% | 5.37 |
| 7373 | 2.36225 | 10.615 | 46.0% | 6.02 |
| 8192 | 2.30589 | 10.033 | 47.7% | 6.67 |
| 9012 | 2.25920 | 9.575 | 48.0% | 7.34 |
| 9831 | 2.21843 | 9.193 | 48.8% | 8.00 |
| 10650 | 2.18582 | 8.898 | 49.3% | 8.66 |
| 11469 | 2.16803 | 8.741 | 49.5% | 9.33 |
| 12288 | 2.12668 | 8.387 | 50.5% | 9.98 |
| 13108 | 2.10273 | 8.189 | 51.3% | 10.66 |
| 13927 | 2.08362 | 8.034 | 50.9% | 11.32 |
| 14746 | 2.07124 | 7.935 | 51.4% | 11.98 |
| 15565 | 2.04935 | 7.763 | 52.0% | 12.64 |
| 16384 | 2.03888 | 7.682 | 52.3% | 13.30 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim could listen to the bird, and he couldn&#x27;t listen to his friends. The bird learned that even if the same

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T03) · [Recomputed validation and update counts](../../../results/T03/integrity.json) · [First-batch replay, exact match](../../../results/T03/hub-replay.json) · [Experiment index](../experiments.md).
