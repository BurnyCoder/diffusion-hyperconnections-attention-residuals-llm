# T37 · Masked · MSAR · seed 17

Status **partial**. [Machine record](../../../results/T37/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -5.77351 nats per token from initialization to update 4,096. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.32655 | 4132.156 | 0.0% | 0.14 |
| 820 | 3.92910 | 50.861 | 28.0% | 2.13 |
| 1639 | 3.18943 | 24.275 | 34.8% | 4.16 |
| 2458 | 2.86058 | 17.472 | 39.8% | 6.12 |
| 3277 | 2.67189 | 14.467 | 41.9% | 8.09 |
| 4096 | 2.55304 | 12.846 | 43.9% | 10.05 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He saw a bird with a triangle. The bird liked the trick about the funny sound. But the big toy, it was a big bird!

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

Final weights pending · [Experiment index](../experiments.md).
