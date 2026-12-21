# How should diffusion language models reuse earlier layers?

{{HEADLINE}}

Diffusion fills gaps in a story. Can two ways of reusing earlier layers help it predict the ending? [Manifold-constrained hyper-connections (mHC)](https://arxiv.org/abs/2512.24880) keep four versions of the text in memory. [Block Attention Residuals (AttnRes)](https://arxiv.org/abs/2603.15031) select information from earlier layers. The [hybrid](https://arxiv.org/html/2610.13630v1#S4.SS4) adds both signals.

We trained [{{RUNS}} small Transformers](#completed-models-by-objective) in PyTorch with [{{SIZES}} parameters each](#model-sizes). We compared [masked diffusion](https://arxiv.org/abs/2406.07524), [block diffusion](https://arxiv.org/abs/2503.09573) and autoregressive next-token prediction (AR). We included [Multi-Stream Attention Residuals (MSAR)](https://arxiv.org/html/2610.13630v1#S3.SS3) as an alternative.

[Paper](reports/paper.pdf) · [Read with animations]({{PAGES}}paper.html) · [Interactive results]({{PAGES}}) · [Video]({{PAGES}}figures/token-replay.mp4) · [Chat]({{PAGES}}chat.html) · [Checkpoints](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm) · [Run locally](#running-the-study) · [All runs](#ordered-run-matrix)

## Which model predicted the endings best?

**Lower loss means better predictions.** Each cell shows **loss (training minutes)** averaged over {{SEEDS}} seeds on the same {{TEST}} held-out stories. Bold marks the lowest loss in nats per token. Plain uses standard residuals. Hybrid combines mHC and AttnRes.

{{SCORES}}

**Fastest to train** · Plain in every family. **Lowest average loss** · mHC for both diffusion models, AR with MSAR overall. Times include validation. Each seed changes the starting weights and training examples.

[Loss and time by model, with variation across seeds](#completed-models-by-objective) · [How we measured time](reports/compute.md) · [Held-out scores](reports/endpoints.md)

{{PAIRWISE}}

## What did we measure?

We show the first {{PREFIX}} tokens of a story and hide the next {{TARGETS}}. A **token** can be a word, part of a word or punctuation. Before revealing each hidden token, we record the probability the model gave it. The score is the average negative log probability, in nats per token. A model can earn a better score even if its first choice stays the same.

We also checked whether the results carried over to [educational web text](#held-out-gains-by-objective), whether predictions changed when we [changed a fact](#a-paired-example), and [how long a continuation took](#measured-held-out-evaluation-and-generation). The test stories were reused [after the first results became public](#run-order-and-data), which limits independent confirmation.

### See the predictions one token at a time

![Five masked models score the same reference ending. Green marks a correct first choice, orange a miss. Each bar shows the probability assigned to the original token.](docs/figures/next-token.gif)

All five models chose “drum” first. None guessed “more” next. Later, the hybrid correctly guessed “a” where the standard model chose “Tim”. One token later, the standard model got “great” right and the hybrid guessed “loud”. Every model sees the **original** words up to that point. This is the first validation example, separate from the held-out test.

[Inspect any token]({{PAGES}}#stories) · [Recorded predictions and probabilities](docs/examples.json) · [How to rebuild the GIF and video](docs/guide.md#rebuild-the-readme-and-media)

### What happens when the models choose their own words?

Here is the last line of the same prompt and the complete continuations for seed {{SEED}}. These samples run left to right. Each model sees the words it generated. The fixed length can cut a sentence short.

{{SAMPLES}}

The masked hybrid repeats “From that day on”, the block hybrid introduces a film, and the original story stays with the bird. A single sample can illustrate errors. The test averages above measure how well the models predicted the text that was actually written.

### Watch the model fill the gaps

Now the two hybrids choose the blank they are most confident about before sampling a token. They read the same story about Tim and a singing bird. Each fills **one token per step**. **Masked diffusion** can choose any of the 32 blanks. **Block diffusion** finishes the first 16 before it sees the next 16.

![All 32 generation steps for masked diffusion on the left and block diffusion on the right. In step two, one fills “all” and the other skips a blank to fill “day”.](docs/figures/token-replay.svg)

**Orange** marks the new choice. **Green** marks earlier choices. A **purple** tile belongs to a future block. Both models open with “drum all day long.” The masked model fills the “s” in “voices” on step 17 and waits until step 32 to add “voice”. Neither model saw the original ending. These are unedited samples from the first validation prompt.

**[Play the side-by-side video]({{PAGES}}figures/token-replay.mp4)** · [Download the MP4](docs/figures/token-replay.mp4) · [Pause or choose any step](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/#token-replay) · [All choices, probabilities and sentences](reports/token-replay.md) · [Masked trace](results/examples/T01-confidence1.json) · [Block trace](results/examples/T09-confidence1.json) · [Reproduce both samples](docs/guide.md#trace-a-masked-continuation)

### What if the model fills four blanks at once?

![T01 starts with a masked ending to a story about Tim and a singing bird. It fills four positions at a time, sometimes skipping over blanks.](docs/figures/denoising.svg)

The purple tiles show the original ending for comparison. The model sees only the prompt and 32 blanks. Each round it picks the four positions where it is most confident, then samples a token for each. **Orange** marks the new tokens. **Green** marks earlier choices.

This is the same validation prompt and a separate unedited sample from the masked hybrid. The model starts with “drum” but soon loses the thread of the story. Both illustrations use a different reveal order from the main scoring run.

[Pause or step through the animation](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/#denoising) · [Read each round as text](reports/denoising.md) · [Recorded inputs and output](results/examples/T01-confidence4.json) · [How to reproduce it](docs/guide.md#trace-a-masked-continuation) · [Progress and results](#progress-and-key-results)

### How does the story end?

**[Chat with the trained models](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html)** · Send a message or start a story, watch each token appear, then retry the same prompt with another checkpoint. These are story-completion models. Dialogue gives them two characters to write about. The [browser implementation](docs/chat.md) loads the selected weights from Hugging Face and processes your text locally.

Try the same prompt with the [masked hybrid](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T01), [block hybrid](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T09) or [autoregressive hybrid](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T08). Switch checkpoints in the chat and press **Retry** to compare continuations. [Browser checks and example replies for every model](reports/browser-chat.md)

[![A real reply from T01, showing the token order and inference log](docs/figures/chat.png)](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html)

The [interactive reader](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/#stories) shows the first 16 validation stories in their original order for every completed checkpoint. Select a model and a token to compare its prediction with the original. The free continuation shows what the model wrote on its own. The colored squares show a separate test where the model sees the real continuation one token at a time. [Raw examples and scores](reports/validation.md)

![Sampled continuations and teacher-forced predictions on the first shared story](docs/figures/stories.png)

## Evidence and figures

The summary graphic and conference poster show the **gain over standard residuals**. They compare how much each family improved. The [absolute scores](#which-model-predicted-the-endings-best) answer which model predicted best.

[Share the summary graphic](docs/figures/social.png) · [Full-size conference poster](docs/figures/poster.png) · [Interactive residual paths]({{PAGES}}#design)

![Study summary and evidence](docs/figures/social.png)

![Study design, prior evidence for all eight combinations, matched evaluation and validation results](docs/figures/poster.png)

The [landscape poster for printing](reports/poster.pdf) brings the baseline scores, paired seed differences, training time and a missed prediction together. [Open the full-resolution image](docs/figures/conference.png)

![Landscape poster with matched model scores, all training seeds, the registered comparison and an example where the plain model was correct](docs/figures/conference.png)

## How the experiment works

In a standard Transformer, each layer adds its changes to a running representation of the text. A later layer reads that sum. In the hybrid, one path mixes several running representations and another selects earlier groups of layers. Their sum becomes the input to the next computation.

![The hybrid reads four parallel streams and earlier layer outputs, adds the two signals and updates the streams](docs/figures/hybrid.svg)

Compare the paths for [standard residuals](docs/figures/standard.svg), [mHC](docs/figures/mhc.svg), [AttnRes](docs/figures/attnres.svg) and [MSAR](docs/figures/msar.svg). [Explore each layer]({{PAGES}}#design)

[MDLM](https://arxiv.org/abs/2406.07524) denoises missing tokens with a bidirectional Transformer. [Block diffusion](https://arxiv.org/abs/2503.09573) works through neighboring groups of 16 tokens, conditioning each group on earlier clean groups. The autoregressive (AR) control predicts the next token from a causal prefix. We train all three from scratch. [The discrete mask objective](https://arxiv.org/pdf/2409.02908v6#page=4) averages within each positive mask count. [DUEL](https://arxiv.org/abs/2603.01367) justifies the common likelihood under the stated left-to-right reveal rule. Parallel decoding gets a separate score.

| Residual design | What a sublayer can read | Why test it? |
| --- | --- | --- |
| [Direct hybrid](https://arxiv.org/html/2610.13630v1#S4.SS4) | Sum of the stream read and the depth read | Main intervention |
| [Block MSAR](https://arxiv.org/html/2610.13630v1#S3.SS3) | Four views of summed outputs from earlier layers | Alternative without persistent stream mixing |
| Standard | One running sum | Reference for absolute benefit |
| [Block AttnRes](https://arxiv.org/abs/2603.15031) | A learned weighted average across earlier layer groups | Is depth selection sufficient? |
| [mHC](https://arxiv.org/abs/2512.24880) | Four persistent streams with iterative row and column normalization. {{MHC_COL_NOTE}} | Is stream routing sufficient? |

The direct combination is a published autoregressive ablation. [Alimaskina et al.](https://arxiv.org/abs/2610.18407) tested a related multi-stream architecture for denoising. Our contribution is a controlled comparison with the same held-out continuations. [Literature](reports/literature-review.md) · [Existing results](reports/state-of-the-art-review.md) · [Methods](reports/standardized-methods-review.md) · [Exact architecture](reports/architecture.md).

### From stories to test scores

![The study from screening through paired scoring](docs/figures/pipeline.svg)

The [data pipeline](src/residual_lab/corpus.py) screens overlapping stories and builds a tokenizer on training text. For a given seed, every architecture gets the same story windows. [Training](reports/preregistration.md) saves intermediate weights and validation predictions. We freeze the final weights before testing, then compare models on the same passages and archive their token probabilities. The [reproduction tests](tests/test_heldout_reproduction.py) rebuild scores from those records.

{{SCHEDULE}}

### A paired example

| Context | Candidate to score | Correct answer |
| --- | --- | --- |
| The bag was in the hall. The box was in the shed. Jo left the key in the **bag**. | The key was in the … | hall |
| The bag was in the hall. The box was in the shed. Jo left the key in the **box**. | The key was in the … | shed |

This is an illustration. The scored items use balanced alternatives and equal token lengths. Both answers must change correctly within a pair to get credit for that pair. The evaluation also removes the decisive fact and compares with random choices. [A prompt audit](reports/reviews/06-reasoning-cues.md) found that some items can be answered by preferring the only candidate location in the story. We report the original combined score alongside the subset where both locations appear. These probes cannot establish broad reasoning ability.

**How often did both answers change correctly?** Higher is better here. These are the masked models on seed {{SEED}}. Recall asks for a stated location. Deduction connects an object to its container and then to a location. The last column isolates the deduction pairs where both possible locations appear.

{{PROBES}}

The hybrid scored below the standard model on recall and slightly above it on deduction. When both locations appeared, every masked model on this seed scored below the random control.{{REASONING_NOTE}} Removing the key fact gives the same prompt with opposite correct answers, so a deterministic model must miss at least one. The random row uses the recorded independent guesses. [All seeds, controls and intervals](reports/endpoints.md) · [Why the shortcut matters](reports/reviews/06-reasoning-cues.md) · [Constant-choice audit](reports/audit-sensitivity.md#4-reasoning-probe-constant-choice-invariance-deduction_container)

### What would count as evidence?

On the [first matched validation seed](reports/reviews/22-first-objective-contrast.md), the hybrid helped both masked diffusion and autoregression. The improvement was larger for masked diffusion, but the paired interval for the difference included zero. Block diffusion showed a clearer advantage over the autoregressive gain on these stories. It is a secondary comparison. [See the estimates and intervals](reports/validation-effects.md).

On [validation for the complete first seed](reports/reviews/25-seed-17.md), the answer depended on the baseline. The hybrid improved on standard residuals and AttnRes alone in all three objectives. Its advantage over mHC alone was uncertain in every objective. In block diffusion, the gain from using both methods was smaller than the sum of their separate gains. The [timing records](reports/trajectories.md) show that the standard models reached their own final loss faster than the hybrids matched it.

For each seed we subtract hybrid loss from standard loss in each family. Then we subtract the AR improvement from the masked improvement. A positive difference supports the direction of the primary prediction. The masked improvement itself must be positive to claim a benefit there. We report all seed values and paired document intervals. With three seeds the smallest two-sided exact sign-test probability is 0.25. We also show individual-method comparisons, interactions, transfer and failures.

The model size and training data are deliberately small. Matching source tokens leaves different numbers of predicted targets, additional routing parameters and different compute costs. A bidirectional reconstruction score cannot be read as left-to-right perplexity.

### Independent audit highlights

{{AUDIT_SUMMARY}}

## Explained in three levels of detail

### In layman terms

Most modern AI text models write one word at a time from left to right. A **diffusion language model** works differently: you show it a story with blanks at the end, and it tries to fill in those blanks in parallel rounds, starting with the easiest guesses.

Inside every neural network, text passes through a stack of layers—like passing a draft down an assembly line. Usually, each layer just adds its notes onto one single sheet of paper (a **standard residual**). Recent research proposed two richer ways to pass information forward: keeping four parallel notebooks that mix their contents at every step (**mHC**), or letting each layer look back and cherry-pick earlier drafts from previous groups of layers (**Block AttnRes**).

We asked a simple question: **if you give a diffusion model both memory upgrades at once (the hybrid), does it help more than giving the same upgrade to a standard left-to-right model?** We trained 45 small story-writing models under identical story exposure across three random seeds to find out.

The clear positive result is that **upgrading the memory path reliably beat plain residuals** in every family, and the hybrid beat AttnRes alone in both diffusion types. The clear negative results are just as informative: **using both upgrades together yielded less than the sum of their separate gains** (sub-additivity), **mHC alone was faster and slightly lower-loss on average in diffusion**, and none of these small models reliably followed swapped facts when both candidate answers appeared in the story.

### In plainer terms

To test whether multi-stream routing (mHC) and depth attention (Block AttnRes) complement each other in text diffusion, we ran a controlled 3 × 5 × 3 factorial matrix (`masked diffusion`, `block diffusion`, `autoregression` × `standard`, `mHC`, `AttnRes`, `direct hybrid`, `MSAR` × seeds `17, 29, 43`). Every checkpoint shares the same {{LAYERS}}-layer, {{WIDTH}}-wide Transformer backbone ({{SIZES}} parameters), training-only 4,094-token byte-level BPE tokenizer, and `134.2M` source tokens per seed.

All three objectives are evaluated on the exact same `2,048` TinyStories continuations (96 visible prefix tokens, 32 hidden targets) under a common deterministic left-to-right reveal rule, plus `1,024` FineWeb-Edu transfer passages, synthetic counterfactual fact-change pairs, and timed batch-1/batch-8 generation.

Across TinyStories, the direct hybrid beat plain residuals and AttnRes alone in both diffusion objectives, while mHC alone trained faster and achieved marginally lower mean loss (differences not statistically significant after Holm multiplicity adjustment or across seeds). In autoregression, unlike diffusion, adding AttnRes to mHC (`ar.M-J`) produced a small gain that replicated across all three seeds. However, an [independent audit](reports/reviews/42-independent-audit.md) showed that the primary relative contrast (`D = masked.G − ar.G`) varies sharply across seeds—Seed 17 drives over four-fifths of the average while Seeds 29 and 43 individually span zero—and that raw FineWeb-Edu averages are heavily affected by `{{UNSEEN_PCT}}` unseen-byte target tokens whose output classes never appeared in TinyStories training.

### In expert terms

This study evaluates the direct sum of [manifold-constrained hyper-connections (mHC; Xie et al., 2025)](https://arxiv.org/abs/2512.24880) and [Block Attention Residuals (AttnRes; Kimi Team, 2026)](https://arxiv.org/abs/2603.15031), alongside [Multi-Stream Attention Residuals (MSAR; Qin et al., 2026)](https://arxiv.org/abs/2610.13630), across [MDLM masked diffusion](https://arxiv.org/abs/2406.07524), [BD3-LM block diffusion (block size 16)](https://arxiv.org/abs/2503.09573), and causal AR. Denoising objectives use the exact time-independent positive-count discrete ELBO estimator of [Zheng et al. (2024, Prop. 3.1)](https://arxiv.org/abs/2409.02908), and block diffusion enforces packed `[noisy, clean]` staircase attention and block-causal MSAR convolutions (`4, 8, 12` taps) verified by perturbation tests. Common-policy likelihood scoring follows [DUEL (2026)](https://arxiv.org/abs/2603.01367).

{{EXPERT_AUDIT_PARA}}

### Jargon glossary (layman & expert definitions)

| Term | Layman explanation | Expert definition |
| --- | --- | --- |
| **Masked diffusion (MDLM)** | Hides random words across a passage and trains the model to guess all blanks using surrounding context on both sides. | Bidirectional absorbing-state discrete diffusion denoiser ([Sahoo et al., 2024](https://arxiv.org/abs/2406.07524)) trained via time-agnostic positive-count ELBO ([Zheng et al., 2024](https://arxiv.org/abs/2409.02908)). |
| **Block diffusion (BD3-LM)** | Fills blanks one 16-token chunk at a time, reading finished earlier chunks cleanly while denoising the current chunk. | Semi-autoregressive block denoiser ([Arriola et al., 2025](https://arxiv.org/abs/2503.09573)) with packed 256-token `[noisy, clean]` staircase attention and clean-block KV/history caching. |
| **Autoregression (AR)** | Predicts each next word strictly from left to right using only earlier words. | Causal next-token factorized language model trained with shifted teacher-forced cross-entropy over all 128 positions. |
| **mHC** | Keeps four parallel memory streams per word and mixes them with balanced weights so signals neither explode nor vanish. | Manifold-constrained hyper-connections ([Xie et al., 2025](https://arxiv.org/abs/2512.24880)): 4-stream width expansion with sigmoid pre/post gates and 20-cycle Sinkhorn–Knopp transport intended to lie on the Birkhoff doubly-stochastic polytope. |
| **Block AttnRes** | Lets each layer score and blend summaries of earlier layer groups rather than relying only on the latest sum. | Block Attention Residuals ([Kimi Team, 2026](https://arxiv.org/abs/2603.15031)): learned per-sublayer pseudo-query softmax over RMS-normalized block-summed depth histories plus the embedding. |
| **Direct hybrid** | Simply adds the output of mHC’s four-stream memory read and Block AttnRes’s depth lookup before each sublayer. | Additive fusion `u = Hᵀa + A` updating both persistent 4-stream state and block depth history with shared sublayer output `Δ` ([Qin et al., 2026, §4.4](https://arxiv.org/html/2610.13630v1#S4.SS4)). |
| **MSAR** | Builds four temporary filtered views of earlier layers on demand and combines them with gates, without four persistent streams. | Multi-Stream Attention Residuals ([Qin et al., 2026, §3.3](https://arxiv.org/html/2610.13630v1#S3.SS3)): raw + causal depthwise 1D convolutions (widths `4, 8, 12`) with per-view depth softmax and sigmoid output gating. |
| **Nats per token & perplexity** | A surprise score where lower is better; `exp(loss)` is roughly how many equally likely words the model was choosing among. | Mean negative natural log-likelihood `−(1/T) ∑ log p_θ(x_t | context)` under the fixed DUEL reveal policy; perplexity equals `exp(NLL)`. |
| **Sub-additivity (`S`)** | Combining two improvements helps less than adding their individual gains together. | Interaction contrast `S = (B − J) − [(B − M) + (B − A)] = M + A − B − J`; `S < 0` indicates redundant/overlapping gains. |
| **Difference-in-differences (`D`)** | Compares how much the hybrid helped diffusion versus how much the same hybrid helped a standard left-to-right model. | Primary cross-objective contrast `D = masked.G − ar.G = (B_masked − J_masked) − (B_ar − J_ar)`. |
| **Document CI vs. seed `t`-test (`SE_total`)** | Document CIs ask if the gap holds on new stories for *these trained checkpoints*; seed tests ask if retraining from scratch reproduces it. | Fixed-weights paired whole-document bootstrap (`SE_doc`) vs. `df = 2` paired `t`-test across training seeds and crossed random-effects `SE_total` ([Bouthillier et al., 2021](https://arxiv.org/abs/2103.03098)). |
| **Holm correction** | Tightens the bar for calling a difference statistically significant when running many tests at once. | Step-down Holm–Bonferroni familywise error-rate control across the 12 post hoc paired document t-tests. |
| **Unseen-byte OOV confounder** | Web pages contain symbols/characters never seen in children’s stories, adding noisy surprise spikes unrelated to grammar. | `{{UNSEEN_CLASSES}}` single-byte BPE classes receive zero positive targets on TinyStories, inflating FineWeb-Edu loss on `{{UNSEEN_PCT}}` of target tokens and affecting prefix embeddings outside the `{{CLEAN128_N}}` Clean-128 windows ([audit table](reports/audit-sensitivity.md#2-fineweb-edu-transfer-confounder-seen-bytes-prefix-unseen-bytes--clean-128-windows)). |

### Execution data flow

When you run the study end to end, data moves through five reproducible stages:

1. **Corpus & screening (`uv run reslab data` → [`corpus.py`](src/residual_lab/corpus.py), [`overlap.py`](src/residual_lab/overlap.py)):** Downloads pinned TinyStories and FineWeb-Edu shards, screens exact duplicates, 50-word spans, and Jaccard ≥ 0.8 five-word shingle overlaps via exact prefix filtering, trains the training-only 4,094-token byte-level BPE tokenizer, and writes locked per-seed crop orders and reasoning probes (`results/data/manifest.json`).
2. **Restartable GPU training (`uv run reslab run` / `queue` → [`train.py`](src/residual_lab/train.py), [`engine.py`](src/residual_lab/engine.py)):** Trains each scheduled checkpoint (`T01`–`T45`) in BF16 with Triton Sinkhorn/MSAR kernels and CUDA graphs, logging real-time updates, prompts, and NVML telemetry to `logs/` and `results/T*/updates.jsonl.zst`, saving recoverable checkpoints and validation snapshots.
3. **Frozen diagnostics & held-out evaluation (`uv run reslab diagnose` / `evaluate` → [`diagnose.py`](src/residual_lab/diagnose.py), [`evaluate.py`](src/residual_lab/evaluate.py), [`score.py`](src/residual_lab/score.py)):** Verifies frozen SHA-256 weight manifests, runs post-training path ablations & Sinkhorn audits (`balance.py`), scores all held-out panels under exact DUEL left-to-right likelihood, archives per-token compressed log-probabilities (`*.jsonl.zst`), evaluates counterfactual reasoning pairs, and benchmarks generation policies.
4. **Statistical aggregation & independent audit (`uv run reslab render` → [`analysis.py`](src/residual_lab/analysis.py), [`pairwise.py`](src/residual_lab/pairwise.py), [`audit_sensitivity.py`](src/residual_lab/audit_sensitivity.py)):** Recomputes preregistered contrasts (`results/analysis.json`), post hoc Holm-adjusted tests (`results/pairwise.json`), and hierarchical/confounder audit diagnostics (`results/audit-sensitivity.json`, `reports/audit-sensitivity.md`), then renders all SVGs, Playwright PNGs/PDFs (`paper.pdf`, `poster.pdf`), `docs/study.json`, and `README.md` with zero hand-typed numbers.
5. **Local inspection & browser inference (`uv run reslab serve` → `docs/index.html`, `docs/chat.html`):** Serves the interactive study explorer and client-side ONNX Runtime Web chat locally on loopback without needing a GPU.

### Features and technologies

| Capability | Technologies & implementation |
| --- | --- |
| **Core modeling & custom GPU kernels** | Python 3.13, [PyTorch](https://pytorch.org/) (BF16, SDPA, CUDA graphs), [Triton](https://triton-lang.org/) custom Sinkhorn–Knopp (`kernels.py`) & MSAR depth/conv (`msar_gpu.py`) kernels, [Safetensors](https://huggingface.co/docs/safetensors). |
| **Data screening & tokenization** | [Hugging Face Tokenizers 0.22.1](https://github.com/huggingface/tokenizers/tree/v0.22.1) (byte-level BPE), exact prefix-filtered Jaccard & 50-word span screening (`overlap.py`), [python-zstandard](https://python-zstandard.readthedocs.io/) archives. |
| **Statistical & forensic verification** | [NumPy](https://numpy.org/), [SciPy](https://scipy.org/) (paired bootstrap, paired t-tests, Wilcoxon signed-rank, exact power quadrature, Holm/BH-FDR adjustment), [mpmath](https://mpmath.org/), [pytest](https://docs.pytest.org/) automated verification suite. |
| **Publication, plots & media** | Custom deterministic SVG generators (`art.py`, `seed_plot.py`, `heldout_plot.py`), [Playwright](https://playwright.dev/python/) headless Chromium for A4 PDF paper & 140 × 90 cm conference poster, [FFmpeg](https://ffmpeg.org/) & Pillow for GIF/MP4 replays, [pypdf](https://pypdf.readthedocs.io/). |
| **Interactive web UI & browser chat** | Static HTML/CSS/JS GitHub Pages explorer (`docs/index.html`), [ONNX Runtime Web](https://onnxruntime.ai/) (`docs/chat.html`, verified by Node.js tests), real-time NVML/psutil telemetry monitor. |
| **Environment & artifact publishing** | [uv](https://docs.astral.sh/uv/) locked environment (`uv.lock`), [GitHub CLI](https://cli.github.com/), [Hugging Face Hub](https://huggingface.co/docs/huggingface_hub/). |

## Running the study

To try the models without installing anything, open [browser chat]({{PAGES}}chat.html). To explore the saved results locally, install [Git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/getting-started/installation/). The locked environment uses Python 3.13 on Windows x64.

```powershell
git clone https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm.git
Set-Location hyperconnections-attention-residuals-diffusion-llm
uv sync --frozen
uv run reslab serve
```

Open [the local dashboard](http://127.0.0.1:8765/). The read-only server shows the saved curves, prompts, outputs and system measurements without a GPU. During local training the monitor shows live examples and telemetry. The [public explorer]({{PAGES}}) uses the published snapshot.

![Dashboard screenshot](docs/figures/dashboard.png)

| What you can do | How it works |
| --- | --- |
| [Compare checkpoints](docs/chat.md) | The browser loads the selected weights from Hugging Face and uses ONNX Runtime Web to run the model locally. |
| [Check the reported scores](reports/pairwise.md) | Python and pytest reconstruct the comparisons from saved predictions. |
| [Train and resume](docs/guide.md#run-locally) | PyTorch uses a BF16-capable CUDA GPU. The training loop saves model and optimizer state for recovery. |
| [Rebuild the publication](docs/guide.md#rebuild-the-readme-and-media) | Python builds the tables and SVGs. Playwright renders the paper and screenshots. FFmpeg encodes the GIF and video. |

From a second terminal in the checkout, the first command verifies the results without inference. The second downloads the masked hybrid and samples a new ending on the CPU. Prompts are logged locally.

```powershell
uv run --frozen python -m pytest -q tests/test_heldout_reproduction.py tests/test_pairwise.py tests/test_readme.py
uv run --frozen python -m residual_lab.reproduce T01 --hub --cpu --prompt "Tim heard a bird singing in the old tree. He picked up his drum and"
```

Follow the [reproduction guide](docs/guide.md) for setup, checkpoint recovery, local monitoring, testing and publication. Use `uv run --frozen python -m residual_lab.readme` for the README and media, or `uv run reslab render` to rebuild all evidence views.

## Reproduce the corpus

The [training exposure audit](reports/training-exposure.md) counts how many stories, identical windows and individual token positions are shared across seeds. All models for one seed receive the same ordered story windows. Across seeds, the training text changes along with initialization and diffusion corruption.

From the repository root, copy `.env.example` to `.env` with local storage paths. Use `uv run python -m residual_lab.corpus` for the pinned files, screening, tokenizer and per-seed crop manifests. Raw text and arrays stay local. The [data protocol](reports/preregistration.md#data-boundaries) explains the protected splits. Run `uv run pytest tests/test_data.py` for offline fixtures.

To try a completed checkpoint without rebuilding the corpus, use `uv run python -m residual_lab.reproduce T01 --hub`. The [replay guide](docs/guide.md#replay-a-published-checkpoint) also covers custom story prompts and the CPU reference.

## Run order and data

The [registered order](config/runs.csv) covers seeds 17, 29 and 43. Each seed starts with masked diffusion, then block diffusion, then AR. Each family tests the hybrid, MSAR, standard, AttnRes and mHC, in that order. Stable IDs identify models, even when their order differs.

**Completed scope.** The [first evaluation](reports/amendments.md#evaluation-after-t24) covered every model through T24. After seeing [those scores](results/first-wave/analysis.json), the researcher requested [all remaining runs](reports/amendments.md#completing-the-registered-matrix-after-seeing-test-scores). The [fixed continuation](config/continuation.json) completed seed 29 autoregression and then seed 43. We [froze all additional models together](results/continuation-checkpoints.json) before scoring them. Comparisons use only matched seeds. Reusing the same test stories limits independent confirmation.

Only [TinyStories GPT-4 Clean](https://huggingface.co/datasets/karpathy/tinystories-gpt4-clean/tree/0397e27157956705a0260709da3095bb9c43d6a7) supplies training stories and the tokenizer fit. [FineWeb-Edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/tree/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/sample/10BT) is a transfer set. Keep the two corpora separate. See [data terms and software notices](NOTICE.md).

## Reproducibility

Use Python 3.13, [uv](https://docs.astral.sh/uv/), the committed lock file and a CUDA-capable PyTorch installation. Store credentials outside the checkout. The [Hub study repository](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm) contains the publication snapshots, checkpoint weights, configurations and example outputs. Follow [protocol amendments](reports/amendments.md) and [reviews](reports/reviews/) alongside the results.

### Execution checklist

- [x] Publish the [design](reports/preregistration.md) and review it against the [primary sources](reports/standardized-methods-review.md).
- [x] Build the data screen, models, scoring tools, restartable training and visual reporting.
- [x] [Check](results/verification.json) losses, gradients, masks, direct and cached execution, recovery and resource estimates.
- [x] Lock the tier, train through T24 and publish validation checkpoints. Freeze the [included models](results/frozen-checkpoints.json) before testing.
- [x] Score the first set and [check the results from saved predictions](reports/reviews/36-held-out-evidence.md).
- [{{TRAINED}}] Complete the [remaining training runs](config/continuation.json) using the original schedule.
- [{{EVALUATED}}] Evaluate the second set and [reconstruct the matched comparisons](tests/test_heldout_reproduction.py).
- [{{EVALUATED}}] [Review the completed matrix](reports/reviews/38-completed-matrix.md) and report the results, limitations and costs.
- [x] Conduct two passes of [independent scientific audit](reports/reviews/42-independent-audit.md) ([deep forensic audit](reports/reviews/43-deep-scientific-audit.md)) and publish [script-generated sensitivity diagnostics](reports/audit-sensitivity.md).

### Future work

The scheduled matrix is complete. These are proposals for a new study.

- [ ] Register the hybrid versus mHC comparison on fresh training seeds and previously unseen stories.
- [ ] Give each design the same training time to test whether the small loss differences survive a fixed compute budget.
- [ ] Build fact-change tests where both candidate locations always appear and balance the order of the alternatives.
- [ ] Apply weight decay to `mixers.*` parameters, increase Sinkhorn–Knopp iterations (or adopt exact mHC-lite), run per-architecture LR/WD sweeps across 16+ independent seeds (to reach 80% power on `D`), and evaluate transfer on clean-vocabulary domains.

## Detailed results

[Models and scores](#completed-models-by-objective) · [Progress and results](#progress-and-key-results) · [Held-out comparisons](#held-out-gains-by-objective) · [Cost of completing the matrix](#cost-of-completing-the-matrix) · [Gain and cost](#what-did-the-hybrid-gain-and-cost) · [Progress by seed](#remaining-training-by-seed) · [Training hardware](#measured-training-time-hardware-and-energy) · [Generation costs](#measured-held-out-evaluation-and-generation) · [All scheduled runs](#ordered-run-matrix)

{{OVERVIEW}}

{{LEAD}}

<!-- combinations -->
## Diffusion LLM + mHC + Attention Residuals

Can we improve text prediction by combining all three? Earlier work reports gains for two pairs, one using mHC-lite. For diffusion with depth attention, we found a related model but no controlled held-out gain.

Diffusion switches between full-sequence masked diffusion (Yes) and autoregressive next-token prediction (AR, No). mHC means manifold-constrained hyper-connections. AttnRes means Block Attention Residuals.

| Diffusion LM | mHC | AttnRes | Architecture | Earlier evidence · lower loss is better | Our runs |
| :---: | :---: | :---: | --- | --- | --- |
| No | No | No | AR baseline | Pile loss 1.898. [Qin](https://arxiv.org/html/2610.13630v1#S4.SS4) | T02, T14, T26 |
| **Yes** | No | No | Masked diffusion | FineWeb-Edu validation reconstruction loss 3.6055. [Alimaskina](https://arxiv.org/html/2610.18407v1#A2) | T03, T15, T27 |
| No | **Yes** | No | AR + mHC | Pile loss 1.871 vs 1.898 for standard residuals. [Qin](https://arxiv.org/html/2610.13630v1#S4.SS4) | T06, T18, T30 |
| No | No | **Yes** | AR + AttnRes | Pile loss 1.867 vs 1.898 for standard residuals. [Qin](https://arxiv.org/html/2610.13630v1#S4.SS4) | T04, T16, T28 |
| No | **Yes** | **Yes** | mHC + AttnRes | Direct sum achieved 1.861 Pile loss vs 1.867 for AttnRes alone. [Qin](https://arxiv.org/html/2610.13630v1#S4.SS4) | T08, T20, T32 |
| **Yes** | **Yes** | No | Diffusion + mHC | Four-stream mHC-lite reduced reconstruction loss from 3.6055 to 3.5422. The mixer differs. [Alimaskina](https://arxiv.org/html/2610.18407v1#A2) | T07, T19, T31 |
| **Yes** | No | **Yes** | Diffusion + AttnRes | A related denoiser reached 0.386 training loss at all three block sizes. No held-out gain was established. [Kairos](https://arxiv.org/html/2610.12495v1#S5.SS1) | T05, T17, T29 |
| **Yes** | **Yes** | **Yes** | **All three** | Our search found no verified text diffusion experiment combining both residual methods. This is our main test. [Review](https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm/blob/main/reports/literature-review.md) | **T01, T13, T25** |

Compare numbers only within a source and metric. The earlier losses come from different corpora, scales and objectives. Run IDs follow seeds 17, 29 and 43. Block diffusion and Multi-Stream Attention Residuals (MSAR) are separate extensions.

**What we test.** Does adding both residual methods lower continuation loss more in masked diffusion than in autoregression? We also test whether the joint gain exceeds the sum of the individual gains.
<!-- /combinations -->

[Evidence and caveats](reports/combinations.md) · [Explore all eight combinations](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/#combinations) · [Preregistration](reports/preregistration.md) · [Run matrix](reports/runs.md) · [Progress](reports/progress.md) · [Research plan](reports/plan.md) · [Hub collection](https://huggingface.co/collections/BurnyCoder/residual-architectures-in-text-diffusion-6b27136da20210a27c83e5b2)

## What the validation runs showed

These comparisons follow individual checkpoints during training. The [held-out story test](#which-model-predicted-the-endings-best) above uses the final models across all seeds.

### First three-way checkpoint on validation

The [first masked hybrid](reports/reviews/07-T01.md) learned to continue stories. With its weights frozen, removing either the stream read or the depth read made the original continuations less likely. Replacing the learned depth weights with an equal average hurt more than removing the depth read. In a separate task, matching the average read weights to visible and masked tokens gave lower reconstruction loss than swapping them.

{{INTERVENTIONS}}

The trained hybrid relied on both paths. When we [trained mHC from scratch](#which-model-predicted-the-endings-best) without the depth path, its mean test loss was slightly lower than the hybrid’s. [T01 measurements](results/T01/diagnostics.json) · [All interventions](reports/interventions.md)

These are interventions on one trained network. The [numerical audit](reports/reviews/09-finite-normalization.md) also found that the registered mixing procedure leaves measurable column-sum errors.

In the [first matched training comparison](reports/reviews/11-T03.md), the hybrid assigned more probability to the actual story continuations than the standard masked model. Standard residuals trained faster and used less GPU memory. The [first MSAR checkpoint](reports/reviews/10-T37.md) had slightly lower loss than the hybrid, with a paired interval that includes zero. These observations concern validation on the first seed. Neither comparison establishes that the hybrid needs both paths or that diffusion benefits more than autoregression.

In the [first complete masked set](reports/reviews/13-masked-seed-17.md), the hybrid narrowly improved on mHC alone in average loss. The paired interval includes zero. Adding up the separate gains would overpredict what the hybrid gained on this seed, though the interaction interval also includes zero. Replacing learned stream mixing with the identity matrix damaged mHC alone more than the hybrid. This difference across separately trained networks cannot establish that one pathway compensates for the other. See the [paired changes and intervals](reports/validation-effects.md).

![T01 continuation and reconstruction loss changes with paired 95% document intervals](docs/figures/interventions-T01.svg)

### What reaches each layer?

The [interactive figure](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/#reads) shows both vectors before addition. The top panel shows their average lengths. The bottom panel shows how closely they point in the same direction. At the first read, the depth path has only the embedding and all four streams hold copies of it. Alignment there follows from the design. Later reads can differ. These are averages on a [fixed validation batch](src/residual_lab/diagnose.py), so neither the larger vector nor the higher cosine identifies a better model.

![Stream and depth read lengths and cosine similarity at every sublayer and the language head of the first masked hybrid](docs/figures/readouts-T01.svg)

### Can a better prediction save time?

The [compute report](reports/compute.md) gives remaining training time by seed, a separate evaluation allowance and a GPU energy estimate from the recorded power samples. Open **Time and energy** in the [training monitor](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/#monitor) to compare timing assumptions.

The [first block hybrid](reports/reviews/15-T09.md) had lower validation loss than the full masked hybrid and took about twice as long to train. Removing either read also hurt prediction in this model. Comparing the two hybrids changes the training objective. To estimate what adding the residual methods did, compare each hybrid with its own standard baseline.

The [first block MSAR comparison](reports/reviews/16-T43.md) shows a tradeoff. The hybrid predicted the reference continuations better, while MSAR trained faster and {{BLOCK_MSAR_VRAM_NOTE}}. The ordering by loss reversed relative to the first masked comparison. Only the block comparison had a paired interval excluding zero. These observations concern the first seed. The [storage interruption and recovery](reports/amendments.md) also limit timing comparisons.

Against the [standard block baseline](reports/reviews/17-T10.md), both the hybrid and MSAR reached lower validation loss at the end of training. Each first matched the baseline’s final loss after seeing fewer tokens, yet each took more than three times as many active minutes to do so. The [recorded checkpoints](reports/trajectories.md) show how the answer changes when we measure time instead of tokens.

On the first seed, [AttnRes alone](reports/reviews/18-T11.md) reduced validation loss relative to standard residuals in both diffusion models. Its most likely token was correct slightly more often in block diffusion and less often in masked diffusion. Increasing the probability of the right answer does not always make it the model’s first choice.

In [autoregression on that same seed](reports/reviews/23-T04.md), AttnRes alone took nearly twice as long as standard residuals. Its final loss was slightly higher and the paired interval included zero. Replacing the trained depth weights with equal weights was much more damaging. A trained model can depend on a mechanism even when a simpler model learns just as well.

In the [first complete block comparison](reports/reviews/19-block-seed-17.md), the hybrid had the lowest average validation loss. Its lead over mHC alone was uncertain, and combining the methods gave less than the sum of their individual gains. Some [mHC mixing matrices](reports/interventions.md) still had columns that summed to far more or less than one after normalization. The constraint is approximate.

The [first autoregressive hybrid](reports/reviews/20-T08.md) predicted the reference continuations better than either diffusion hybrid. It also learned from more target tokens and trained directly on next-token prediction. To measure how much the combined design helps, we compare each hybrid with its own standard baseline.

An architecture may need fewer stories and still take longer to train. We compare losses after the same number of source tokens, following [Wang’s BabyLM study](https://aclanthology.org/2026.babylm-main.68.pdf#page=5). The [timing table](reports/trajectories.md) also shows when each model first matched its baseline’s final validation loss. This exploratory comparison uses scheduled measurements and leaves the training duration unchanged.

On the [first masked seed](reports/trajectories.md#time-to-the-standard-models-final-loss), every alternative reached that loss after seeing fewer tokens. All took longer on this GPU. The curves below show loss reduction relative to standard residuals. Above zero favors the alternative. The initial dip for MSAR and AttnRes reversed as training continued.

![Change in validation loss relative to standard residuals at equal training exposure](docs/figures/validation-gains.svg)

### Learning curves and training cost

[Plot the paired differences]({{PAGES}}#effects) · [Seed estimates and 95% document intervals](reports/validation-effects.md) · [First matched review](reports/reviews/10-T37.md)

![Masked diffusion validation comparisons with matched seeds and paired document intervals](docs/figures/effects.png)

[Validation loss by source tokens](docs/figures/nll-tokens.svg) · [Post-warmup zoomed loss (update ≥ 2,048)](docs/figures/nll-tokens-zoom.svg) · [Loss by elapsed minutes](docs/figures/nll-minutes.svg) · [Post-warmup loss by minutes](docs/figures/nll-minutes-zoom.svg) · [Token accuracy](docs/figures/accuracy-tokens.svg)

![Validation learning curves](docs/figures/nll-tokens.svg)

![Post-warmup zoomed validation loss curves (update ≥ 2,048, non-zero y-axis showing convergence separation)](docs/figures/nll-tokens-zoom.svg)

[Matched validation inputs, samples and references](reports/experiments/experiments.md)

![Measured training throughput and peak tensor allocation](docs/figures/training-efficiency.svg)

## Time, hardware and energy

{{HARDWARE}}

## Measurements for every run

[Interactive explorer]({{PAGES}}) · [Paper](reports/paper.pdf) · [All experiments](reports/experiments/experiments.md) · [Data inventory](results/data/manifest.json)

[Same prompt across checkpoints](reports/validation.md) · [Intervention effects and intervals](reports/interventions.md) · [Held-out scores, paired effects, reasoning and generation](reports/endpoints.md)

{{RESULTS_TABLE}}

[Paired validation differences and intervals](reports/validation-effects.md) · [First masked hybrid review](reports/reviews/07-T01.md) · [Public checkpoint replay](results/T01/hub-replay.json) · [Download T01](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T01)

## Ordered run matrix

Train h left uses observed rates for unfinished runs. The other estimates retain the original timing scenario. Completed runs have a dash in the remaining-time column. ¹ The last two columns give measured minutes and hours. Training includes validation and checkpointing. Evaluation includes scoring, controls and generation after model loading. Both exclude publication gaps and discarded work. The estimates use the planned allowances and locked training tier. See [measurements](reports/progress.md) for GPU, CPU and RAM. A dash indicates missing evidence. See [evaluation codes](reports/runs.md#extra-checks).

{{MATRIX}}
