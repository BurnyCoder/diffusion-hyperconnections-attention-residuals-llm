# T27 · Masked · Standard · seed 43

Status **evaluated** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T27/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.31765 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Held-out evaluation took 1.1 min. TinyStories loss was 2.08026 and FineWeb-Edu loss was 6.44981 nats per token. Both answers were correct for 78.9% of recall pairs and 44.1% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.36409 | 4290.191 | 0.0% | 0.03 |
| 820 | 3.83638 | 46.358 | 28.6% | 0.64 |
| 1639 | 3.23034 | 25.288 | 34.2% | 1.25 |
| 2458 | 2.94342 | 18.981 | 37.9% | 1.88 |
| 3277 | 2.75445 | 15.712 | 40.5% | 2.50 |
| 4096 | 2.62920 | 13.863 | 42.7% | 3.11 |
| 4916 | 2.52676 | 12.513 | 43.3% | 3.74 |
| 5735 | 2.46537 | 11.768 | 45.3% | 4.38 |
| 6554 | 2.40410 | 11.068 | 46.0% | 5.02 |
| 7373 | 2.35421 | 10.530 | 46.4% | 5.66 |
| 8192 | 2.28787 | 9.854 | 47.7% | 6.29 |
| 9012 | 2.26579 | 9.639 | 47.6% | 6.94 |
| 9831 | 2.21879 | 9.196 | 48.8% | 7.56 |
| 10650 | 2.19662 | 8.995 | 48.4% | 8.16 |
| 11469 | 2.16900 | 8.750 | 49.1% | 8.77 |
| 12288 | 2.13418 | 8.450 | 49.7% | 9.40 |
| 13108 | 2.09759 | 8.147 | 50.5% | 10.04 |
| 13927 | 2.07579 | 7.971 | 51.0% | 10.68 |
| 14746 | 2.06187 | 7.861 | 51.2% | 11.30 |
| 15565 | 2.05120 | 7.777 | 51.6% | 11.91 |
| 16384 | 2.04644 | 7.740 | 51.3% | 12.53 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He learned that the bird could help. The bird liked the way, and he could sing. Tim was not scared anymore. He did not listen

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T27) · [Recomputed validation and update counts](../../../results/T27/integrity.json) · [First-batch replay, exact match](../../../results/T27/hub-replay.json) · [Chat with T27](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T27) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 2.08026 | 2.053 to 2.107 | 51.0% |
| FineWeb-Edu | 1024 | 6.44981 | 6.390 to 6.509 | 10.0% |
| FineWeb-Edu · ASCII | 289 | 6.24747 | 6.156 to 6.342 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 89.5% | 78.9% | 73.8% to 83.6% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 71.1% | 44.1% | 38.3% to 50.4% |
| deduction_location | intact | 128 | 93.4% | 86.7% | 80.5% to 92.2% |
| deduction_container | intact | 128 | 48.8% | 1.6% | 0.0% to 3.9% |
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
| Left to right | 1 | 2.05087 | 25.8 | 27.4 | 1234.3 | 0.2% |
| Left to right | 8 | 2.05087 | 56.2 | 58.5 | 4510.9 | 0.3% |
| Confidence × 1 | 1 | 2.06945 | 34.6 | 37.2 | 917.7 | 0.2% |
| Confidence × 1 | 8 | 2.06945 | 61.6 | 65.0 | 4122.0 | 0.2% |
| Confidence × 4 | 1 | 2.91876 | 9.0 | 10.7 | 3470.2 | 0.0% |
| Confidence × 4 | 8 | 2.91876 | 16.0 | 17.0 | 16105.7 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here you go. Maybe I can make a friend, but we can learn before you want to search for some crayon to make people happy and peaceful. I</pre>

**Confidence × 1**

<pre> &quot;Thank you, Lily. I hope you have to get it. There are you and searching or friends. Everyone can also find Rex and to make people</pre>

**Confidence × 4**

<pre> &quot;id Anna,&quot; come back. Can can please hug with you a sir says she &quot; &quot;Sure,, can I please me some aunguna.</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
