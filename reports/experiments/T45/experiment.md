# T45 · Block · MSAR · seed 43

Status **evaluated** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T45/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.49748 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +4.01103, copies +4.79226, average +3.60300.

Held-out evaluation took 1.8 min. TinyStories loss was 1.85965 and FineWeb-Edu loss was 6.25900 nats per token. Both answers were correct for 65.6% of recall pairs and 34.8% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 8 windows, accumulated 8 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33078 | 4149.650 | 0.0% | 0.06 |
| 820 | 3.61980 | 37.330 | 31.3% | 3.75 |
| 1639 | 2.91245 | 18.402 | 39.2% | 7.51 |
| 2458 | 2.61448 | 13.660 | 42.9% | 11.25 |
| 3277 | 2.41894 | 11.234 | 46.1% | 15.04 |
| 4096 | 2.30381 | 10.012 | 47.2% | 18.92 |
| 4916 | 2.23426 | 9.340 | 48.9% | 22.86 |
| 5735 | 2.17707 | 8.820 | 49.9% | 26.69 |
| 6554 | 2.13081 | 8.422 | 50.7% | 30.51 |
| 7373 | 2.09987 | 8.165 | 51.0% | 34.33 |
| 8192 | 2.03926 | 7.685 | 52.3% | 38.21 |
| 9012 | 2.00957 | 7.460 | 52.2% | 42.10 |
| 9831 | 1.98935 | 7.311 | 52.5% | 45.99 |
| 10650 | 1.94903 | 7.022 | 53.0% | 49.86 |
| 11469 | 1.92585 | 6.861 | 53.7% | 53.73 |
| 12288 | 1.90031 | 6.688 | 53.7% | 57.61 |
| 13108 | 1.88063 | 6.558 | 54.7% | 61.48 |
| 13927 | 1.85985 | 6.423 | 54.8% | 65.37 |
| 14746 | 1.84580 | 6.333 | 54.9% | 69.35 |
| 15565 | 1.83456 | 6.262 | 55.0% | 73.22 |
| 16384 | 1.83330 | 6.255 | 55.3% | 76.89 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum every day. The bird and Tim became good friends. And they lived happily ever after. And the unexpected day was not to be relaxed, the bird

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T45) · [Recomputed validation and update counts](../../../results/T45/integrity.json) · [First-batch replay, exact match](../../../results/T45/hub-replay.json) · [Chat with T45](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T45) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.85965 | 1.833 to 1.886 | 54.9% |
| FineWeb-Edu | 1024 | 6.25900 | 6.198 to 6.321 | 11.6% |
| FineWeb-Edu · ASCII | 289 | 6.05382 | 5.958 to 6.151 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 82.8% | 65.6% | 59.8% to 71.5% |
| recall | removed | 256 | 49.6% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 66.2% | 34.8% | 28.9% to 40.6% |
| deduction_location | intact | 128 | 83.2% | 66.4% | 57.8% to 74.2% |
| deduction_container | intact | 128 | 49.2% | 3.1% | 0.8% to 6.2% |
| deduction | removed | 256 | 49.2% | 0.0% | 0.0% to 0.0% |
| deduction_location | removed | 128 | 50.0% | 0.0% | 0.0% to 0.0% |
| deduction_container | removed | 128 | 48.4% | 0.0% | 0.0% to 0.0% |
| deduction | coin | 256 | 49.0% | 21.1% | 16.4% to 26.2% |
| deduction_location | coin | 128 | 48.0% | 18.8% | 12.5% to 25.8% |
| deduction_container | coin | 128 | 50.0% | 23.4% | 16.4% to 31.2% |

### Generation

Loss uses the fixed timing subset of reference continuations. Latencies cover a full batch. Repeat measures the share of four-token spans already seen in the same continuation.

| Rule | Batch | Loss | p50 ms | p90 ms | Tokens/s | Repeat |
| --- | --- | --- | --- | --- | --- | --- |
| Left to right | 1 | 1.81026 | 60.5 | 64.5 | 524.3 | 0.1% |
| Left to right | 8 | 1.81026 | 69.0 | 71.3 | 3688.0 | 0.2% |
| Confidence × 1 | 1 | 1.84425 | 64.9 | 69.9 | 487.5 | 0.2% |
| Confidence × 1 | 8 | 1.84425 | 75.4 | 81.2 | 3358.2 | 0.2% |
| Confidence × 4 | 1 | 2.73635 | 21.0 | 22.8 | 1531.5 | 0.0% |
| Confidence × 4 | 8 | 2.73635 | 27.8 | 30.0 | 9382.6 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Maybe you are still different from animals, but you are different to get you there. Some photos are expensive to take people from many,&quot; Lily said</pre>

**Confidence × 1**

<pre> &quot;Go away, Lily. And Pepper is calledowed have to get you. I want to search to steer to your teacher and daddy.&quot;
Lily</pre>

**Confidence × 4**

<pre> &quot;Why know you dogs are. He can&#x27;t find a bone. I want a bend value with me.&quot;, his smiled from the coins from his mom</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
