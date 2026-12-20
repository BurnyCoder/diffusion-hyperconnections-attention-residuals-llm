# T02 · AR · Standard · seed 17

Status **evaluated** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T02/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.93700 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Held-out evaluation took 0.4 min. TinyStories loss was 1.45703 and FineWeb-Edu loss was 5.84157 nats per token. Both answers were correct for 72.3% of recall pairs and 43.0% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34881 | 4225.145 | 0.0% | 0.01 |
| 820 | 2.74960 | 15.636 | 43.3% | 0.65 |
| 1639 | 2.11873 | 8.321 | 51.3% | 1.29 |
| 2458 | 1.92676 | 6.867 | 54.3% | 1.93 |
| 3277 | 1.82593 | 6.209 | 55.2% | 2.57 |
| 4096 | 1.76630 | 5.849 | 56.2% | 3.22 |
| 4916 | 1.71077 | 5.533 | 57.4% | 3.87 |
| 5735 | 1.67372 | 5.332 | 58.3% | 4.51 |
| 6554 | 1.62824 | 5.095 | 58.9% | 5.14 |
| 7373 | 1.60777 | 4.992 | 59.4% | 5.78 |
| 8192 | 1.57263 | 4.819 | 59.8% | 6.42 |
| 9012 | 1.54707 | 4.698 | 60.3% | 7.06 |
| 9831 | 1.51778 | 4.562 | 60.6% | 7.70 |
| 10650 | 1.49882 | 4.476 | 61.2% | 8.33 |
| 11469 | 1.47638 | 4.377 | 62.0% | 8.92 |
| 12288 | 1.45742 | 4.295 | 61.8% | 9.51 |
| 13108 | 1.44139 | 4.227 | 62.3% | 10.10 |
| 13927 | 1.42996 | 4.179 | 62.9% | 10.70 |
| 14746 | 1.42244 | 4.147 | 62.8% | 11.30 |
| 15565 | 1.41732 | 4.126 | 62.8% | 11.90 |
| 16384 | 1.41181 | 4.103 | 63.3% | 12.49 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they became best friends. They lived happily ever after, and Tim&#x27;s drum made

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T02) · [Recomputed validation and update counts](../../../results/T02/integrity.json) · [First-batch replay, exact match](../../../results/T02/hub-replay.json) · [Chat with T02](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T02) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.45703 | 1.433 to 1.480 | 61.9% |
| FineWeb-Edu | 1024 | 5.84157 | 5.784 to 5.899 | 16.1% |
| FineWeb-Edu · ASCII | 289 | 5.75326 | 5.647 to 5.859 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 86.1% | 72.3% | 66.8% to 77.3% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 69.7% | 43.0% | 37.1% to 49.2% |
| deduction_location | intact | 128 | 91.4% | 82.8% | 76.6% to 89.1% |
| deduction_container | intact | 128 | 48.0% | 3.1% | 0.8% to 6.2% |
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
| Left to right | 1 | 1.43228 | 32.7 | 38.3 | 972.5 | 0.2% |
| Left to right | 8 | 1.43228 | 40.4 | 45.3 | 6300.2 | 0.2% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Maybe you can make a Peach card for Rex. He will make you a friend if you want.&quot; Ben crayon to draw again.
Tim put two</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
