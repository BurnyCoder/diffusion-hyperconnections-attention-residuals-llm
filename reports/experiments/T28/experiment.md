# T28 · AR · AttnRes · seed 43

Status **evaluated** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T28/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.92492 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +4.46412.

Held-out evaluation took 0.4 min. TinyStories loss was 1.44927 and FineWeb-Edu loss was 5.87020 nats per token. Both answers were correct for 69.5% of recall pairs and 40.6% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34158 | 4194.711 | 0.0% | 0.01 |
| 820 | 2.76452 | 15.871 | 43.1% | 1.17 |
| 1639 | 2.09602 | 8.134 | 50.8% | 2.32 |
| 2458 | 1.90598 | 6.726 | 54.3% | 3.49 |
| 3277 | 1.80625 | 6.088 | 55.8% | 4.66 |
| 4096 | 1.72888 | 5.634 | 57.7% | 5.83 |
| 4916 | 1.69713 | 5.458 | 58.0% | 7.00 |
| 5735 | 1.65694 | 5.243 | 58.5% | 8.17 |
| 6554 | 1.63136 | 5.111 | 58.9% | 9.34 |
| 7373 | 1.59737 | 4.940 | 59.8% | 10.51 |
| 8192 | 1.56257 | 4.771 | 60.4% | 11.68 |
| 9012 | 1.54195 | 4.674 | 59.8% | 12.85 |
| 9831 | 1.52912 | 4.614 | 60.4% | 14.03 |
| 10650 | 1.50427 | 4.501 | 61.2% | 15.20 |
| 11469 | 1.48618 | 4.420 | 61.5% | 16.37 |
| 12288 | 1.46585 | 4.331 | 61.7% | 17.53 |
| 13108 | 1.44343 | 4.235 | 62.2% | 18.70 |
| 13927 | 1.43358 | 4.194 | 62.6% | 19.87 |
| 14746 | 1.42787 | 4.170 | 62.5% | 21.04 |
| 15565 | 1.42156 | 4.144 | 62.7% | 22.21 |
| 16384 | 1.41666 | 4.123 | 62.8% | 23.38 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. They were not scared, and they lived happily ever after

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T28) · [Recomputed validation and update counts](../../../results/T28/integrity.json) · [First-batch replay, exact match](../../../results/T28/hub-replay.json) · [Chat with T28](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T28) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.44927 | 1.426 to 1.472 | 62.1% |
| FineWeb-Edu | 1024 | 5.87020 | 5.807 to 5.932 | 16.7% |
| FineWeb-Edu · ASCII | 289 | 5.71641 | 5.608 to 5.823 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 84.8% | 69.5% | 64.1% to 75.0% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 68.2% | 40.6% | 34.8% to 46.5% |
| deduction_location | intact | 128 | 87.5% | 75.0% | 67.2% to 82.8% |
| deduction_container | intact | 128 | 48.8% | 6.2% | 2.3% to 10.9% |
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
| Left to right | 1 | 1.43160 | 34.7 | 38.7 | 908.9 | 0.1% |
| Left to right | 8 | 1.43160 | 44.6 | 46.8 | 5714.7 | 0.2% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Maybe you can make Max a small bone to play with. Maybe we can try using this stick.&quot;
Mom crayon to Rex and bit him. Rex growl</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
