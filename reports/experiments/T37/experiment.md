# T37 · Masked · MSAR · seed 17

Status **trained** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T37/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.33393 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +4.25873, copies +5.03127, average +3.73347.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.32655 | 4132.156 | 0.0% | 0.14 |
| 820 | 3.92910 | 50.861 | 28.0% | 2.13 |
| 1639 | 3.18943 | 24.275 | 34.8% | 4.16 |
| 2458 | 2.86058 | 17.472 | 39.8% | 6.12 |
| 3277 | 2.67189 | 14.467 | 41.9% | 8.09 |
| 4096 | 2.55304 | 12.846 | 43.9% | 10.05 |
| 4916 | 2.45957 | 11.700 | 44.0% | 12.01 |
| 5735 | 2.37553 | 10.757 | 46.1% | 13.97 |
| 6554 | 2.32517 | 10.228 | 46.7% | 16.00 |
| 7373 | 2.28434 | 9.819 | 47.3% | 18.04 |
| 8192 | 2.23124 | 9.311 | 48.5% | 20.08 |
| 9012 | 2.18996 | 8.935 | 48.7% | 22.07 |
| 9831 | 2.15515 | 8.629 | 49.5% | 24.04 |
| 10650 | 2.12402 | 8.365 | 50.1% | 26.02 |
| 11469 | 2.10255 | 8.187 | 50.6% | 28.05 |
| 12288 | 2.06910 | 7.918 | 51.4% | 30.08 |
| 13108 | 2.05072 | 7.773 | 51.5% | 32.08 |
| 13927 | 2.02855 | 7.603 | 52.1% | 34.07 |
| 14746 | 2.01168 | 7.476 | 52.1% | 36.07 |
| 15565 | 1.99912 | 7.383 | 52.8% | 38.13 |
| 16384 | 1.99263 | 7.335 | 52.9% | 40.16 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He saw a bird flying around and laughing. Tim liked the bird&#x27;s music and how the bird gave him a big hug.
From the bird

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T37) · [Recomputed validation and update counts](../../../results/T37/integrity.json) · [First-batch replay, exact match](../../../results/T37/hub-replay.json) · [Experiment index](../experiments.md).
