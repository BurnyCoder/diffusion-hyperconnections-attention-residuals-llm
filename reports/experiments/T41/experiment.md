# T41 · Masked · MSAR · seed 43

Status **evaluated** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T41/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.32333 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +4.22853, copies +4.65813, average +3.34855.

Held-out evaluation took 2.2 min. TinyStories loss was 2.04881 and FineWeb-Edu loss was 6.29161 nats per token. Both answers were correct for 66.0% of recall pairs and 35.5% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33779 | 4178.841 | 0.0% | 0.07 |
| 820 | 3.94749 | 51.805 | 27.1% | 2.02 |
| 1639 | 3.22890 | 25.252 | 34.4% | 3.92 |
| 2458 | 2.90582 | 18.280 | 38.6% | 5.79 |
| 3277 | 2.69527 | 14.810 | 41.6% | 7.72 |
| 4096 | 2.54864 | 12.790 | 43.2% | 9.69 |
| 4916 | 2.44994 | 11.588 | 44.4% | 11.59 |
| 5735 | 2.40585 | 11.088 | 45.4% | 13.51 |
| 6554 | 2.36715 | 10.667 | 46.1% | 15.47 |
| 7373 | 2.30454 | 10.020 | 46.9% | 17.34 |
| 8192 | 2.25463 | 9.532 | 47.3% | 19.23 |
| 9012 | 2.22462 | 9.250 | 48.2% | 21.10 |
| 9831 | 2.17132 | 8.770 | 49.4% | 22.97 |
| 10650 | 2.14246 | 8.520 | 50.0% | 24.89 |
| 11469 | 2.13281 | 8.439 | 49.7% | 26.78 |
| 12288 | 2.09050 | 8.089 | 50.7% | 28.65 |
| 13108 | 2.06760 | 7.906 | 51.2% | 30.63 |
| 13927 | 2.04750 | 7.749 | 51.5% | 32.56 |
| 14746 | 2.03456 | 7.649 | 51.8% | 34.49 |
| 15565 | 2.02051 | 7.542 | 52.1% | 36.43 |
| 16384 | 2.01446 | 7.497 | 51.8% | 38.39 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He saw a bird flying around him. The bird liked the way out of the tree.
Tim was not scared of the bird, but he

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T41) · [Recomputed validation and update counts](../../../results/T41/integrity.json) · [First-batch replay, exact match](../../../results/T41/hub-replay.json) · [Chat with T41](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T41) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 2.04881 | 2.022 to 2.074 | 51.4% |
| FineWeb-Edu | 1024 | 6.29161 | 6.235 to 6.348 | 11.1% |
| FineWeb-Edu · ASCII | 289 | 6.11052 | 6.022 to 6.200 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 83.0% | 66.0% | 60.2% to 71.9% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 66.4% | 35.5% | 29.7% to 41.4% |
| deduction_location | intact | 128 | 84.8% | 69.5% | 61.7% to 77.3% |
| deduction_container | intact | 128 | 48.0% | 1.6% | 0.0% to 3.9% |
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
| Left to right | 1 | 2.01358 | 47.4 | 49.2 | 676.3 | 0.3% |
| Left to right | 8 | 2.01358 | 118.5 | 128.4 | 2138.3 | 0.2% |
| Confidence × 1 | 1 | 2.03806 | 56.2 | 58.8 | 565.2 | 0.2% |
| Confidence × 1 | 8 | 2.03806 | 127.8 | 136.2 | 1992.7 | 0.2% |
| Confidence × 4 | 1 | 2.86493 | 14.3 | 15.3 | 2246.9 | 0.0% |
| Confidence × 4 | 8 | 2.86493 | 30.9 | 32.7 | 8225.2 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here you get a bone! Go away have to There. A man is there from the zoo. He is a cage and people who need him to play</pre>

**Confidence × 1**

<pre> &quot;My dreams.&quot; Dad said, &quot;You never have one. Goch has my crayon.&quot; Mom smiled and said, &quot;Time happen, thank you,</pre>

**Confidence × 4**

<pre> &quot;Letid you toy big or not.&quot;
orry?&quot; Ben thought his.I sold auna dog. He a forguten at her&#x27;s bed.</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
