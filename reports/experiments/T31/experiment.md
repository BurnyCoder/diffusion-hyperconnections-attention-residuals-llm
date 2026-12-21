# T31 · Masked · mHC · seed 43

Status **evaluated** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T31/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.36131 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +0.64550. Swapped minus matched role-gate loss was +1.64324 nats per masked token.

Held-out evaluation took 2.3 min. TinyStories loss was 2.04118 and FineWeb-Edu loss was 6.37943 nats per token. Both answers were correct for 72.7% of recall pairs and 42.6% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.36453 | 4292.084 | 0.0% | 0.07 |
| 820 | 3.83626 | 46.352 | 28.6% | 1.65 |
| 1639 | 3.18394 | 24.142 | 34.5% | 3.25 |
| 2458 | 2.87850 | 17.788 | 38.9% | 4.89 |
| 3277 | 2.68690 | 14.686 | 42.1% | 6.57 |
| 4096 | 2.55617 | 12.886 | 43.5% | 8.22 |
| 4916 | 2.45224 | 11.614 | 44.7% | 9.85 |
| 5735 | 2.40076 | 11.032 | 45.3% | 11.47 |
| 6554 | 2.37389 | 10.739 | 46.1% | 13.10 |
| 7373 | 2.29027 | 9.878 | 46.6% | 14.66 |
| 8192 | 2.25215 | 9.508 | 47.5% | 16.21 |
| 9012 | 2.20509 | 9.071 | 48.4% | 17.79 |
| 9831 | 2.15581 | 8.635 | 49.5% | 19.36 |
| 10650 | 2.13728 | 8.476 | 50.0% | 20.95 |
| 11469 | 2.11119 | 8.258 | 49.9% | 22.52 |
| 12288 | 2.08510 | 8.045 | 50.8% | 24.08 |
| 13108 | 2.05207 | 7.784 | 51.2% | 25.64 |
| 13927 | 2.02926 | 7.608 | 51.7% | 27.18 |
| 14746 | 2.02094 | 7.545 | 51.8% | 28.71 |
| 15565 | 2.00708 | 7.442 | 52.1% | 30.25 |
| 16384 | 2.00322 | 7.413 | 51.9% | 31.79 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He became a good language. The bird played together, and Tim learned that it is important to listen to your friends. And that is how

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T31) · [Recomputed validation and update counts](../../../results/T31/integrity.json) · [First-batch replay, exact match](../../../results/T31/hub-replay.json) · [Chat with T31](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T31) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 2.04118 | 2.014 to 2.067 | 51.2% |
| FineWeb-Edu | 1024 | 6.37943 | 6.321 to 6.439 | 10.0% |
| FineWeb-Edu · ASCII | 289 | 6.16093 | 6.070 to 6.252 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 86.3% | 72.7% | 67.2% to 78.1% |
| recall | removed | 256 | 49.6% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 70.1% | 42.6% | 36.7% to 48.8% |
| deduction_location | intact | 128 | 91.8% | 83.6% | 77.3% to 89.8% |
| deduction_container | intact | 128 | 48.4% | 1.6% | 0.0% to 3.9% |
| deduction | removed | 256 | 49.6% | 0.0% | 0.0% to 0.0% |
| deduction_location | removed | 128 | 50.0% | 0.0% | 0.0% to 0.0% |
| deduction_container | removed | 128 | 49.2% | 0.0% | 0.0% to 0.0% |
| deduction | coin | 256 | 49.0% | 21.1% | 16.4% to 26.2% |
| deduction_location | coin | 128 | 48.0% | 18.8% | 12.5% to 25.8% |
| deduction_container | coin | 128 | 50.0% | 23.4% | 16.4% to 31.2% |

### Generation

Loss uses the fixed timing subset of reference continuations. Latencies cover a full batch. Repeat measures the share of four-token spans already seen in the same continuation.

| Rule | Batch | Loss | p50 ms | p90 ms | Tokens/s | Repeat |
| --- | --- | --- | --- | --- | --- | --- |
| Left to right | 1 | 2.00303 | 52.5 | 55.3 | 605.1 | 0.2% |
| Left to right | 8 | 2.00303 | 135.2 | 150.7 | 1856.7 | 0.1% |
| Confidence × 1 | 1 | 2.02220 | 64.5 | 68.8 | 487.8 | 0.3% |
| Confidence × 1 | 8 | 2.02220 | 146.8 | 156.5 | 1729.6 | 0.2% |
| Confidence × 4 | 1 | 2.84618 | 16.4 | 18.7 | 1921.0 | 0.0% |
| Confidence × 4 | 8 | 2.84618 | 36.0 | 39.1 | 7012.4 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here you go. Maybe Peies are have to take home. Getce from this zoo.&quot; He felt a sad song again.
Tim was sorry</pre>

**Confidence × 1**

<pre> &quot;Go away, Lily. Go can use you to have cardowed you to be careful. I want to find Ben to use the crayon.&quot; Mom smiled and</pre>

**Confidence × 4**

<pre> &quot;id Anna has naughty friends. He meowed you to pay your ashamed. He value for a forgir of He. Go have sold his things. He</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
