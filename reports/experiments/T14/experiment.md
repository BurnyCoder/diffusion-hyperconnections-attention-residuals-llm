# T14 · AR · Standard · seed 29

Status **evaluated** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T14/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.93779 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Held-out evaluation took 0.4 min. TinyStories loss was 1.45354 and FineWeb-Edu loss was 5.96124 nats per token. Both answers were correct for 73.4% of recall pairs and 46.5% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35249 | 4240.725 | 0.0% | 0.01 |
| 820 | 2.76365 | 15.858 | 43.2% | 0.60 |
| 1639 | 2.12643 | 8.385 | 51.8% | 1.20 |
| 2458 | 1.93055 | 6.893 | 54.4% | 1.80 |
| 3277 | 1.83233 | 6.248 | 56.2% | 2.41 |
| 4096 | 1.75780 | 5.800 | 56.3% | 3.01 |
| 4916 | 1.71021 | 5.530 | 57.5% | 3.61 |
| 5735 | 1.68225 | 5.378 | 58.1% | 4.22 |
| 6554 | 1.63724 | 5.141 | 58.5% | 4.82 |
| 7373 | 1.60149 | 4.960 | 59.6% | 5.43 |
| 8192 | 1.57727 | 4.842 | 60.2% | 6.03 |
| 9012 | 1.54729 | 4.699 | 60.7% | 6.64 |
| 9831 | 1.52741 | 4.606 | 60.5% | 7.24 |
| 10650 | 1.50919 | 4.523 | 61.1% | 7.85 |
| 11469 | 1.48323 | 4.407 | 61.5% | 8.46 |
| 12288 | 1.47063 | 4.352 | 62.0% | 9.06 |
| 13108 | 1.45009 | 4.264 | 62.5% | 9.67 |
| 13927 | 1.44104 | 4.225 | 62.8% | 10.28 |
| 14746 | 1.42936 | 4.176 | 62.8% | 10.89 |
| 15565 | 1.42454 | 4.156 | 62.7% | 11.49 |
| 16384 | 1.41470 | 4.115 | 62.8% | 12.10 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had lots of fun. And they became best friends. And the moral

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T14) · [Recomputed validation and update counts](../../../results/T14/integrity.json) · [First-batch replay, exact match](../../../results/T14/hub-replay.json) · [Chat with T14](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T14) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.45354 | 1.430 to 1.477 | 61.9% |
| FineWeb-Edu | 1024 | 5.96124 | 5.899 to 6.023 | 15.9% |
| FineWeb-Edu · ASCII | 289 | 5.78473 | 5.677 to 5.892 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 86.7% | 73.4% | 68.0% to 78.9% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 71.5% | 46.5% | 40.2% to 52.7% |
| deduction_location | intact | 128 | 94.1% | 88.3% | 82.8% to 93.8% |
| deduction_container | intact | 128 | 48.8% | 4.7% | 1.6% to 8.6% |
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
| Left to right | 1 | 1.42734 | 31.2 | 39.4 | 1001.7 | 0.2% |
| Left to right | 8 | 1.42734 | 35.6 | 38.6 | 7024.8 | 0.1% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &#x27; dreams that we are going to the zoo&#x27;. There were many animals. There wereTelling to sign crayon to Rex again. Ben tried to understand</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
