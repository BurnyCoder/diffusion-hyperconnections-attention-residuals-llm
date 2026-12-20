# T09 · Block · Direct hybrid · seed 17

Status **evaluated** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T09/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.57247 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include no_stream +3.43039, no_depth +1.13200, uniform +2.00241, identity +0.03364.

Held-out evaluation took 2.1 min. TinyStories loss was 1.82291 and FineWeb-Edu loss was 6.15036 nats per token. Both answers were correct for 57.4% of recall pairs and 41.0% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.36277 | 4284.562 | 0.0% | 0.05 |
| 820 | 3.48312 | 32.561 | 32.7% | 4.79 |
| 1639 | 2.85668 | 17.404 | 39.3% | 9.64 |
| 2458 | 2.55536 | 12.876 | 43.8% | 14.66 |
| 3277 | 2.40528 | 11.082 | 45.9% | 19.35 |
| 4096 | 2.27412 | 9.719 | 48.5% | 24.14 |
| 4916 | 2.19131 | 8.947 | 49.2% | 28.94 |
| 5735 | 2.15165 | 8.599 | 49.8% | 33.70 |
| 6554 | 2.09355 | 8.114 | 50.9% | 38.49 |
| 7373 | 2.04274 | 7.712 | 51.5% | 43.18 |
| 8192 | 2.01687 | 7.515 | 52.0% | 47.91 |
| 9012 | 1.96057 | 7.103 | 52.9% | 52.65 |
| 9831 | 1.93595 | 6.931 | 53.0% | 57.42 |
| 10650 | 1.91269 | 6.771 | 54.0% | 62.18 |
| 11469 | 1.88476 | 6.585 | 54.3% | 66.98 |
| 12288 | 1.84970 | 6.358 | 54.9% | 71.77 |
| 13108 | 1.82946 | 6.231 | 55.1% | 76.50 |
| 13927 | 1.82177 | 6.183 | 55.5% | 81.22 |
| 14746 | 1.80486 | 6.079 | 55.6% | 86.22 |
| 15565 | 1.79696 | 6.031 | 55.9% | 91.18 |
| 16384 | 1.79030 | 5.991 | 56.4% | 96.04 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both laughed and had fun. And Tim, his film was not fun anymore

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T09) · [Recomputed validation and update counts](../../../results/T09/integrity.json) · [First-batch replay, exact match](../../../results/T09/hub-replay.json) · [Chat with T09](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T09) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.82291 | 1.796 to 1.848 | 55.5% |
| FineWeb-Edu | 1024 | 6.15036 | 6.094 to 6.206 | 12.0% |
| FineWeb-Edu · ASCII | 289 | 5.97512 | 5.881 to 6.068 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 78.7% | 57.4% | 51.2% to 63.3% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 69.9% | 41.0% | 35.2% to 47.3% |
| deduction_location | intact | 128 | 89.1% | 78.1% | 70.3% to 85.2% |
| deduction_container | intact | 128 | 50.8% | 3.9% | 0.8% to 7.8% |
| deduction | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| deduction_location | removed | 128 | 50.0% | 0.0% | 0.0% to 0.0% |
| deduction_container | removed | 128 | 50.0% | 0.0% | 0.0% to 0.0% |
| deduction | coin | 256 | 49.0% | 21.1% | 16.4% to 26.2% |
| deduction_location | coin | 128 | 48.0% | 18.8% | 12.5% to 25.8% |
| deduction_container | coin | 128 | 50.0% | 23.4% | 16.4% to 31.2% |

### Generation

Loss uses the fixed timing subset of reference continuations. Latencies cover a full batch. Repeat measures the share of four-token spans already seen in the same continuation.

| Rule | Batch | Loss | p50 ms | p90 ms | Tokens/s | Repeat |
| --- | --- | --- | --- | --- | --- | --- |
| Left to right | 1 | 1.77695 | 71.6 | 75.5 | 445.5 | 0.1% |
| Left to right | 8 | 1.77695 | 86.4 | 93.2 | 2925.3 | 0.2% |
| Confidence × 1 | 1 | 1.80558 | 80.5 | 86.3 | 396.6 | 0.3% |
| Confidence × 1 | 8 | 1.80558 | 93.4 | 97.7 | 2732.9 | 0.1% |
| Confidence × 4 | 1 | 2.71547 | 24.5 | 26.8 | 1295.3 | 0.0% |
| Confidence × 4 | 8 | 2.71547 | 30.9 | 31.9 | 8330.0 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here you go. Le Pepper, have toowed Rex to get you a bone. He might hurt you if you can play with him.&quot;
Lily</pre>

**Confidence × 1**

<pre> &quot;Let&#x27;s make a new bone for you. There can make things you, or do by using them if you use the crayon.&quot; Mom smiled and said,</pre>

**Confidence × 4**

<pre> &quot;id&#x27;s order a bone toy Dad.&quot; I.&quot;
Mom her a clever value and gave them her ashamed. She She said it sold newtsiesuna</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
