# T13 · Masked · Direct hybrid · seed 29

Status **trained** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T13/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.33566 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include no_stream +6.38156, no_depth +1.66133, uniform +2.25254, identity +0.05266. Swapped minus matched role-gate loss was +0.13044 nats per masked token.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34180 | 4195.626 | 0.0% | 0.10 |
| 820 | 3.82502 | 45.834 | 28.6% | 2.36 |
| 1639 | 3.16545 | 23.699 | 35.3% | 4.63 |
| 2458 | 2.86493 | 17.548 | 39.0% | 6.89 |
| 3277 | 2.68633 | 14.678 | 41.1% | 9.17 |
| 4096 | 2.57457 | 13.126 | 43.0% | 11.44 |
| 4916 | 2.47927 | 11.933 | 44.0% | 13.72 |
| 5735 | 2.41514 | 11.191 | 45.3% | 16.00 |
| 6554 | 2.34797 | 10.464 | 46.9% | 18.27 |
| 7373 | 2.28709 | 9.846 | 47.5% | 20.55 |
| 8192 | 2.27001 | 9.679 | 47.9% | 22.83 |
| 9012 | 2.22244 | 9.230 | 48.5% | 25.11 |
| 9831 | 2.17470 | 8.800 | 49.3% | 27.38 |
| 10650 | 2.14462 | 8.539 | 49.7% | 29.66 |
| 11469 | 2.10513 | 8.208 | 50.3% | 31.93 |
| 12288 | 2.09334 | 8.112 | 51.0% | 34.21 |
| 13108 | 2.06260 | 7.866 | 51.4% | 36.50 |
| 13927 | 2.03962 | 7.688 | 51.8% | 38.77 |
| 14746 | 2.02712 | 7.592 | 52.2% | 41.05 |
| 15565 | 2.01234 | 7.481 | 52.5% | 43.32 |
| 16384 | 2.00614 | 7.435 | 52.6% | 45.60 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum every day. He forgot the language and went outside to play, and he told him that the drum was not not to tell something. Tim wished he

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T13) · [Recomputed validation and update counts](../../../results/T13/integrity.json) · [First-batch replay, exact match](../../../results/T13/hub-replay.json) · [Experiment index](../experiments.md).
