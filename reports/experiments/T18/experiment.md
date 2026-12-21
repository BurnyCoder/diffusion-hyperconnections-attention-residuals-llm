# T18 · AR · mHC · seed 29

Status **evaluated** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T18/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.96572 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +0.29360.

Held-out evaluation took 0.6 min. TinyStories loss was 1.43314 and FineWeb-Edu loss was 5.72655 nats per token. Both answers were correct for 68.4% of recall pairs and 45.3% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35251 | 4240.798 | 0.0% | 0.01 |
| 820 | 2.74053 | 15.495 | 43.5% | 1.53 |
| 1639 | 2.09780 | 8.148 | 51.6% | 3.06 |
| 2458 | 1.89333 | 6.641 | 54.6% | 4.59 |
| 3277 | 1.78525 | 5.961 | 56.3% | 6.12 |
| 4096 | 1.72796 | 5.629 | 56.9% | 7.65 |
| 4916 | 1.68468 | 5.391 | 58.3% | 9.19 |
| 5735 | 1.64388 | 5.175 | 58.6% | 10.72 |
| 6554 | 1.60118 | 4.959 | 59.2% | 12.26 |
| 7373 | 1.56165 | 4.767 | 59.7% | 13.79 |
| 8192 | 1.54613 | 4.693 | 60.8% | 15.33 |
| 9012 | 1.51531 | 4.551 | 60.4% | 16.88 |
| 9831 | 1.50044 | 4.484 | 61.0% | 18.42 |
| 10650 | 1.47734 | 4.381 | 62.0% | 19.96 |
| 11469 | 1.45758 | 4.296 | 61.8% | 21.49 |
| 12288 | 1.44444 | 4.239 | 61.8% | 23.04 |
| 13108 | 1.42111 | 4.142 | 62.3% | 24.58 |
| 13927 | 1.41144 | 4.102 | 62.7% | 26.14 |
| 14746 | 1.40483 | 4.075 | 62.9% | 27.72 |
| 15565 | 1.39562 | 4.037 | 62.9% | 29.30 |
| 16384 | 1.38678 | 4.002 | 63.2% | 30.85 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. They became best friends, and they lived happily ever after

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T18) · [Recomputed validation and update counts](../../../results/T18/integrity.json) · [First-batch replay, exact match](../../../results/T18/hub-replay.json) · [Chat with T18](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T18) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.43314 | 1.410 to 1.456 | 62.3% |
| FineWeb-Edu | 1024 | 5.72655 | 5.669 to 5.785 | 17.4% |
| FineWeb-Edu · ASCII | 289 | 5.59956 | 5.495 to 5.704 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 84.2% | 68.4% | 62.5% to 73.8% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 71.1% | 45.3% | 39.1% to 51.6% |
| deduction_location | intact | 128 | 94.5% | 89.1% | 83.6% to 94.5% |
| deduction_container | intact | 128 | 47.7% | 1.6% | 0.0% to 3.9% |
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
| Left to right | 1 | 1.41216 | 45.1 | 49.0 | 703.2 | 0.1% |
| Left to right | 8 | 1.41216 | 58.6 | 61.4 | 4327.7 | 0.2% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot; dreams, Mom. Maybe Pepper just have to order. Maybe they will come from the zoo.&quot;
Mom said, &quot;OK, Ben, but only</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
