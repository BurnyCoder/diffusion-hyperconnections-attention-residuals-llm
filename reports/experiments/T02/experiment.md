# T02 · AR · Standard · seed 17

Status **trained** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T02/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.93700 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34881 | 4225.145 | 0.0% | 0.01 |
| 820 | 2.74960 | 15.636 | 43.3% | 0.65 |
| 1639 | 2.11873 | 8.321 | 51.3% | 1.29 |
| 2458 | 1.92676 | 6.867 | 54.3% | 1.93 |
| 3277 | 1.82593 | 6.209 | 55.2% | 2.57 |
| 4096 | 1.76630 | 5.849 | 56.2% | 3.22 |
| 4916 | 1.71077 | 5.533 | 57.4% | 3.87 |
| 5735 | 1.67372 | 5.332 | 58.3% | 4.51 |
| 6554 | 1.62824 | 5.095 | 58.9% | 5.14 |
| 7373 | 1.60777 | 4.992 | 59.4% | 5.78 |
| 8192 | 1.57263 | 4.819 | 59.8% | 6.42 |
| 9012 | 1.54707 | 4.698 | 60.3% | 7.06 |
| 9831 | 1.51778 | 4.562 | 60.6% | 7.70 |
| 10650 | 1.49882 | 4.476 | 61.2% | 8.33 |
| 11469 | 1.47638 | 4.377 | 62.0% | 8.92 |
| 12288 | 1.45742 | 4.295 | 61.8% | 9.51 |
| 13108 | 1.44139 | 4.227 | 62.3% | 10.10 |
| 13927 | 1.42996 | 4.179 | 62.9% | 10.70 |
| 14746 | 1.42244 | 4.147 | 62.8% | 11.30 |
| 15565 | 1.41732 | 4.126 | 62.8% | 11.90 |
| 16384 | 1.41181 | 4.103 | 63.3% | 12.49 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they became best friends. They lived happily ever after, and Tim&#x27;s drum made

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T02) · [Recomputed validation and update counts](../../../results/T02/integrity.json) · [First-batch replay, exact match](../../../results/T02/hub-replay.json) · [Experiment index](../experiments.md).
