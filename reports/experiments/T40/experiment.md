# T40 · AR · MSAR · seed 29

Status **evaluated** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T40/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.93076 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +3.62987, copies +4.59699, average +2.02604.

Held-out evaluation took 0.6 min. TinyStories loss was 1.42835 and FineWeb-Edu loss was 5.70616 nats per token. Both answers were correct for 81.6% of recall pairs and 40.6% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.32564 | 4128.383 | 0.0% | 0.04 |
| 820 | 2.72820 | 15.305 | 44.0% | 1.92 |
| 1639 | 2.07397 | 7.956 | 52.3% | 3.80 |
| 2458 | 1.87134 | 6.497 | 55.4% | 5.69 |
| 3277 | 1.77833 | 5.920 | 57.1% | 7.58 |
| 4096 | 1.70844 | 5.520 | 57.5% | 9.48 |
| 4916 | 1.66639 | 5.293 | 58.3% | 11.38 |
| 5735 | 1.63256 | 5.117 | 59.1% | 13.27 |
| 6554 | 1.58960 | 4.902 | 59.1% | 15.17 |
| 7373 | 1.56585 | 4.787 | 59.9% | 17.07 |
| 8192 | 1.54863 | 4.705 | 60.3% | 18.96 |
| 9012 | 1.51748 | 4.561 | 60.9% | 20.86 |
| 9831 | 1.49170 | 4.445 | 61.2% | 22.76 |
| 10650 | 1.48128 | 4.399 | 61.9% | 24.66 |
| 11469 | 1.45603 | 4.289 | 62.1% | 26.56 |
| 12288 | 1.44443 | 4.239 | 62.7% | 28.46 |
| 13108 | 1.42168 | 4.144 | 62.8% | 30.36 |
| 13927 | 1.41731 | 4.126 | 62.8% | 32.26 |
| 14746 | 1.40998 | 4.096 | 63.2% | 34.16 |
| 15565 | 1.39832 | 4.048 | 63.5% | 36.06 |
| 16384 | 1.39488 | 4.035 | 63.2% | 37.96 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had lots of fun. And the bird learned that even if it was

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T40) · [Recomputed validation and update counts](../../../results/T40/integrity.json) · [First-batch replay, exact match](../../../results/T40/hub-replay.json) · [Chat with T40](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T40) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.42835 | 1.405 to 1.451 | 62.4% |
| FineWeb-Edu | 1024 | 5.70616 | 5.646 to 5.766 | 18.2% |
| FineWeb-Edu · ASCII | 289 | 5.56171 | 5.453 to 5.672 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 90.8% | 81.6% | 77.0% to 86.3% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 68.9% | 40.6% | 34.4% to 46.5% |
| deduction_location | intact | 128 | 87.5% | 75.0% | 67.2% to 82.0% |
| deduction_container | intact | 128 | 50.4% | 6.2% | 2.3% to 10.9% |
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
| Left to right | 1 | 1.39269 | 42.3 | 45.1 | 753.0 | 0.2% |
| Left to right | 8 | 1.39269 | 62.7 | 69.6 | 4002.5 | 0.2% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Maybe Rex is still a Peach of you. There is a bird. Don&#x27;t worry, Lily, and crayon to me. You can use one of</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
