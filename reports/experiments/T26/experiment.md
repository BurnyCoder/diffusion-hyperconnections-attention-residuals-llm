# T26 · AR · Standard · seed 43

Status **trained** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T26/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.92819 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35011 | 4230.625 | 0.0% | 0.01 |
| 820 | 2.76297 | 15.847 | 42.7% | 0.62 |
| 1639 | 2.14581 | 8.549 | 50.8% | 1.24 |
| 2458 | 1.94713 | 7.009 | 53.4% | 1.86 |
| 3277 | 1.84518 | 6.329 | 55.0% | 2.47 |
| 4096 | 1.76324 | 5.831 | 56.4% | 3.09 |
| 4916 | 1.73573 | 5.673 | 56.8% | 3.71 |
| 5735 | 1.68757 | 5.406 | 57.3% | 4.33 |
| 6554 | 1.65849 | 5.251 | 58.2% | 4.95 |
| 7373 | 1.61744 | 5.040 | 59.2% | 5.56 |
| 8192 | 1.57804 | 4.845 | 59.9% | 6.18 |
| 9012 | 1.55747 | 4.747 | 60.1% | 6.80 |
| 9831 | 1.53757 | 4.653 | 60.4% | 7.42 |
| 10650 | 1.51859 | 4.566 | 60.9% | 8.03 |
| 11469 | 1.49857 | 4.475 | 61.1% | 8.65 |
| 12288 | 1.46838 | 4.342 | 62.1% | 9.27 |
| 13108 | 1.44763 | 4.253 | 62.7% | 9.89 |
| 13927 | 1.43908 | 4.217 | 62.3% | 10.51 |
| 14746 | 1.43347 | 4.193 | 62.8% | 11.13 |
| 15565 | 1.42927 | 4.176 | 62.2% | 11.74 |
| 16384 | 1.42192 | 4.145 | 62.9% | 12.36 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum even louder. The bird and the drum became friends. They liked to play together, and they were always happy when they heard the music. And they lived

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T26) · [Recomputed validation and update counts](../../../results/T26/integrity.json) · [First-batch replay, exact match](../../../results/T26/hub-replay.json) · [Chat with T26](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T26) · [Experiment index](../experiments.md).
