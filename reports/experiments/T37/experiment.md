# T37 · Masked · MSAR · seed 17

Status **evaluated** · [6,298,675 parameters](../../parameters.md) · [Machine record](../../../results/T37/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.33393 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +4.25873, copies +5.03127, average +3.73347.

Held-out evaluation took 2.2 min. TinyStories loss was 2.02860 and FineWeb-Edu loss was 6.38629 nats per token. Both answers were correct for 71.1% of recall pairs and 43.4% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.32655 | 4132.156 | 0.0% | 0.14 |
| 820 | 3.92910 | 50.861 | 28.0% | 2.13 |
| 1639 | 3.18943 | 24.275 | 34.8% | 4.16 |
| 2458 | 2.86058 | 17.472 | 39.8% | 6.12 |
| 3277 | 2.67189 | 14.467 | 41.9% | 8.09 |
| 4096 | 2.55304 | 12.846 | 43.9% | 10.05 |
| 4916 | 2.45957 | 11.700 | 44.0% | 12.01 |
| 5735 | 2.37553 | 10.757 | 46.1% | 13.97 |
| 6554 | 2.32517 | 10.228 | 46.7% | 16.00 |
| 7373 | 2.28434 | 9.819 | 47.3% | 18.04 |
| 8192 | 2.23124 | 9.311 | 48.5% | 20.08 |
| 9012 | 2.18996 | 8.935 | 48.7% | 22.07 |
| 9831 | 2.15515 | 8.629 | 49.5% | 24.04 |
| 10650 | 2.12402 | 8.365 | 50.1% | 26.02 |
| 11469 | 2.10255 | 8.187 | 50.6% | 28.05 |
| 12288 | 2.06910 | 7.918 | 51.4% | 30.08 |
| 13108 | 2.05072 | 7.773 | 51.5% | 32.08 |
| 13927 | 2.02855 | 7.603 | 52.1% | 34.07 |
| 14746 | 2.01168 | 7.476 | 52.1% | 36.07 |
| 15565 | 1.99912 | 7.383 | 52.8% | 38.13 |
| 16384 | 1.99263 | 7.335 | 52.9% | 40.16 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He saw a bird flying around and laughing. Tim liked the bird&#x27;s music and how the bird gave him a big hug.
From the bird

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T37) · [Recomputed validation and update counts](../../../results/T37/integrity.json) · [First-batch replay, exact match](../../../results/T37/hub-replay.json) · [Chat with T37](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T37) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 2.02860 | 2.002 to 2.055 | 51.9% |
| FineWeb-Edu | 1024 | 6.38629 | 6.326 to 6.447 | 10.8% |
| FineWeb-Edu · ASCII | 289 | 6.17780 | 6.086 to 6.271 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 85.5% | 71.1% | 65.6% to 76.6% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 70.9% | 43.4% | 37.5% to 49.6% |
| deduction_location | intact | 128 | 91.8% | 83.6% | 77.3% to 89.8% |
| deduction_container | intact | 128 | 50.0% | 3.1% | 0.8% to 6.2% |
| deduction | removed | 256 | 49.4% | 0.0% | 0.0% to 0.0% |
| deduction_location | removed | 128 | 49.2% | 0.0% | 0.0% to 0.0% |
| deduction_container | removed | 128 | 49.6% | 0.0% | 0.0% to 0.0% |
| deduction | coin | 256 | 49.0% | 21.1% | 16.4% to 26.2% |
| deduction_location | coin | 128 | 48.0% | 18.8% | 12.5% to 25.8% |
| deduction_container | coin | 128 | 50.0% | 23.4% | 16.4% to 31.2% |

### Generation

Loss uses the fixed timing subset of reference continuations. Latencies cover a full batch. Repeat measures the share of four-token spans already seen in the same continuation.

| Rule | Batch | Loss | p50 ms | p90 ms | Tokens/s | Repeat |
| --- | --- | --- | --- | --- | --- | --- |
| Left to right | 1 | 1.99077 | 44.5 | 45.8 | 716.8 | 0.1% |
| Left to right | 8 | 1.99077 | 111.4 | 123.7 | 2246.2 | 0.1% |
| Confidence × 1 | 1 | 2.03439 | 56.1 | 59.4 | 567.4 | 0.2% |
| Confidence × 1 | 8 | 2.03439 | 123.9 | 133.0 | 2041.7 | 0.1% |
| Confidence × 4 | 1 | 2.84607 | 14.4 | 15.8 | 2215.8 | 0.0% |
| Confidence × 4 | 8 | 2.84607 | 32.4 | 34.5 | 7899.0 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here you go. Maybe I can make things toowed. Maybe we can take a bite and search to.&quot;
Lily nodded again and said, &quot;How</pre>

**Confidence × 1**

<pre> &quot;Here, you can get the bone. You have never read it to someone else, but you have to share the bone.&quot; Mom nodded and said, &quot;</pre>

**Confidence × 4**

<pre> &quot;Let&#x27;s try sometimes,&quot; Annaid me.&quot;
Mom smiled Ben. She ashamed, &quot;. ruined. They My mom agreed.&quot;
 to gave Lily a</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
