# T03 · Masked · Standard · seed 17

Status **evaluated** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T03/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.29911 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Held-out evaluation took 1.1 min. TinyStories loss was 2.08660 and FineWeb-Edu loss was 6.48015 nats per token. Both answers were correct for 57.4% of recall pairs and 34.4% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33798 | 4179.657 | 0.0% | 0.03 |
| 820 | 3.80562 | 44.953 | 28.7% | 0.69 |
| 1639 | 3.23908 | 25.510 | 33.8% | 1.36 |
| 2458 | 2.93850 | 18.888 | 38.0% | 2.04 |
| 3277 | 2.77605 | 16.056 | 39.9% | 2.71 |
| 4096 | 2.63539 | 13.949 | 42.5% | 3.39 |
| 4916 | 2.52932 | 12.545 | 44.1% | 4.06 |
| 5735 | 2.46634 | 11.779 | 44.6% | 4.72 |
| 6554 | 2.41098 | 11.145 | 45.7% | 5.37 |
| 7373 | 2.36225 | 10.615 | 46.0% | 6.02 |
| 8192 | 2.30589 | 10.033 | 47.7% | 6.67 |
| 9012 | 2.25920 | 9.575 | 48.0% | 7.34 |
| 9831 | 2.21843 | 9.193 | 48.8% | 8.00 |
| 10650 | 2.18582 | 8.898 | 49.3% | 8.66 |
| 11469 | 2.16803 | 8.741 | 49.5% | 9.33 |
| 12288 | 2.12668 | 8.387 | 50.5% | 9.98 |
| 13108 | 2.10273 | 8.189 | 51.3% | 10.66 |
| 13927 | 2.08362 | 8.034 | 50.9% | 11.32 |
| 14746 | 2.07124 | 7.935 | 51.4% | 11.98 |
| 15565 | 2.04935 | 7.763 | 52.0% | 12.64 |
| 16384 | 2.03888 | 7.682 | 52.3% | 13.30 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim could listen to the bird, and he couldn&#x27;t listen to his friends. The bird learned that even if the same

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T03) · [Recomputed validation and update counts](../../../results/T03/integrity.json) · [First-batch replay, exact match](../../../results/T03/hub-replay.json) · [Chat with T03](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T03) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 2.08660 | 2.060 to 2.113 | 50.9% |
| FineWeb-Edu | 1024 | 6.48015 | 6.419 to 6.541 | 10.7% |
| FineWeb-Edu · ASCII | 289 | 6.25892 | 6.162 to 6.355 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 78.7% | 57.4% | 51.6% to 63.3% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 67.0% | 34.4% | 28.5% to 40.2% |
| deduction_location | intact | 128 | 83.6% | 67.2% | 59.4% to 75.0% |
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
| Left to right | 1 | 2.02789 | 25.0 | 26.4 | 1271.4 | 0.2% |
| Left to right | 8 | 2.02789 | 53.0 | 56.1 | 4781.4 | 0.1% |
| Confidence × 1 | 1 | 2.05002 | 35.7 | 39.2 | 885.0 | 0.1% |
| Confidence × 1 | 8 | 2.05002 | 63.9 | 67.2 | 4005.9 | 0.1% |
| Confidence × 4 | 1 | 2.88163 | 9.3 | 10.9 | 3384.1 | 0.0% |
| Confidence × 4 | 8 | 2.88163 | 16.3 | 17.7 | 15593.6 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Maybe you are a different Pepper friend. Let&#x27;s ask our secret. So, Lily and Ben went to the museum and asked their mom.
But</pre>

**Confidence × 1**

<pre> &quot;Let&#x27;s go get a Peue from the have. No dears. Don&#x27;t want to do crayon. It can be happy.&quot; Mom said.
</pre>

**Confidence × 4**

<pre> &quot;id&#x27;s order me something. Maybe can&#x27;t talk.&quot;
She to a shop. and says, &quot;I can talk Pe elderly. solduna you Go</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
