# T19 · Masked · mHC · seed 29

Status **trained** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T19/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.33378 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +1.06456. Swapped minus matched role-gate loss was +1.59278 nats per masked token.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34178 | 4195.556 | 0.0% | 0.07 |
| 820 | 3.83041 | 46.081 | 28.7% | 1.65 |
| 1639 | 3.17210 | 23.858 | 35.4% | 3.24 |
| 2458 | 2.89112 | 18.013 | 38.6% | 4.85 |
| 3277 | 2.69373 | 14.787 | 41.0% | 6.45 |
| 4096 | 2.57468 | 13.127 | 42.5% | 8.05 |
| 4916 | 2.48155 | 11.960 | 44.6% | 9.65 |
| 5735 | 2.44731 | 11.557 | 44.8% | 11.25 |
| 6554 | 2.35457 | 10.534 | 46.4% | 12.85 |
| 7373 | 2.29140 | 9.889 | 47.7% | 14.45 |
| 8192 | 2.26786 | 9.659 | 47.9% | 16.05 |
| 9012 | 2.20387 | 9.060 | 48.6% | 17.65 |
| 9831 | 2.17049 | 8.763 | 49.4% | 19.26 |
| 10650 | 2.13850 | 8.487 | 49.9% | 20.86 |
| 11469 | 2.11208 | 8.265 | 50.3% | 22.46 |
| 12288 | 2.09676 | 8.140 | 50.6% | 24.06 |
| 13108 | 2.06014 | 7.847 | 51.6% | 25.66 |
| 13927 | 2.03940 | 7.686 | 52.2% | 27.27 |
| 14746 | 2.02697 | 7.591 | 52.5% | 28.87 |
| 15565 | 2.01784 | 7.522 | 52.3% | 30.47 |
| 16384 | 2.00800 | 7.448 | 52.3% | 32.07 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He became good at language all day. And everyone in the park learned that it is important to listen to your friends and say hello to everyone

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T19) · [Recomputed validation and update counts](../../../results/T19/integrity.json) · [First-batch replay, exact match](../../../results/T19/hub-replay.json) · [Experiment index](../experiments.md).
