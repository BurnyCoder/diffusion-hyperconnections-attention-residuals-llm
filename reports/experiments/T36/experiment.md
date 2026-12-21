# T36 · Block · mHC · seed 43

Status **trained** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T36/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.55104 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +1.16277.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35228 | 4239.826 | 0.0% | 0.03 |
| 820 | 3.53912 | 34.437 | 32.0% | 3.36 |
| 1639 | 2.88309 | 17.869 | 39.6% | 6.72 |
| 2458 | 2.58477 | 13.260 | 43.2% | 10.09 |
| 3277 | 2.40332 | 11.060 | 46.3% | 13.44 |
| 4096 | 2.29205 | 9.895 | 47.6% | 16.76 |
| 4916 | 2.22478 | 9.251 | 48.3% | 20.09 |
| 5735 | 2.16278 | 8.695 | 49.7% | 23.41 |
| 6554 | 2.10131 | 8.177 | 50.6% | 26.73 |
| 7373 | 2.06815 | 7.910 | 51.3% | 30.04 |
| 8192 | 2.01614 | 7.509 | 52.1% | 33.39 |
| 9012 | 1.98567 | 7.284 | 52.5% | 36.71 |
| 9831 | 1.95691 | 7.077 | 53.3% | 40.06 |
| 10650 | 1.90845 | 6.743 | 53.9% | 43.42 |
| 11469 | 1.89290 | 6.639 | 54.0% | 46.78 |
| 12288 | 1.86605 | 6.463 | 54.4% | 50.12 |
| 13108 | 1.84407 | 6.322 | 55.4% | 53.47 |
| 13927 | 1.83383 | 6.258 | 55.5% | 56.83 |
| 14746 | 1.81663 | 6.151 | 55.8% | 60.15 |
| 15565 | 1.80620 | 6.087 | 56.1% | 63.49 |
| 16384 | 1.80123 | 6.057 | 56.2% | 66.81 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they always played together. They were not scared anymore, and they were the best

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T36) · [Recomputed validation and update counts](../../../results/T36/integrity.json) · [First-batch replay, exact match](../../../results/T36/hub-replay.json) · [Chat with T36](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T36) · [Experiment index](../experiments.md).
