# T39 · Masked · MSAR · seed 29

Status **partial** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T39/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -5.88837 nats per token from initialization to update 5,735. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.31818 | 4097.713 | 0.1% | 0.09 |
| 820 | 3.92888 | 50.850 | 27.3% | 2.03 |
| 1639 | 3.20195 | 24.580 | 35.0% | 3.99 |
| 2458 | 2.89571 | 18.096 | 38.9% | 5.94 |
| 3277 | 2.70249 | 14.917 | 41.3% | 7.90 |
| 4096 | 2.57296 | 13.105 | 43.0% | 9.85 |
| 4916 | 2.48653 | 12.019 | 43.9% | 11.81 |
| 5735 | 2.42981 | 11.357 | 45.2% | 13.77 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He said goodbye and went back inside. The squirrel was happy and surprised. He said the bird to not not to tell his friends. He learned

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

Final weights pending · [Experiment index](../experiments.md).
