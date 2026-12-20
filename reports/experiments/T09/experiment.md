# T09 · Block · Direct hybrid · seed 17

Status **partial**. [Machine record](../../../results/T09/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -5.80741 nats per token from initialization to update 2,458. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.36277 | 4284.562 | 0.0% | 0.05 |
| 820 | 3.48312 | 32.561 | 32.7% | 4.79 |
| 1639 | 2.85668 | 17.404 | 39.3% | 9.64 |
| 2458 | 2.55536 | 12.876 | 43.8% | 14.66 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim saw that even sometimes, need and deaf, he could sleep. But when he woke up, the blouse became very

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

Final weights pending · [Experiment index](../experiments.md).
