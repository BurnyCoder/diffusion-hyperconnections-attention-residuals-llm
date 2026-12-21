# T28 · AR · AttnRes · seed 43

Status **trained** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T28/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.92492 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +4.46412.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34158 | 4194.711 | 0.0% | 0.01 |
| 820 | 2.76452 | 15.871 | 43.1% | 1.17 |
| 1639 | 2.09602 | 8.134 | 50.8% | 2.32 |
| 2458 | 1.90598 | 6.726 | 54.3% | 3.49 |
| 3277 | 1.80625 | 6.088 | 55.8% | 4.66 |
| 4096 | 1.72888 | 5.634 | 57.7% | 5.83 |
| 4916 | 1.69713 | 5.458 | 58.0% | 7.00 |
| 5735 | 1.65694 | 5.243 | 58.5% | 8.17 |
| 6554 | 1.63136 | 5.111 | 58.9% | 9.34 |
| 7373 | 1.59737 | 4.940 | 59.8% | 10.51 |
| 8192 | 1.56257 | 4.771 | 60.4% | 11.68 |
| 9012 | 1.54195 | 4.674 | 59.8% | 12.85 |
| 9831 | 1.52912 | 4.614 | 60.4% | 14.03 |
| 10650 | 1.50427 | 4.501 | 61.2% | 15.20 |
| 11469 | 1.48618 | 4.420 | 61.5% | 16.37 |
| 12288 | 1.46585 | 4.331 | 61.7% | 17.53 |
| 13108 | 1.44343 | 4.235 | 62.2% | 18.70 |
| 13927 | 1.43358 | 4.194 | 62.6% | 19.87 |
| 14746 | 1.42787 | 4.170 | 62.5% | 21.04 |
| 15565 | 1.42156 | 4.144 | 62.7% | 22.21 |
| 16384 | 1.41666 | 4.123 | 62.8% | 23.38 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. They were not scared, and they lived happily ever after

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T28) · [Recomputed validation and update counts](../../../results/T28/integrity.json) · [First-batch replay, exact match](../../../results/T28/hub-replay.json) · [Chat with T28](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T28) · [Experiment index](../experiments.md).
