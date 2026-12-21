# T34 · Block · Standard · seed 43

Status **evaluated** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T34/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.53565 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Held-out evaluation took 1.1 min. TinyStories loss was 1.87184 and FineWeb-Edu loss was 6.26378 nats per token. Both answers were correct for 67.6% of recall pairs and 34.4% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35188 | 4238.159 | 0.0% | 0.02 |
| 820 | 3.55309 | 34.921 | 32.3% | 1.02 |
| 1639 | 2.91891 | 18.521 | 39.0% | 2.03 |
| 2458 | 2.65211 | 14.184 | 42.5% | 3.05 |
| 3277 | 2.45969 | 11.701 | 45.6% | 4.06 |
| 4096 | 2.34676 | 10.452 | 46.7% | 5.07 |
| 4916 | 2.27575 | 9.735 | 48.3% | 6.09 |
| 5735 | 2.21932 | 9.201 | 49.1% | 7.10 |
| 6554 | 2.15734 | 8.648 | 50.1% | 8.12 |
| 7373 | 2.11923 | 8.325 | 50.7% | 9.13 |
| 8192 | 2.05283 | 7.790 | 51.8% | 10.15 |
| 9012 | 2.02463 | 7.573 | 52.1% | 11.16 |
| 9831 | 1.98811 | 7.302 | 52.9% | 12.18 |
| 10650 | 1.94517 | 6.995 | 53.0% | 13.19 |
| 11469 | 1.92529 | 6.857 | 53.9% | 14.21 |
| 12288 | 1.89723 | 6.667 | 54.2% | 15.23 |
| 13108 | 1.87203 | 6.501 | 54.7% | 16.31 |
| 13927 | 1.85575 | 6.396 | 55.4% | 17.45 |
| 14746 | 1.83591 | 6.271 | 55.3% | 18.56 |
| 15565 | 1.82411 | 6.197 | 55.8% | 19.66 |
| 16384 | 1.81624 | 6.149 | 56.0% | 20.76 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He saw that the bird was happy too. They all played and had a fun time. And they all went to tell relax. Tim never heard

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T34) · [Recomputed validation and update counts](../../../results/T34/integrity.json) · [First-batch replay, exact match](../../../results/T34/hub-replay.json) · [Chat with T34](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T34) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.87184 | 1.845 to 1.898 | 54.8% |
| FineWeb-Edu | 1024 | 6.26378 | 6.203 to 6.325 | 11.5% |
| FineWeb-Edu · ASCII | 289 | 6.03944 | 5.948 to 6.132 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 83.8% | 67.6% | 61.7% to 73.4% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 66.8% | 34.4% | 28.5% to 40.2% |
| deduction_location | intact | 128 | 82.0% | 64.1% | 55.5% to 72.7% |
| deduction_container | intact | 128 | 51.6% | 4.7% | 1.6% to 8.6% |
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
| Left to right | 1 | 1.84207 | 37.1 | 41.4 | 850.5 | 0.1% |
| Left to right | 8 | 1.84207 | 44.2 | 46.6 | 5778.8 | 0.2% |
| Confidence × 1 | 1 | 1.88965 | 42.0 | 47.7 | 746.8 | 0.2% |
| Confidence × 1 | 8 | 1.88965 | 50.0 | 55.6 | 4998.2 | 0.2% |
| Confidence × 4 | 1 | 2.78471 | 12.5 | 15.8 | 2435.3 | 0.0% |
| Confidence × 4 | 8 | 2.78471 | 17.3 | 19.2 | 14537.6 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Let&#x27;s order a bone for the chunk toowed. Maybe they will be happy if they search to.&quot;
They went to their room and put two</pre>

**Confidence × 1**

<pre> &quot;Let&#x27;s go, Max. We can help you have a bone, but you have to go search and use a bone to make you happy again.&quot;
</pre>

**Confidence × 4**

<pre> &quot;id Anna, my toy
Max meowedious aw to He He touched the teeth. He sh at the Pe teeth at his mom. HeLily</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
