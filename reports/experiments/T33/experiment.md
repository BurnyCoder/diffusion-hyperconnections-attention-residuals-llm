# T33 · Block · Direct hybrid · seed 43

Status **partial** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T33/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.24369 nats per token from initialization to update 6,554. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35236 | 4240.158 | 0.0% | 0.04 |
| 820 | 3.52810 | 34.059 | 32.8% | 4.49 |
| 1639 | 2.85737 | 17.416 | 39.7% | 9.08 |
| 2458 | 2.57116 | 13.081 | 43.8% | 13.72 |
| 3277 | 2.39883 | 11.010 | 46.2% | 18.33 |
| 4096 | 2.29715 | 9.946 | 47.2% | 23.08 |
| 4916 | 2.22228 | 9.228 | 48.7% | 27.91 |
| 5735 | 2.17012 | 8.759 | 49.8% | 32.71 |
| 6554 | 2.10866 | 8.237 | 50.6% | 37.49 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He saw a bird flying around him. The bird flew high and flew down.
Tim took the drum out to his music. He forgot about

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

Final weights pending · [Experiment index](../experiments.md).
