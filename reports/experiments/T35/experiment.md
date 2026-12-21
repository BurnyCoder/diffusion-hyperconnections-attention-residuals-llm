# T35 · Block · AttnRes · seed 43

Status **trained** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T35/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.52612 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +5.38543.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34048 | 4190.086 | 0.0% | 0.02 |
| 820 | 3.53262 | 34.214 | 32.3% | 2.42 |
| 1639 | 2.87528 | 17.730 | 39.3% | 4.84 |
| 2458 | 2.57560 | 13.139 | 43.7% | 7.26 |
| 3277 | 2.40747 | 11.106 | 46.0% | 9.68 |
| 4096 | 2.30040 | 9.978 | 46.8% | 12.11 |
| 4916 | 2.23491 | 9.346 | 48.0% | 14.54 |
| 5735 | 2.17078 | 8.765 | 49.5% | 16.97 |
| 6554 | 2.12373 | 8.362 | 50.0% | 19.40 |
| 7373 | 2.07649 | 7.976 | 51.2% | 21.82 |
| 8192 | 2.02988 | 7.613 | 51.1% | 24.26 |
| 9012 | 2.01345 | 7.489 | 51.8% | 26.68 |
| 9831 | 1.98090 | 7.249 | 52.5% | 29.12 |
| 10650 | 1.94231 | 6.975 | 53.0% | 31.58 |
| 11469 | 1.91404 | 6.780 | 53.1% | 34.07 |
| 12288 | 1.89000 | 6.619 | 53.8% | 36.54 |
| 13108 | 1.86678 | 6.467 | 54.7% | 39.00 |
| 13927 | 1.84897 | 6.353 | 54.9% | 41.47 |
| 14746 | 1.82966 | 6.232 | 55.6% | 43.90 |
| 15565 | 1.81732 | 6.155 | 55.4% | 46.32 |
| 16384 | 1.81435 | 6.137 | 55.5% | 48.75 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He became good at shouting and laughing at the big, friendly bird. And they both became friends, and they played happily ever after. And

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T35) · [Recomputed validation and update counts](../../../results/T35/integrity.json) · [First-batch replay, exact match](../../../results/T35/hub-replay.json) · [Chat with T35](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T35) · [Experiment index](../experiments.md).
