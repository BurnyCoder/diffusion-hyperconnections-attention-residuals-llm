# T07 · Masked · mHC · seed 17

Status **trained** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T07/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.33390 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +1.56468. Swapped minus matched role-gate loss was +1.50854 nats per masked token.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33828 | 4180.910 | 0.0% | 0.07 |
| 820 | 3.78496 | 44.034 | 28.9% | 1.64 |
| 1639 | 3.16496 | 23.688 | 35.0% | 3.28 |
| 2458 | 2.86360 | 17.525 | 39.1% | 4.90 |
| 3277 | 2.71193 | 15.058 | 41.1% | 6.49 |
| 4096 | 2.54705 | 12.769 | 43.6% | 8.14 |
| 4916 | 2.46209 | 11.729 | 44.3% | 9.82 |
| 5735 | 2.40135 | 11.038 | 45.4% | 11.41 |
| 6554 | 2.33614 | 10.341 | 47.1% | 13.02 |
| 7373 | 2.28304 | 9.806 | 47.6% | 14.62 |
| 8192 | 2.24801 | 9.469 | 47.7% | 16.23 |
| 9012 | 2.21384 | 9.151 | 48.2% | 17.88 |
| 9831 | 2.17119 | 8.769 | 49.3% | 19.49 |
| 10650 | 2.13443 | 8.452 | 49.9% | 21.08 |
| 11469 | 2.10738 | 8.227 | 50.3% | 22.70 |
| 12288 | 2.07835 | 7.991 | 50.7% | 24.30 |
| 13108 | 2.05697 | 7.822 | 51.5% | 25.91 |
| 13927 | 2.03857 | 7.680 | 51.7% | 27.52 |
| 14746 | 2.02849 | 7.603 | 51.9% | 29.14 |
| 15565 | 2.00866 | 7.453 | 52.2% | 30.76 |
| 16384 | 2.00439 | 7.422 | 52.5% | 32.36 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both laughed and had fun. And not that it was a big magic drum

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T07) · [Recomputed validation and update counts](../../../results/T07/integrity.json) · [First-batch replay, exact match](../../../results/T07/hub-replay.json) · [Experiment index](../experiments.md).
