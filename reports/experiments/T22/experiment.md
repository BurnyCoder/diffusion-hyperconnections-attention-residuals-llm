# T22 · Block · Standard · seed 29

Status **evaluated** · [6,099,648 parameters](../../parameters.md) · [Machine record](../../../results/T22/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.50691 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Held-out evaluation took 1.2 min. TinyStories loss was 1.87079 and FineWeb-Edu loss was 6.12030 nats per token. Both answers were correct for 70.7% of recall pairs and 33.6% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34006 | 4188.326 | 0.0% | 0.02 |
| 820 | 3.54517 | 34.646 | 31.9% | 1.08 |
| 1639 | 2.91350 | 18.421 | 39.2% | 2.15 |
| 2458 | 2.65359 | 14.205 | 42.2% | 3.23 |
| 3277 | 2.46253 | 11.734 | 45.4% | 4.30 |
| 4096 | 2.33286 | 10.307 | 46.9% | 5.38 |
| 4916 | 2.28703 | 9.846 | 48.4% | 6.45 |
| 5735 | 2.20130 | 9.037 | 49.5% | 7.53 |
| 6554 | 2.15991 | 8.670 | 49.9% | 8.61 |
| 7373 | 2.10390 | 8.198 | 51.2% | 9.69 |
| 8192 | 2.06007 | 7.847 | 51.2% | 10.76 |
| 9012 | 2.03280 | 7.635 | 51.6% | 11.84 |
| 9831 | 1.99296 | 7.337 | 52.7% | 12.92 |
| 10650 | 1.95570 | 7.069 | 54.1% | 14.00 |
| 11469 | 1.92937 | 6.885 | 53.7% | 15.07 |
| 12288 | 1.90492 | 6.719 | 54.0% | 16.15 |
| 13108 | 1.88002 | 6.554 | 54.7% | 17.23 |
| 13927 | 1.86103 | 6.430 | 55.0% | 18.31 |
| 14746 | 1.85161 | 6.370 | 55.2% | 19.39 |
| 15565 | 1.83999 | 6.296 | 55.5% | 20.47 |
| 16384 | 1.83315 | 6.254 | 55.4% | 21.54 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both had fun. They were not scared, and they lived happily ever after

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T22) · [Recomputed validation and update counts](../../../results/T22/integrity.json) · [First-batch replay, exact match](../../../results/T22/hub-replay.json) · [Chat with T22](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T22) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.87079 | 1.844 to 1.897 | 54.6% |
| FineWeb-Edu | 1024 | 6.12030 | 6.067 to 6.173 | 11.8% |
| FineWeb-Edu · ASCII | 289 | 5.93276 | 5.847 to 6.019 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 85.4% | 70.7% | 65.2% to 76.2% |
| recall | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 66.2% | 33.6% | 27.7% to 39.5% |
| deduction_location | intact | 128 | 82.0% | 64.1% | 55.5% to 72.7% |
| deduction_container | intact | 128 | 50.4% | 3.1% | 0.8% to 6.2% |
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
| Left to right | 1 | 1.83393 | 38.6 | 46.7 | 804.2 | 0.1% |
| Left to right | 8 | 1.83393 | 44.2 | 51.8 | 5643.5 | 0.2% |
| Confidence × 1 | 1 | 1.88159 | 45.8 | 55.9 | 682.5 | 0.1% |
| Confidence × 1 | 8 | 1.88159 | 51.6 | 57.9 | 4873.0 | 0.1% |
| Confidence × 4 | 1 | 2.81495 | 13.9 | 19.0 | 2157.8 | 0.0% |
| Confidence × 4 | 8 | 2.81495 | 18.7 | 21.7 | 13646.6 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here you go. You can keep the things forowed. Just hold you before using the sausage.&quot; He felt a little better and bites. He felt</pre>

**Confidence × 1**

<pre> &quot;I will make you learn life. Pe helps have toowed to see, or if I go in search to make a extit you.&quot; He put</pre>

**Confidence × 4**

<pre> &quot;id&#x27;s buy nice bone bone. He can&#x27;t with them too to says. He is sold. your teeth don&#x27;t value something ashamed, Peanut it</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
