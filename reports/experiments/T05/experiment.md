# T05 · Masked · AttnRes · seed 17

Status **trained** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T05/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.31119 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +4.10314.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.32913 | 4142.817 | 0.0% | 0.06 |
| 820 | 3.85548 | 47.251 | 28.3% | 1.29 |
| 1639 | 3.17796 | 23.998 | 35.2% | 2.54 |
| 2458 | 2.86326 | 17.519 | 39.5% | 3.79 |
| 3277 | 2.70633 | 14.974 | 40.8% | 5.02 |
| 4096 | 2.57243 | 13.098 | 43.1% | 6.26 |
| 4916 | 2.47357 | 11.865 | 44.6% | 7.51 |
| 5735 | 2.41085 | 11.143 | 45.5% | 8.77 |
| 6554 | 2.35210 | 10.508 | 46.8% | 10.02 |
| 7373 | 2.30959 | 10.070 | 47.2% | 11.27 |
| 8192 | 2.27182 | 9.697 | 48.2% | 12.52 |
| 9012 | 2.22331 | 9.238 | 48.6% | 13.78 |
| 9831 | 2.19435 | 8.974 | 48.9% | 15.03 |
| 10650 | 2.15730 | 8.648 | 49.7% | 16.27 |
| 11469 | 2.13561 | 8.462 | 50.1% | 17.51 |
| 12288 | 2.09468 | 8.123 | 51.3% | 18.75 |
| 13108 | 2.07588 | 7.972 | 51.5% | 19.99 |
| 13927 | 2.05246 | 7.787 | 51.3% | 21.22 |
| 14746 | 2.04415 | 7.723 | 51.3% | 22.46 |
| 15565 | 2.02307 | 7.562 | 51.8% | 23.71 |
| 16384 | 2.01795 | 7.523 | 52.0% | 24.95 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He saw a bird singing and Sue clapped his hands. But then, something unexpected happened. The bird flew out, it landed on Tim&#x27;s back

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T05) · [Recomputed validation and update counts](../../../results/T05/integrity.json) · [First-batch replay, exact match](../../../results/T05/hub-replay.json) · [Experiment index](../experiments.md).
