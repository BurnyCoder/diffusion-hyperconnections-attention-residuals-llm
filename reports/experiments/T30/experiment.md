# T30 · AR · mHC · seed 43

Status **evaluated** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T30/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.95611 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +0.25735.

Held-out evaluation took 0.6 min. TinyStories loss was 1.43494 and FineWeb-Edu loss was 5.86083 nats per token. Both answers were correct for 67.6% of recall pairs and 37.9% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35007 | 4230.468 | 0.0% | 0.01 |
| 820 | 2.74058 | 15.496 | 43.3% | 1.56 |
| 1639 | 2.11231 | 8.267 | 51.1% | 3.12 |
| 2458 | 1.91964 | 6.818 | 53.4% | 4.68 |
| 3277 | 1.80882 | 6.103 | 55.3% | 6.24 |
| 4096 | 1.72803 | 5.630 | 57.4% | 7.81 |
| 4916 | 1.68896 | 5.414 | 57.2% | 9.38 |
| 5735 | 1.65704 | 5.244 | 58.1% | 10.96 |
| 6554 | 1.62304 | 5.068 | 58.9% | 12.53 |
| 7373 | 1.59038 | 4.906 | 58.9% | 14.09 |
| 8192 | 1.54883 | 4.706 | 60.2% | 15.68 |
| 9012 | 1.52492 | 4.595 | 60.7% | 17.27 |
| 9831 | 1.50791 | 4.517 | 60.3% | 18.87 |
| 10650 | 1.49210 | 4.446 | 61.0% | 20.44 |
| 11469 | 1.46953 | 4.347 | 61.7% | 22.02 |
| 12288 | 1.44369 | 4.236 | 62.4% | 23.60 |
| 13108 | 1.42381 | 4.153 | 62.6% | 25.19 |
| 13927 | 1.41524 | 4.117 | 62.6% | 26.78 |
| 14746 | 1.40466 | 4.074 | 63.1% | 28.39 |
| 15565 | 1.40149 | 4.061 | 62.8% | 29.98 |
| 16384 | 1.39396 | 4.031 | 62.9% | 31.58 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they became best friends. They lived happily ever after, relaxing in the park

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T30) · [Recomputed validation and update counts](../../../results/T30/integrity.json) · [First-batch replay, exact match](../../../results/T30/hub-replay.json) · [Chat with T30](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T30) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.43494 | 1.412 to 1.458 | 62.4% |
| FineWeb-Edu | 1024 | 5.86083 | 5.799 to 5.923 | 16.7% |
| FineWeb-Edu · ASCII | 289 | 5.66197 | 5.556 to 5.769 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 83.8% | 67.6% | 61.7% to 73.4% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 68.4% | 37.9% | 32.0% to 43.8% |
| deduction_location | intact | 128 | 86.7% | 73.4% | 65.6% to 81.2% |
| deduction_container | intact | 128 | 50.0% | 2.3% | 0.0% to 5.5% |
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
| Left to right | 1 | 1.41460 | 46.3 | 48.8 | 688.7 | 0.1% |
| Left to right | 8 | 1.41460 | 59.9 | 62.4 | 4225.0 | 0.1% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Let&#x27;s go find a Peachy dessert. Maybe they will come from the zoo.&quot;
Mom and Dad smiled and nodded. They put Pe</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
