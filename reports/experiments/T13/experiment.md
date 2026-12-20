# T13 · Masked · Direct hybrid · seed 29

Status **evaluated** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T13/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.33566 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include no_stream +6.38156, no_depth +1.66133, uniform +2.25254, identity +0.05266. Swapped minus matched role-gate loss was +0.13044 nats per masked token.

Held-out evaluation took 2.9 min. TinyStories loss was 2.04674 and FineWeb-Edu loss was 6.24155 nats per token. Both answers were correct for 72.3% of recall pairs and 44.1% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34180 | 4195.626 | 0.0% | 0.10 |
| 820 | 3.82502 | 45.834 | 28.6% | 2.36 |
| 1639 | 3.16545 | 23.699 | 35.3% | 4.63 |
| 2458 | 2.86493 | 17.548 | 39.0% | 6.89 |
| 3277 | 2.68633 | 14.678 | 41.1% | 9.17 |
| 4096 | 2.57457 | 13.126 | 43.0% | 11.44 |
| 4916 | 2.47927 | 11.933 | 44.0% | 13.72 |
| 5735 | 2.41514 | 11.191 | 45.3% | 16.00 |
| 6554 | 2.34797 | 10.464 | 46.9% | 18.27 |
| 7373 | 2.28709 | 9.846 | 47.5% | 20.55 |
| 8192 | 2.27001 | 9.679 | 47.9% | 22.83 |
| 9012 | 2.22244 | 9.230 | 48.5% | 25.11 |
| 9831 | 2.17470 | 8.800 | 49.3% | 27.38 |
| 10650 | 2.14462 | 8.539 | 49.7% | 29.66 |
| 11469 | 2.10513 | 8.208 | 50.3% | 31.93 |
| 12288 | 2.09334 | 8.112 | 51.0% | 34.21 |
| 13108 | 2.06260 | 7.866 | 51.4% | 36.50 |
| 13927 | 2.03962 | 7.688 | 51.8% | 38.77 |
| 14746 | 2.02712 | 7.592 | 52.2% | 41.05 |
| 15565 | 2.01234 | 7.481 | 52.5% | 43.32 |
| 16384 | 2.00614 | 7.435 | 52.6% | 45.60 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum every day. He forgot the language and went outside to play, and he told him that the drum was not not to tell something. Tim wished he

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T13) · [Recomputed validation and update counts](../../../results/T13/integrity.json) · [First-batch replay, exact match](../../../results/T13/hub-replay.json) · [Chat with T13](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T13) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 2.04674 | 2.020 to 2.072 | 51.3% |
| FineWeb-Edu | 1024 | 6.24155 | 6.186 to 6.297 | 10.9% |
| FineWeb-Edu · ASCII | 289 | 6.06905 | 5.981 to 6.157 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 86.1% | 72.3% | 66.8% to 77.7% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 70.1% | 44.1% | 38.3% to 50.4% |
| deduction_location | intact | 128 | 90.2% | 80.5% | 73.4% to 87.5% |
| deduction_container | intact | 128 | 50.0% | 7.8% | 3.9% to 12.5% |
| deduction | removed | 256 | 49.6% | 0.0% | 0.0% to 0.0% |
| deduction_location | removed | 128 | 49.6% | 0.0% | 0.0% to 0.0% |
| deduction_container | removed | 128 | 49.6% | 0.0% | 0.0% to 0.0% |
| deduction | coin | 256 | 49.0% | 21.1% | 16.4% to 26.2% |
| deduction_location | coin | 128 | 48.0% | 18.8% | 12.5% to 25.8% |
| deduction_container | coin | 128 | 50.0% | 23.4% | 16.4% to 31.2% |

### Generation

Loss uses the fixed timing subset of reference continuations. Latencies cover a full batch. Repeat measures the share of four-token spans already seen in the same continuation.

| Rule | Batch | Loss | p50 ms | p90 ms | Tokens/s | Repeat |
| --- | --- | --- | --- | --- | --- | --- |
| Left to right | 1 | 1.99639 | 61.8 | 63.3 | 516.2 | 0.2% |
| Left to right | 8 | 1.99639 | 170.7 | 184.7 | 1476.4 | 0.2% |
| Confidence × 1 | 1 | 2.01495 | 73.2 | 76.3 | 435.9 | 0.1% |
| Confidence × 1 | 8 | 2.01495 | 180.4 | 193.4 | 1408.4 | 0.1% |
| Confidence × 4 | 1 | 2.87048 | 18.3 | 20.7 | 1716.5 | 0.0% |
| Confidence × 4 | 8 | 2.87048 | 45.3 | 49.7 | 5563.7 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here, we can do Peones to have a bone for us, but first please if you want to use crayon to make people happy and nice.&quot;
</pre>

**Confidence × 1**

<pre> &quot;Let&#x27;s order a bone from the museum have to beatowed, but I cannot take one.&quot;
Lily crayoned the bone very high and opened it</pre>

**Confidence × 4**

<pre> &quot;id Anna away me? auna you mine. She said, &quot;You have a Pe.&quot; Go teeth, ashamed. to hug.
She hugged and</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
