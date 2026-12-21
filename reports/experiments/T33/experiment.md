# T33 · Block · Direct hybrid · seed 43

Status **evaluated** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T33/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.54628 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include no_stream +2.80284, no_depth +1.03923, uniform +1.90665, identity +0.06644.

Held-out evaluation took 2.1 min. TinyStories loss was 1.83959 and FineWeb-Edu loss was 6.14096 nats per token. Both answers were correct for 82.8% of recall pairs and 41.4% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35236 | 4240.158 | 0.0% | 0.04 |
| 820 | 3.52810 | 34.059 | 32.8% | 4.49 |
| 1639 | 2.85737 | 17.416 | 39.7% | 9.08 |
| 2458 | 2.57116 | 13.081 | 43.8% | 13.72 |
| 3277 | 2.39883 | 11.010 | 46.2% | 18.33 |
| 4096 | 2.29715 | 9.946 | 47.2% | 23.08 |
| 4916 | 2.22228 | 9.228 | 48.7% | 27.91 |
| 5735 | 2.17012 | 8.759 | 49.8% | 32.71 |
| 6554 | 2.10866 | 8.237 | 50.6% | 37.49 |
| 7373 | 2.07164 | 7.938 | 51.5% | 42.22 |
| 8192 | 2.02369 | 7.566 | 52.0% | 46.88 |
| 9012 | 1.98770 | 7.299 | 52.3% | 51.51 |
| 9831 | 1.95973 | 7.097 | 53.5% | 56.12 |
| 10650 | 1.92244 | 6.838 | 53.5% | 60.73 |
| 11469 | 1.90979 | 6.752 | 53.4% | 65.38 |
| 12288 | 1.88323 | 6.575 | 54.1% | 70.01 |
| 13108 | 1.85825 | 6.412 | 54.9% | 74.64 |
| 13927 | 1.83764 | 6.282 | 54.9% | 79.27 |
| 14746 | 1.82383 | 6.196 | 55.2% | 83.90 |
| 15565 | 1.80938 | 6.107 | 55.4% | 88.62 |
| 16384 | 1.80608 | 6.087 | 55.7% | 93.29 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they were both very happy. The moral of the story is that if you don

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T33) · [Recomputed validation and update counts](../../../results/T33/integrity.json) · [First-batch replay, exact match](../../../results/T33/hub-replay.json) · [Chat with T33](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T33) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.83959 | 1.813 to 1.865 | 55.1% |
| FineWeb-Edu | 1024 | 6.14096 | 6.084 to 6.198 | 12.4% |
| FineWeb-Edu · ASCII | 289 | 5.94535 | 5.851 to 6.038 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 91.4% | 82.8% | 77.7% to 87.1% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 70.5% | 41.4% | 35.5% to 47.3% |
| deduction_location | intact | 128 | 90.6% | 81.2% | 74.2% to 87.5% |
| deduction_container | intact | 128 | 50.4% | 1.6% | 0.0% to 3.9% |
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
| Left to right | 1 | 1.80126 | 71.4 | 74.9 | 445.1 | 0.2% |
| Left to right | 8 | 1.80126 | 84.7 | 90.7 | 2969.9 | 0.2% |
| Confidence × 1 | 1 | 1.86160 | 79.3 | 83.0 | 400.8 | 0.2% |
| Confidence × 1 | 8 | 1.86160 | 92.4 | 96.8 | 2743.2 | 0.1% |
| Confidence × 4 | 1 | 2.78586 | 24.0 | 26.1 | 1318.2 | 0.0% |
| Confidence × 4 | 8 | 2.78586 | 30.7 | 34.6 | 8101.3 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Do you want a bone? Go inside have aowed. A secret is important from this zoo.&quot;
Lily nodded. She said, &quot;Okay, I</pre>

**Confidence × 1**

<pre> &quot;Go away, Lily. Pearsies are have to see you. Goodbye, Lily. I will come back later!&quot;
Lily smiled and followed</pre>

**Confidence × 4**

<pre> &quot;Please Anna has no me paid. Why will we put to me a sh of with value?&quot;?&quot; ashamedHis mom said, &quot;No. I you</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
