# T06 · AR · mHC · seed 17

Status **evaluated** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T06/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.95098 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +0.26782.

Held-out evaluation took 0.6 min. TinyStories loss was 1.44093 and FineWeb-Edu loss was 5.76587 nats per token. Both answers were correct for 75.4% of recall pairs and 44.1% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34901 | 4225.988 | 0.0% | 0.02 |
| 820 | 2.72612 | 15.273 | 43.8% | 1.64 |
| 1639 | 2.07588 | 7.972 | 52.2% | 3.26 |
| 2458 | 1.88853 | 6.610 | 54.7% | 4.89 |
| 3277 | 1.79496 | 6.019 | 55.9% | 6.52 |
| 4096 | 1.72233 | 5.598 | 57.3% | 8.15 |
| 4916 | 1.67798 | 5.355 | 58.2% | 9.69 |
| 5735 | 1.64097 | 5.160 | 58.3% | 11.22 |
| 6554 | 1.60425 | 4.974 | 59.3% | 12.76 |
| 7373 | 1.58091 | 4.859 | 60.0% | 14.29 |
| 8192 | 1.55302 | 4.726 | 60.0% | 15.82 |
| 9012 | 1.52604 | 4.600 | 60.9% | 17.36 |
| 9831 | 1.50004 | 4.482 | 61.3% | 18.89 |
| 10650 | 1.48472 | 4.414 | 61.7% | 20.42 |
| 11469 | 1.46243 | 4.316 | 61.5% | 21.96 |
| 12288 | 1.43973 | 4.220 | 62.4% | 23.50 |
| 13108 | 1.42559 | 4.160 | 62.7% | 25.03 |
| 13927 | 1.41836 | 4.130 | 63.1% | 26.57 |
| 14746 | 1.40693 | 4.083 | 63.2% | 28.10 |
| 15565 | 1.39952 | 4.053 | 63.1% | 29.63 |
| 16384 | 1.39802 | 4.047 | 63.3% | 31.16 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. They became best friends, and they lived happily ever after

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T06) · [Recomputed validation and update counts](../../../results/T06/integrity.json) · [First-batch replay, exact match](../../../results/T06/hub-replay.json) · [Chat with T06](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T06) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.44093 | 1.417 to 1.464 | 62.1% |
| FineWeb-Edu | 1024 | 5.76587 | 5.708 to 5.824 | 17.1% |
| FineWeb-Edu · ASCII | 289 | 5.62399 | 5.521 to 5.729 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 87.7% | 75.4% | 69.9% to 80.5% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 71.1% | 44.1% | 38.3% to 50.4% |
| deduction_location | intact | 128 | 92.2% | 84.4% | 78.1% to 89.8% |
| deduction_container | intact | 128 | 50.0% | 3.9% | 0.8% to 7.8% |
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
| Left to right | 1 | 1.42714 | 45.3 | 50.7 | 693.6 | 0.2% |
| Left to right | 8 | 1.42714 | 60.8 | 69.3 | 4150.6 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Maybe Rex is a good Peach. Maybe he will make us a tasty bone.&quot;
He went to Ben&#x27;s house and brought back many tasty treats.</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
