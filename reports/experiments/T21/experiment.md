# T21 · Block · Direct hybrid · seed 29

Status **evaluated** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T21/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.52336 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include no_stream +3.69222, no_depth +1.51487, uniform +2.63480, identity +0.05682.

Held-out evaluation took 2.1 min. TinyStories loss was 1.83451 and FineWeb-Edu loss was 6.11550 nats per token. Both answers were correct for 68.4% of recall pairs and 41.0% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34014 | 4188.661 | 0.0% | 0.04 |
| 820 | 3.51110 | 33.485 | 32.3% | 4.70 |
| 1639 | 2.84074 | 17.129 | 40.2% | 9.36 |
| 2458 | 2.56832 | 13.044 | 43.8% | 14.04 |
| 3277 | 2.38690 | 10.880 | 46.1% | 18.70 |
| 4096 | 2.26835 | 9.663 | 47.9% | 23.37 |
| 4916 | 2.22089 | 9.216 | 48.6% | 28.11 |
| 5735 | 2.15405 | 8.620 | 49.9% | 32.84 |
| 6554 | 2.11131 | 8.259 | 50.2% | 37.57 |
| 7373 | 2.06144 | 7.857 | 51.4% | 42.29 |
| 8192 | 2.02230 | 7.556 | 52.1% | 46.99 |
| 9012 | 1.99051 | 7.319 | 52.2% | 51.73 |
| 9831 | 1.95623 | 7.073 | 53.1% | 56.45 |
| 10650 | 1.93060 | 6.894 | 54.1% | 61.15 |
| 11469 | 1.90786 | 6.739 | 54.1% | 65.84 |
| 12288 | 1.88014 | 6.554 | 54.4% | 70.54 |
| 13108 | 1.85381 | 6.384 | 54.8% | 75.25 |
| 13927 | 1.84362 | 6.319 | 55.3% | 79.97 |
| 14746 | 1.83166 | 6.244 | 55.7% | 84.70 |
| 15565 | 1.81973 | 6.170 | 55.7% | 89.40 |
| 16384 | 1.81678 | 6.152 | 55.7% | 94.11 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum for a long time.
The next day, Tim played his drum and the bird ran back to. But when he woke up, the bear said,

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T21) · [Recomputed validation and update counts](../../../results/T21/integrity.json) · [First-batch replay, exact match](../../../results/T21/hub-replay.json) · [Chat with T21](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T21) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.83451 | 1.808 to 1.860 | 55.1% |
| FineWeb-Edu | 1024 | 6.11550 | 6.062 to 6.169 | 12.3% |
| FineWeb-Edu · ASCII | 289 | 5.96774 | 5.878 to 6.058 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 84.2% | 68.4% | 62.5% to 73.8% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 69.9% | 41.0% | 35.2% to 47.3% |
| deduction_location | intact | 128 | 90.6% | 81.2% | 74.2% to 87.5% |
| deduction_container | intact | 128 | 49.2% | 0.8% | 0.0% to 2.3% |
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
| Left to right | 1 | 1.79810 | 69.5 | 75.1 | 455.1 | 0.2% |
| Left to right | 8 | 1.79810 | 85.2 | 97.7 | 2937.1 | 0.3% |
| Confidence × 1 | 1 | 1.81987 | 77.3 | 84.0 | 408.6 | 0.2% |
| Confidence × 1 | 8 | 1.81987 | 93.7 | 98.6 | 2715.7 | 0.3% |
| Confidence × 4 | 1 | 2.73249 | 23.8 | 26.6 | 1320.2 | 0.0% |
| Confidence × 4 | 8 | 2.73249 | 31.0 | 34.7 | 8069.2 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Maybe you can make me learn from the things. There are many things you want. Some are searching and crayon to make people happy.&quot;
He smiled</pre>

**Confidence × 1**

<pre> &quot;Maybe we can buy a bone for our life.&quot;
Sam listened to Lily. He said, &quot;Okay, Lily. I am happy you, Lily.&quot;</pre>

**Confidence × 4**

<pre> &quot;id Anna me tonight. Can can I hug to cookies and a bone with?&quot;
Mom smiled and took that&#x27;s,. She hugged, &quot;</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
