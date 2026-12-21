# T25 · Masked · Direct hybrid · seed 43

Status **trained** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T25/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.34305 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include no_stream +3.75318, no_depth +1.46790, uniform +2.22690, identity +0.12156. Swapped minus matched role-gate loss was +0.29773 nats per masked token.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.36466 | 4292.645 | 0.0% | 0.10 |
| 820 | 3.82777 | 45.960 | 28.5% | 2.25 |
| 1639 | 3.15304 | 23.407 | 34.9% | 4.41 |
| 2458 | 2.84591 | 17.217 | 39.6% | 6.58 |
| 3277 | 2.67243 | 14.475 | 41.7% | 8.82 |
| 4096 | 2.54772 | 12.778 | 43.8% | 11.10 |
| 4916 | 2.45237 | 11.616 | 44.7% | 13.38 |
| 5735 | 2.40835 | 11.116 | 45.5% | 15.66 |
| 6554 | 2.37246 | 10.724 | 45.8% | 17.88 |
| 7373 | 2.29579 | 9.932 | 46.9% | 20.04 |
| 8192 | 2.25502 | 9.535 | 47.7% | 22.24 |
| 9012 | 2.22172 | 9.223 | 47.9% | 24.45 |
| 9831 | 2.17727 | 8.822 | 49.2% | 26.76 |
| 10650 | 2.16092 | 8.679 | 49.0% | 29.00 |
| 11469 | 2.13545 | 8.461 | 49.5% | 31.36 |
| 12288 | 2.10052 | 8.170 | 49.9% | 33.75 |
| 13108 | 2.06762 | 7.906 | 51.2% | 36.02 |
| 13927 | 2.04696 | 7.744 | 51.2% | 38.26 |
| 14746 | 2.03703 | 7.668 | 51.5% | 40.53 |
| 15565 | 2.02161 | 7.550 | 52.0% | 42.80 |
| 16384 | 2.02161 | 7.550 | 51.7% | 45.10 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He became the best of friends. And from that day, Tim was always playing with the drum, not not to hurt his friends. And they

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T25) · [Recomputed validation and update counts](../../../results/T25/integrity.json) · [First-batch replay, exact match](../../../results/T25/hub-replay.json) · [Chat with T25](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T25) · [Experiment index](../experiments.md).
