# T11 · Block · AttnRes · seed 17

Status **partial**. [Machine record](../../../results/T11/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.17454 nats per token from initialization to update 5,735. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34746 | 4219.439 | 0.0% | 0.03 |
| 820 | 3.51863 | 33.738 | 32.7% | 2.34 |
| 1639 | 2.84532 | 17.207 | 39.5% | 4.69 |
| 2458 | 2.56776 | 13.037 | 44.0% | 7.08 |
| 3277 | 2.41138 | 11.149 | 45.4% | 9.53 |
| 4096 | 2.29122 | 9.887 | 48.0% | 11.98 |
| 4916 | 2.21736 | 9.183 | 49.2% | 14.39 |
| 5735 | 2.17291 | 8.784 | 49.1% | 16.81 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum every day. He forgot the language and went outside to take the way to the bird&#x27;s drum. The bird flew, it landed on his skin and

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

Final weights pending · [Experiment index](../experiments.md).
