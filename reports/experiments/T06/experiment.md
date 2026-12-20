# T06 · AR · mHC · seed 17

Status **partial** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T06/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.74476 nats per token from initialization to update 6,554. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34901 | 4225.988 | 0.0% | 0.02 |
| 820 | 2.72612 | 15.273 | 43.8% | 1.64 |
| 1639 | 2.07588 | 7.972 | 52.2% | 3.26 |
| 2458 | 1.88853 | 6.610 | 54.7% | 4.89 |
| 3277 | 1.79496 | 6.019 | 55.9% | 6.52 |
| 4096 | 1.72233 | 5.598 | 57.3% | 8.15 |
| 4916 | 1.67798 | 5.355 | 58.2% | 9.69 |
| 5735 | 1.64097 | 5.160 | 58.3% | 11.22 |
| 6554 | 1.60425 | 4.974 | 59.3% | 12.76 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He built a new song for the bird. They both had fun together, and they became the best of friends. And from that day on,

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

Final weights pending · [Experiment index](../experiments.md).
