# T30 · AR · mHC · seed 43

Status **trained** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T30/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.95611 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +0.25735.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35007 | 4230.468 | 0.0% | 0.01 |
| 820 | 2.74058 | 15.496 | 43.3% | 1.56 |
| 1639 | 2.11231 | 8.267 | 51.1% | 3.12 |
| 2458 | 1.91964 | 6.818 | 53.4% | 4.68 |
| 3277 | 1.80882 | 6.103 | 55.3% | 6.24 |
| 4096 | 1.72803 | 5.630 | 57.4% | 7.81 |
| 4916 | 1.68896 | 5.414 | 57.2% | 9.38 |
| 5735 | 1.65704 | 5.244 | 58.1% | 10.96 |
| 6554 | 1.62304 | 5.068 | 58.9% | 12.53 |
| 7373 | 1.59038 | 4.906 | 58.9% | 14.09 |
| 8192 | 1.54883 | 4.706 | 60.2% | 15.68 |
| 9012 | 1.52492 | 4.595 | 60.7% | 17.27 |
| 9831 | 1.50791 | 4.517 | 60.3% | 18.87 |
| 10650 | 1.49210 | 4.446 | 61.0% | 20.44 |
| 11469 | 1.46953 | 4.347 | 61.7% | 22.02 |
| 12288 | 1.44369 | 4.236 | 62.4% | 23.60 |
| 13108 | 1.42381 | 4.153 | 62.6% | 25.19 |
| 13927 | 1.41524 | 4.117 | 62.6% | 26.78 |
| 14746 | 1.40466 | 4.074 | 63.1% | 28.39 |
| 15565 | 1.40149 | 4.061 | 62.8% | 29.98 |
| 16384 | 1.39396 | 4.031 | 62.9% | 31.58 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they became best friends. They lived happily ever after, relaxing in the park

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T30) · [Recomputed validation and update counts](../../../results/T30/integrity.json) · [First-batch replay, exact match](../../../results/T30/hub-replay.json) · [Chat with T30](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T30) · [Experiment index](../experiments.md).
