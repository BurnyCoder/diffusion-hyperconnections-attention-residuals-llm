# One story, two denoising orders

[Play, pause or choose any step](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/#token-replay) · [Display protocol](amendments.md#20-december-2026--paired-token-replay) · [Reproduction commands](../docs/guide.md#trace-a-masked-continuation)

![T01 and T09 fill their continuations one token per step. The first sixteen decisions of T09 stay inside its first block.](../docs/figures/token-replay.svg)

## What both models read

the drum. He played it every day, and everyone liked to listen.

One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.

In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

**Hidden reference** · drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

**Masked diffusion** · drum all day long. In the end, the bird joined the bird in the voices. "We must go home!" Tim said. The bird told Tim

**Block diffusion** · drum all day long. But then, something unexpected happened. The bird came back to the tree and had a joke. Tim won the moment and told his friends

Both begin with the same phrase. Their stories then diverge. The masked sample repeats “bird” and the block sample introduces an unexplained joke. Neither continuation establishes how often a model succeeds. The display ends after 32 tokens, even mid-sentence.

## Which piece appeared when

The two hybrids each see the same 96 prompt tokens. [T01](../results/examples/T01-confidence1.json) can fill any blank. [T09](../results/examples/T09-confidence1.json) fills its first 16 positions before seeing the second group. Its [cache](../src/residual_lab/score.py) holds the prompt and each completed block. Purple “later” tiles have no input or probability yet.

Position counts from one after the prompt. A ␣ stands for a space. **Max** is the probability of the most likely token at the chosen blank. That value determines which blank is selected. **Draw** is the probability assigned to the token actually sampled there. It can be far lower. See the [one-token sampling rule](../src/residual_lab/score.py) and [recorder](../src/residual_lab/sampling_trace.py).

| Step | T01 pos. | T01 token | T01 max | T01 draw | T09 pos. | T09 token | T09 max | T09 draw |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | ␣drum | 91.03% | 91.03% | 1 | ␣drum | 90.76% | 90.76% |
| 2 | 2 | ␣all | 38.83% | 13.57% | 3 | ␣day | 51.22% | 8.30% |
| 3 | 3 | ␣day | 96.24% | 96.24% | 2 | ␣all | 97.56% | 97.56% |
| 4 | 4 | ␣long | 83.35% | 15.53% | 4 | ␣long | 83.48% | 13.97% |
| 5 | 5 | . | 98.71% | 98.71% | 5 | . | 99.16% | 99.16% |
| 6 | 7 | ␣the | 23.31% | 6.13% | 6 | ␣But | 65.67% | 2.61% |
| 7 | 8 | ␣end | 77.69% | 77.69% | 8 | , | 76.37% | 76.37% |
| 8 | 10 | ␣the | 67.30% | 67.30% | 7 | ␣then | 63.74% | 63.74% |
| 9 | 9 | , | 93.88% | 5.85% | 11 | ␣happened | 62.89% | 62.89% |
| 10 | 6 | ␣In | 94.59% | 94.59% | 9 | ␣something | 99.95% | 99.95% |
| 11 | 11 | ␣bird | 81.50% | 81.50% | 10 | ␣unexpected | 96.53% | 96.53% |
| 12 | 12 | ␣joined | 22.01% | 0.86% | 12 | . | 94.20% | 94.20% |
| 13 | 13 | ␣the | 53.18% | 11.52% | 13 | ␣The | 93.59% | 93.59% |
| 14 | 14 | ␣bird | 59.94% | 1.99% | 14 | ␣bird | 78.50% | 78.50% |
| 15 | 15 | ␣in | 51.88% | 1.79% | 16 | ␣back | 49.05% | 4.15% |
| 16 | 16 | ␣the | 58.59% | 58.59% | 15 | ␣came | 88.48% | 88.48% |
| 17 | 18 | s | 54.53% | 0.10% | 17 | ␣to | 31.09% | 12.08% |
| 18 | 19 | . | 65.18% | 65.18% | 18 | ␣the | 33.27% | 32.09% |
| 19 | 20 | ␣" | 56.55% | 0.17% | 20 | ␣and | 61.79% | 61.79% |
| 20 | 23 | ␣go | 36.72% | 0.81% | 19 | ␣tree | 62.29% | 62.29% |
| 21 | 26 | ␣Tim | 40.48% | 40.48% | 21 | ␣had | 25.28% | 0.39% |
| 22 | 27 | ␣said | 62.88% | 62.88% | 22 | ␣a | 59.14% | 59.14% |
| 23 | 25 | !" | 66.17% | 66.17% | 25 | ␣Tim | 30.25% | 5.78% |
| 24 | 28 | . | 57.12% | 57.12% | 23 | ␣joke | 44.28% | 1.10% |
| 25 | 24 | ␣home | 55.50% | 55.50% | 24 | . | 66.12% | 66.12% |
| 26 | 29 | ␣The | 46.19% | 46.19% | 26 | ␣won | 41.55% | 0.06% |
| 27 | 30 | ␣bird | 92.34% | 92.34% | 27 | ␣the | 91.03% | 91.03% |
| 28 | 21 | We | 46.47% | 4.01% | 28 | ␣moment | 50.87% | 0.03% |
| 29 | 22 | ␣must | 42.50% | 42.50% | 29 | ␣and | 63.60% | 63.60% |
| 30 | 31 | ␣told | 21.65% | 0.45% | 30 | ␣told | 27.20% | 0.48% |
| 31 | 32 | ␣Tim | 86.44% | 86.44% | 31 | ␣his | 66.25% | 26.99% |
| 32 | 17 | ␣voice | 9.25% | 7.77% | 32 | ␣friends | 31.37% | 31.37% |

## Read every step

An ellipsis covers one or more missing pieces. T01 can sample a suffix before its stem. Step 17 fills the letter “s” at position 18. Step 32 fills “voice” at position 17 to form “voices”.

| Step | Masked diffusion | Block diffusion |
| --- | --- | --- |
| 0 | … | … |
| 1 | drum … | drum … |
| 2 | drum all … | drum … day … |
| 3 | drum all day … | drum all day … |
| 4 | drum all day long … | drum all day long … |
| 5 | drum all day long. … | drum all day long. … |
| 6 | drum all day long. … the … | drum all day long. But … |
| 7 | drum all day long. … the end … | drum all day long. But …, … |
| 8 | drum all day long. … the end … the … | drum all day long. But then, … |
| 9 | drum all day long. … the end, the … | drum all day long. But then, … happened … |
| 10 | drum all day long. In the end, the … | drum all day long. But then, something … happened … |
| 11 | drum all day long. In the end, the bird … | drum all day long. But then, something unexpected happened … |
| 12 | drum all day long. In the end, the bird joined … | drum all day long. But then, something unexpected happened. … |
| 13 | drum all day long. In the end, the bird joined the … | drum all day long. But then, something unexpected happened. The … |
| 14 | drum all day long. In the end, the bird joined the bird … | drum all day long. But then, something unexpected happened. The bird … |
| 15 | drum all day long. In the end, the bird joined the bird in … | drum all day long. But then, something unexpected happened. The bird … back … |
| 16 | drum all day long. In the end, the bird joined the bird in the … | drum all day long. But then, something unexpected happened. The bird came back … |
| 17 | drum all day long. In the end, the bird joined the bird in the …s … | drum all day long. But then, something unexpected happened. The bird came back to … |
| 18 | drum all day long. In the end, the bird joined the bird in the …s. … | drum all day long. But then, something unexpected happened. The bird came back to the … |
| 19 | drum all day long. In the end, the bird joined the bird in the …s. " … | drum all day long. But then, something unexpected happened. The bird came back to the … and … |
| 20 | drum all day long. In the end, the bird joined the bird in the …s. " … go … | drum all day long. But then, something unexpected happened. The bird came back to the tree and … |
| 21 | drum all day long. In the end, the bird joined the bird in the …s. " … go … Tim … | drum all day long. But then, something unexpected happened. The bird came back to the tree and had … |
| 22 | drum all day long. In the end, the bird joined the bird in the …s. " … go … Tim said … | drum all day long. But then, something unexpected happened. The bird came back to the tree and had a … |
| 23 | drum all day long. In the end, the bird joined the bird in the …s. " … go …!" Tim said … | drum all day long. But then, something unexpected happened. The bird came back to the tree and had a … Tim … |
| 24 | drum all day long. In the end, the bird joined the bird in the …s. " … go …!" Tim said. … | drum all day long. But then, something unexpected happened. The bird came back to the tree and had a joke … Tim … |
| 25 | drum all day long. In the end, the bird joined the bird in the …s. " … go home!" Tim said. … | drum all day long. But then, something unexpected happened. The bird came back to the tree and had a joke. Tim … |
| 26 | drum all day long. In the end, the bird joined the bird in the …s. " … go home!" Tim said. The … | drum all day long. But then, something unexpected happened. The bird came back to the tree and had a joke. Tim won … |
| 27 | drum all day long. In the end, the bird joined the bird in the …s. " … go home!" Tim said. The bird … | drum all day long. But then, something unexpected happened. The bird came back to the tree and had a joke. Tim won the … |
| 28 | drum all day long. In the end, the bird joined the bird in the …s. "We … go home!" Tim said. The bird … | drum all day long. But then, something unexpected happened. The bird came back to the tree and had a joke. Tim won the moment … |
| 29 | drum all day long. In the end, the bird joined the bird in the …s. "We must go home!" Tim said. The bird … | drum all day long. But then, something unexpected happened. The bird came back to the tree and had a joke. Tim won the moment and … |
| 30 | drum all day long. In the end, the bird joined the bird in the …s. "We must go home!" Tim said. The bird told … | drum all day long. But then, something unexpected happened. The bird came back to the tree and had a joke. Tim won the moment and told … |
| 31 | drum all day long. In the end, the bird joined the bird in the …s. "We must go home!" Tim said. The bird told Tim | drum all day long. But then, something unexpected happened. The bird came back to the tree and had a joke. Tim won the moment and told his … |
| 32 | drum all day long. In the end, the bird joined the bird in the voices. "We must go home!" Tim said. The bird told Tim | drum all day long. But then, something unexpected happened. The bird came back to the tree and had a joke. Tim won the moment and told his friends |

Each checkpoint used the first available validation story, sampling seed 65537, batch size one and CPU FP32. The generator received only the prompt. The [training code](../src/residual_lab/objective.py) samples a corruption level directly. This replay shows generation from blank positions. It is separate from the left-to-right [likelihood measurement](preregistration.md#primary-endpoint) and the [four-token illustration](denoising.md).
