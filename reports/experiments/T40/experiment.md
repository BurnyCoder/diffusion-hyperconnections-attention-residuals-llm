# T40 · AR · MSAR · seed 29

Status **trained** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T40/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.93076 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +3.62987, copies +4.59699, average +2.02604.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.32564 | 4128.383 | 0.0% | 0.04 |
| 820 | 2.72820 | 15.305 | 44.0% | 1.92 |
| 1639 | 2.07397 | 7.956 | 52.3% | 3.80 |
| 2458 | 1.87134 | 6.497 | 55.4% | 5.69 |
| 3277 | 1.77833 | 5.920 | 57.1% | 7.58 |
| 4096 | 1.70844 | 5.520 | 57.5% | 9.48 |
| 4916 | 1.66639 | 5.293 | 58.3% | 11.38 |
| 5735 | 1.63256 | 5.117 | 59.1% | 13.27 |
| 6554 | 1.58960 | 4.902 | 59.1% | 15.17 |
| 7373 | 1.56585 | 4.787 | 59.9% | 17.07 |
| 8192 | 1.54863 | 4.705 | 60.3% | 18.96 |
| 9012 | 1.51748 | 4.561 | 60.9% | 20.86 |
| 9831 | 1.49170 | 4.445 | 61.2% | 22.76 |
| 10650 | 1.48128 | 4.399 | 61.9% | 24.66 |
| 11469 | 1.45603 | 4.289 | 62.1% | 26.56 |
| 12288 | 1.44443 | 4.239 | 62.7% | 28.46 |
| 13108 | 1.42168 | 4.144 | 62.8% | 30.36 |
| 13927 | 1.41731 | 4.126 | 62.8% | 32.26 |
| 14746 | 1.40998 | 4.096 | 63.2% | 34.16 |
| 15565 | 1.39832 | 4.048 | 63.5% | 36.06 |
| 16384 | 1.39488 | 4.035 | 63.2% | 37.96 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had lots of fun. And the bird learned that even if it was

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T40) · [Recomputed validation and update counts](../../../results/T40/integrity.json) · [First-batch replay, exact match](../../../results/T40/hub-replay.json) · [Chat with T40](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T40) · [Experiment index](../experiments.md).
