# T42 · AR · MSAR · seed 43

Status **evaluated** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T42/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.93305 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +3.87983, copies +4.73856, average +2.09836.

Held-out evaluation took 0.6 min. TinyStories loss was 1.43146 and FineWeb-Edu loss was 5.65365 nats per token. Both answers were correct for 72.3% of recall pairs and 39.8% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33002 | 4146.498 | 0.0% | 0.02 |
| 820 | 2.73101 | 15.348 | 44.0% | 1.90 |
| 1639 | 2.08149 | 8.016 | 51.7% | 3.79 |
| 2458 | 1.88566 | 6.591 | 55.3% | 5.68 |
| 3277 | 1.77462 | 5.898 | 57.0% | 7.57 |
| 4096 | 1.70922 | 5.525 | 58.7% | 9.47 |
| 4916 | 1.67391 | 5.333 | 57.8% | 11.37 |
| 5735 | 1.64192 | 5.165 | 59.1% | 13.27 |
| 6554 | 1.60304 | 4.968 | 59.2% | 15.17 |
| 7373 | 1.57296 | 4.821 | 60.3% | 17.07 |
| 8192 | 1.53585 | 4.645 | 61.3% | 18.96 |
| 9012 | 1.52094 | 4.577 | 61.0% | 20.87 |
| 9831 | 1.50316 | 4.496 | 61.7% | 22.77 |
| 10650 | 1.47963 | 4.391 | 62.0% | 24.69 |
| 11469 | 1.46428 | 4.324 | 62.5% | 26.60 |
| 12288 | 1.44257 | 4.232 | 62.6% | 28.50 |
| 13108 | 1.42271 | 4.148 | 62.8% | 30.41 |
| 13927 | 1.41405 | 4.113 | 63.2% | 32.31 |
| 14746 | 1.40477 | 4.075 | 63.8% | 34.22 |
| 15565 | 1.40272 | 4.066 | 63.4% | 36.13 |
| 16384 | 1.39697 | 4.043 | 63.7% | 38.03 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He said &quot;hello&quot; to the bird, and the bird liked his drum too. They became friends and played together every day, making everyone

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T42) · [Recomputed validation and update counts](../../../results/T42/integrity.json) · [First-batch replay, exact match](../../../results/T42/hub-replay.json) · [Chat with T42](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T42) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.43146 | 1.408 to 1.455 | 62.3% |
| FineWeb-Edu | 1024 | 5.65365 | 5.593 to 5.713 | 18.3% |
| FineWeb-Edu · ASCII | 289 | 5.51664 | 5.412 to 5.623 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 86.1% | 72.3% | 66.8% to 77.7% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 68.9% | 39.8% | 34.0% to 46.1% |
| deduction_location | intact | 128 | 88.3% | 76.6% | 69.5% to 83.6% |
| deduction_container | intact | 128 | 49.6% | 3.1% | 0.8% to 6.2% |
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
| Left to right | 1 | 1.41034 | 42.9 | 46.3 | 735.2 | 0.1% |
| Left to right | 8 | 1.41034 | 61.9 | 66.5 | 4036.9 | 0.2% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Maybe you are a bird Peachy. Heowed me to get you a bone if you search and use crayon to make people happy.&quot;
He opened</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
