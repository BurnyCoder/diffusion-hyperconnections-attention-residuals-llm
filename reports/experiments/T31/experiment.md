# T31 · Masked · mHC · seed 43

Status **trained** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T31/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.36131 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +0.64550. Swapped minus matched role-gate loss was +1.64324 nats per masked token.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.36453 | 4292.084 | 0.0% | 0.07 |
| 820 | 3.83626 | 46.352 | 28.6% | 1.65 |
| 1639 | 3.18394 | 24.142 | 34.5% | 3.25 |
| 2458 | 2.87850 | 17.788 | 38.9% | 4.89 |
| 3277 | 2.68690 | 14.686 | 42.1% | 6.57 |
| 4096 | 2.55617 | 12.886 | 43.5% | 8.22 |
| 4916 | 2.45224 | 11.614 | 44.7% | 9.85 |
| 5735 | 2.40076 | 11.032 | 45.3% | 11.47 |
| 6554 | 2.37389 | 10.739 | 46.1% | 13.10 |
| 7373 | 2.29027 | 9.878 | 46.6% | 14.66 |
| 8192 | 2.25215 | 9.508 | 47.5% | 16.21 |
| 9012 | 2.20509 | 9.071 | 48.4% | 17.79 |
| 9831 | 2.15581 | 8.635 | 49.5% | 19.36 |
| 10650 | 2.13728 | 8.476 | 50.0% | 20.95 |
| 11469 | 2.11119 | 8.258 | 49.9% | 22.52 |
| 12288 | 2.08510 | 8.045 | 50.8% | 24.08 |
| 13108 | 2.05207 | 7.784 | 51.2% | 25.64 |
| 13927 | 2.02926 | 7.608 | 51.7% | 27.18 |
| 14746 | 2.02094 | 7.545 | 51.8% | 28.71 |
| 15565 | 2.00708 | 7.442 | 52.1% | 30.25 |
| 16384 | 2.00322 | 7.413 | 51.9% | 31.79 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He became a good language. The bird played together, and Tim learned that it is important to listen to your friends. And that is how

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T31) · [Recomputed validation and update counts](../../../results/T31/integrity.json) · [First-batch replay, exact match](../../../results/T31/hub-replay.json) · [Chat with T31](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T31) · [Experiment index](../experiments.md).
