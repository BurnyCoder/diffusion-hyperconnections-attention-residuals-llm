# T05 · Masked · AttnRes · seed 17

Status **evaluated** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T05/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.31119 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +4.10314.

Held-out evaluation took 1.7 min. TinyStories loss was 2.05507 and FineWeb-Edu loss was 6.35663 nats per token. Both answers were correct for 55.5% of recall pairs and 33.6% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.32913 | 4142.817 | 0.0% | 0.06 |
| 820 | 3.85548 | 47.251 | 28.3% | 1.29 |
| 1639 | 3.17796 | 23.998 | 35.2% | 2.54 |
| 2458 | 2.86326 | 17.519 | 39.5% | 3.79 |
| 3277 | 2.70633 | 14.974 | 40.8% | 5.02 |
| 4096 | 2.57243 | 13.098 | 43.1% | 6.26 |
| 4916 | 2.47357 | 11.865 | 44.6% | 7.51 |
| 5735 | 2.41085 | 11.143 | 45.5% | 8.77 |
| 6554 | 2.35210 | 10.508 | 46.8% | 10.02 |
| 7373 | 2.30959 | 10.070 | 47.2% | 11.27 |
| 8192 | 2.27182 | 9.697 | 48.2% | 12.52 |
| 9012 | 2.22331 | 9.238 | 48.6% | 13.78 |
| 9831 | 2.19435 | 8.974 | 48.9% | 15.03 |
| 10650 | 2.15730 | 8.648 | 49.7% | 16.27 |
| 11469 | 2.13561 | 8.462 | 50.1% | 17.51 |
| 12288 | 2.09468 | 8.123 | 51.3% | 18.75 |
| 13108 | 2.07588 | 7.972 | 51.5% | 19.99 |
| 13927 | 2.05246 | 7.787 | 51.3% | 21.22 |
| 14746 | 2.04415 | 7.723 | 51.3% | 22.46 |
| 15565 | 2.02307 | 7.562 | 51.8% | 23.71 |
| 16384 | 2.01795 | 7.523 | 52.0% | 24.95 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He saw a bird singing and Sue clapped his hands. But then, something unexpected happened. The bird flew out, it landed on Tim&#x27;s back

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T05) · [Recomputed validation and update counts](../../../results/T05/integrity.json) · [First-batch replay, exact match](../../../results/T05/hub-replay.json) · [Chat with T05](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T05) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 2.05507 | 2.028 to 2.081 | 51.3% |
| FineWeb-Edu | 1024 | 6.35663 | 6.297 to 6.417 | 11.0% |
| FineWeb-Edu · ASCII | 289 | 6.13959 | 6.049 to 6.231 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 77.7% | 55.5% | 49.2% to 61.7% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 66.2% | 33.6% | 27.7% to 39.5% |
| deduction_location | intact | 128 | 82.4% | 64.8% | 56.2% to 72.7% |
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
| Left to right | 1 | 2.00856 | 34.0 | 35.3 | 933.9 | 0.2% |
| Left to right | 8 | 2.00856 | 91.7 | 101.3 | 2738.1 | 0.1% |
| Confidence × 1 | 1 | 2.04489 | 44.4 | 47.1 | 720.3 | 0.2% |
| Confidence × 1 | 8 | 2.04489 | 100.9 | 108.6 | 2499.0 | 0.1% |
| Confidence × 4 | 1 | 2.86733 | 11.7 | 13.8 | 2697.0 | 0.0% |
| Confidence × 4 | 8 | 2.86733 | 26.6 | 29.4 | 9526.9 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Maybe you are still different. Go away from them. You are not good at using the phothes. crayon to make people happy and peaceful. Then</pre>

**Confidence × 1**

<pre> &quot;Go away, Lily. Pepper is called if you have to leave. Here, one another one.&quot;
Mom showed another crayon to water and a blue</pre>

**Confidence × 4**

<pre> &quot;id&#x27;s play me a toy? You will have a value. Can. You you be story with friend, Ben. They still play with a story.</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
