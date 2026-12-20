# T01 · Masked · Direct hybrid · seed 17

Status **evaluated** · [6,547,464 parameters](../../parameters.md) · [Machine record](../../../results/T01/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

Validation loss changed by -6.33526 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

Frozen validation loss changes after intervention include no_stream +5.15401, no_depth +1.32947, uniform +2.42611, identity +0.06306. Swapped minus matched role-gate loss was +0.17629 nats per masked token.

Held-out evaluation took 2.9 min. TinyStories loss was 2.03590 and FineWeb-Edu loss was 6.27314 nats per token. Both answers were correct for 54.7% of recall pairs and 36.7% of deduction pairs. [Paired controls and generation](experiment.md#held-out-evidence)

The microbatch contains 16 windows, accumulated 4 times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

| Update | Loss | Perplexity | Token accuracy | Elapsed min |
| --- | --- | --- | --- | --- |
| 0 | 8.33825 | 4180.763 | 0.0% | 0.11 |
| 820 | 3.77321 | 43.520 | 28.8% | 2.46 |
| 1639 | 3.15691 | 23.498 | 34.7% | 4.83 |
| 2458 | 2.84138 | 17.139 | 39.9% | 7.20 |
| 3277 | 2.68025 | 14.589 | 41.3% | 9.54 |
| 4096 | 2.53351 | 12.598 | 43.6% | 11.90 |
| 4916 | 2.45539 | 11.651 | 44.7% | 14.23 |
| 5735 | 2.40237 | 11.049 | 45.3% | 16.56 |
| 6554 | 2.33710 | 10.351 | 47.3% | 18.91 |
| 7373 | 2.29515 | 9.926 | 47.5% | 21.26 |
| 8192 | 2.24482 | 9.439 | 48.2% | 23.59 |
| 9012 | 2.20761 | 9.094 | 48.7% | 25.91 |
| 9831 | 2.17385 | 8.792 | 49.3% | 28.24 |
| 10650 | 2.13867 | 8.488 | 50.1% | 30.56 |
| 11469 | 2.11688 | 8.305 | 50.5% | 32.84 |
| 12288 | 2.07543 | 7.968 | 51.3% | 35.12 |
| 13108 | 2.06202 | 7.862 | 52.0% | 37.41 |
| 13927 | 2.04324 | 7.716 | 52.0% | 40.10 |
| 14746 | 2.02958 | 7.611 | 52.0% | 42.83 |
| 15565 | 2.00810 | 7.449 | 52.5% | 45.32 |
| 16384 | 2.00299 | 7.411 | 52.5% | 47.77 |

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix**  the drum. He played it every day, and everyone liked to listen.
One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.
In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Sample**  drum again. From that day on, Tim and the bird played together, and they both laughed and had fun. And from that day on, Tim and the

**Reference**  drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

[Full checkpoint artifacts](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T01) · [Recomputed validation and update counts](../../../results/T01/integrity.json) · [First-batch replay, exact match](../../../results/T01/hub-replay.json) · [Chat with T01](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T01) · [Experiment index](../experiments.md).

## Held-out evidence

The 95% intervals resample complete documents or complete question pairs for these fixed weights. The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.

| Panel | Windows | Loss | 95% interval | Token accuracy |
| --- | --- | --- | --- | --- |
| TinyStories | 2048 | 2.03590 | 2.010 to 2.061 | 51.6% |
| FineWeb-Edu | 1024 | 6.27314 | 6.219 to 6.327 | 11.4% |
| FineWeb-Edu · ASCII | 289 | 6.10892 | 6.017 to 6.203 | — |

### Paired reasoning

A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context for opposite answers. Coin is a simulated fair guess on each question. The location and container rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).

| Task | Condition | Pairs | Individual | Both | 95% interval for both |
| --- | --- | --- | --- | --- | --- |
| recall | intact | 256 | 77.3% | 54.7% | 48.4% to 60.9% |
| recall | removed | 256 | 50.0% | 0.0% | 0.0% to 0.0% |
| recall | coin | 256 | 50.6% | 26.6% | 21.1% to 32.0% |
| deduction | intact | 256 | 66.4% | 36.7% | 30.9% to 42.6% |
| deduction_location | intact | 128 | 85.2% | 70.3% | 62.5% to 78.1% |
| deduction_container | intact | 128 | 47.7% | 3.1% | 0.8% to 6.2% |
| deduction | removed | 256 | 49.8% | 0.0% | 0.0% to 0.0% |
| deduction_location | removed | 128 | 50.0% | 0.0% | 0.0% to 0.0% |
| deduction_container | removed | 128 | 49.6% | 0.0% | 0.0% to 0.0% |
| deduction | coin | 256 | 49.0% | 21.1% | 16.4% to 26.2% |
| deduction_location | coin | 128 | 48.0% | 18.8% | 12.5% to 25.8% |
| deduction_container | coin | 128 | 50.0% | 23.4% | 16.4% to 31.2% |

### Generation

Loss uses the fixed timing subset of reference continuations. Latencies cover a full batch. Repeat measures the share of four-token spans already seen in the same continuation.

| Rule | Batch | Loss | p50 ms | p90 ms | Tokens/s | Repeat |
| --- | --- | --- | --- | --- | --- | --- |
| Left to right | 1 | 1.99076 | 61.9 | 62.8 | 516.5 | 0.2% |
| Left to right | 8 | 1.99076 | 169.2 | 187.6 | 1471.9 | 0.2% |
| Confidence × 1 | 1 | 2.02627 | 74.5 | 77.6 | 428.9 | 0.2% |
| Confidence × 1 | 8 | 2.02627 | 180.2 | 198.7 | 1394.2 | 0.2% |
| Confidence × 4 | 1 | 2.88944 | 19.0 | 20.9 | 1667.6 | 0.0% |
| Confidence × 4 | 8 | 2.88944 | 46.1 | 49.7 | 5518.1 | 0.0% |

First prompt and unedited batch-one continuations from the first timed repeat for each policy.

<pre> like it a lot.&quot;
Mom said, &quot;No, Lily, you can&#x27;t order a bone from the museum. These bones are not for dogs. They are for learning and looking. They are very special and rare.&quot;
Lily was sad. She did not understand why Rex could not have a bone. She thought Rex would be a good learner and looker too.
Ben saw that Lily was sad. He had an idea. He whispered to Dad,</pre>

**Left to right**

<pre> &quot;Here, we are going to keep the bone?&quot; There&#x27;s we belonged to them.
Ben and Lily felt sorry to Rex again. They said, &quot;</pre>

**Confidence × 1**

<pre> &quot;Go away, Rex. Go can to life have allowed to get lost. You cannot use our search to use crayon to make people happy.&quot;
She</pre>

**Confidence × 4**

<pre> &quot;id ran to away?&quot; He Dad said the hug saw his face and a sad face named Rex. Lily thought Rex, Pe. She gave her mom teeth</pre>

[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)
