# T32 · AR · Direct hybrid · seed 43

Status **trained** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T32/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.96720 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include no_stream +3.54912, no_depth +0.80674, uniform +1.50305, identity +0.04159.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35025 | 4231.256 | 0.0% | 0.02 |
| 820 | 2.72110 | 15.197 | 43.8% | 2.23 |
| 1639 | 2.08627 | 8.055 | 51.2% | 4.45 |
| 2458 | 1.89180 | 6.631 | 53.9% | 6.66 |
| 3277 | 1.79094 | 5.995 | 55.8% | 8.87 |
| 4096 | 1.71053 | 5.532 | 57.6% | 11.09 |
| 4916 | 1.67189 | 5.322 | 58.1% | 13.34 |
| 5735 | 1.64520 | 5.182 | 57.9% | 15.56 |
| 6554 | 1.60632 | 4.984 | 59.2% | 17.78 |
| 7373 | 1.57959 | 4.853 | 59.6% | 20.00 |
| 8192 | 1.53450 | 4.639 | 60.2% | 22.22 |
| 9012 | 1.51473 | 4.548 | 60.8% | 24.44 |
| 9831 | 1.49566 | 4.462 | 60.7% | 26.65 |
| 10650 | 1.47027 | 4.350 | 61.6% | 28.89 |
| 11469 | 1.45215 | 4.272 | 62.2% | 31.10 |
| 12288 | 1.43482 | 4.199 | 62.6% | 33.32 |
| 13108 | 1.41054 | 4.098 | 63.0% | 35.54 |
| 13927 | 1.40319 | 4.068 | 62.5% | 37.76 |
| 14746 | 1.39510 | 4.035 | 63.6% | 39.99 |
| 15565 | 1.38990 | 4.014 | 63.3% | 42.22 |
| 16384 | 1.38306 | 3.987 | 63.3% | 44.44 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He saw a girl named Sue playing with some toys too. Tim liked the drum and the bird. They became friends and relaxed together in the

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T32) · [Recomputed validation and update counts](../../../results/T32/integrity.json) · [First-batch replay, exact match](../../../results/T32/hub-replay.json) · [Chat with T32](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T32) · [Experiment index](../experiments.md).
