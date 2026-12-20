# T14 · AR · Standard · seed 29

Status **trained** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T14/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.93779 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35249 | 4240.725 | 0.0% | 0.01 |
| 820 | 2.76365 | 15.858 | 43.2% | 0.60 |
| 1639 | 2.12643 | 8.385 | 51.8% | 1.20 |
| 2458 | 1.93055 | 6.893 | 54.4% | 1.80 |
| 3277 | 1.83233 | 6.248 | 56.2% | 2.41 |
| 4096 | 1.75780 | 5.800 | 56.3% | 3.01 |
| 4916 | 1.71021 | 5.530 | 57.5% | 3.61 |
| 5735 | 1.68225 | 5.378 | 58.1% | 4.22 |
| 6554 | 1.63724 | 5.141 | 58.5% | 4.82 |
| 7373 | 1.60149 | 4.960 | 59.6% | 5.43 |
| 8192 | 1.57727 | 4.842 | 60.2% | 6.03 |
| 9012 | 1.54729 | 4.699 | 60.7% | 6.64 |
| 9831 | 1.52741 | 4.606 | 60.5% | 7.24 |
| 10650 | 1.50919 | 4.523 | 61.1% | 7.85 |
| 11469 | 1.48323 | 4.407 | 61.5% | 8.46 |
| 12288 | 1.47063 | 4.352 | 62.0% | 9.06 |
| 13108 | 1.45009 | 4.264 | 62.5% | 9.67 |
| 13927 | 1.44104 | 4.225 | 62.8% | 10.28 |
| 14746 | 1.42936 | 4.176 | 62.8% | 10.89 |
| 15565 | 1.42454 | 4.156 | 62.7% | 11.49 |
| 16384 | 1.41470 | 4.115 | 62.8% | 12.10 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had lots of fun. And they became best friends. And the moral

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T14) · [Recomputed validation and update counts](../../../results/T14/integrity.json) · [First-batch replay, exact match](../../../results/T14/hub-replay.json) · [Chat with T14](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T14) · [Experiment index](../experiments.md).
