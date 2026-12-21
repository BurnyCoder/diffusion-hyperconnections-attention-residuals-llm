# T42 · AR · MSAR · seed 43

Status **trained** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T42/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.93305 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +3.87983, copies +4.73856, average +2.09836.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33002 | 4146.498 | 0.0% | 0.02 |
| 820 | 2.73101 | 15.348 | 44.0% | 1.90 |
| 1639 | 2.08149 | 8.016 | 51.7% | 3.79 |
| 2458 | 1.88566 | 6.591 | 55.3% | 5.68 |
| 3277 | 1.77462 | 5.898 | 57.0% | 7.57 |
| 4096 | 1.70922 | 5.525 | 58.7% | 9.47 |
| 4916 | 1.67391 | 5.333 | 57.8% | 11.37 |
| 5735 | 1.64192 | 5.165 | 59.1% | 13.27 |
| 6554 | 1.60304 | 4.968 | 59.2% | 15.17 |
| 7373 | 1.57296 | 4.821 | 60.3% | 17.07 |
| 8192 | 1.53585 | 4.645 | 61.3% | 18.96 |
| 9012 | 1.52094 | 4.577 | 61.0% | 20.87 |
| 9831 | 1.50316 | 4.496 | 61.7% | 22.77 |
| 10650 | 1.47963 | 4.391 | 62.0% | 24.69 |
| 11469 | 1.46428 | 4.324 | 62.5% | 26.60 |
| 12288 | 1.44257 | 4.232 | 62.6% | 28.50 |
| 13108 | 1.42271 | 4.148 | 62.8% | 30.41 |
| 13927 | 1.41405 | 4.113 | 63.2% | 32.31 |
| 14746 | 1.40477 | 4.075 | 63.8% | 34.22 |
| 15565 | 1.40272 | 4.066 | 63.4% | 36.13 |
| 16384 | 1.39697 | 4.043 | 63.7% | 38.03 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He said &quot;hello&quot; to the bird, and the bird liked his drum too. They became friends and played together every day, making everyone

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T42) · [Recomputed validation and update counts](../../../results/T42/integrity.json) · [First-batch replay, exact match](../../../results/T42/hub-replay.json) · [Chat with T42](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T42) · [Experiment index](../experiments.md).
