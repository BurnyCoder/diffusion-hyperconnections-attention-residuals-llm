# T45 · Block · MSAR · seed 43

Status **trained** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T45/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.49748 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +4.01103, copies +4.79226, average +3.60300.

The microbatch contains 8 windows, accumulated 8 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33078 | 4149.650 | 0.0% | 0.06 |
| 820 | 3.61980 | 37.330 | 31.3% | 3.75 |
| 1639 | 2.91245 | 18.402 | 39.2% | 7.51 |
| 2458 | 2.61448 | 13.660 | 42.9% | 11.25 |
| 3277 | 2.41894 | 11.234 | 46.1% | 15.04 |
| 4096 | 2.30381 | 10.012 | 47.2% | 18.92 |
| 4916 | 2.23426 | 9.340 | 48.9% | 22.86 |
| 5735 | 2.17707 | 8.820 | 49.9% | 26.69 |
| 6554 | 2.13081 | 8.422 | 50.7% | 30.51 |
| 7373 | 2.09987 | 8.165 | 51.0% | 34.33 |
| 8192 | 2.03926 | 7.685 | 52.3% | 38.21 |
| 9012 | 2.00957 | 7.460 | 52.2% | 42.10 |
| 9831 | 1.98935 | 7.311 | 52.5% | 45.99 |
| 10650 | 1.94903 | 7.022 | 53.0% | 49.86 |
| 11469 | 1.92585 | 6.861 | 53.7% | 53.73 |
| 12288 | 1.90031 | 6.688 | 53.7% | 57.61 |
| 13108 | 1.88063 | 6.558 | 54.7% | 61.48 |
| 13927 | 1.85985 | 6.423 | 54.8% | 65.37 |
| 14746 | 1.84580 | 6.333 | 54.9% | 69.35 |
| 15565 | 1.83456 | 6.262 | 55.0% | 73.22 |
| 16384 | 1.83330 | 6.255 | 55.3% | 76.89 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum every day. The bird and Tim became good friends. And they lived happily ever after. And the unexpected day was not to be relaxed, the bird

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T45) · [Recomputed validation and update counts](../../../results/T45/integrity.json) · [First-batch replay, exact match](../../../results/T45/hub-replay.json) · [Chat with T45](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T45) · [Experiment index](../experiments.md).
