# T26 · AR · Standard · seed 43

Status **evaluated** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T26/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.92819 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Held-out evaluation took 0.4 min. TinyStories loss was 1.45861 and FineWeb-Edu loss was 5.91226 nats per token. Both answers were correct for 58.2% of recall pairs and 40.6% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35011 | 4230.625 | 0.0% | 0.01 |
| 820 | 2.76297 | 15.847 | 42.7% | 0.62 |
| 1639 | 2.14581 | 8.549 | 50.8% | 1.24 |
| 2458 | 1.94713 | 7.009 | 53.4% | 1.86 |
| 3277 | 1.84518 | 6.329 | 55.0% | 2.47 |
| 4096 | 1.76324 | 5.831 | 56.4% | 3.09 |
| 4916 | 1.73573 | 5.673 | 56.8% | 3.71 |
| 5735 | 1.68757 | 5.406 | 57.3% | 4.33 |
| 6554 | 1.65849 | 5.251 | 58.2% | 4.95 |
| 7373 | 1.61744 | 5.040 | 59.2% | 5.56 |
| 8192 | 1.57804 | 4.845 | 59.9% | 6.18 |
| 9012 | 1.55747 | 4.747 | 60.1% | 6.80 |
| 9831 | 1.53757 | 4.653 | 60.4% | 7.42 |
| 10650 | 1.51859 | 4.566 | 60.9% | 8.03 |
| 11469 | 1.49857 | 4.475 | 61.1% | 8.65 |
| 12288 | 1.46838 | 4.342 | 62.1% | 9.27 |
| 13108 | 1.44763 | 4.253 | 62.7% | 9.89 |
| 13927 | 1.43908 | 4.217 | 62.3% | 10.51 |
| 14746 | 1.43347 | 4.193 | 62.8% | 11.13 |
| 15565 | 1.42927 | 4.176 | 62.2% | 11.74 |
| 16384 | 1.42192 | 4.145 | 62.9% | 12.36 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum even louder. The bird and the drum became friends. They liked to play together, and they were always happy when they heard the music. And they lived

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T26) · [Recomputed validation and update counts](../../../results/T26/integrity.json) · [First-batch replay, exact match](../../../results/T26/hub-replay.json) · [Chat with T26](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T26) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.45861 | 1.435 to 1.482 | 61.9% |
| FineWeb-Edu | 1024 | 5.91226 | 5.851 to 5.973 | 16.3% |
| FineWeb-Edu · ASCII | 289 | 5.77983 | 5.671 to 5.887 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 79.1% | 58.2% | 52.3% to 64.1% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 68.6% | 40.6% | 34.8% to 46.5% |
| deduction_location | intact | 128 | 87.9% | 75.8% | 68.0% to 82.8% |
| deduction_container | intact | 128 | 49.2% | 5.5% | 2.3% to 9.4% |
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
| Left to right | 1 | 1.43944 | 30.8 | 36.1 | 1034.8 | 0.2% |
| Left to right | 8 | 1.43944 | 38.8 | 44.8 | 6517.8 | 0.3% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Maybe Buddy ate a bone and sent a cookie. Maybe we can learn more aboutT photos and crayon.&quot;
He gave him a cookie.</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
