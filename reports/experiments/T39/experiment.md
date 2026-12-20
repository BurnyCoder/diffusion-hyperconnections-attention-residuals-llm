# T39 · Masked · MSAR · seed 29

Status **trained** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T39/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.27803 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +3.25065, copies +4.76682, average +3.68711.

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
| 6554 | 2.36717 | 10.667 | 45.7% | 15.74 |
| 7373 | 2.30237 | 9.998 | 46.7% | 17.70 |
| 8192 | 2.28598 | 9.835 | 47.4% | 19.66 |
| 9012 | 2.23483 | 9.345 | 48.2% | 21.62 |
| 9831 | 2.19822 | 9.009 | 48.6% | 23.58 |
| 10650 | 2.17417 | 8.795 | 49.2% | 25.54 |
| 11469 | 2.13347 | 8.444 | 50.0% | 27.50 |
| 12288 | 2.12463 | 8.370 | 50.0% | 29.46 |
| 13108 | 2.09593 | 8.133 | 50.7% | 31.43 |
| 13927 | 2.06768 | 7.906 | 50.7% | 33.38 |
| 14746 | 2.05936 | 7.841 | 51.5% | 35.34 |
| 15565 | 2.04621 | 7.739 | 51.3% | 37.30 |
| 16384 | 2.04016 | 7.692 | 51.4% | 39.26 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. They lived happily ever after. The bird and the bird

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T39) · [Recomputed validation and update counts](../../../results/T39/integrity.json) · [First-batch replay, exact match](../../../results/T39/hub-replay.json) · [Experiment index](../experiments.md).
