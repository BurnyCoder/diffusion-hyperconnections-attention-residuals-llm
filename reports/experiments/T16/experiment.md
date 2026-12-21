# T16 · AR · AttnRes · seed 29

Status **trained** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T16/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.93541 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +3.88943.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34230 | 4197.714 | 0.0% | 0.01 |
| 820 | 2.75456 | 15.714 | 43.3% | 1.16 |
| 1639 | 2.06973 | 7.923 | 52.1% | 2.31 |
| 2458 | 1.89359 | 6.643 | 54.5% | 3.47 |
| 3277 | 1.79855 | 6.041 | 55.7% | 4.63 |
| 4096 | 1.73250 | 5.655 | 56.7% | 5.79 |
| 4916 | 1.68873 | 5.413 | 58.1% | 6.95 |
| 5735 | 1.64891 | 5.201 | 58.4% | 8.11 |
| 6554 | 1.61020 | 5.004 | 59.3% | 9.27 |
| 7373 | 1.58366 | 4.873 | 59.6% | 10.43 |
| 8192 | 1.56296 | 4.773 | 59.8% | 11.59 |
| 9012 | 1.53433 | 4.638 | 60.0% | 12.75 |
| 9831 | 1.51601 | 4.554 | 60.7% | 13.91 |
| 10650 | 1.50425 | 4.501 | 61.2% | 15.07 |
| 11469 | 1.47014 | 4.350 | 61.6% | 16.24 |
| 12288 | 1.46231 | 4.316 | 62.1% | 17.40 |
| 13108 | 1.44438 | 4.239 | 62.2% | 18.56 |
| 13927 | 1.44049 | 4.223 | 62.1% | 19.73 |
| 14746 | 1.42607 | 4.162 | 62.3% | 20.89 |
| 15565 | 1.41772 | 4.128 | 62.8% | 22.05 |
| 16384 | 1.40689 | 4.083 | 62.6% | 23.21 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. They became best friends, and Tim was not scared of

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T16) · [Recomputed validation and update counts](../../../results/T16/integrity.json) · [First-batch replay, exact match](../../../results/T16/hub-replay.json) · [Chat with T16](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T16) · [Experiment index](../experiments.md).
