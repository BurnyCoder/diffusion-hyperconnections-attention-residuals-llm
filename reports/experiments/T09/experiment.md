# T09 · Block · Direct hybrid · seed 17

Status **trained** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T09/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.57247 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include no_stream +3.43039, no_depth +1.13200, uniform +2.00241, identity +0.03364.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.36277 | 4284.562 | 0.0% | 0.05 |
| 820 | 3.48312 | 32.561 | 32.7% | 4.79 |
| 1639 | 2.85668 | 17.404 | 39.3% | 9.64 |
| 2458 | 2.55536 | 12.876 | 43.8% | 14.66 |
| 3277 | 2.40528 | 11.082 | 45.9% | 19.35 |
| 4096 | 2.27412 | 9.719 | 48.5% | 24.14 |
| 4916 | 2.19131 | 8.947 | 49.2% | 28.94 |
| 5735 | 2.15165 | 8.599 | 49.8% | 33.70 |
| 6554 | 2.09355 | 8.114 | 50.9% | 38.49 |
| 7373 | 2.04274 | 7.712 | 51.5% | 43.18 |
| 8192 | 2.01687 | 7.515 | 52.0% | 47.91 |
| 9012 | 1.96057 | 7.103 | 52.9% | 52.65 |
| 9831 | 1.93595 | 6.931 | 53.0% | 57.42 |
| 10650 | 1.91269 | 6.771 | 54.0% | 62.18 |
| 11469 | 1.88476 | 6.585 | 54.3% | 66.98 |
| 12288 | 1.84970 | 6.358 | 54.9% | 71.77 |
| 13108 | 1.82946 | 6.231 | 55.1% | 76.50 |
| 13927 | 1.82177 | 6.183 | 55.5% | 81.22 |
| 14746 | 1.80486 | 6.079 | 55.6% | 86.22 |
| 15565 | 1.79696 | 6.031 | 55.9% | 91.18 |
| 16384 | 1.79030 | 5.991 | 56.4% | 96.04 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both laughed and had fun. And Tim, his film was not fun anymore

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T09) · [Recomputed validation and update counts](../../../results/T09/integrity.json) · [First-batch replay, exact match](../../../results/T09/hub-replay.json) · [Experiment index](../experiments.md).
