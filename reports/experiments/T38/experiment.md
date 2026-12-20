# T38 · AR · MSAR · seed 17

Status **trained** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T38/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.94033 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +3.37635, copies +4.48544, average +1.78138.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.32863 | 4140.735 | 0.0% | 0.06 |
| 820 | 2.72445 | 15.248 | 44.1% | 1.89 |
| 1639 | 2.06945 | 7.920 | 52.2% | 3.74 |
| 2458 | 1.87468 | 6.519 | 55.0% | 5.59 |
| 3277 | 1.77302 | 5.889 | 56.4% | 7.44 |
| 4096 | 1.69756 | 5.461 | 57.6% | 9.30 |
| 4916 | 1.66299 | 5.275 | 58.5% | 11.16 |
| 5735 | 1.62296 | 5.068 | 59.5% | 13.02 |
| 6554 | 1.58044 | 4.857 | 59.8% | 14.88 |
| 7373 | 1.55748 | 4.747 | 60.3% | 16.74 |
| 8192 | 1.53372 | 4.635 | 60.5% | 18.63 |
| 9012 | 1.50905 | 4.522 | 61.2% | 20.52 |
| 9831 | 1.49122 | 4.443 | 61.3% | 22.42 |
| 10650 | 1.46387 | 4.323 | 62.5% | 24.30 |
| 11469 | 1.45130 | 4.269 | 62.1% | 26.19 |
| 12288 | 1.43204 | 4.187 | 62.6% | 28.07 |
| 13108 | 1.41813 | 4.129 | 63.0% | 29.96 |
| 13927 | 1.40773 | 4.087 | 63.4% | 31.86 |
| 14746 | 1.39555 | 4.037 | 63.8% | 33.75 |
| 15565 | 1.39308 | 4.027 | 63.6% | 35.64 |
| 16384 | 1.38830 | 4.008 | 63.6% | 37.52 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. They were not scared, they were happy and the &quot;

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T38) · [Recomputed validation and update counts](../../../results/T38/integrity.json) · [First-batch replay, exact match](../../../results/T38/hub-replay.json) · [Experiment index](../experiments.md).
