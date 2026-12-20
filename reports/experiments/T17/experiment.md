# T17 · Masked · AttnRes · seed 29

Status **trained** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T17/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.30610 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +4.50211.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.32822 | 4139.039 | 0.0% | 0.06 |
| 820 | 3.83612 | 46.345 | 28.9% | 1.26 |
| 1639 | 3.21819 | 24.983 | 34.8% | 2.46 |
| 2458 | 2.90632 | 18.289 | 38.3% | 3.67 |
| 3277 | 2.71495 | 15.104 | 41.5% | 4.88 |
| 4096 | 2.60314 | 13.506 | 42.7% | 6.09 |
| 4916 | 2.50235 | 12.211 | 43.6% | 7.31 |
| 5735 | 2.45294 | 11.622 | 44.9% | 8.51 |
| 6554 | 2.36551 | 10.649 | 46.5% | 9.73 |
| 7373 | 2.32024 | 10.178 | 46.7% | 10.94 |
| 8192 | 2.29414 | 9.916 | 47.5% | 12.16 |
| 9012 | 2.23704 | 9.366 | 48.8% | 13.37 |
| 9831 | 2.19010 | 8.936 | 49.4% | 14.58 |
| 10650 | 2.15411 | 8.620 | 50.4% | 15.79 |
| 11469 | 2.12776 | 8.396 | 50.7% | 17.00 |
| 12288 | 2.10669 | 8.221 | 51.1% | 18.21 |
| 13108 | 2.07461 | 7.961 | 51.2% | 19.43 |
| 13927 | 2.05442 | 7.802 | 51.8% | 20.64 |
| 14746 | 2.04287 | 7.713 | 52.0% | 21.86 |
| 15565 | 2.02753 | 7.595 | 52.5% | 23.07 |
| 16384 | 2.02212 | 7.554 | 52.4% | 24.28 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they had lots of fun. Tim was not scared of his drum anymore, but

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T17) · [Recomputed validation and update counts](../../../results/T17/integrity.json) · [First-batch replay, exact match](../../../results/T17/hub-replay.json) · [Experiment index](../experiments.md).
