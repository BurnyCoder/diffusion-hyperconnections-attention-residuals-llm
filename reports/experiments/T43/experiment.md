# T43 · Block · MSAR · seed 17

Status **evaluated** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T43/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.52820 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +3.25060, copies +4.65520, average +3.18591.

Held-out evaluation took 1.9 min. TinyStories loss was 1.84010 and FineWeb-Edu loss was 6.16675 nats per token. Both answers were correct for 68.4% of recall pairs and 36.3% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 8 windows, accumulated 8 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33790 | 4179.305 | 0.0% | 0.16 |
| 820 | 3.61018 | 36.973 | 31.6% | 3.96 |
| 1639 | 2.87957 | 17.807 | 39.5% | 7.76 |
| 2458 | 2.56703 | 13.027 | 44.1% | 11.56 |
| 3277 | 2.39551 | 10.974 | 46.6% | 15.43 |
| 4096 | 2.26999 | 9.679 | 48.4% | 19.70 |
| 4916 | 2.20573 | 9.077 | 49.6% | 26.04 |
| 5735 | 2.16259 | 8.694 | 49.3% | 29.83 |
| 6554 | 2.10840 | 8.235 | 51.0% | 33.57 |
| 7373 | 2.07657 | 7.977 | 51.3% | 37.29 |
| 8192 | 2.03106 | 7.622 | 51.7% | 41.02 |
| 9012 | 1.99222 | 7.332 | 52.4% | 44.76 |
| 9831 | 1.95479 | 7.062 | 53.2% | 48.43 |
| 10650 | 1.92876 | 6.881 | 53.9% | 52.07 |
| 11469 | 1.89558 | 6.656 | 54.2% | 55.71 |
| 12288 | 1.87404 | 6.515 | 54.6% | 59.36 |
| 13108 | 1.85310 | 6.380 | 54.8% | 63.11 |
| 13927 | 1.83713 | 6.279 | 55.2% | 66.84 |
| 14746 | 1.81611 | 6.148 | 55.5% | 70.40 |
| 15565 | 1.81032 | 6.112 | 55.8% | 73.96 |
| 16384 | 1.80970 | 6.109 | 56.1% | 77.50 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they always played and had fun. And from that day on, Tim always remembered

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T43) · [Recomputed validation and update counts](../../../results/T43/integrity.json) · [First-batch replay, exact match](../../../results/T43/hub-replay.json) · [Chat with T43](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T43) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.84010 | 1.814 to 1.866 | 55.1% |
| FineWeb-Edu | 1024 | 6.16675 | 6.108 to 6.225 | 12.0% |
| FineWeb-Edu · ASCII | 289 | 5.96670 | 5.874 to 6.061 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 84.2% | 68.4% | 62.5% to 73.8% |
| recall | removed | 256 | 49.4% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 66.2% | 36.3% | 30.5% to 42.2% |
| deduction_location | intact | 128 | 84.0% | 68.0% | 59.4% to 75.8% |
| deduction_container | intact | 128 | 48.4% | 4.7% | 1.6% to 8.6% |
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
| Left to right | 1 | 1.80435 | 61.0 | 65.0 | 526.0 | 0.1% |
| Left to right | 8 | 1.80435 | 72.3 | 79.1 | 3494.3 | 0.2% |
| Confidence × 1 | 1 | 1.85418 | 70.2 | 76.6 | 453.4 | 0.3% |
| Confidence × 1 | 8 | 1.85418 | 79.3 | 84.7 | 3252.9 | 0.1% |
| Confidence × 4 | 1 | 2.77715 | 20.6 | 23.3 | 1533.7 | 0.0% |
| Confidence × 4 | 8 | 2.77715 | 27.1 | 29.5 | 9387.9 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here you are a bone! Go look have a treasure. Maybe, you can find one in the corner and crayon.&quot;
He ran to the attic.</pre>

**Confidence × 1**

<pre> &quot;Here you are a bone! Go look have a cookie for you, but you have one disappear.&quot; Ben said crayon to Lily and said, &quot;How</pre>

**Confidence × 4**

<pre> &quot;Iid you a big toy for me.&quot; I putered to play a car with a bone. I sold my a you.&quot;
Lily thought Ben value</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
