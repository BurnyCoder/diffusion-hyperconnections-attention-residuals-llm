# T04 · AR · AttnRes · seed 17

Status **evaluated** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T04/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.92511 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +4.40523.

Held-out evaluation took 0.5 min. TinyStories loss was 1.44591 and FineWeb-Edu loss was 5.81110 nats per token. Both answers were correct for 66.8% of recall pairs and 39.1% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33873 | 4182.782 | 0.0% | 0.01 |
| 820 | 2.73629 | 15.430 | 43.0% | 1.20 |
| 1639 | 2.07055 | 7.929 | 52.0% | 2.40 |
| 2458 | 1.87987 | 6.553 | 54.5% | 3.60 |
| 3277 | 1.79669 | 6.030 | 55.6% | 4.82 |
| 4096 | 1.73024 | 5.642 | 56.9% | 6.02 |
| 4916 | 1.68748 | 5.406 | 57.5% | 7.22 |
| 5735 | 1.64338 | 5.173 | 58.7% | 8.44 |
| 6554 | 1.61060 | 5.006 | 59.0% | 9.64 |
| 7373 | 1.59596 | 4.933 | 59.4% | 10.84 |
| 8192 | 1.56611 | 4.788 | 60.0% | 12.05 |
| 9012 | 1.54222 | 4.675 | 60.7% | 13.26 |
| 9831 | 1.51294 | 4.540 | 60.9% | 14.47 |
| 10650 | 1.49437 | 4.457 | 61.6% | 15.68 |
| 11469 | 1.47447 | 4.369 | 61.6% | 16.89 |
| 12288 | 1.45186 | 4.271 | 62.1% | 18.10 |
| 13108 | 1.44363 | 4.236 | 62.2% | 19.32 |
| 13927 | 1.43098 | 4.183 | 62.6% | 20.53 |
| 14746 | 1.42203 | 4.146 | 62.6% | 21.73 |
| 15565 | 1.41429 | 4.114 | 62.7% | 22.93 |
| 16384 | 1.41362 | 4.111 | 62.6% | 24.13 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had lots of fun. And they were always honest friends, knowing they

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T04) · [Recomputed validation and update counts](../../../results/T04/integrity.json) · [First-batch replay, exact match](../../../results/T04/hub-replay.json) · [Chat with T04](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T04) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.44591 | 1.422 to 1.469 | 62.1% |
| FineWeb-Edu | 1024 | 5.81110 | 5.752 to 5.871 | 16.9% |
| FineWeb-Edu · ASCII | 289 | 5.66752 | 5.562 to 5.773 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 83.4% | 66.8% | 60.9% to 72.7% |
| recall | removed | 256 | 49.6% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 68.0% | 39.1% | 33.2% to 44.9% |
| deduction_location | intact | 128 | 86.3% | 72.7% | 64.8% to 80.5% |
| deduction_container | intact | 128 | 49.6% | 5.5% | 1.6% to 9.4% |
| deduction | removed | 256 | 49.6% | 0.0% | 0.0% to 0.0% |
| deduction_location | removed | 128 | 50.0% | 0.0% | 0.0% to 0.0% |
| deduction_container | removed | 128 | 49.2% | 0.0% | 0.0% to 0.0% |
| deduction | coin | 256 | 49.0% | 21.1% | 16.4% to 26.2% |
| deduction_location | coin | 128 | 48.0% | 18.8% | 12.5% to 25.8% |
| deduction_container | coin | 128 | 50.0% | 23.4% | 16.4% to 31.2% |

### Generation

Loss uses the fixed timing subset of reference continuations. Latencies cover a full batch. Repeat measures the share of four-token spans already seen in the same continuation.

| Rule | Batch | Loss | p50 ms | p90 ms | Tokens/s | Repeat |
| --- | --- | --- | --- | --- | --- | --- |
| Left to right | 1 | 1.41634 | 36.8 | 42.7 | 862.1 | 0.2% |
| Left to right | 8 | 1.41634 | 45.7 | 49.5 | 5518.9 | 0.2% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Maybe you cannot make me a bone. Maybe we can ask Mr. Whiskers before using one.Maybe he can crayon the bone again.&quot;
Tim was sorry</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
