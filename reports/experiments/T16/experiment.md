# T16 · AR · AttnRes · seed 29

Status **evaluated** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T16/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.93541 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +3.88943.

Held-out evaluation took 0.4 min. TinyStories loss was 1.44105 and FineWeb-Edu loss was 5.85912 nats per token. Both answers were correct for 71.9% of recall pairs and 43.8% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34230 | 4197.714 | 0.0% | 0.01 |
| 820 | 2.75456 | 15.714 | 43.3% | 1.16 |
| 1639 | 2.06973 | 7.923 | 52.1% | 2.31 |
| 2458 | 1.89359 | 6.643 | 54.5% | 3.47 |
| 3277 | 1.79855 | 6.041 | 55.7% | 4.63 |
| 4096 | 1.73250 | 5.655 | 56.7% | 5.79 |
| 4916 | 1.68873 | 5.413 | 58.1% | 6.95 |
| 5735 | 1.64891 | 5.201 | 58.4% | 8.11 |
| 6554 | 1.61020 | 5.004 | 59.3% | 9.27 |
| 7373 | 1.58366 | 4.873 | 59.6% | 10.43 |
| 8192 | 1.56296 | 4.773 | 59.8% | 11.59 |
| 9012 | 1.53433 | 4.638 | 60.0% | 12.75 |
| 9831 | 1.51601 | 4.554 | 60.7% | 13.91 |
| 10650 | 1.50425 | 4.501 | 61.2% | 15.07 |
| 11469 | 1.47014 | 4.350 | 61.6% | 16.24 |
| 12288 | 1.46231 | 4.316 | 62.1% | 17.40 |
| 13108 | 1.44438 | 4.239 | 62.2% | 18.56 |
| 13927 | 1.44049 | 4.223 | 62.1% | 19.73 |
| 14746 | 1.42607 | 4.162 | 62.3% | 20.89 |
| 15565 | 1.41772 | 4.128 | 62.8% | 22.05 |
| 16384 | 1.40689 | 4.083 | 62.6% | 23.21 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. They became best friends, and Tim was not scared of

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T16) · [Recomputed validation and update counts](../../../results/T16/integrity.json) · [First-batch replay, exact match](../../../results/T16/hub-replay.json) · [Chat with T16](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T16) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.44105 | 1.418 to 1.464 | 62.1% |
| FineWeb-Edu | 1024 | 5.85912 | 5.796 to 5.922 | 17.1% |
| FineWeb-Edu · ASCII | 289 | 5.66375 | 5.555 to 5.773 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 85.9% | 71.9% | 66.4% to 77.3% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 69.9% | 43.8% | 37.5% to 49.6% |
| deduction_location | intact | 128 | 91.4% | 82.8% | 75.8% to 89.1% |
| deduction_container | intact | 128 | 48.4% | 4.7% | 1.6% to 8.6% |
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
| Left to right | 1 | 1.40925 | 34.1 | 38.7 | 923.6 | 0.2% |
| Left to right | 8 | 1.40925 | 44.4 | 46.5 | 5717.4 | 0.1% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Maybe you are still learning Pepper. Maybe he will make friends, but before I say &quot; spe corner.&quot;
He closed his eyes and tried to play</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
