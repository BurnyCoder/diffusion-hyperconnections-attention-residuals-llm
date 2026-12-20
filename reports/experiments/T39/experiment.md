# T39 · Masked · MSAR · seed 29

Status **evaluated** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T39/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.27803 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +3.25065, copies +4.76682, average +3.68711.

Held-out evaluation took 2.1 min. TinyStories loss was 2.07553 and FineWeb-Edu loss was 6.30898 nats per token. Both answers were correct for 71.1% of recall pairs and 39.1% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.31818 | 4097.713 | 0.1% | 0.09 |
| 820 | 3.92888 | 50.850 | 27.3% | 2.03 |
| 1639 | 3.20195 | 24.580 | 35.0% | 3.99 |
| 2458 | 2.89571 | 18.096 | 38.9% | 5.94 |
| 3277 | 2.70249 | 14.917 | 41.3% | 7.90 |
| 4096 | 2.57296 | 13.105 | 43.0% | 9.85 |
| 4916 | 2.48653 | 12.019 | 43.9% | 11.81 |
| 5735 | 2.42981 | 11.357 | 45.2% | 13.77 |
| 6554 | 2.36717 | 10.667 | 45.7% | 15.74 |
| 7373 | 2.30237 | 9.998 | 46.7% | 17.70 |
| 8192 | 2.28598 | 9.835 | 47.4% | 19.66 |
| 9012 | 2.23483 | 9.345 | 48.2% | 21.62 |
| 9831 | 2.19822 | 9.009 | 48.6% | 23.58 |
| 10650 | 2.17417 | 8.795 | 49.2% | 25.54 |
| 11469 | 2.13347 | 8.444 | 50.0% | 27.50 |
| 12288 | 2.12463 | 8.370 | 50.0% | 29.46 |
| 13108 | 2.09593 | 8.133 | 50.7% | 31.43 |
| 13927 | 2.06768 | 7.906 | 50.7% | 33.38 |
| 14746 | 2.05936 | 7.841 | 51.5% | 35.34 |
| 15565 | 2.04621 | 7.739 | 51.3% | 37.30 |
| 16384 | 2.04016 | 7.692 | 51.4% | 39.26 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. They lived happily ever after. The bird and the bird

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T39) · [Recomputed validation and update counts](../../../results/T39/integrity.json) · [First-batch replay, exact match](../../../results/T39/hub-replay.json) · [Chat with T39](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T39) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 2.07553 | 2.049 to 2.101 | 50.9% |
| FineWeb-Edu | 1024 | 6.30898 | 6.253 to 6.366 | 11.6% |
| FineWeb-Edu · ASCII | 289 | 6.12521 | 6.032 to 6.218 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 85.5% | 71.1% | 65.6% to 76.6% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 68.0% | 39.1% | 33.2% to 45.3% |
| deduction_location | intact | 128 | 87.5% | 75.0% | 67.2% to 82.0% |
| deduction_container | intact | 128 | 48.4% | 3.1% | 0.8% to 6.2% |
| deduction | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| deduction_location | removed | 128 | 49.6% | 0.0% | 0.0% to 0.0% |
| deduction_container | removed | 128 | 50.0% | 0.0% | 0.0% to 0.0% |
| deduction | coin | 256 | 49.0% | 21.1% | 16.4% to 26.2% |
| deduction_location | coin | 128 | 48.0% | 18.8% | 12.5% to 25.8% |
| deduction_container | coin | 128 | 50.0% | 23.4% | 16.4% to 31.2% |

### Generation

Loss uses the fixed timing subset of reference continuations. Latencies cover a full batch. Repeat measures the share of four-token spans already seen in the same continuation.

| Rule | Batch | Loss | p50 ms | p90 ms | Tokens/s | Repeat |
| --- | --- | --- | --- | --- | --- | --- |
| Left to right | 1 | 2.03720 | 45.2 | 46.5 | 707.8 | 0.2% |
| Left to right | 8 | 2.03720 | 112.6 | 122.3 | 2237.7 | 0.2% |
| Confidence × 1 | 1 | 2.06690 | 55.3 | 58.6 | 574.7 | 0.3% |
| Confidence × 1 | 8 | 2.06690 | 121.7 | 131.3 | 2073.5 | 0.2% |
| Confidence × 4 | 1 | 2.85538 | 13.8 | 15.6 | 2294.3 | 0.0% |
| Confidence × 4 | 8 | 2.85538 | 31.7 | 33.5 | 8110.1 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here you go. Le Peies are have toowed. Maybe they can come from inside and find another. crayon to sleep with you.&quot;
He opened</pre>

**Confidence × 1**

<pre> &quot;Go away, but Pe can keepowed chails to see,. She cannot play with the crayon.&quot; Lily looked happy.
&quot;Maybe if I</pre>

**Confidence × 4**

<pre> &quot;id Anna, come when I have Pe bone at Go you! it is a fire or a you. sold me toy.&quot;
Mom smiled and nodded.</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
