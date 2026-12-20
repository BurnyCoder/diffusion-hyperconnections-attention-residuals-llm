# T06 · AR · mHC · seed 17

Status **trained** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T06/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.95098 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +0.26782.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34901 | 4225.988 | 0.0% | 0.02 |
| 820 | 2.72612 | 15.273 | 43.8% | 1.64 |
| 1639 | 2.07588 | 7.972 | 52.2% | 3.26 |
| 2458 | 1.88853 | 6.610 | 54.7% | 4.89 |
| 3277 | 1.79496 | 6.019 | 55.9% | 6.52 |
| 4096 | 1.72233 | 5.598 | 57.3% | 8.15 |
| 4916 | 1.67798 | 5.355 | 58.2% | 9.69 |
| 5735 | 1.64097 | 5.160 | 58.3% | 11.22 |
| 6554 | 1.60425 | 4.974 | 59.3% | 12.76 |
| 7373 | 1.58091 | 4.859 | 60.0% | 14.29 |
| 8192 | 1.55302 | 4.726 | 60.0% | 15.82 |
| 9012 | 1.52604 | 4.600 | 60.9% | 17.36 |
| 9831 | 1.50004 | 4.482 | 61.3% | 18.89 |
| 10650 | 1.48472 | 4.414 | 61.7% | 20.42 |
| 11469 | 1.46243 | 4.316 | 61.5% | 21.96 |
| 12288 | 1.43973 | 4.220 | 62.4% | 23.50 |
| 13108 | 1.42559 | 4.160 | 62.7% | 25.03 |
| 13927 | 1.41836 | 4.130 | 63.1% | 26.57 |
| 14746 | 1.40693 | 4.083 | 63.2% | 28.10 |
| 15565 | 1.39952 | 4.053 | 63.1% | 29.63 |
| 16384 | 1.39802 | 4.047 | 63.3% | 31.16 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. They became best friends, and they lived happily ever after

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T06) · [Recomputed validation and update counts](../../../results/T06/integrity.json) · [First-batch replay, exact match](../../../results/T06/hub-replay.json) · [Experiment index](../experiments.md).
