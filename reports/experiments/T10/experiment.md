# T10 · Block · Standard · seed 17

Status **evaluated** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T10/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.52783 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Held-out evaluation took 1.2 min. TinyStories loss was 1.87074 and FineWeb-Edu loss was 6.16243 nats per token. Both answers were correct for 55.1% of recall pairs and 30.1% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.36231 | 4282.561 | 0.0% | 0.02 |
| 820 | 3.50871 | 33.405 | 32.7% | 1.08 |
| 1639 | 2.93048 | 18.737 | 38.0% | 2.15 |
| 2458 | 2.63189 | 13.900 | 43.0% | 3.24 |
| 3277 | 2.46773 | 11.796 | 45.0% | 4.34 |
| 4096 | 2.34779 | 10.462 | 47.2% | 5.44 |
| 4916 | 2.25462 | 9.532 | 48.6% | 6.53 |
| 5735 | 2.20553 | 9.075 | 48.8% | 7.64 |
| 6554 | 2.15684 | 8.644 | 49.8% | 8.76 |
| 7373 | 2.10518 | 8.209 | 50.7% | 9.91 |
| 8192 | 2.07626 | 7.975 | 51.4% | 11.11 |
| 9012 | 2.02655 | 7.588 | 52.2% | 12.32 |
| 9831 | 1.99379 | 7.343 | 52.6% | 13.43 |
| 10650 | 1.96378 | 7.126 | 53.6% | 14.60 |
| 11469 | 1.93683 | 6.937 | 53.7% | 15.70 |
| 12288 | 1.90461 | 6.717 | 54.3% | 16.77 |
| 13108 | 1.88543 | 6.589 | 54.3% | 17.86 |
| 13927 | 1.86841 | 6.478 | 54.8% | 18.94 |
| 14746 | 1.84986 | 6.359 | 55.0% | 20.01 |
| 15565 | 1.83379 | 6.258 | 55.4% | 21.06 |
| 16384 | 1.83447 | 6.262 | 55.4% | 22.10 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum every day. He forgot the language and the bird played hisoys about the drum. Tim took the drum and played it for a while, but

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T10) · [Recomputed validation and update counts](../../../results/T10/integrity.json) · [First-batch replay, exact match](../../../results/T10/hub-replay.json) · [Chat with T10](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T10) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.87074 | 1.844 to 1.897 | 54.7% |
| FineWeb-Edu | 1024 | 6.16243 | 6.107 to 6.218 | 11.6% |
| FineWeb-Edu · ASCII | 289 | 5.96946 | 5.882 to 6.059 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 77.5% | 55.1% | 48.8% to 60.9% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 63.7% | 30.1% | 24.6% to 35.9% |
| deduction_location | intact | 128 | 78.9% | 57.8% | 49.2% to 66.4% |
| deduction_container | intact | 128 | 48.4% | 2.3% | 0.0% to 5.5% |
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
| Left to right | 1 | 1.84379 | 41.2 | 47.6 | 771.6 | 0.1% |
| Left to right | 8 | 1.84379 | 46.6 | 50.4 | 5465.6 | 0.2% |
| Confidence × 1 | 1 | 1.86291 | 48.6 | 58.9 | 642.8 | 0.2% |
| Confidence × 1 | 8 | 1.86291 | 54.7 | 65.3 | 4565.3 | 0.2% |
| Confidence × 4 | 1 | 2.78763 | 14.5 | 17.8 | 2134.5 | 0.0% |
| Confidence × 4 | 8 | 2.78763 | 20.0 | 26.2 | 12473.7 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here you go. Le Pepper ch have a bone. You can learn more about being good.&quot;
Lily crayoned Rex again and said, &quot;Thank</pre>

**Confidence × 1**

<pre> &quot;Let&#x27;s ask the Pe for Max. I make aowed to learn, or I want to find a special toy to play with you.&quot;
Lily smiled</pre>

**Confidence × 4**

<pre> &quot;Letid you me a bone. He want to talk about youLily says. He is ashamed. He knows his value, not collected all it</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
