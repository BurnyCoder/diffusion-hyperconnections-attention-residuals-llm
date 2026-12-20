# T11 · Block · AttnRes · seed 17

Status **evaluated** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T11/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.54229 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +4.76424.

Held-out evaluation took 1.4 min. TinyStories loss was 1.85006 and FineWeb-Edu loss was 6.17300 nats per token. Both answers were correct for 54.3% of recall pairs and 35.5% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34746 | 4219.439 | 0.0% | 0.03 |
| 820 | 3.51863 | 33.738 | 32.7% | 2.34 |
| 1639 | 2.84532 | 17.207 | 39.5% | 4.69 |
| 2458 | 2.56776 | 13.037 | 44.0% | 7.08 |
| 3277 | 2.41138 | 11.149 | 45.4% | 9.53 |
| 4096 | 2.29122 | 9.887 | 48.0% | 11.98 |
| 4916 | 2.21736 | 9.183 | 49.2% | 14.39 |
| 5735 | 2.17291 | 8.784 | 49.1% | 16.81 |
| 6554 | 2.11480 | 8.288 | 50.3% | 19.14 |
| 7373 | 2.05010 | 7.769 | 51.3% | 21.49 |
| 8192 | 2.02840 | 7.602 | 52.2% | 23.88 |
| 9012 | 1.98237 | 7.260 | 52.6% | 26.25 |
| 9831 | 1.95305 | 7.050 | 52.9% | 28.63 |
| 10650 | 1.92346 | 6.845 | 53.6% | 31.05 |
| 11469 | 1.89408 | 6.646 | 54.4% | 33.48 |
| 12288 | 1.86239 | 6.439 | 54.5% | 35.90 |
| 13108 | 1.85151 | 6.369 | 54.8% | 38.37 |
| 13927 | 1.83282 | 6.252 | 55.2% | 40.78 |
| 14746 | 1.81483 | 6.140 | 55.6% | 43.21 |
| 15565 | 1.80669 | 6.090 | 55.9% | 45.62 |
| 16384 | 1.80517 | 6.081 | 55.5% | 48.17 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He became good at shouting and listening to everyone about their deaf game. And the bird lived happily ever, and Tim was not scared of

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T11) · [Recomputed validation and update counts](../../../results/T11/integrity.json) · [First-batch replay, exact match](../../../results/T11/hub-replay.json) · [Chat with T11](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T11) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.85006 | 1.823 to 1.876 | 55.0% |
| FineWeb-Edu | 1024 | 6.17300 | 6.117 to 6.229 | 11.9% |
| FineWeb-Edu · ASCII | 289 | 5.98891 | 5.900 to 6.079 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 77.1% | 54.3% | 48.0% to 60.5% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 67.2% | 35.5% | 29.7% to 41.4% |
| deduction_location | intact | 128 | 84.4% | 68.8% | 60.2% to 76.6% |
| deduction_container | intact | 128 | 50.0% | 2.3% | 0.0% to 5.5% |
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
| Left to right | 1 | 1.80445 | 47.3 | 53.0 | 675.6 | 0.1% |
| Left to right | 8 | 1.80445 | 54.4 | 64.5 | 4534.0 | 0.2% |
| Confidence × 1 | 1 | 1.85422 | 53.5 | 62.1 | 591.3 | 0.1% |
| Confidence × 1 | 8 | 1.85422 | 61.9 | 71.5 | 3987.9 | 0.2% |
| Confidence × 4 | 1 | 2.73813 | 15.8 | 20.7 | 1916.4 | 0.0% |
| Confidence × 4 | 8 | 2.73813 | 22.6 | 25.2 | 11050.9 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here you go. You can keep the things safe until you see, but you have to stay search to Ben. Bear can still have many,&quot; Lily said</pre>

**Confidence × 1**

<pre> &quot;Let&#x27;s make Jenn for Pef and have fun. Maybe you, Lily, if you search to Ben, Rex&#x27;ll get happy.&quot;
Tim followed</pre>

**Confidence × 4**

<pre> &quot;id&#x27;s order a big or toy bone.&quot; Maybe I forg not a good dog, valueing Rex sold you his bone.I&#x27;m ashamedLily, Ben</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
