# Validation examples and comparisons

These are the first validation prompts in frozen order. Each model samples a continuation without the true suffix. Panel accuracy counts the most likely token when the true preceding tokens are provided. That score does not describe a single free sample. All prompts and outputs from each validation point are in the associated [raw records](../results/).

### Matched final validation loss

Each model cell shows a run ID and its final loss or training status. A percentage counts saved updates in an unfinished run. On hold means postponed. Only completed runs contribute to the two differences. Each row compares the same validation stories, seed and number of training updates. Lower loss in nats per target token is better. A positive difference favors the method on the right of the subtraction sign. A dash means the comparison is pending. These descriptive validation results cannot settle the held-out hypothesis.

| Seed<br>Objective | Standard | mHC | AttnRes | Direct hybrid | MSAR | Standard − hybrid | Hybrid − MSAR |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 17<br>Masked | T03<br>2.03888 | T07<br>2.00439 | T05<br>2.01795 | T01<br>2.00299 | T37<br>1.99263 | +0.03589 | +0.01036 |
| 17<br>Block | T10<br>1.83447 | T12<br>1.79345 | T11<br>1.80517 | T09<br>1.79030 | T43<br>1.80970 | +0.04417 | -0.01940 |
| 17<br>AR | T02<br>1.41181 | T06<br>1.39802 | T04<br>1.41362 | T08<br>1.39433 | T38<br>1.38830 | +0.01749 | +0.00603 |
| 29<br>Masked | T15<br>2.05337 | T19<br>2.00800 | T17<br>2.02212 | T13<br>2.00614 | T39<br>2.04016 | +0.04724 | -0.03402 |
| 29<br>Block | T22<br>1.83315 | T24<br>1.80014 | T23<br>1.82421 | T21<br>1.81678 | T44<br>1.81613 | +0.01637 | +0.00065 |
| 29<br>AR | T14<br>1.41470 | T18<br>1.38678 | T16<br>1.40689 | T20<br>1.39418 | T40<br>1.39488 | +0.02052 | -0.00071 |
| 43<br>Masked | T27<br>2.04644 | T31<br>2.00322 | T29<br>2.03358 | T25<br>2.02161 | T41<br>2.01446 | +0.02482 | +0.00715 |
| 43<br>Block | T34<br>1.81624 | T36<br>1.80123 | T35<br>1.81435 | T33<br>1.80608 | T45<br>1.83330 | +0.01016 | -0.02723 |
| 43<br>AR | T26<br>1.42192 | T30<br>1.39396 | T28<br>1.41666 | T32<br>1.38306 | T42<br>1.39697 | +0.03886 | -0.01391 |

## Masked · seed 17

**Same prefix** <code> the drum. He played it every day, and everyone liked to listen.</code><br><code>One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.</code><br><code>In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his</code>

**Reference** <code> drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played</code>

| Model | Residuals | Parameters | Panel loss | Panel accuracy | Sampled continuation |
| --- | --- | --- | --- | --- | --- |
| T03 | Standard | 6,099,648 | 2.03888 | 52.3% | <code> drum again. From that day on, Tim could listen to the bird, and he couldn&#x27;t listen to his friends. The bird learned that even if the same</code> |
| T07 | mHC | 6,542,664 | 2.00439 | 52.5% | <code> drum again. From that day on, Tim and the bird played together, and they both laughed and had fun. And not that it was a big magic drum</code> |
| T05 | AttnRes | 6,104,448 | 2.01795 | 52.0% | <code> drum again. He saw a bird singing and Sue clapped his hands. But then, something unexpected happened. The bird flew out, it landed on Tim&#x27;s back</code> |
| T01 | Direct hybrid | 6,547,464 | 2.00299 | 52.5% | <code> drum again. From that day on, Tim and the bird played together, and they both laughed and had fun. And from that day on, Tim and the</code> |
| T37 | MSAR | 6,298,675 | 1.99263 | 52.9% | <code> drum again. He saw a bird flying around and laughing. Tim liked the bird&#x27;s music and how the bird gave him a big hug.</code><br><code>From the bird</code> |

[Loss by source tokens](../docs/figures/nll-tokens-17.svg) · [Loss by time](../docs/figures/nll-minutes-17.svg) · [Accuracy by source tokens](../docs/figures/accuracy-tokens-17.svg)

[T01 samples](../results/T01/validation/16384.json) · [T37 samples](../results/T37/validation/16384.json) · [T03 samples](../results/T03/validation/16384.json) · [T05 samples](../results/T05/validation/16384.json) · [T07 samples](../results/T07/validation/16384.json)

## Block · seed 17

**Same prefix** <code> the drum. He played it every day, and everyone liked to listen.</code><br><code>One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.</code><br><code>In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his</code>

**Reference** <code> drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played</code>

| Model | Residuals | Parameters | Panel loss | Panel accuracy | Sampled continuation |
| --- | --- | --- | --- | --- | --- |
| T10 | Standard | 6,099,648 | 1.83447 | 55.4% | <code> drum every day. He forgot the language and the bird played hisoys about the drum. Tim took the drum and played it for a while, but</code> |
| T12 | mHC | 6,542,664 | 1.79345 | 56.2% | <code> drum every day. He forgot the sound and ran back down.</code><br><code>Tim and the bird played together and took turns not to be careless. They had lots of</code> |
| T11 | AttnRes | 6,104,448 | 1.80517 | 55.5% | <code> drum again. He became good at shouting and listening to everyone about their deaf game. And the bird lived happily ever, and Tim was not scared of</code> |
| T09 | Direct hybrid | 6,547,464 | 1.79030 | 56.4% | <code> drum again. From that day on, Tim and the bird played together, and they both laughed and had fun. And Tim, his film was not fun anymore</code> |
| T43 | MSAR | 6,298,675 | 1.80970 | 56.1% | <code> drum again. From that day on, Tim and the bird played together, and they always played and had fun. And from that day on, Tim always remembered</code> |

[Loss by source tokens](../docs/figures/nll-tokens-17.svg) · [Loss by time](../docs/figures/nll-minutes-17.svg) · [Accuracy by source tokens](../docs/figures/accuracy-tokens-17.svg)

[T09 samples](../results/T09/validation/16384.json) · [T43 samples](../results/T43/validation/16384.json) · [T10 samples](../results/T10/validation/16384.json) · [T11 samples](../results/T11/validation/16384.json) · [T12 samples](../results/T12/validation/16384.json)

## AR · seed 17

**Same prefix** <code> the drum. He played it every day, and everyone liked to listen.</code><br><code>One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.</code><br><code>In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his</code>

**Reference** <code> drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played</code>

| Model | Residuals | Parameters | Panel loss | Panel accuracy | Sampled continuation |
| --- | --- | --- | --- | --- | --- |
| T02 | Standard | 6,099,648 | 1.41181 | 63.3% | <code> drum again. From that day on, Tim and the bird played together, and they became best friends. They lived happily ever after, and Tim&#x27;s drum made</code> |
| T06 | mHC | 6,542,664 | 1.39802 | 63.3% | <code> drum again. From that day on, Tim and the bird played together, and they both had fun. They became best friends, and they lived happily ever after</code> |
| T04 | AttnRes | 6,104,448 | 1.41362 | 62.6% | <code> drum again. From that day on, Tim and the bird played together, and they both had lots of fun. And they were always honest friends, knowing they</code> |
| T08 | Direct hybrid | 6,547,464 | 1.39433 | 63.5% | <code> drum again. From that day on, Tim and the bird played together, and they both had fun. The unknown land was now a happy day for the little</code> |
| T38 | MSAR | 6,298,675 | 1.38830 | 63.6% | <code> drum again. From that day on, Tim and the bird played together, and they both had fun. They were not scared, they were happy and the &quot;</code> |

[Loss by source tokens](../docs/figures/nll-tokens-17.svg) · [Loss by time](../docs/figures/nll-minutes-17.svg) · [Accuracy by source tokens](../docs/figures/accuracy-tokens-17.svg)

[T08 samples](../results/T08/validation/16384.json) · [T38 samples](../results/T38/validation/16384.json) · [T02 samples](../results/T02/validation/16384.json) · [T04 samples](../results/T04/validation/16384.json) · [T06 samples](../results/T06/validation/16384.json)

## Masked · seed 29

**Same prefix** <code> the drum. He played it every day, and everyone liked to listen.</code><br><code>One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.</code><br><code>In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his</code>

**Reference** <code> drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played</code>

| Model | Residuals | Parameters | Panel loss | Panel accuracy | Sampled continuation |
| --- | --- | --- | --- | --- | --- |
| T15 | Standard | 6,099,648 | 2.05337 | 51.4% | <code> drum again. From that day on, Tim and the bird played together, and they couldn&#x27;t catch the drum anymore. Tim was very relaxed and the bird</code> |
| T19 | mHC | 6,542,664 | 2.00800 | 52.3% | <code> drum again. He became good at language all day. And everyone in the park learned that it is important to listen to your friends and say hello to everyone</code> |
| T17 | AttnRes | 6,104,448 | 2.02212 | 52.4% | <code> drum again. From that day on, Tim and the bird played together, and they had lots of fun. Tim was not scared of his drum anymore, but</code> |
| T13 | Direct hybrid | 6,547,464 | 2.00614 | 52.6% | <code> drum every day. He forgot the language and went outside to play, and he told him that the drum was not not to tell something. Tim wished he</code> |
| T39 | MSAR | 6,298,675 | 2.04016 | 51.4% | <code> drum again. From that day on, Tim and the bird played together, and they both had fun. They lived happily ever after. The bird and the bird</code> |

[Loss by source tokens](../docs/figures/nll-tokens-29.svg) · [Loss by time](../docs/figures/nll-minutes-29.svg) · [Accuracy by source tokens](../docs/figures/accuracy-tokens-29.svg)

[T13 samples](../results/T13/validation/16384.json) · [T39 samples](../results/T39/validation/16384.json) · [T15 samples](../results/T15/validation/16384.json) · [T17 samples](../results/T17/validation/16384.json) · [T19 samples](../results/T19/validation/16384.json)

## Block · seed 29

**Same prefix** <code> the drum. He played it every day, and everyone liked to listen.</code><br><code>One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.</code><br><code>In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his</code>

**Reference** <code> drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played</code>

| Model | Residuals | Parameters | Panel loss | Panel accuracy | Sampled continuation |
| --- | --- | --- | --- | --- | --- |
| T22 | Standard | 6,099,648 | 1.83315 | 55.4% | <code> drum again. From that day on, Tim and the bird played together, and they both had fun. They were not scared, and they lived happily ever after</code> |
| T24 | mHC | 6,542,664 | 1.80014 | 55.9% | <code> drum again. From that day on, Tim and the bird played together, and they both had fun. They were not not to tell each other&#x27;s name,</code> |
| T23 | AttnRes | 6,104,448 | 1.82421 | 55.3% | <code> drum every day. They were the best of friends. And every day, Tim was always playing with the drum when he went to his music. And the moral</code> |
| T21 | Direct hybrid | 6,547,464 | 1.81678 | 55.7% | <code> drum for a long time.</code><br><code>The next day, Tim played his drum and the bird ran back to. But when he woke up, the bear said,</code> |
| T44 | MSAR | 6,298,675 | 1.81613 | 55.8% | <code> drum every day. He forgot the song and made it even more fun. The bird was happy that the drum gave Tim a friend to relax. They became good</code> |

[Loss by source tokens](../docs/figures/nll-tokens-29.svg) · [Loss by time](../docs/figures/nll-minutes-29.svg) · [Accuracy by source tokens](../docs/figures/accuracy-tokens-29.svg)

[T21 samples](../results/T21/validation/16384.json) · [T44 samples](../results/T44/validation/16384.json) · [T22 samples](../results/T22/validation/16384.json) · [T23 samples](../results/T23/validation/16384.json) · [T24 samples](../results/T24/validation/16384.json)

## AR · seed 29

**Same prefix** <code> the drum. He played it every day, and everyone liked to listen.</code><br><code>One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.</code><br><code>In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his</code>

**Reference** <code> drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played</code>

| Model | Residuals | Parameters | Panel loss | Panel accuracy | Sampled continuation |
| --- | --- | --- | --- | --- | --- |
| T14 | Standard | 6,099,648 | 1.41470 | 62.8% | <code> drum again. From that day on, Tim and the bird played together, and they both had lots of fun. And they became best friends. And the moral</code> |
| T18 | mHC | 6,542,664 | 1.38678 | 63.2% | <code> drum again. From that day on, Tim and the bird played together, and they both had fun. They became best friends, and they lived happily ever after</code> |
| T16 | AttnRes | 6,104,448 | 1.40689 | 62.6% | <code> drum again. From that day on, Tim and the bird played together, and they both had fun. They became best friends, and Tim was not scared of</code> |
| T20 | Direct hybrid | 6,547,464 | 1.39418 | 63.0% | <code> drum again. From that day on, Tim and the bird played together, and they both had fun. They became best friends, and they lived happily ever after</code> |
| T40 | MSAR | 6,298,675 | 1.39488 | 63.2% | <code> drum again. From that day on, Tim and the bird played together, and they both had lots of fun. And the bird learned that even if it was</code> |

[Loss by source tokens](../docs/figures/nll-tokens-29.svg) · [Loss by time](../docs/figures/nll-minutes-29.svg) · [Accuracy by source tokens](../docs/figures/accuracy-tokens-29.svg)

[T20 samples](../results/T20/validation/16384.json) · [T40 samples](../results/T40/validation/16384.json) · [T14 samples](../results/T14/validation/16384.json) · [T16 samples](../results/T16/validation/16384.json) · [T18 samples](../results/T18/validation/16384.json)

## Masked · seed 43

**Same prefix** <code> the drum. He played it every day, and everyone liked to listen.</code><br><code>One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.</code><br><code>In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his</code>

**Reference** <code> drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played</code>

| Model | Residuals | Parameters | Panel loss | Panel accuracy | Sampled continuation |
| --- | --- | --- | --- | --- | --- |
| T27 | Standard | 6,099,648 | 2.04644 | 51.3% | <code> drum again. He learned that the bird could help. The bird liked the way, and he could sing. Tim was not scared anymore. He did not listen</code> |
| T31 | mHC | 6,542,664 | 2.00322 | 51.9% | <code> drum again. He became a good language. The bird played together, and Tim learned that it is important to listen to your friends. And that is how</code> |
| T29 | AttnRes | 6,104,448 | 2.03358 | 51.5% | <code> drum again. He became friends and showed it all his friends. They all played together, and they had fun, not not to hurt his drum anymore. Tim</code> |
| T25 | Direct hybrid | 6,547,464 | 2.02161 | 51.7% | <code> drum again. He became the best of friends. And from that day, Tim was always playing with the drum, not not to hurt his friends. And they</code> |
| T41 | MSAR | 6,298,675 | 2.01446 | 51.8% | <code> drum again. He saw a bird flying around him. The bird liked the way out of the tree.</code><br><code>Tim was not scared of the bird, but he</code> |

[Loss by source tokens](../docs/figures/nll-tokens-43.svg) · [Loss by time](../docs/figures/nll-minutes-43.svg) · [Accuracy by source tokens](../docs/figures/accuracy-tokens-43.svg)

[T25 samples](../results/T25/validation/16384.json) · [T41 samples](../results/T41/validation/16384.json) · [T27 samples](../results/T27/validation/16384.json) · [T29 samples](../results/T29/validation/16384.json) · [T31 samples](../results/T31/validation/16384.json)

## Block · seed 43

**Same prefix** <code> the drum. He played it every day, and everyone liked to listen.</code><br><code>One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.</code><br><code>In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his</code>

**Reference** <code> drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played</code>

| Model | Residuals | Parameters | Panel loss | Panel accuracy | Sampled continuation |
| --- | --- | --- | --- | --- | --- |
| T34 | Standard | 6,099,648 | 1.81624 | 56.0% | <code> drum again. He saw that the bird was happy too. They all played and had a fun time. And they all went to tell relax. Tim never heard</code> |
| T36 | mHC | 6,542,664 | 1.80123 | 56.2% | <code> drum again. From that day on, Tim and the bird played together, and they always played together. They were not scared anymore, and they were the best</code> |
| T35 | AttnRes | 6,104,448 | 1.81435 | 55.5% | <code> drum again. He became good at shouting and laughing at the big, friendly bird. And they both became friends, and they played happily ever after. And</code> |
| T33 | Direct hybrid | 6,547,464 | 1.80608 | 55.7% | <code> drum again. From that day on, Tim and the bird played together, and they were both very happy. The moral of the story is that if you don</code> |
| T45 | MSAR | 6,298,675 | 1.83330 | 55.3% | <code> drum every day. The bird and Tim became good friends. And they lived happily ever after. And the unexpected day was not to be relaxed, the bird</code> |

[Loss by source tokens](../docs/figures/nll-tokens-43.svg) · [Loss by time](../docs/figures/nll-minutes-43.svg) · [Accuracy by source tokens](../docs/figures/accuracy-tokens-43.svg)

[T33 samples](../results/T33/validation/16384.json) · [T45 samples](../results/T45/validation/16384.json) · [T34 samples](../results/T34/validation/16384.json) · [T35 samples](../results/T35/validation/16384.json) · [T36 samples](../results/T36/validation/16384.json)

## AR · seed 43

**Same prefix** <code> the drum. He played it every day, and everyone liked to listen.</code><br><code>One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.</code><br><code>In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his</code>

**Reference** <code> drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played</code>

| Model | Residuals | Parameters | Panel loss | Panel accuracy | Sampled continuation |
| --- | --- | --- | --- | --- | --- |
| T26 | Standard | 6,099,648 | 1.42192 | 62.9% | <code> drum even louder. The bird and the drum became friends. They liked to play together, and they were always happy when they heard the music. And they lived</code> |
| T30 | mHC | 6,542,664 | 1.39396 | 62.9% | <code> drum again. From that day on, Tim and the bird played together, and they became best friends. They lived happily ever after, relaxing in the park</code> |
| T28 | AttnRes | 6,104,448 | 1.41666 | 62.8% | <code> drum again. From that day on, Tim and the bird played together, and they both had fun. They were not scared, and they lived happily ever after</code> |
| T32 | Direct hybrid | 6,547,464 | 1.38306 | 63.3% | <code> drum again. He saw a girl named Sue playing with some toys too. Tim liked the drum and the bird. They became friends and relaxed together in the</code> |
| T42 | MSAR | 6,298,675 | 1.39697 | 63.7% | <code> drum again. He said &quot;hello&quot; to the bird, and the bird liked his drum too. They became friends and played together every day, making everyone</code> |

[Loss by source tokens](../docs/figures/nll-tokens-43.svg) · [Loss by time](../docs/figures/nll-minutes-43.svg) · [Accuracy by source tokens](../docs/figures/accuracy-tokens-43.svg)

[T32 samples](../results/T32/validation/16384.json) · [T42 samples](../results/T42/validation/16384.json) · [T26 samples](../results/T26/validation/16384.json) · [T28 samples](../results/T28/validation/16384.json) · [T30 samples](../results/T30/validation/16384.json)

[Validation controls](interventions.md) · [Data and outcomes](preregistration.md) · [All training curves](../docs/figures/nll-tokens.svg)
