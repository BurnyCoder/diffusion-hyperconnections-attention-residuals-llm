# T44 · Block · MSAR · seed 29

Status **evaluated** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T44/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.49881 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +3.71830, copies +4.63250, average +3.95139.

Held-out evaluation took 1.7 min. TinyStories loss was 1.84537 and FineWeb-Edu loss was 6.20640 nats per token. Both answers were correct for 71.9% of recall pairs and 37.5% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 8 windows, accumulated 8 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.31494 | 4084.445 | 0.1% | 0.04 |
| 820 | 3.61529 | 37.162 | 30.9% | 3.81 |
| 1639 | 2.86232 | 17.502 | 39.7% | 7.59 |
| 2458 | 2.60446 | 13.524 | 43.8% | 11.38 |
| 3277 | 2.40018 | 11.025 | 46.1% | 15.17 |
| 4096 | 2.28508 | 9.826 | 47.9% | 18.96 |
| 4916 | 2.21289 | 9.142 | 49.1% | 22.75 |
| 5735 | 2.16591 | 8.723 | 50.5% | 26.54 |
| 6554 | 2.11741 | 8.310 | 50.5% | 30.32 |
| 7373 | 2.06762 | 7.906 | 51.4% | 34.11 |
| 8192 | 2.01730 | 7.518 | 52.4% | 37.89 |
| 9012 | 1.99293 | 7.337 | 53.0% | 41.68 |
| 9831 | 1.95817 | 7.086 | 52.9% | 45.47 |
| 10650 | 1.93519 | 6.925 | 54.0% | 49.27 |
| 11469 | 1.90695 | 6.732 | 54.1% | 53.05 |
| 12288 | 1.88421 | 6.581 | 54.5% | 56.83 |
| 13108 | 1.85631 | 6.400 | 55.0% | 60.66 |
| 13927 | 1.84540 | 6.331 | 55.2% | 64.47 |
| 14746 | 1.83071 | 6.238 | 55.4% | 68.30 |
| 15565 | 1.82439 | 6.199 | 55.5% | 72.12 |
| 16384 | 1.81613 | 6.148 | 55.8% | 75.94 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum every day. He forgot the song and made it even more fun. The bird was happy that the drum gave Tim a friend to relax. They became good

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T44) · [Recomputed validation and update counts](../../../results/T44/integrity.json) · [First-batch replay, exact match](../../../results/T44/hub-replay.json) · [Chat with T44](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T44) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.84537 | 1.819 to 1.871 | 54.9% |
| FineWeb-Edu | 1024 | 6.20640 | 6.148 to 6.264 | 11.9% |
| FineWeb-Edu · ASCII | 289 | 6.00537 | 5.914 to 6.096 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 85.9% | 71.9% | 66.4% to 77.3% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 67.8% | 37.5% | 31.6% to 43.8% |
| deduction_location | intact | 128 | 85.9% | 71.9% | 64.1% to 79.7% |
| deduction_container | intact | 128 | 49.6% | 3.1% | 0.8% to 6.2% |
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
| Left to right | 1 | 1.79392 | 56.5 | 60.9 | 561.2 | 0.2% |
| Left to right | 8 | 1.79392 | 69.3 | 76.4 | 3624.1 | 0.1% |
| Confidence × 1 | 1 | 1.84268 | 64.7 | 74.6 | 480.5 | 0.2% |
| Confidence × 1 | 8 | 1.84268 | 77.7 | 85.5 | 3250.0 | 0.2% |
| Confidence × 4 | 1 | 2.74604 | 20.1 | 23.0 | 1561.6 | 0.0% |
| Confidence × 4 | 8 | 2.74604 | 27.1 | 28.4 | 9676.1 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here, Max. You can keep the bone andowed. And, you cannot eat this photos. crayon to make people happy and peaceful. Then</pre>

**Confidence × 1**

<pre> &quot;Let&#x27;s watch the museum and we have parties. There are other animals there. Some people find n and crayon to draw people and. They also are</pre>

**Confidence × 4**

<pre> &quot;id&#x27;s buy big dreams later. He will talk and you sometimes a says. He value his toys,. He will is not and ashamedLily,&quot; Ben</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
