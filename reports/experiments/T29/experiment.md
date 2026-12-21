# T29 · Masked · AttnRes · seed 43

Status **trained** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T29/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.31843 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +3.69687.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35200 | 4238.666 | 0.0% | 0.05 |
| 820 | 3.89281 | 49.049 | 28.8% | 1.24 |
| 1639 | 3.21510 | 24.906 | 34.6% | 2.42 |
| 2458 | 2.89950 | 18.165 | 38.8% | 3.59 |
| 3277 | 2.71304 | 15.075 | 41.5% | 4.77 |
| 4096 | 2.60108 | 13.478 | 42.7% | 5.97 |
| 4916 | 2.47995 | 11.941 | 44.3% | 7.18 |
| 5735 | 2.42669 | 11.321 | 45.2% | 8.41 |
| 6554 | 2.40390 | 11.066 | 45.3% | 9.66 |
| 7373 | 2.32720 | 10.249 | 46.8% | 10.87 |
| 8192 | 2.27003 | 9.680 | 47.5% | 12.06 |
| 9012 | 2.24244 | 9.416 | 47.6% | 13.27 |
| 9831 | 2.21599 | 9.170 | 48.2% | 14.46 |
| 10650 | 2.17957 | 8.843 | 48.7% | 15.66 |
| 11469 | 2.15195 | 8.602 | 49.5% | 16.84 |
| 12288 | 2.11514 | 8.291 | 49.9% | 18.02 |
| 13108 | 2.08664 | 8.058 | 50.8% | 19.22 |
| 13927 | 2.07115 | 7.934 | 51.0% | 20.42 |
| 14746 | 2.05343 | 7.795 | 51.2% | 21.64 |
| 15565 | 2.03797 | 7.675 | 51.7% | 22.89 |
| 16384 | 2.03358 | 7.641 | 51.5% | 24.13 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He became friends and showed it all his friends. They all played together, and they had fun, not not to hurt his drum anymore. Tim

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T29) · [Recomputed validation and update counts](../../../results/T29/integrity.json) · [First-batch replay, exact match](../../../results/T29/hub-replay.json) · [Chat with T29](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T29) · [Experiment index](../experiments.md).
