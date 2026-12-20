# T12 · Block · mHC · seed 17

Status **partial**. [Machine record](../../../results/T12/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.39305 nats per token from initialization to update 9,012. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.36275 | 4284.474 | 0.0% | 0.04 |
| 820 | 3.49147 | 32.834 | 33.0% | 3.19 |
| 1639 | 2.86611 | 17.568 | 39.2% | 6.32 |
| 2458 | 2.56311 | 12.976 | 43.3% | 9.45 |
| 3277 | 2.39149 | 10.930 | 46.1% | 12.61 |
| 4096 | 2.26886 | 9.668 | 48.1% | 15.83 |
| 4916 | 2.17744 | 8.824 | 49.9% | 19.13 |
| 5735 | 2.14689 | 8.558 | 50.3% | 22.49 |
| 6554 | 2.08920 | 8.078 | 51.1% | 25.88 |
| 7373 | 2.04970 | 7.766 | 51.9% | 29.25 |
| 8192 | 2.01085 | 7.470 | 52.3% | 32.61 |
| 9012 | 1.96970 | 7.169 | 52.9% | 35.93 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum every day. The bird and Tim became good friends. They played together and had lots of fun.
After a while, it was time for the bird

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

Final weights pending · [Experiment index](../experiments.md).
