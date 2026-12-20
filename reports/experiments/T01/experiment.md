# T01 · Masked · Direct hybrid · seed 17

Status **partial**. [Machine record](../../../results/T01/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -5.80474 nats per token from initialization to update 4,096. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33825 | 4180.763 | 0.0% | 0.11 |
| 820 | 3.77321 | 43.520 | 28.8% | 2.46 |
| 1639 | 3.15691 | 23.498 | 34.7% | 4.83 |
| 2458 | 2.84138 | 17.139 | 39.9% | 7.20 |
| 3277 | 2.68025 | 14.589 | 41.3% | 9.54 |
| 4096 | 2.53351 | 12.598 | 43.6% | 11.90 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  flag again. He saw a bird. He saw that he was different about and about the drum. The bird gave the music to his friend. Tim was very

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

Final weights pending · [Experiment index](../experiments.md).
