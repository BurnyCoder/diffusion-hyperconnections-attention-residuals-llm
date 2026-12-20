# T43 · Block · MSAR · seed 17

Status **partial**. [Machine record](../../../results/T43/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -4.72772 nats per token from initialization to update 820. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 8 windows, accumulated 8 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33790 | 4179.305 | 0.0% | 0.16 |
| 820 | 3.61018 | 36.973 | 31.6% | 3.96 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  touched the room. He were very happy. From that day on, need and help, he will take your friends. You, it was happy and the bird

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

Final weights pending · [Experiment index](../experiments.md).
