# T13 · Masked · Direct hybrid · seed 29

Status **partial** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T13/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -5.92666 nats per token from initialization to update 5,735. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34180 | 4195.626 | 0.0% | 0.10 |
| 820 | 3.82502 | 45.834 | 28.6% | 2.36 |
| 1639 | 3.16545 | 23.699 | 35.3% | 4.63 |
| 2458 | 2.86493 | 17.548 | 39.0% | 6.89 |
| 3277 | 2.68633 | 14.678 | 41.1% | 9.17 |
| 4096 | 2.57457 | 13.126 | 43.0% | 11.44 |
| 4916 | 2.47927 | 11.933 | 44.0% | 13.72 |
| 5735 | 2.41514 | 11.191 | 45.3% | 16.00 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He became friends and played together all day long.
Tim and the bird played together and became friends. They were happy for helping his name and

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

Final weights pending · [Experiment index](../experiments.md).
