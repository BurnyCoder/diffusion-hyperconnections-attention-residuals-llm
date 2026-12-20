# T08 · AR · Direct hybrid · seed 17

Status **evaluated** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T08/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.95472 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include no_stream +3.14588, no_depth +0.53341, uniform +1.10611, identity +0.03644.

Held-out evaluation took 0.7 min. TinyStories loss was 1.43482 and FineWeb-Edu loss was 5.77663 nats per token. Both answers were correct for 60.5% of recall pairs and 41.4% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34904 | 4226.133 | 0.0% | 0.02 |
| 820 | 2.72134 | 15.201 | 44.1% | 2.32 |
| 1639 | 2.07461 | 7.961 | 52.1% | 4.65 |
| 2458 | 1.87998 | 6.553 | 54.9% | 7.04 |
| 3277 | 1.79391 | 6.013 | 56.3% | 9.47 |
| 4096 | 1.72281 | 5.600 | 57.2% | 11.85 |
| 4916 | 1.67695 | 5.349 | 58.1% | 14.23 |
| 5735 | 1.63316 | 5.120 | 58.9% | 16.58 |
| 6554 | 1.60494 | 4.978 | 59.7% | 18.93 |
| 7373 | 1.57033 | 4.808 | 59.6% | 21.33 |
| 8192 | 1.54887 | 4.706 | 60.1% | 23.64 |
| 9012 | 1.51462 | 4.548 | 60.9% | 26.00 |
| 9831 | 1.50082 | 4.485 | 61.2% | 28.37 |
| 10650 | 1.47660 | 4.378 | 61.7% | 30.70 |
| 11469 | 1.45825 | 4.298 | 61.9% | 33.07 |
| 12288 | 1.43677 | 4.207 | 62.1% | 35.39 |
| 13108 | 1.42144 | 4.143 | 62.8% | 37.70 |
| 13927 | 1.41339 | 4.110 | 63.0% | 40.03 |
| 14746 | 1.40268 | 4.066 | 63.4% | 42.26 |
| 15565 | 1.39479 | 4.034 | 63.2% | 44.44 |
| 16384 | 1.39433 | 4.032 | 63.5% | 46.61 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. The unknown land was now a happy day for the little

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T08) · [Recomputed validation and update counts](../../../results/T08/integrity.json) · [First-batch replay, exact match](../../../results/T08/hub-replay.json) · [Chat with T08](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T08) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.43482 | 1.412 to 1.458 | 62.4% |
| FineWeb-Edu | 1024 | 5.77663 | 5.716 to 5.837 | 17.5% |
| FineWeb-Edu · ASCII | 289 | 5.64954 | 5.540 to 5.759 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 80.3% | 60.5% | 54.7% to 66.4% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 69.1% | 41.4% | 35.5% to 47.7% |
| deduction_location | intact | 128 | 89.1% | 78.1% | 71.1% to 85.2% |
| deduction_container | intact | 128 | 49.2% | 4.7% | 1.6% to 8.6% |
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
| Left to right | 1 | 1.41477 | 53.0 | 57.1 | 598.9 | 0.1% |
| Left to right | 8 | 1.41477 | 68.2 | 73.6 | 3705.2 | 0.2% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Maybe you can make Max Peies with other food. Maybe we can learn how to use the stones to make a bone.&quot; Mom smiled and said, &quot;</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
