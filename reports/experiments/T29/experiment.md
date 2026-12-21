# T29 · Masked · AttnRes · seed 43

Status **evaluated** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T29/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.31843 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +3.69687.

Held-out evaluation took 1.7 min. TinyStories loss was 2.05692 and FineWeb-Edu loss was 6.46101 nats per token. Both answers were correct for 63.7% of recall pairs and 37.9% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.35200 | 4238.666 | 0.0% | 0.05 |
| 820 | 3.89281 | 49.049 | 28.8% | 1.24 |
| 1639 | 3.21510 | 24.906 | 34.6% | 2.42 |
| 2458 | 2.89950 | 18.165 | 38.8% | 3.59 |
| 3277 | 2.71304 | 15.075 | 41.5% | 4.77 |
| 4096 | 2.60108 | 13.478 | 42.7% | 5.97 |
| 4916 | 2.47995 | 11.941 | 44.3% | 7.18 |
| 5735 | 2.42669 | 11.321 | 45.2% | 8.41 |
| 6554 | 2.40390 | 11.066 | 45.3% | 9.66 |
| 7373 | 2.32720 | 10.249 | 46.8% | 10.87 |
| 8192 | 2.27003 | 9.680 | 47.5% | 12.06 |
| 9012 | 2.24244 | 9.416 | 47.6% | 13.27 |
| 9831 | 2.21599 | 9.170 | 48.2% | 14.46 |
| 10650 | 2.17957 | 8.843 | 48.7% | 15.66 |
| 11469 | 2.15195 | 8.602 | 49.5% | 16.84 |
| 12288 | 2.11514 | 8.291 | 49.9% | 18.02 |
| 13108 | 2.08664 | 8.058 | 50.8% | 19.22 |
| 13927 | 2.07115 | 7.934 | 51.0% | 20.42 |
| 14746 | 2.05343 | 7.795 | 51.2% | 21.64 |
| 15565 | 2.03797 | 7.675 | 51.7% | 22.89 |
| 16384 | 2.03358 | 7.641 | 51.5% | 24.13 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He became friends and showed it all his friends. They all played together, and they had fun, not not to hurt his drum anymore. Tim

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T29) · [Recomputed validation and update counts](../../../results/T29/integrity.json) · [First-batch replay, exact match](../../../results/T29/hub-replay.json) · [Chat with T29](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T29) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 2.05692 | 2.030 to 2.083 | 51.2% |
| FineWeb-Edu | 1024 | 6.46101 | 6.397 to 6.526 | 10.9% |
| FineWeb-Edu · ASCII | 289 | 6.23873 | 6.138 to 6.338 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 81.8% | 63.7% | 57.4% to 69.5% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 66.4% | 37.9% | 32.0% to 43.8% |
| deduction_location | intact | 128 | 86.7% | 73.4% | 65.6% to 81.2% |
| deduction_container | intact | 128 | 46.1% | 2.3% | 0.0% to 5.5% |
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
| Left to right | 1 | 2.03143 | 37.2 | 39.1 | 855.2 | 0.1% |
| Left to right | 8 | 2.03143 | 98.0 | 104.0 | 2578.8 | 0.1% |
| Confidence × 1 | 1 | 2.04528 | 45.7 | 48.3 | 696.4 | 0.2% |
| Confidence × 1 | 8 | 2.04528 | 105.0 | 114.3 | 2408.5 | 0.2% |
| Confidence × 4 | 1 | 2.93431 | 12.1 | 14.1 | 2635.7 | 0.0% |
| Confidence × 4 | 8 | 2.93431 | 25.0 | 26.8 | 10142.8 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Maybe you are a different place from the other sideowed. Maybe they can be using the phMaybe corner and crayon to your people who also need to do</pre>

**Confidence × 1**

<pre> &quot;Go away, Rex. Maybe Peail is called I haveowed. Please, Rex. We want to be patient and reve to play with Rex,</pre>

**Confidence × 4**

<pre> &quot;Heid you, let can give TV a bone too! I can try, not ashamed.. You is keep you. Ben says value and hug Dad</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
