# T24 · Block · mHC · seed 29

Status **evaluated** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T24/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.53998 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +0.89881.

Held-out evaluation took 1.8 min. TinyStories loss was 1.83712 and FineWeb-Edu loss was 6.10231 nats per token. Both answers were correct for 78.5% of recall pairs and 35.9% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34012 | 4188.588 | 0.0% | 0.03 |
| 820 | 3.53739 | 34.377 | 32.1% | 3.25 |
| 1639 | 2.86858 | 17.612 | 39.9% | 6.49 |
| 2458 | 2.58089 | 13.209 | 43.7% | 9.73 |
| 3277 | 2.40146 | 11.039 | 45.8% | 12.97 |
| 4096 | 2.26313 | 9.613 | 48.0% | 16.21 |
| 4916 | 2.20451 | 9.066 | 49.3% | 19.45 |
| 5735 | 2.14968 | 8.582 | 50.0% | 22.73 |
| 6554 | 2.10296 | 8.190 | 50.7% | 25.99 |
| 7373 | 2.04369 | 7.719 | 51.7% | 29.27 |
| 8192 | 2.00088 | 7.396 | 52.8% | 32.55 |
| 9012 | 1.98135 | 7.253 | 53.1% | 35.84 |
| 9831 | 1.94886 | 7.021 | 53.6% | 39.12 |
| 10650 | 1.91919 | 6.815 | 54.6% | 42.47 |
| 11469 | 1.89092 | 6.625 | 54.5% | 45.83 |
| 12288 | 1.86980 | 6.487 | 54.6% | 49.20 |
| 13108 | 1.84305 | 6.316 | 55.7% | 52.55 |
| 13927 | 1.83201 | 6.246 | 55.2% | 55.87 |
| 14746 | 1.82262 | 6.188 | 55.6% | 59.16 |
| 15565 | 1.80967 | 6.108 | 56.0% | 62.43 |
| 16384 | 1.80014 | 6.050 | 55.9% | 65.70 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. They were not not to tell each other&#x27;s name,

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T24) · [Recomputed validation and update counts](../../../results/T24/integrity.json) · [First-batch replay, exact match](../../../results/T24/hub-replay.json) · [Chat with T24](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T24) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.83712 | 1.811 to 1.863 | 54.9% |
| FineWeb-Edu | 1024 | 6.10231 | 6.047 to 6.159 | 12.1% |
| FineWeb-Edu · ASCII | 289 | 5.90062 | 5.811 to 5.989 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 89.3% | 78.5% | 73.4% to 83.2% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 67.2% | 35.9% | 30.1% to 41.8% |
| deduction_location | intact | 128 | 85.2% | 70.3% | 62.5% to 78.1% |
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
| Left to right | 1 | 1.80512 | 59.6 | 66.2 | 527.8 | 0.3% |
| Left to right | 8 | 1.80512 | 72.4 | 79.8 | 3444.0 | 0.1% |
| Confidence × 1 | 1 | 1.84356 | 66.6 | 74.7 | 469.6 | 0.1% |
| Confidence × 1 | 8 | 1.84356 | 80.6 | 89.3 | 3119.0 | 0.1% |
| Confidence × 4 | 1 | 2.74315 | 20.2 | 23.4 | 1528.3 | 0.0% |
| Confidence × 4 | 8 | 2.74315 | 25.4 | 27.1 | 10003.4 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Somese are different. Go to have a treasure. Maybe they can be happy and healthy.&quot;
Mom crayon shrugged again. She said, &quot;</pre>

**Confidence × 1**

<pre> &quot;SNways make Pe quest. Go home to have fun. Then we can learn about the search and one later.&quot;
Lily did not listen. She</pre>

**Confidence × 4**

<pre> &quot;Max&#x27;s help you order Sparing his toy. a way to a says we you value something else else. He will repl him or food, and sh</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
