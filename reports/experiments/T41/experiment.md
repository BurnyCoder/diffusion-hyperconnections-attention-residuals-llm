# T41 · Masked · MSAR · seed 43

Status **trained** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T41/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.32333 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +4.22853, copies +4.65813, average +3.34855.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33779 | 4178.841 | 0.0% | 0.07 |
| 820 | 3.94749 | 51.805 | 27.1% | 2.02 |
| 1639 | 3.22890 | 25.252 | 34.4% | 3.92 |
| 2458 | 2.90582 | 18.280 | 38.6% | 5.79 |
| 3277 | 2.69527 | 14.810 | 41.6% | 7.72 |
| 4096 | 2.54864 | 12.790 | 43.2% | 9.69 |
| 4916 | 2.44994 | 11.588 | 44.4% | 11.59 |
| 5735 | 2.40585 | 11.088 | 45.4% | 13.51 |
| 6554 | 2.36715 | 10.667 | 46.1% | 15.47 |
| 7373 | 2.30454 | 10.020 | 46.9% | 17.34 |
| 8192 | 2.25463 | 9.532 | 47.3% | 19.23 |
| 9012 | 2.22462 | 9.250 | 48.2% | 21.10 |
| 9831 | 2.17132 | 8.770 | 49.4% | 22.97 |
| 10650 | 2.14246 | 8.520 | 50.0% | 24.89 |
| 11469 | 2.13281 | 8.439 | 49.7% | 26.78 |
| 12288 | 2.09050 | 8.089 | 50.7% | 28.65 |
| 13108 | 2.06760 | 7.906 | 51.2% | 30.63 |
| 13927 | 2.04750 | 7.749 | 51.5% | 32.56 |
| 14746 | 2.03456 | 7.649 | 51.8% | 34.49 |
| 15565 | 2.02051 | 7.542 | 52.1% | 36.43 |
| 16384 | 2.01446 | 7.497 | 51.8% | 38.39 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He saw a bird flying around him. The bird liked the way out of the tree.
Tim was not scared of the bird, but he

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T41) · [Recomputed validation and update counts](../../../results/T41/integrity.json) · [First-batch replay, exact match](../../../results/T41/hub-replay.json) · [Chat with T41](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T41) · [Experiment index](../experiments.md).
