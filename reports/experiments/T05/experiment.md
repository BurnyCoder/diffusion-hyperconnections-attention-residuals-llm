# T05 · Masked · AttnRes · seed 17

Status **partial**. [Machine record](../../../results/T05/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -5.62280 nats per token from initialization to update 3,277. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.32913 | 4142.817 | 0.0% | 0.06 |
| 820 | 3.85548 | 47.251 | 28.3% | 1.29 |
| 1639 | 3.17796 | 23.998 | 35.2% | 2.54 |
| 2458 | 2.86326 | 17.519 | 39.5% | 3.79 |
| 3277 | 2.70633 | 14.974 | 40.8% | 5.02 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  T bike too. He forgot the language all day long, and the bird liked to watch how the bird lived in a tree. The bird called the bird

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

Final weights pending · [Experiment index](../experiments.md).
