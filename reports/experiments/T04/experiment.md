# T04 · AR · AttnRes · seed 17

Status **trained** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T04/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.92511 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +4.40523.

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33873 | 4182.782 | 0.0% | 0.01 |
| 820 | 2.73629 | 15.430 | 43.0% | 1.20 |
| 1639 | 2.07055 | 7.929 | 52.0% | 2.40 |
| 2458 | 1.87987 | 6.553 | 54.5% | 3.60 |
| 3277 | 1.79669 | 6.030 | 55.6% | 4.82 |
| 4096 | 1.73024 | 5.642 | 56.9% | 6.02 |
| 4916 | 1.68748 | 5.406 | 57.5% | 7.22 |
| 5735 | 1.64338 | 5.173 | 58.7% | 8.44 |
| 6554 | 1.61060 | 5.006 | 59.0% | 9.64 |
| 7373 | 1.59596 | 4.933 | 59.4% | 10.84 |
| 8192 | 1.56611 | 4.788 | 60.0% | 12.05 |
| 9012 | 1.54222 | 4.675 | 60.7% | 13.26 |
| 9831 | 1.51294 | 4.540 | 60.9% | 14.47 |
| 10650 | 1.49437 | 4.457 | 61.6% | 15.68 |
| 11469 | 1.47447 | 4.369 | 61.6% | 16.89 |
| 12288 | 1.45186 | 4.271 | 62.1% | 18.10 |
| 13108 | 1.44363 | 4.236 | 62.2% | 19.32 |
| 13927 | 1.43098 | 4.183 | 62.6% | 20.53 |
| 14746 | 1.42203 | 4.146 | 62.6% | 21.73 |
| 15565 | 1.41429 | 4.114 | 62.7% | 22.93 |
| 16384 | 1.41362 | 4.111 | 62.6% | 24.13 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had lots of fun. And they were always honest friends, knowing they

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T04) · [Recomputed validation and update counts](../../../results/T04/integrity.json) · [First-batch replay, exact match](../../../results/T04/hub-replay.json) · [Experiment index](../experiments.md).
