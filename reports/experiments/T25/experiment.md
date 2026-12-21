# T25 · Masked · Direct hybrid · seed 43

Status **evaluated** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T25/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.34305 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include no_stream +3.75318, no_depth +1.46790, uniform +2.22690, identity +0.12156. Swapped minus matched role-gate loss was +0.29773 nats per masked token.

Held-out evaluation took 2.9 min. TinyStories loss was 2.05217 and FineWeb-Edu loss was 6.32453 nats per token. Both answers were correct for 79.7% of recall pairs and 43.8% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.36466 | 4292.645 | 0.0% | 0.10 |
| 820 | 3.82777 | 45.960 | 28.5% | 2.25 |
| 1639 | 3.15304 | 23.407 | 34.9% | 4.41 |
| 2458 | 2.84591 | 17.217 | 39.6% | 6.58 |
| 3277 | 2.67243 | 14.475 | 41.7% | 8.82 |
| 4096 | 2.54772 | 12.778 | 43.8% | 11.10 |
| 4916 | 2.45237 | 11.616 | 44.7% | 13.38 |
| 5735 | 2.40835 | 11.116 | 45.5% | 15.66 |
| 6554 | 2.37246 | 10.724 | 45.8% | 17.88 |
| 7373 | 2.29579 | 9.932 | 46.9% | 20.04 |
| 8192 | 2.25502 | 9.535 | 47.7% | 22.24 |
| 9012 | 2.22172 | 9.223 | 47.9% | 24.45 |
| 9831 | 2.17727 | 8.822 | 49.2% | 26.76 |
| 10650 | 2.16092 | 8.679 | 49.0% | 29.00 |
| 11469 | 2.13545 | 8.461 | 49.5% | 31.36 |
| 12288 | 2.10052 | 8.170 | 49.9% | 33.75 |
| 13108 | 2.06762 | 7.906 | 51.2% | 36.02 |
| 13927 | 2.04696 | 7.744 | 51.2% | 38.26 |
| 14746 | 2.03703 | 7.668 | 51.5% | 40.53 |
| 15565 | 2.02161 | 7.550 | 52.0% | 42.80 |
| 16384 | 2.02161 | 7.550 | 51.7% | 45.10 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He became the best of friends. And from that day, Tim was always playing with the drum, not not to hurt his friends. And they

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T25) · [Recomputed validation and update counts](../../../results/T25/integrity.json) · [First-batch replay, exact match](../../../results/T25/hub-replay.json) · [Chat with T25](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T25) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 2.05217 | 2.026 to 2.078 | 51.2% |
| FineWeb-Edu | 1024 | 6.32453 | 6.266 to 6.382 | 11.0% |
| FineWeb-Edu · ASCII | 289 | 6.12566 | 6.033 to 6.218 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 89.8% | 79.7% | 74.6% to 84.4% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 70.5% | 43.8% | 37.9% to 50.0% |
| deduction_location | intact | 128 | 93.0% | 85.9% | 79.7% to 91.4% |
| deduction_container | intact | 128 | 48.0% | 1.6% | 0.0% to 3.9% |
| deduction | removed | 256 | 49.6% | 0.0% | 0.0% to 0.0% |
| deduction_location | removed | 128 | 49.6% | 0.0% | 0.0% to 0.0% |
| deduction_container | removed | 128 | 49.6% | 0.0% | 0.0% to 0.0% |
| deduction | coin | 256 | 49.0% | 21.1% | 16.4% to 26.2% |
| deduction_location | coin | 128 | 48.0% | 18.8% | 12.5% to 25.8% |
| deduction_container | coin | 128 | 50.0% | 23.4% | 16.4% to 31.2% |

### Generation

Loss uses the fixed timing subset of reference continuations. Latencies cover a full batch. Repeat measures the share of four-token spans already seen in the same continuation.

| Rule | Batch | Loss | p50 ms | p90 ms | Tokens/s | Repeat |
| --- | --- | --- | --- | --- | --- | --- |
| Left to right | 1 | 2.02873 | 63.2 | 64.8 | 505.1 | 0.1% |
| Left to right | 8 | 2.02873 | 173.3 | 189.0 | 1446.2 | 0.2% |
| Confidence × 1 | 1 | 2.04327 | 72.6 | 76.2 | 438.1 | 0.3% |
| Confidence × 1 | 8 | 2.04327 | 184.7 | 209.4 | 1351.1 | 0.2% |
| Confidence × 4 | 1 | 2.87817 | 18.9 | 20.0 | 1699.9 | 0.0% |
| Confidence × 4 | 8 | 2.87817 | 46.0 | 48.9 | 5499.2 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here you go. You can keep the bone to make someone happy, but you have one. It is special crayon to me. You can use one.</pre>

**Confidence × 1**

<pre> &quot;Go away! You can Peones are bad! Go away! Get leopardner is very important. It is not a place to get your own people</pre>

**Confidence × 4**

<pre> &quot;Iid you a bone. He me hug me to made a bone with his teeth. was ashamed said, &quot;IYes, mom, dad. I</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
