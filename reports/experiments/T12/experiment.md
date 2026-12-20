# T12 · Block · mHC · seed 17

Status **evaluated** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T12/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.56930 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +1.33153.

Held-out evaluation took 1.8 min. TinyStories loss was 1.83031 and FineWeb-Edu loss was 6.10650 nats per token. Both answers were correct for 72.7% of recall pairs and 37.1% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.36275 | 4284.474 | 0.0% | 0.04 |
| 820 | 3.49147 | 32.834 | 33.0% | 3.19 |
| 1639 | 2.86611 | 17.568 | 39.2% | 6.32 |
| 2458 | 2.56311 | 12.976 | 43.3% | 9.45 |
| 3277 | 2.39149 | 10.930 | 46.1% | 12.61 |
| 4096 | 2.26886 | 9.668 | 48.1% | 15.83 |
| 4916 | 2.17744 | 8.824 | 49.9% | 19.13 |
| 5735 | 2.14689 | 8.558 | 50.3% | 22.49 |
| 6554 | 2.08920 | 8.078 | 51.1% | 25.88 |
| 7373 | 2.04970 | 7.766 | 51.9% | 29.25 |
| 8192 | 2.01085 | 7.470 | 52.3% | 32.61 |
| 9012 | 1.96970 | 7.169 | 52.9% | 35.93 |
| 9831 | 1.94500 | 6.994 | 53.9% | 39.26 |
| 10650 | 1.91230 | 6.769 | 54.2% | 42.48 |
| 11469 | 1.88202 | 6.567 | 54.9% | 45.77 |
| 12288 | 1.85834 | 6.413 | 54.8% | 49.03 |
| 13108 | 1.83949 | 6.293 | 55.3% | 52.31 |
| 13927 | 1.82391 | 6.196 | 55.2% | 55.59 |
| 14746 | 1.80608 | 6.087 | 55.5% | 58.95 |
| 15565 | 1.79503 | 6.020 | 55.9% | 62.45 |
| 16384 | 1.79345 | 6.010 | 56.2% | 65.94 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum every day. He forgot the sound and ran back down.
Tim and the bird played together and took turns not to be careless. They had lots of

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T12) · [Recomputed validation and update counts](../../../results/T12/integrity.json) · [First-batch replay, exact match](../../../results/T12/hub-replay.json) · [Chat with T12](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T12) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.83031 | 1.804 to 1.856 | 55.4% |
| FineWeb-Edu | 1024 | 6.10650 | 6.050 to 6.162 | 12.2% |
| FineWeb-Edu · ASCII | 289 | 5.92049 | 5.828 to 6.013 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 86.3% | 72.7% | 67.2% to 78.1% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 67.6% | 37.1% | 31.2% to 43.0% |
| deduction_location | intact | 128 | 84.8% | 69.5% | 61.7% to 77.3% |
| deduction_container | intact | 128 | 50.4% | 4.7% | 1.6% to 8.6% |
| deduction | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| deduction_location | removed | 128 | 50.0% | 0.0% | 0.0% to 0.0% |
| deduction_container | removed | 128 | 49.6% | 0.0% | 0.0% to 0.0% |
| deduction | coin | 256 | 49.0% | 21.1% | 16.4% to 26.2% |
| deduction_location | coin | 128 | 48.0% | 18.8% | 12.5% to 25.8% |
| deduction_container | coin | 128 | 50.0% | 23.4% | 16.4% to 31.2% |

### Generation

Loss uses the fixed timing subset of reference continuations. Latencies cover a full batch. Repeat measures the share of four-token spans already seen in the same continuation.

| Rule | Batch | Loss | p50 ms | p90 ms | Tokens/s | Repeat |
| --- | --- | --- | --- | --- | --- | --- |
| Left to right | 1 | 1.78821 | 60.1 | 65.9 | 525.7 | 0.3% |
| Left to right | 8 | 1.78821 | 75.9 | 81.0 | 3371.0 | 0.1% |
| Confidence × 1 | 1 | 1.82392 | 68.8 | 76.1 | 460.8 | 0.2% |
| Confidence × 1 | 8 | 1.82392 | 80.6 | 86.5 | 3153.0 | 0.1% |
| Confidence × 4 | 1 | 2.72853 | 20.8 | 23.5 | 1514.6 | 0.0% |
| Confidence × 4 | 8 | 2.72853 | 27.6 | 29.1 | 9274.1 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here you go. You can keep ch towards the museum. Just hold you or I&#x27;ll go find a special crayon to make people happy.&quot;
Lily followed</pre>

**Confidence × 1**

<pre> &quot;Let&#x27;s go find a new bone to have to allowed to get toce lettuce. Ben will crayon to me and you will feel better.&quot;</pre>

**Confidence × 4**

<pre> &quot;Letid you have big bone. Dad likes I play to a sun danging. Lily is big and win else today
Lily agreed Dad said,</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
