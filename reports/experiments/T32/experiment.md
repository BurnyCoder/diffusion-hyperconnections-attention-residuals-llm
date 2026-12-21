# T32 · AR · Direct hybrid · seed 43

Status **evaluated** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T32/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.96720 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include no_stream +3.54912, no_depth +0.80674, uniform +1.50305, identity +0.04159.

Held-out evaluation took 0.7 min. TinyStories loss was 1.43071 and FineWeb-Edu loss was 5.80179 nats per token. Both answers were correct for 60.5% of recall pairs and 35.9% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35025 | 4231.256 | 0.0% | 0.02 |
| 820 | 2.72110 | 15.197 | 43.8% | 2.23 |
| 1639 | 2.08627 | 8.055 | 51.2% | 4.45 |
| 2458 | 1.89180 | 6.631 | 53.9% | 6.66 |
| 3277 | 1.79094 | 5.995 | 55.8% | 8.87 |
| 4096 | 1.71053 | 5.532 | 57.6% | 11.09 |
| 4916 | 1.67189 | 5.322 | 58.1% | 13.34 |
| 5735 | 1.64520 | 5.182 | 57.9% | 15.56 |
| 6554 | 1.60632 | 4.984 | 59.2% | 17.78 |
| 7373 | 1.57959 | 4.853 | 59.6% | 20.00 |
| 8192 | 1.53450 | 4.639 | 60.2% | 22.22 |
| 9012 | 1.51473 | 4.548 | 60.8% | 24.44 |
| 9831 | 1.49566 | 4.462 | 60.7% | 26.65 |
| 10650 | 1.47027 | 4.350 | 61.6% | 28.89 |
| 11469 | 1.45215 | 4.272 | 62.2% | 31.10 |
| 12288 | 1.43482 | 4.199 | 62.6% | 33.32 |
| 13108 | 1.41054 | 4.098 | 63.0% | 35.54 |
| 13927 | 1.40319 | 4.068 | 62.5% | 37.76 |
| 14746 | 1.39510 | 4.035 | 63.6% | 39.99 |
| 15565 | 1.38990 | 4.014 | 63.3% | 42.22 |
| 16384 | 1.38306 | 3.987 | 63.3% | 44.44 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He saw a girl named Sue playing with some toys too. Tim liked the drum and the bird. They became friends and relaxed together in the

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T32) · [Recomputed validation and update counts](../../../results/T32/integrity.json) · [First-batch replay, exact match](../../../results/T32/hub-replay.json) · [Chat with T32](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T32) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.43071 | 1.407 to 1.454 | 62.3% |
| FineWeb-Edu | 1024 | 5.80179 | 5.742 to 5.862 | 17.3% |
| FineWeb-Edu · ASCII | 289 | 5.65009 | 5.543 to 5.757 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 80.3% | 60.5% | 54.7% to 66.4% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 66.8% | 35.9% | 30.1% to 41.8% |
| deduction_location | intact | 128 | 85.2% | 70.3% | 62.5% to 78.1% |
| deduction_container | intact | 128 | 48.4% | 1.6% | 0.0% to 3.9% |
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
| Left to right | 1 | 1.41142 | 54.5 | 57.3 | 583.9 | 0.2% |
| Left to right | 8 | 1.41142 | 71.1 | 77.1 | 3532.3 | 0.2% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Maybe he is a rare Peach of other animals. Maybe we can learn more about the zoo.&quot; He put the bone in his sack and tried to play</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
