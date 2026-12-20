# How the masked hybrid filled the gaps

[Watch or pause the animation](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/#denoising) · [Sampling record](../results/examples/T01-confidence4.json) · [Reproduction guide](../docs/guide.md#trace-a-masked-continuation)

The [first validation prompt](../results/T01/validation/16384.json) begins partway through a story. The generator read 96 prompt tokens followed by 32 mask tokens. It had no access to the original ending. At each blank, confidence is the probability of the most likely token. In every round the model chose the four blanks with the highest confidence, then sampled independently at those positions before updating the context. Each ellipsis below stands for one or more missing pieces. Positions start at one after the prompt.

## What the model read

the drum. He played it every day, and everyone liked to listen.

One day, Tim was playing his drum when he heard a shout. The shout came from a big tree. Tim was scared, but he wanted to know who shouted. He walked to the tree and looked up.

In the tree, he saw a little bird. The bird was not shouting at Tim. The bird was singing along with the drum. Tim was happy, and he played his

## How its continuation developed

| Round | Positions filled | Continuation so far |
| --- | --- | --- |
| 1 | 1, 2, 3, 4 | drum. The sun … |
| 2 | 5, 6, 7, 8 | drum. The sun made out, and … |
| 3 | 9, 10, 13, 14 | drum. The sun made out, and it made … The sing … |
| 4 | 11, 12, 15, 16 | drum. The sun made out, and it made music. The sing in the … |
| 5 | 17, 19, 22, 23 | drum. The sun made out, and it made music. The sing in the song … him … clapped " … |
| 6 | 18, 20, 21, 25 | drum. The sun made out, and it made music. The sing in the song watched him. and clapped " …!" … |
| 7 | 24, 26, 28, 31 | drum. The sun made out, and it made music. The sing in the song watched him. and clapped "Tim!", … was … moment … |
| 8 | 27, 29, 30, 32 | drum. The sun made out, and it made music. The sing in the song watched him. and clapped "Tim!", that was a fun moment he |

**Original ending** · drum more. The bird sang louder, and they made a great song together. From that day on, Tim and the bird were best friends, and they played

The first word fits the prompt. The model then introduces the sun without explanation, and the line about the song watching Tim is difficult to interpret. Both sequences stop at a fixed token count. The first draw was retained unchanged. This is one qualitative example, separate from the accuracy and generation benchmarks.

The [illustration protocol](amendments.md#20-december-2026--illustrative-denoising-example) uses T01, sampling seed 65537, CPU FP32 and the [confidence4 rule](../src/residual_lab/score.py). The [recorder](../src/residual_lab/sampling_trace.py) checked that an uninstrumented call gave identical tokens. The [renderer](../src/residual_lab/denoising_art.py) uses the same saved states for this table and the animation.
