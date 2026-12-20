# T01 · Masked · Direct hybrid · seed 17

Status **trained** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T01/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.33526 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include no_stream +5.15401, no_depth +1.32947, uniform +2.42611, identity +0.06306. Swapped minus matched role-gate loss was +0.17629 nats per masked token.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33825 | 4180.763 | 0.0% | 0.11 |
| 820 | 3.77321 | 43.520 | 28.8% | 2.46 |
| 1639 | 3.15691 | 23.498 | 34.7% | 4.83 |
| 2458 | 2.84138 | 17.139 | 39.9% | 7.20 |
| 3277 | 2.68025 | 14.589 | 41.3% | 9.54 |
| 4096 | 2.53351 | 12.598 | 43.6% | 11.90 |
| 4916 | 2.45539 | 11.651 | 44.7% | 14.23 |
| 5735 | 2.40237 | 11.049 | 45.3% | 16.56 |
| 6554 | 2.33710 | 10.351 | 47.3% | 18.91 |
| 7373 | 2.29515 | 9.926 | 47.5% | 21.26 |
| 8192 | 2.24482 | 9.439 | 48.2% | 23.59 |
| 9012 | 2.20761 | 9.094 | 48.7% | 25.91 |
| 9831 | 2.17385 | 8.792 | 49.3% | 28.24 |
| 10650 | 2.13867 | 8.488 | 50.1% | 30.56 |
| 11469 | 2.11688 | 8.305 | 50.5% | 32.84 |
| 12288 | 2.07543 | 7.968 | 51.3% | 35.12 |
| 13108 | 2.06202 | 7.862 | 52.0% | 37.41 |
| 13927 | 2.04324 | 7.716 | 52.0% | 40.10 |
| 14746 | 2.02958 | 7.611 | 52.0% | 42.83 |
| 15565 | 2.00810 | 7.449 | 52.5% | 45.32 |
| 16384 | 2.00299 | 7.411 | 52.5% | 47.77 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both laughed and had fun. And from that day on, Tim and the

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T01) · [Recomputed validation and update counts](../../../results/T01/integrity.json) · [First-batch replay, exact match](../../../results/T01/hub-replay.json) · [Experiment index](../experiments.md).
