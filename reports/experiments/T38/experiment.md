# T38 · AR · MSAR · seed 17

Status **partial** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T38/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.45395 nats per token from initialization to update 2,458. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.32863 | 4140.735 | 0.0% | 0.06 |
| 820 | 2.72445 | 15.248 | 44.1% | 1.89 |
| 1639 | 2.06945 | 7.920 | 52.2% | 3.74 |
| 2458 | 1.87468 | 6.519 | 55.0% | 5.59 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample** le knowing even more. The bird could not listen and sometimes talk, and Tim knew he could join. From that day, Tim and the bird became best

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

Final weights pending · [Experiment index](../experiments.md).
