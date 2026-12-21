# T35 · Block · AttnRes · seed 43

Status **evaluated** · [6,104,448 parameters](../../parameters.md) · [Machine record](../../../results/T35/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.52612 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include uniform +5.38543.

Held-out evaluation took 1.4 min. TinyStories loss was 1.85960 and FineWeb-Edu loss was 6.19868 nats per token. Both answers were correct for 72.3% of recall pairs and 36.7% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.34048 | 4190.086 | 0.0% | 0.02 |
| 820 | 3.53262 | 34.214 | 32.3% | 2.42 |
| 1639 | 2.87528 | 17.730 | 39.3% | 4.84 |
| 2458 | 2.57560 | 13.139 | 43.7% | 7.26 |
| 3277 | 2.40747 | 11.106 | 46.0% | 9.68 |
| 4096 | 2.30040 | 9.978 | 46.8% | 12.11 |
| 4916 | 2.23491 | 9.346 | 48.0% | 14.54 |
| 5735 | 2.17078 | 8.765 | 49.5% | 16.97 |
| 6554 | 2.12373 | 8.362 | 50.0% | 19.40 |
| 7373 | 2.07649 | 7.976 | 51.2% | 21.82 |
| 8192 | 2.02988 | 7.613 | 51.1% | 24.26 |
| 9012 | 2.01345 | 7.489 | 51.8% | 26.68 |
| 9831 | 1.98090 | 7.249 | 52.5% | 29.12 |
| 10650 | 1.94231 | 6.975 | 53.0% | 31.58 |
| 11469 | 1.91404 | 6.780 | 53.1% | 34.07 |
| 12288 | 1.89000 | 6.619 | 53.8% | 36.54 |
| 13108 | 1.86678 | 6.467 | 54.7% | 39.00 |
| 13927 | 1.84897 | 6.353 | 54.9% | 41.47 |
| 14746 | 1.82966 | 6.232 | 55.6% | 43.90 |
| 15565 | 1.81732 | 6.155 | 55.4% | 46.32 |
| 16384 | 1.81435 | 6.137 | 55.5% | 48.75 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. He became good at shouting and laughing at the big, friendly bird. And they both became friends, and they played happily ever after. And

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T35) · [Recomputed validation and update counts](../../../results/T35/integrity.json) · [First-batch replay, exact match](../../../results/T35/hub-replay.json) · [Chat with T35](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T35) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 1.85960 | 1.833 to 1.885 | 54.6% |
| FineWeb-Edu | 1024 | 6.19868 | 6.138 to 6.260 | 12.3% |
| FineWeb-Edu · ASCII | 289 | 5.96163 | 5.871 to 6.052 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 86.1% | 72.3% | 66.4% to 77.7% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 67.6% | 36.7% | 30.9% to 42.6% |
| deduction_location | intact | 128 | 84.8% | 69.5% | 60.9% to 77.3% |
| deduction_container | intact | 128 | 50.4% | 3.9% | 0.8% to 7.8% |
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
| Left to right | 1 | 1.82711 | 46.3 | 50.1 | 684.5 | 0.1% |
| Left to right | 8 | 1.82711 | 57.2 | 59.2 | 4476.0 | 0.1% |
| Confidence × 1 | 1 | 1.86633 | 52.0 | 57.0 | 607.2 | 0.2% |
| Confidence × 1 | 8 | 1.86633 | 61.7 | 63.6 | 4141.7 | 0.2% |
| Confidence × 4 | 1 | 2.80612 | 15.1 | 17.8 | 2035.4 | 0.0% |
| Confidence × 4 | 8 | 2.80612 | 21.5 | 23.4 | 12109.5 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Let&#x27;s order a bone for the life have toowed. Maybe they will come from the zoo.&quot; He put a bone in his bag and ran to get</pre>

**Confidence × 1**

<pre> &quot;Go away, Lily. Pe questies are have to leave. There are nicers and many people. It is a place to many people.&quot;
</pre>

**Confidence × 4**

<pre> &quot;id Anna help play have a bone?&quot;
Mom and Dad looked at a bone bone at They coll. ashamed, Pe. Rex They their teeth solders</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
