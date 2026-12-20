# T19 · Masked · mHC · seed 29

Status **evaluated** · [6,542,664 parameters](../../parameters.md) · [Machine record](../../../results/T19/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.33378 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include identity +1.06456. Swapped minus matched role-gate loss was +1.59278 nats per masked token.

Held-out evaluation took 2.2 min. TinyStories loss was 2.03770 and FineWeb-Edu loss was 6.21907 nats per token. Both answers were correct for 76.6% of recall pairs and 43.4% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34178 | 4195.556 | 0.0% | 0.07 |
| 820 | 3.83041 | 46.081 | 28.7% | 1.65 |
| 1639 | 3.17210 | 23.858 | 35.4% | 3.24 |
| 2458 | 2.89112 | 18.013 | 38.6% | 4.85 |
| 3277 | 2.69373 | 14.787 | 41.0% | 6.45 |
| 4096 | 2.57468 | 13.127 | 42.5% | 8.05 |
| 4916 | 2.48155 | 11.960 | 44.6% | 9.65 |
| 5735 | 2.44731 | 11.557 | 44.8% | 11.25 |
| 6554 | 2.35457 | 10.534 | 46.4% | 12.85 |
| 7373 | 2.29140 | 9.889 | 47.7% | 14.45 |
| 8192 | 2.26786 | 9.659 | 47.9% | 16.05 |
| 9012 | 2.20387 | 9.060 | 48.6% | 17.65 |
| 9831 | 2.17049 | 8.763 | 49.4% | 19.26 |
| 10650 | 2.13850 | 8.487 | 49.9% | 20.86 |
| 11469 | 2.11208 | 8.265 | 50.3% | 22.46 |
| 12288 | 2.09676 | 8.140 | 50.6% | 24.06 |
| 13108 | 2.06014 | 7.847 | 51.6% | 25.66 |
| 13927 | 2.03940 | 7.686 | 52.2% | 27.27 |
| 14746 | 2.02697 | 7.591 | 52.5% | 28.87 |
| 15565 | 2.01784 | 7.522 | 52.3% | 30.47 |
| 16384 | 2.00800 | 7.448 | 52.3% | 32.07 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He became good at language all day. And everyone in the park learned that it is important to listen to your friends and say hello to everyone

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T19) · [Recomputed validation and update counts](../../../results/T19/integrity.json) · [First-batch replay, exact match](../../../results/T19/hub-replay.json) · [Chat with T19](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T19) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 2.03770 | 2.011 to 2.064 | 51.5% |
| FineWeb-Edu | 1024 | 6.21907 | 6.166 to 6.272 | 10.7% |
| FineWeb-Edu · ASCII | 289 | 6.04421 | 5.957 to 6.131 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 88.3% | 76.6% | 71.1% to 81.6% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 69.9% | 43.4% | 37.5% to 49.6% |
| deduction_location | intact | 128 | 92.2% | 84.4% | 78.1% to 90.6% |
| deduction_container | intact | 128 | 47.7% | 2.3% | 0.0% to 5.5% |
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
| Left to right | 1 | 1.99472 | 50.9 | 52.4 | 625.4 | 0.1% |
| Left to right | 8 | 1.99472 | 127.7 | 142.6 | 1962.8 | 0.1% |
| Confidence × 1 | 1 | 2.03255 | 61.7 | 66.3 | 513.2 | 0.2% |
| Confidence × 1 | 8 | 2.03255 | 138.5 | 153.0 | 1816.6 | 0.2% |
| Confidence × 4 | 1 | 2.87301 | 15.9 | 18.1 | 1978.7 | 0.0% |
| Confidence × 4 | 8 | 2.87301 | 35.0 | 38.4 | 7171.6 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Some dessessert is called have toowed. Maybe, you cannot find one else.&quot; He felt crayon next to Lily and said,&quot; to her</pre>

**Confidence × 1**

<pre> &quot;Go away, Lily. Peves is called have to belonged. There are only one friend before you search to your museum. crayon to people who love to</pre>

**Confidence × 4**

<pre> &quot;Heid you my toy big bone to Pe else. I win, not you. it says not for nice with me.&quot; a man.
 understood.</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
