# T11 · Block · AttnRes · seed 17

Status **trained** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T11/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.54229 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +4.76424.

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
| 6554 | 2.11480 | 8.288 | 50.3% | 19.14 |
| 7373 | 2.05010 | 7.769 | 51.3% | 21.49 |
| 8192 | 2.02840 | 7.602 | 52.2% | 23.88 |
| 9012 | 1.98237 | 7.260 | 52.6% | 26.25 |
| 9831 | 1.95305 | 7.050 | 52.9% | 28.63 |
| 10650 | 1.92346 | 6.845 | 53.6% | 31.05 |
| 11469 | 1.89408 | 6.646 | 54.4% | 33.48 |
| 12288 | 1.86239 | 6.439 | 54.5% | 35.90 |
| 13108 | 1.85151 | 6.369 | 54.8% | 38.37 |
| 13927 | 1.83282 | 6.252 | 55.2% | 40.78 |
| 14746 | 1.81483 | 6.140 | 55.6% | 43.21 |
| 15565 | 1.80669 | 6.090 | 55.9% | 45.62 |
| 16384 | 1.80517 | 6.081 | 55.5% | 48.17 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He became good at shouting and listening to everyone about their deaf game. And the bird lived happily ever, and Tim was not scared of

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T11) · [Recomputed validation and update counts](../../../results/T11/integrity.json) · [First-batch replay, exact match](../../../results/T11/hub-replay.json) · [Experiment index](../experiments.md).
