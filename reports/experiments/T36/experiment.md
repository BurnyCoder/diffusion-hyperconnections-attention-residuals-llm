# T36 · Block · mHC · seed 43

Status **evaluated** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T36/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.55104 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +1.16277.

Held-out evaluation took 1.9 min. TinyStories loss was 1.82928 and FineWeb-Edu loss was 6.19225 nats per token. Both answers were correct for 66.0% of recall pairs and 33.2% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35228 | 4239.826 | 0.0% | 0.03 |
| 820 | 3.53912 | 34.437 | 32.0% | 3.36 |
| 1639 | 2.88309 | 17.869 | 39.6% | 6.72 |
| 2458 | 2.58477 | 13.260 | 43.2% | 10.09 |
| 3277 | 2.40332 | 11.060 | 46.3% | 13.44 |
| 4096 | 2.29205 | 9.895 | 47.6% | 16.76 |
| 4916 | 2.22478 | 9.251 | 48.3% | 20.09 |
| 5735 | 2.16278 | 8.695 | 49.7% | 23.41 |
| 6554 | 2.10131 | 8.177 | 50.6% | 26.73 |
| 7373 | 2.06815 | 7.910 | 51.3% | 30.04 |
| 8192 | 2.01614 | 7.509 | 52.1% | 33.39 |
| 9012 | 1.98567 | 7.284 | 52.5% | 36.71 |
| 9831 | 1.95691 | 7.077 | 53.3% | 40.06 |
| 10650 | 1.90845 | 6.743 | 53.9% | 43.42 |
| 11469 | 1.89290 | 6.639 | 54.0% | 46.78 |
| 12288 | 1.86605 | 6.463 | 54.4% | 50.12 |
| 13108 | 1.84407 | 6.322 | 55.4% | 53.47 |
| 13927 | 1.83383 | 6.258 | 55.5% | 56.83 |
| 14746 | 1.81663 | 6.151 | 55.8% | 60.15 |
| 15565 | 1.80620 | 6.087 | 56.1% | 63.49 |
| 16384 | 1.80123 | 6.057 | 56.2% | 66.81 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they always played together. They were not scared anymore, and they were the best

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T36) · [Recomputed validation and update counts](../../../results/T36/integrity.json) · [First-batch replay, exact match](../../../results/T36/hub-replay.json) · [Chat with T36](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T36) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.82928 | 1.803 to 1.855 | 55.2% |
| FineWeb-Edu | 1024 | 6.19225 | 6.135 to 6.251 | 11.8% |
| FineWeb-Edu · ASCII | 289 | 5.99191 | 5.896 to 6.086 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 83.0% | 66.0% | 60.2% to 71.9% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 65.8% | 33.2% | 27.7% to 39.1% |
| deduction_location | intact | 128 | 82.4% | 64.8% | 56.2% to 73.4% |
| deduction_container | intact | 128 | 49.2% | 1.6% | 0.0% to 3.9% |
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
| Left to right | 1 | 1.79180 | 63.0 | 66.8 | 505.3 | 0.2% |
| Left to right | 8 | 1.79180 | 80.2 | 83.8 | 3184.3 | 0.1% |
| Confidence × 1 | 1 | 1.83445 | 73.8 | 80.2 | 434.9 | 0.2% |
| Confidence × 1 | 8 | 1.83445 | 81.1 | 85.5 | 3125.3 | 0.1% |
| Confidence × 4 | 1 | 2.75927 | 20.6 | 23.1 | 1522.1 | 0.0% |
| Confidence × 4 | 8 | 2.75927 | 26.9 | 29.4 | 9503.9 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Let&#x27;s go find a Pepper bone to give you. Maybe we can find a one. It will make a picture.&quot; Mom smiled and said, &quot;</pre>

**Confidence × 1**

<pre> &quot;Let&#x27;s make a bone for Mom. I have a surprise for you. Will you please help me?&quot;
Lily ran to Rex and gave him one.</pre>

**Confidence × 4**

<pre> &quot;id you want a me away. Why want we sometimes to a I? You have many food and sold value your adieso you.&quot; Lily ashamed Ben</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
