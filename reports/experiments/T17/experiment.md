# T17 · Masked · AttnRes · seed 29

Status **evaluated** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T17/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.30610 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +4.50211.

Held-out evaluation took 1.7 min. TinyStories loss was 2.05546 and FineWeb-Edu loss was 6.28169 nats per token. Both answers were correct for 48.4% of recall pairs and 30.1% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.32822 | 4139.039 | 0.0% | 0.06 |
| 820 | 3.83612 | 46.345 | 28.9% | 1.26 |
| 1639 | 3.21819 | 24.983 | 34.8% | 2.46 |
| 2458 | 2.90632 | 18.289 | 38.3% | 3.67 |
| 3277 | 2.71495 | 15.104 | 41.5% | 4.88 |
| 4096 | 2.60314 | 13.506 | 42.7% | 6.09 |
| 4916 | 2.50235 | 12.211 | 43.6% | 7.31 |
| 5735 | 2.45294 | 11.622 | 44.9% | 8.51 |
| 6554 | 2.36551 | 10.649 | 46.5% | 9.73 |
| 7373 | 2.32024 | 10.178 | 46.7% | 10.94 |
| 8192 | 2.29414 | 9.916 | 47.5% | 12.16 |
| 9012 | 2.23704 | 9.366 | 48.8% | 13.37 |
| 9831 | 2.19010 | 8.936 | 49.4% | 14.58 |
| 10650 | 2.15411 | 8.620 | 50.4% | 15.79 |
| 11469 | 2.12776 | 8.396 | 50.7% | 17.00 |
| 12288 | 2.10669 | 8.221 | 51.1% | 18.21 |
| 13108 | 2.07461 | 7.961 | 51.2% | 19.43 |
| 13927 | 2.05442 | 7.802 | 51.8% | 20.64 |
| 14746 | 2.04287 | 7.713 | 52.0% | 21.86 |
| 15565 | 2.02753 | 7.595 | 52.5% | 23.07 |
| 16384 | 2.02212 | 7.554 | 52.4% | 24.28 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they had lots of fun. Tim was not scared of his drum anymore, but

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T17) · [Recomputed validation and update counts](../../../results/T17/integrity.json) · [First-batch replay, exact match](../../../results/T17/hub-replay.json) · [Chat with T17](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T17) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 2.05546 | 2.029 to 2.081 | 51.4% |
| FineWeb-Edu | 1024 | 6.28169 | 6.227 to 6.336 | 10.9% |
| FineWeb-Edu · ASCII | 289 | 6.11171 | 6.026 to 6.198 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 74.2% | 48.4% | 42.2% to 54.7% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 64.1% | 30.1% | 24.6% to 35.9% |
| deduction_location | intact | 128 | 78.9% | 57.8% | 49.2% to 66.4% |
| deduction_container | intact | 128 | 49.2% | 2.3% | 0.0% to 5.5% |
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
| Left to right | 1 | 2.01644 | 33.6 | 35.0 | 944.1 | 0.3% |
| Left to right | 8 | 2.01644 | 91.7 | 102.1 | 2724.7 | 0.2% |
| Confidence × 1 | 1 | 2.04359 | 43.2 | 46.8 | 731.9 | 0.3% |
| Confidence × 1 | 8 | 2.04359 | 100.8 | 108.6 | 2502.2 | 0.3% |
| Confidence × 4 | 1 | 2.88240 | 11.4 | 13.3 | 2768.5 | 0.0% |
| Confidence × 4 | 8 | 2.88240 | 27.0 | 28.8 | 9508.6 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here you are a different Peones, have toowed. Just, you cannot find one else.&quot; He felt a bit shy again. He tried to play</pre>

**Confidence × 1**

<pre> &quot;Go away, Rex. You have Peisies,owed. You are a good friend. You have to stay in the museum again?&quot;
Tim put</pre>

**Confidence × 4**

<pre> &quot;id&#x27;s not add your big dreams toy or. says sorry to sold happy. Sh with me d I am coll ashamed, Pe you can&#x27;t am you</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
