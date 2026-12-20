# How should diffusion language models reuse earlier layers?

When a model fills gaps in a story, it must keep the words it can see and use them to guess the words that are missing. We test two ways of carrying that information through a Transformer. One keeps four running representations. The other lets each layer look back at earlier layers. We also try their direct combination and a different method called Multi-Stream Attention Residuals (MSAR).

We train small models on TinyStories. For a common test we show 96 tokens, hide the next 32 and score each missing word piece before revealing it. Lower loss means the model gave the real continuation more probability. We ask whether the combined design helps a masked diffusion model more than it helps an ordinary left-to-right predictor. We also test educational web text, simple context changes and the cost of producing a continuation.

[Preregistration](reports/preregistration.md) · [Run matrix](reports/runs.md) · [Progress](reports/progress.md) · [Research plan](reports/plan.md) · [Hub collection](https://huggingface.co/collections/BurnyCoder/residual-architectures-in-text-diffusion-6b27136da20210a27c83e5b2)

## Reproduce the corpus

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), run `uv sync` from the repository root and copy `.env.example` to `.env` with local storage paths. Use `uv run python -m residual_lab.corpus` for the pinned files, screening, tokenizer and per-seed crop manifests. Raw text and arrays stay local. The [data protocol](reports/preregistration.md#data-boundaries) explains the protected splits. Run `uv run pytest tests/test_data.py` for offline fixtures.

{{STATUS}}

## How the experiment works

[MDLM](https://arxiv.org/abs/2406.07524) denoises missing tokens with a bidirectional Transformer. [Block diffusion](https://arxiv.org/abs/2503.09573) works through neighboring groups of 16 tokens, conditioning each group on earlier clean groups. The autoregressive (AR) control predicts the next token from a causal prefix. We train all three from scratch. [The discrete mask objective](https://arxiv.org/pdf/2409.02908v6#page=4) averages within each positive mask count. [DUEL](https://arxiv.org/abs/2603.01367) justifies the common likelihood under the stated left-to-right reveal rule. Parallel decoding gets a separate score.

| Residual design | What a sublayer can read | Why test it? |
| --- | --- | --- |
| [Direct hybrid](https://arxiv.org/html/2610.13630v1#S4.SS4) | Sum of the stream read and the depth read | Main intervention |
| [Block MSAR](https://arxiv.org/html/2610.13630v1#S3.SS3) | Four views of summed outputs from earlier layers | Alternative without persistent stream mixing |
| Standard | One running sum | Reference for absolute benefit |
| [Block AttnRes](https://arxiv.org/abs/2603.15031) | A learned weighted average across earlier layer groups | Is depth selection sufficient? |
| [mHC](https://arxiv.org/abs/2512.24880) | Four persistent streams with near doubly stochastic mixing | Is stream routing sufficient? |

The direct combination is a published autoregressive ablation. [Alimaskina et al.](https://arxiv.org/abs/2610.18407) tested a related multi-stream architecture for denoising. Our contribution is a controlled comparison with the same held-out continuations. [Literature](reports/literature-review.md) · [Existing results](reports/state-of-the-art-review.md) · [Methods](reports/standardized-methods-review.md) · [Exact architecture](reports/architecture.md).

### A paired example

| Context | Candidate to score | Correct answer |
| --- | --- | --- |
| The bag was in the hall. The box was in the shed. Jo left the key in the **bag**. | The key was in the … | hall |
| The bag was in the hall. The box was in the shed. Jo left the key in the **box**. | The key was in the … | shed |

This is an illustration. The scored items use balanced alternatives and equal token lengths. Both answers must change correctly within a pair to get credit for that pair. The evaluation also removes the decisive fact and compares with random choices. These probes cannot establish broad reasoning ability.

### What would count as evidence?

For each seed we subtract hybrid loss from standard loss in each family. Then we subtract the AR improvement from the masked improvement. A positive difference supports the direction of the primary prediction. The masked improvement itself must be positive to claim a benefit there. We report all seed values and paired document intervals. With three seeds the smallest two-sided exact sign-test probability is 0.25. We also show individual-method comparisons, interactions, transfer and failures.

The model size and training data are deliberately small. Matching source tokens leaves different numbers of predicted targets, additional routing parameters and different compute costs. A bidirectional reconstruction score cannot be read as left-to-right perplexity.

## Run order and data

Use seeds 17, 29 and 43 in sequence. For each seed start with masked diffusion, then block diffusion, then AR. Within each family train the hybrid, MSAR, standard, AttnRes and mHC, in that order. The **Order** column of [the schedule](config/runs.csv) controls execution. Stable IDs identify models, even when their order differs.

Only [TinyStories GPT-4 Clean](https://huggingface.co/datasets/karpathy/tinystories-gpt4-clean/tree/0397e27157956705a0260709da3095bb9c43d6a7) supplies training stories and the tokenizer fit. [FineWeb-Edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/tree/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/sample/10BT) is a transfer set. Keep the two corpora separate. See [data terms and software notices](NOTICE.md).

## Reproducibility

Use Python 3.13, [uv](https://docs.astral.sh/uv/), the committed lock file and a CUDA-capable PyTorch installation. Store credentials outside the checkout. The [Hub study repository](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm) contains publication snapshots and will hold checkpoint artifacts. Follow [protocol amendments](reports/amendments.md) and [reviews](reports/reviews/) alongside the results.

### Planned execution

1. Publish the design and review it against the primary sources.
2. Build the data screen, models, scoring tools, restartable training and visual reporting. Publish code before executing initial tests.
3. Confirm small-instance losses and gradients, masks, direct and cached execution, recovery and resource estimates.
4. Lock the tier, train the matrix and publish validation checkpoints. Keep the final tests sealed.
5. Freeze available endpoints, score held-out panels and audit all claims.

