# T18 · AR · mHC · seed 29

Status **trained** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T18/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.96572 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +0.29360.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35251 | 4240.798 | 0.0% | 0.01 |
| 820 | 2.74053 | 15.495 | 43.5% | 1.53 |
| 1639 | 2.09780 | 8.148 | 51.6% | 3.06 |
| 2458 | 1.89333 | 6.641 | 54.6% | 4.59 |
| 3277 | 1.78525 | 5.961 | 56.3% | 6.12 |
| 4096 | 1.72796 | 5.629 | 56.9% | 7.65 |
| 4916 | 1.68468 | 5.391 | 58.3% | 9.19 |
| 5735 | 1.64388 | 5.175 | 58.6% | 10.72 |
| 6554 | 1.60118 | 4.959 | 59.2% | 12.26 |
| 7373 | 1.56165 | 4.767 | 59.7% | 13.79 |
| 8192 | 1.54613 | 4.693 | 60.8% | 15.33 |
| 9012 | 1.51531 | 4.551 | 60.4% | 16.88 |
| 9831 | 1.50044 | 4.484 | 61.0% | 18.42 |
| 10650 | 1.47734 | 4.381 | 62.0% | 19.96 |
| 11469 | 1.45758 | 4.296 | 61.8% | 21.49 |
| 12288 | 1.44444 | 4.239 | 61.8% | 23.04 |
| 13108 | 1.42111 | 4.142 | 62.3% | 24.58 |
| 13927 | 1.41144 | 4.102 | 62.7% | 26.14 |
| 14746 | 1.40483 | 4.075 | 62.9% | 27.72 |
| 15565 | 1.39562 | 4.037 | 62.9% | 29.30 |
| 16384 | 1.38678 | 4.002 | 63.2% | 30.85 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. They became best friends, and they lived happily ever after

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T18) · [Recomputed validation and update counts](../../../results/T18/integrity.json) · [First-batch replay, exact match](../../../results/T18/hub-replay.json) · [Chat with T18](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T18) · [Experiment index](../experiments.md).
