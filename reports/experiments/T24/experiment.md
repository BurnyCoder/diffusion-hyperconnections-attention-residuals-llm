# T24 · Block · mHC · seed 29

Status **trained** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T24/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.53998 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +0.89881.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34012 | 4188.588 | 0.0% | 0.03 |
| 820 | 3.53739 | 34.377 | 32.1% | 3.25 |
| 1639 | 2.86858 | 17.612 | 39.9% | 6.49 |
| 2458 | 2.58089 | 13.209 | 43.7% | 9.73 |
| 3277 | 2.40146 | 11.039 | 45.8% | 12.97 |
| 4096 | 2.26313 | 9.613 | 48.0% | 16.21 |
| 4916 | 2.20451 | 9.066 | 49.3% | 19.45 |
| 5735 | 2.14968 | 8.582 | 50.0% | 22.73 |
| 6554 | 2.10296 | 8.190 | 50.7% | 25.99 |
| 7373 | 2.04369 | 7.719 | 51.7% | 29.27 |
| 8192 | 2.00088 | 7.396 | 52.8% | 32.55 |
| 9012 | 1.98135 | 7.253 | 53.1% | 35.84 |
| 9831 | 1.94886 | 7.021 | 53.6% | 39.12 |
| 10650 | 1.91919 | 6.815 | 54.6% | 42.47 |
| 11469 | 1.89092 | 6.625 | 54.5% | 45.83 |
| 12288 | 1.86980 | 6.487 | 54.6% | 49.20 |
| 13108 | 1.84305 | 6.316 | 55.7% | 52.55 |
| 13927 | 1.83201 | 6.246 | 55.2% | 55.87 |
| 14746 | 1.82262 | 6.188 | 55.6% | 59.16 |
| 15565 | 1.80967 | 6.108 | 56.0% | 62.43 |
| 16384 | 1.80014 | 6.050 | 55.9% | 65.70 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. They were not not to tell each other&#x27;s name,

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T24) · [Recomputed validation and update counts](../../../results/T24/integrity.json) · [First-batch replay, exact match](../../../results/T24/hub-replay.json) · [Experiment index](../experiments.md).
