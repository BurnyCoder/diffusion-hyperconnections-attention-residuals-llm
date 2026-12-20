# T21 · Block · Direct hybrid · seed 29

Status **partial** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T21/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -4.82904 nats per token from initialization to update 820. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34014 | 4188.661 | 0.0% | 0.04 |
| 820 | 3.51110 | 33.485 | 32.3% | 4.70 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  touched the frogs. He forgot the big hole all day long, and need and help. He said the bird to not not fly too. He bearSam moved

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

Final weights pending · [Experiment index](../experiments.md).
