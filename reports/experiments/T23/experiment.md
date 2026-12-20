# T23 · Block · AttnRes · seed 29

Status **trained** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T23/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.50216 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +5.48097.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.32637 | 4131.393 | 0.0% | 0.03 |
| 820 | 3.58330 | 35.992 | 31.2% | 2.42 |
| 1639 | 2.85735 | 17.415 | 39.8% | 4.81 |
| 2458 | 2.56751 | 13.033 | 43.6% | 7.20 |
| 3277 | 2.40931 | 11.126 | 45.8% | 9.60 |
| 4096 | 2.29659 | 9.940 | 47.2% | 12.00 |
| 4916 | 2.24322 | 9.424 | 48.1% | 14.40 |
| 5735 | 2.17648 | 8.815 | 49.4% | 16.80 |
| 6554 | 2.11516 | 8.291 | 50.2% | 19.20 |
| 7373 | 2.08010 | 8.005 | 51.0% | 21.60 |
| 8192 | 2.04039 | 7.694 | 51.8% | 23.99 |
| 9012 | 2.01363 | 7.490 | 52.0% | 26.40 |
| 9831 | 1.97067 | 7.176 | 53.3% | 28.80 |
| 10650 | 1.94453 | 6.990 | 53.7% | 31.20 |
| 11469 | 1.91428 | 6.782 | 53.8% | 33.59 |
| 12288 | 1.89974 | 6.684 | 54.2% | 35.99 |
| 13108 | 1.86897 | 6.482 | 54.6% | 38.39 |
| 13927 | 1.85558 | 6.395 | 54.7% | 40.79 |
| 14746 | 1.84207 | 6.310 | 54.9% | 43.19 |
| 15565 | 1.83467 | 6.263 | 55.2% | 45.60 |
| 16384 | 1.82421 | 6.198 | 55.3% | 48.00 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum every day. They were the best of friends. And every day, Tim was always playing with the drum when he went to his music. And the moral

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T23) · [Recomputed validation and update counts](../../../results/T23/integrity.json) · [First-batch replay, exact match](../../../results/T23/hub-replay.json) · [Experiment index](../experiments.md).
