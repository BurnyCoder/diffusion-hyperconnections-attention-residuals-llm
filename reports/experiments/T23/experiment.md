# T23 · Block · AttnRes · seed 29

Status **evaluated** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T23/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.50216 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +5.48097.

Held-out evaluation took 1.4 min. TinyStories loss was 1.85263 and FineWeb-Edu loss was 6.07130 nats per token. Both answers were correct for 78.5% of recall pairs and 40.6% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.32637 | 4131.393 | 0.0% | 0.03 |
| 820 | 3.58330 | 35.992 | 31.2% | 2.42 |
| 1639 | 2.85735 | 17.415 | 39.8% | 4.81 |
| 2458 | 2.56751 | 13.033 | 43.6% | 7.20 |
| 3277 | 2.40931 | 11.126 | 45.8% | 9.60 |
| 4096 | 2.29659 | 9.940 | 47.2% | 12.00 |
| 4916 | 2.24322 | 9.424 | 48.1% | 14.40 |
| 5735 | 2.17648 | 8.815 | 49.4% | 16.80 |
| 6554 | 2.11516 | 8.291 | 50.2% | 19.20 |
| 7373 | 2.08010 | 8.005 | 51.0% | 21.60 |
| 8192 | 2.04039 | 7.694 | 51.8% | 23.99 |
| 9012 | 2.01363 | 7.490 | 52.0% | 26.40 |
| 9831 | 1.97067 | 7.176 | 53.3% | 28.80 |
| 10650 | 1.94453 | 6.990 | 53.7% | 31.20 |
| 11469 | 1.91428 | 6.782 | 53.8% | 33.59 |
| 12288 | 1.89974 | 6.684 | 54.2% | 35.99 |
| 13108 | 1.86897 | 6.482 | 54.6% | 38.39 |
| 13927 | 1.85558 | 6.395 | 54.7% | 40.79 |
| 14746 | 1.84207 | 6.310 | 54.9% | 43.19 |
| 15565 | 1.83467 | 6.263 | 55.2% | 45.60 |
| 16384 | 1.82421 | 6.198 | 55.3% | 48.00 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum every day. They were the best of friends. And every day, Tim was always playing with the drum when he went to his music. And the moral

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T23) · [Recomputed validation and update counts](../../../results/T23/integrity.json) · [First-batch replay, exact match](../../../results/T23/hub-replay.json) · [Chat with T23](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T23) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.85263 | 1.826 to 1.878 | 54.7% |
| FineWeb-Edu | 1024 | 6.07130 | 6.015 to 6.127 | 13.0% |
| FineWeb-Edu · ASCII | 289 | 5.90233 | 5.811 to 5.993 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 89.3% | 78.5% | 73.4% to 83.2% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 69.3% | 40.6% | 34.8% to 46.5% |
| deduction_location | intact | 128 | 90.2% | 80.5% | 73.4% to 86.7% |
| deduction_container | intact | 128 | 48.4% | 0.8% | 0.0% to 2.3% |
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
| Left to right | 1 | 1.80615 | 43.9 | 52.2 | 701.5 | 0.2% |
| Left to right | 8 | 1.80615 | 56.7 | 61.8 | 4464.5 | 0.1% |
| Confidence × 1 | 1 | 1.85094 | 51.4 | 59.1 | 610.3 | 0.3% |
| Confidence × 1 | 8 | 1.85094 | 63.1 | 68.8 | 4045.5 | 0.2% |
| Confidence × 4 | 1 | 2.73878 | 16.0 | 20.1 | 1909.6 | 0.0% |
| Confidence × 4 | 8 | 2.73878 | 22.1 | 23.9 | 11893.4 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here you go. You can keep chunk andowed. You can learn a new one. It is special crayon.&quot;
He bit Lily a pen.</pre>

**Confidence × 1**

<pre> &quot;Go away, Lily. Pe parties are not have allowed to get angry or worse. We are greedy. This is not very nice and</pre>

**Confidence × 4**

<pre> &quot;id&#x27;s find a big away. Dad will help angry look Maybe I a bone bone value.&quot; He&quot;. hisunaies not you?&quot; ashamed, Ben</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
