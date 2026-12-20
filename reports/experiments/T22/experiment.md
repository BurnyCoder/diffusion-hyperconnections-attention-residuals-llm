# T22 · Block · Standard · seed 29

Status **trained** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T22/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.50691 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34006 | 4188.326 | 0.0% | 0.02 |
| 820 | 3.54517 | 34.646 | 31.9% | 1.08 |
| 1639 | 2.91350 | 18.421 | 39.2% | 2.15 |
| 2458 | 2.65359 | 14.205 | 42.2% | 3.23 |
| 3277 | 2.46253 | 11.734 | 45.4% | 4.30 |
| 4096 | 2.33286 | 10.307 | 46.9% | 5.38 |
| 4916 | 2.28703 | 9.846 | 48.4% | 6.45 |
| 5735 | 2.20130 | 9.037 | 49.5% | 7.53 |
| 6554 | 2.15991 | 8.670 | 49.9% | 8.61 |
| 7373 | 2.10390 | 8.198 | 51.2% | 9.69 |
| 8192 | 2.06007 | 7.847 | 51.2% | 10.76 |
| 9012 | 2.03280 | 7.635 | 51.6% | 11.84 |
| 9831 | 1.99296 | 7.337 | 52.7% | 12.92 |
| 10650 | 1.95570 | 7.069 | 54.1% | 14.00 |
| 11469 | 1.92937 | 6.885 | 53.7% | 15.07 |
| 12288 | 1.90492 | 6.719 | 54.0% | 16.15 |
| 13108 | 1.88002 | 6.554 | 54.7% | 17.23 |
| 13927 | 1.86103 | 6.430 | 55.0% | 18.31 |
| 14746 | 1.85161 | 6.370 | 55.2% | 19.39 |
| 15565 | 1.83999 | 6.296 | 55.5% | 20.47 |
| 16384 | 1.83315 | 6.254 | 55.4% | 21.54 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. They were not scared, and they lived happily ever after

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T22) · [Recomputed validation and update counts](../../../results/T22/integrity.json) · [First-batch replay, exact match](../../../results/T22/hub-replay.json) · [Experiment index](../experiments.md).
