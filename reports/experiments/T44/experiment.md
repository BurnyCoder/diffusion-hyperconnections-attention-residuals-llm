# T44 · Block · MSAR · seed 29

Status **trained** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T44/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.49881 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +3.71830, copies +4.63250, average +3.95139.

The microbatch contains 8 windows, accumulated 8 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.31494 | 4084.445 | 0.1% | 0.04 |
| 820 | 3.61529 | 37.162 | 30.9% | 3.81 |
| 1639 | 2.86232 | 17.502 | 39.7% | 7.59 |
| 2458 | 2.60446 | 13.524 | 43.8% | 11.38 |
| 3277 | 2.40018 | 11.025 | 46.1% | 15.17 |
| 4096 | 2.28508 | 9.826 | 47.9% | 18.96 |
| 4916 | 2.21289 | 9.142 | 49.1% | 22.75 |
| 5735 | 2.16591 | 8.723 | 50.5% | 26.54 |
| 6554 | 2.11741 | 8.310 | 50.5% | 30.32 |
| 7373 | 2.06762 | 7.906 | 51.4% | 34.11 |
| 8192 | 2.01730 | 7.518 | 52.4% | 37.89 |
| 9012 | 1.99293 | 7.337 | 53.0% | 41.68 |
| 9831 | 1.95817 | 7.086 | 52.9% | 45.47 |
| 10650 | 1.93519 | 6.925 | 54.0% | 49.27 |
| 11469 | 1.90695 | 6.732 | 54.1% | 53.05 |
| 12288 | 1.88421 | 6.581 | 54.5% | 56.83 |
| 13108 | 1.85631 | 6.400 | 55.0% | 60.66 |
| 13927 | 1.84540 | 6.331 | 55.2% | 64.47 |
| 14746 | 1.83071 | 6.238 | 55.4% | 68.30 |
| 15565 | 1.82439 | 6.199 | 55.5% | 72.12 |
| 16384 | 1.81613 | 6.148 | 55.8% | 75.94 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum every day. He forgot the song and made it even more fun. The bird was happy that the drum gave Tim a friend to relax. They became good

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T44) · [Recomputed validation and update counts](../../../results/T44/integrity.json) · [First-batch replay, exact match](../../../results/T44/hub-replay.json) · [Experiment index](../experiments.md).
