# T15 · Masked · Standard · seed 29

Status **evaluated** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T15/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.28834 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Held-out evaluation took 1.1 min. TinyStories loss was 2.07806 and FineWeb-Edu loss was 6.39514 nats per token. Both answers were correct for 73.4% of recall pairs and 36.3% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34171 | 4195.269 | 0.0% | 0.03 |
| 820 | 3.83693 | 46.383 | 28.8% | 0.66 |
| 1639 | 3.24314 | 25.614 | 34.4% | 1.30 |
| 2458 | 2.97644 | 19.618 | 37.0% | 1.94 |
| 3277 | 2.76894 | 15.942 | 40.1% | 2.58 |
| 4096 | 2.64285 | 14.053 | 41.5% | 3.22 |
| 4916 | 2.54348 | 12.724 | 43.6% | 3.87 |
| 5735 | 2.49733 | 12.150 | 44.1% | 4.51 |
| 6554 | 2.40160 | 11.041 | 45.6% | 5.15 |
| 7373 | 2.33890 | 10.370 | 46.8% | 5.79 |
| 8192 | 2.31975 | 10.173 | 47.3% | 6.43 |
| 9012 | 2.27069 | 9.686 | 48.0% | 7.07 |
| 9831 | 2.23302 | 9.328 | 48.9% | 7.71 |
| 10650 | 2.19644 | 8.993 | 49.4% | 8.35 |
| 11469 | 2.16502 | 8.715 | 49.5% | 8.99 |
| 12288 | 2.14382 | 8.532 | 50.0% | 9.63 |
| 13108 | 2.11260 | 8.270 | 50.2% | 10.28 |
| 13927 | 2.08893 | 8.076 | 50.9% | 10.92 |
| 14746 | 2.07997 | 8.004 | 51.1% | 11.56 |
| 15565 | 2.06418 | 7.879 | 51.4% | 12.20 |
| 16384 | 2.05337 | 7.794 | 51.4% | 12.84 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they couldn&#x27;t catch the drum anymore. Tim was very relaxed and the bird

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T15) · [Recomputed validation and update counts](../../../results/T15/integrity.json) · [First-batch replay, exact match](../../../results/T15/hub-replay.json) · [Chat with T15](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T15) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 2.07806 | 2.051 to 2.104 | 51.0% |
| FineWeb-Edu | 1024 | 6.39514 | 6.336 to 6.455 | 10.2% |
| FineWeb-Edu · ASCII | 289 | 6.19090 | 6.102 to 6.279 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 86.7% | 73.4% | 68.0% to 78.9% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 66.2% | 36.3% | 30.5% to 42.2% |
| deduction_location | intact | 128 | 82.8% | 65.6% | 57.0% to 73.4% |
| deduction_container | intact | 128 | 49.6% | 7.0% | 3.1% to 11.7% |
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
| Left to right | 1 | 2.03777 | 24.7 | 26.0 | 1284.7 | 0.2% |
| Left to right | 8 | 2.03777 | 53.4 | 55.7 | 4759.6 | 0.1% |
| Confidence × 1 | 1 | 2.05584 | 33.9 | 39.9 | 910.1 | 0.2% |
| Confidence × 1 | 8 | 2.05584 | 62.4 | 66.0 | 4088.0 | 0.1% |
| Confidence × 4 | 1 | 2.92150 | 8.8 | 10.7 | 3499.2 | 0.0% |
| Confidence × 4 | 8 | 2.92150 | 15.6 | 16.8 | 16304.8 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here you go. You can keep the bone andowed. Just hold you, I want to find a special crayon to make people happy.&quot; He told her</pre>

**Confidence × 1**

<pre> &quot;Go away, Lily. Peves is calledowed have to see her. She cannot find her friends. You can crayon to ask many questions.&quot; Mom said</pre>

**Confidence × 4**

<pre> &quot;Iid you want me bone? Give I a bone first.&quot; Ben nodded. his answer. He likes to bone says, value,&quot;, but Pe mom</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
