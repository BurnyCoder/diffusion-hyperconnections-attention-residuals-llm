# T21 · Block · Direct hybrid · seed 29

Status **trained** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T21/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.52336 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include no_stream +3.69222, no_depth +1.51487, uniform +2.63480, identity +0.05682.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34014 | 4188.661 | 0.0% | 0.04 |
| 820 | 3.51110 | 33.485 | 32.3% | 4.70 |
| 1639 | 2.84074 | 17.129 | 40.2% | 9.36 |
| 2458 | 2.56832 | 13.044 | 43.8% | 14.04 |
| 3277 | 2.38690 | 10.880 | 46.1% | 18.70 |
| 4096 | 2.26835 | 9.663 | 47.9% | 23.37 |
| 4916 | 2.22089 | 9.216 | 48.6% | 28.11 |
| 5735 | 2.15405 | 8.620 | 49.9% | 32.84 |
| 6554 | 2.11131 | 8.259 | 50.2% | 37.57 |
| 7373 | 2.06144 | 7.857 | 51.4% | 42.29 |
| 8192 | 2.02230 | 7.556 | 52.1% | 46.99 |
| 9012 | 1.99051 | 7.319 | 52.2% | 51.73 |
| 9831 | 1.95623 | 7.073 | 53.1% | 56.45 |
| 10650 | 1.93060 | 6.894 | 54.1% | 61.15 |
| 11469 | 1.90786 | 6.739 | 54.1% | 65.84 |
| 12288 | 1.88014 | 6.554 | 54.4% | 70.54 |
| 13108 | 1.85381 | 6.384 | 54.8% | 75.25 |
| 13927 | 1.84362 | 6.319 | 55.3% | 79.97 |
| 14746 | 1.83166 | 6.244 | 55.7% | 84.70 |
| 15565 | 1.81973 | 6.170 | 55.7% | 89.40 |
| 16384 | 1.81678 | 6.152 | 55.7% | 94.11 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum for a long time.
The next day, Tim played his drum and the bird ran back to. But when he woke up, the bear said,

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T21) · [Recomputed validation and update counts](../../../results/T21/integrity.json) · [First-batch replay, exact match](../../../results/T21/hub-replay.json) · [Experiment index](../experiments.md).
