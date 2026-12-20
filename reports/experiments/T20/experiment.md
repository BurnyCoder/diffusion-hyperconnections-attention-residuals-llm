# T20 · AR · Direct hybrid · seed 29

Status **trained** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T20/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.95833 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include no_stream +3.19845, no_depth +0.58226, uniform +1.36122, identity +0.05831.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35251 | 4240.803 | 0.0% | 0.02 |
| 820 | 2.72994 | 15.332 | 43.7% | 2.18 |
| 1639 | 2.07463 | 7.962 | 52.0% | 4.34 |
| 2458 | 1.87547 | 6.524 | 55.2% | 6.52 |
| 3277 | 1.77736 | 5.914 | 56.5% | 8.69 |
| 4096 | 1.71946 | 5.581 | 56.9% | 10.86 |
| 4916 | 1.65903 | 5.254 | 58.0% | 13.05 |
| 5735 | 1.63579 | 5.134 | 58.5% | 15.23 |
| 6554 | 1.59547 | 4.931 | 58.9% | 17.41 |
| 7373 | 1.56653 | 4.790 | 59.8% | 19.60 |
| 8192 | 1.55798 | 4.749 | 59.7% | 21.78 |
| 9012 | 1.52295 | 4.586 | 60.4% | 23.97 |
| 9831 | 1.50091 | 4.486 | 60.9% | 26.16 |
| 10650 | 1.48751 | 4.426 | 61.4% | 28.34 |
| 11469 | 1.46193 | 4.314 | 61.4% | 30.52 |
| 12288 | 1.45042 | 4.265 | 61.9% | 32.70 |
| 13108 | 1.42814 | 4.171 | 62.3% | 34.89 |
| 13927 | 1.42292 | 4.149 | 62.7% | 37.07 |
| 14746 | 1.41553 | 4.119 | 63.1% | 39.25 |
| 15565 | 1.40564 | 4.078 | 62.7% | 41.43 |
| 16384 | 1.39418 | 4.032 | 63.0% | 43.62 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. They became best friends, and they lived happily ever after

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T20) · [Recomputed validation and update counts](../../../results/T20/integrity.json) · [First-batch replay, exact match](../../../results/T20/hub-replay.json) · [Chat with T20](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T20) · [Experiment index](../experiments.md).
