# T33 · Block · Direct hybrid · seed 43

Status **trained** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T33/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.54628 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include no_stream +2.80284, no_depth +1.03923, uniform +1.90665, identity +0.06644.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35236 | 4240.158 | 0.0% | 0.04 |
| 820 | 3.52810 | 34.059 | 32.8% | 4.49 |
| 1639 | 2.85737 | 17.416 | 39.7% | 9.08 |
| 2458 | 2.57116 | 13.081 | 43.8% | 13.72 |
| 3277 | 2.39883 | 11.010 | 46.2% | 18.33 |
| 4096 | 2.29715 | 9.946 | 47.2% | 23.08 |
| 4916 | 2.22228 | 9.228 | 48.7% | 27.91 |
| 5735 | 2.17012 | 8.759 | 49.8% | 32.71 |
| 6554 | 2.10866 | 8.237 | 50.6% | 37.49 |
| 7373 | 2.07164 | 7.938 | 51.5% | 42.22 |
| 8192 | 2.02369 | 7.566 | 52.0% | 46.88 |
| 9012 | 1.98770 | 7.299 | 52.3% | 51.51 |
| 9831 | 1.95973 | 7.097 | 53.5% | 56.12 |
| 10650 | 1.92244 | 6.838 | 53.5% | 60.73 |
| 11469 | 1.90979 | 6.752 | 53.4% | 65.38 |
| 12288 | 1.88323 | 6.575 | 54.1% | 70.01 |
| 13108 | 1.85825 | 6.412 | 54.9% | 74.64 |
| 13927 | 1.83764 | 6.282 | 54.9% | 79.27 |
| 14746 | 1.82383 | 6.196 | 55.2% | 83.90 |
| 15565 | 1.80938 | 6.107 | 55.4% | 88.62 |
| 16384 | 1.80608 | 6.087 | 55.7% | 93.29 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they were both very happy. The moral of the story is that if you don

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T33) · [Recomputed validation and update counts](../../../results/T33/integrity.json) · [First-batch replay, exact match](../../../results/T33/hub-replay.json) · [Chat with T33](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T33) · [Experiment index](../experiments.md).
