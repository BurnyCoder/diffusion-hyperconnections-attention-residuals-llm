# T07 · Masked · mHC · seed 17

Status **evaluated** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T07/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.33390 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +1.56468. Swapped minus matched role-gate loss was +1.50854 nats per masked token.

Held-out evaluation took 2.2 min. TinyStories loss was 2.04413 and FineWeb-Edu loss was 6.34051 nats per token. Both answers were correct for 59.8% of recall pairs and 39.1% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33828 | 4180.910 | 0.0% | 0.07 |
| 820 | 3.78496 | 44.034 | 28.9% | 1.64 |
| 1639 | 3.16496 | 23.688 | 35.0% | 3.28 |
| 2458 | 2.86360 | 17.525 | 39.1% | 4.90 |
| 3277 | 2.71193 | 15.058 | 41.1% | 6.49 |
| 4096 | 2.54705 | 12.769 | 43.6% | 8.14 |
| 4916 | 2.46209 | 11.729 | 44.3% | 9.82 |
| 5735 | 2.40135 | 11.038 | 45.4% | 11.41 |
| 6554 | 2.33614 | 10.341 | 47.1% | 13.02 |
| 7373 | 2.28304 | 9.806 | 47.6% | 14.62 |
| 8192 | 2.24801 | 9.469 | 47.7% | 16.23 |
| 9012 | 2.21384 | 9.151 | 48.2% | 17.88 |
| 9831 | 2.17119 | 8.769 | 49.3% | 19.49 |
| 10650 | 2.13443 | 8.452 | 49.9% | 21.08 |
| 11469 | 2.10738 | 8.227 | 50.3% | 22.70 |
| 12288 | 2.07835 | 7.991 | 50.7% | 24.30 |
| 13108 | 2.05697 | 7.822 | 51.5% | 25.91 |
| 13927 | 2.03857 | 7.680 | 51.7% | 27.52 |
| 14746 | 2.02849 | 7.603 | 51.9% | 29.14 |
| 15565 | 2.00866 | 7.453 | 52.2% | 30.76 |
| 16384 | 2.00439 | 7.422 | 52.5% | 32.36 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both laughed and had fun. And not that it was a big magic drum

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T07) · [Recomputed validation and update counts](../../../results/T07/integrity.json) · [First-batch replay, exact match](../../../results/T07/hub-replay.json) · [Chat with T07](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T07) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 2.04413 | 2.018 to 2.070 | 51.4% |
| FineWeb-Edu | 1024 | 6.34051 | 6.283 to 6.397 | 11.1% |
| FineWeb-Edu · ASCII | 289 | 6.14389 | 6.048 to 6.240 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 79.9% | 59.8% | 53.5% to 65.6% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 69.3% | 39.1% | 33.2% to 44.9% |
| deduction_location | intact | 128 | 87.9% | 75.8% | 68.0% to 82.8% |
| deduction_container | intact | 128 | 50.8% | 2.3% | 0.0% to 5.5% |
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
| Left to right | 1 | 1.98977 | 51.5 | 52.8 | 619.5 | 0.1% |
| Left to right | 8 | 1.98977 | 127.8 | 140.3 | 1963.2 | 0.1% |
| Confidence × 1 | 1 | 2.04163 | 63.4 | 66.6 | 501.7 | 0.2% |
| Confidence × 1 | 8 | 2.04163 | 139.1 | 152.8 | 1802.6 | 0.2% |
| Confidence × 4 | 1 | 2.85892 | 16.3 | 18.2 | 1941.5 | 0.0% |
| Confidence × 4 | 8 | 2.85892 | 35.6 | 38.7 | 7142.5 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Maybe you cannot make a Peies of things to make someone happy, but first I want to find a special crayon to make people happy and peaceful.&quot;
</pre>

**Confidence × 1**

<pre> &quot;Let&#x27;s go for a sall of speed to eat. There are people there from the zoo.&quot;
Tim followed the arrived and ran to the zoo.</pre>

**Confidence × 4**

<pre> &quot;id&#x27;s order you or talk. Maybe can you a better place sold ofiesuna. teeth, something They value Maybe can have a to a to place</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
