# T10 · Block · Standard · seed 17

Status **trained** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T10/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.52783 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.36231 | 4282.561 | 0.0% | 0.02 |
| 820 | 3.50871 | 33.405 | 32.7% | 1.08 |
| 1639 | 2.93048 | 18.737 | 38.0% | 2.15 |
| 2458 | 2.63189 | 13.900 | 43.0% | 3.24 |
| 3277 | 2.46773 | 11.796 | 45.0% | 4.34 |
| 4096 | 2.34779 | 10.462 | 47.2% | 5.44 |
| 4916 | 2.25462 | 9.532 | 48.6% | 6.53 |
| 5735 | 2.20553 | 9.075 | 48.8% | 7.64 |
| 6554 | 2.15684 | 8.644 | 49.8% | 8.76 |
| 7373 | 2.10518 | 8.209 | 50.7% | 9.91 |
| 8192 | 2.07626 | 7.975 | 51.4% | 11.11 |
| 9012 | 2.02655 | 7.588 | 52.2% | 12.32 |
| 9831 | 1.99379 | 7.343 | 52.6% | 13.43 |
| 10650 | 1.96378 | 7.126 | 53.6% | 14.60 |
| 11469 | 1.93683 | 6.937 | 53.7% | 15.70 |
| 12288 | 1.90461 | 6.717 | 54.3% | 16.77 |
| 13108 | 1.88543 | 6.589 | 54.3% | 17.86 |
| 13927 | 1.86841 | 6.478 | 54.8% | 18.94 |
| 14746 | 1.84986 | 6.359 | 55.0% | 20.01 |
| 15565 | 1.83379 | 6.258 | 55.4% | 21.06 |
| 16384 | 1.83447 | 6.262 | 55.4% | 22.10 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum every day. He forgot the language and the bird played hisoys about the drum. Tim took the drum and played it for a while, but

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T10) · [Recomputed validation and update counts](../../../results/T10/integrity.json) · [First-batch replay, exact match](../../../results/T10/hub-replay.json) · [Experiment index](../experiments.md).
