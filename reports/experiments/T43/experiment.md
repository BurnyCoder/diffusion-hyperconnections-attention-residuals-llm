# T43 · Block · MSAR · seed 17

Status **partial**. [Machine record](../../../results/T43/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.13217 nats per token from initialization to update 4,916. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 8 windows, accumulated 8 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33790 | 4179.305 | 0.0% | 0.16 |
| 820 | 3.61018 | 36.973 | 31.6% | 3.96 |
| 1639 | 2.87957 | 17.807 | 39.5% | 7.76 |
| 2458 | 2.56703 | 13.027 | 44.1% | 11.56 |
| 3277 | 2.39551 | 10.974 | 46.6% | 15.43 |
| 4096 | 2.26999 | 9.679 | 48.4% | 19.70 |
| 4916 | 2.20573 | 9.077 | 49.6% | 26.04 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum every day. He forgot the bird and ran back down, still about and about the bird&#x27;s magic. From that day on, Tim was not scared of

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

Final weights pending · [Experiment index](../experiments.md).
