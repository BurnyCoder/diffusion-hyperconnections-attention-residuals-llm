# T27 · Masked · Standard · seed 43

Status **trained** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T27/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.31765 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.36409 | 4290.191 | 0.0% | 0.03 |
| 820 | 3.83638 | 46.358 | 28.6% | 0.64 |
| 1639 | 3.23034 | 25.288 | 34.2% | 1.25 |
| 2458 | 2.94342 | 18.981 | 37.9% | 1.88 |
| 3277 | 2.75445 | 15.712 | 40.5% | 2.50 |
| 4096 | 2.62920 | 13.863 | 42.7% | 3.11 |
| 4916 | 2.52676 | 12.513 | 43.3% | 3.74 |
| 5735 | 2.46537 | 11.768 | 45.3% | 4.38 |
| 6554 | 2.40410 | 11.068 | 46.0% | 5.02 |
| 7373 | 2.35421 | 10.530 | 46.4% | 5.66 |
| 8192 | 2.28787 | 9.854 | 47.7% | 6.29 |
| 9012 | 2.26579 | 9.639 | 47.6% | 6.94 |
| 9831 | 2.21879 | 9.196 | 48.8% | 7.56 |
| 10650 | 2.19662 | 8.995 | 48.4% | 8.16 |
| 11469 | 2.16900 | 8.750 | 49.1% | 8.77 |
| 12288 | 2.13418 | 8.450 | 49.7% | 9.40 |
| 13108 | 2.09759 | 8.147 | 50.5% | 10.04 |
| 13927 | 2.07579 | 7.971 | 51.0% | 10.68 |
| 14746 | 2.06187 | 7.861 | 51.2% | 11.30 |
| 15565 | 2.05120 | 7.777 | 51.6% | 11.91 |
| 16384 | 2.04644 | 7.740 | 51.3% | 12.53 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He learned that the bird could help. The bird liked the way, and he could sing. Tim was not scared anymore. He did not listen

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T27) · [Recomputed validation and update counts](../../../results/T27/integrity.json) · [First-batch replay, exact match](../../../results/T27/hub-replay.json) · [Chat with T27](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T27) · [Experiment index](../experiments.md).
