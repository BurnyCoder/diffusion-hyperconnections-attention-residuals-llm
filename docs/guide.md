# Reproducing the study

**On TinyStories, the hybrid improved on plain diffusion and diffusion with AttnRes. With mHC alone, both diffusion models trained faster and achieved slightly lower mean loss.** The loss differences against mHC alone were inconclusive after correction for multiple comparisons. [Scores and timings](../README.md#which-model-predicted-the-endings-best) · [Uncertainty and individual seeds](../reports/pairwise.md)

The [web paper](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/paper.html) includes a [worked example](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/paper.html#examples). Play the GIF to see each model guess the next original token. Watch the video to see the masked and block models choose their own words. [Four-token rounds](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/paper.html#parallel) and [one-token decisions](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/paper.html#steps) have both animations and text transcripts. The [PDF](../reports/paper.pdf) includes recorded frames and links to the replays.

The [printable poster](../reports/poster.pdf) uses the 140 × 90 cm landscape format in the [NeurIPS 2026 main conference instructions](https://neurips.cc/Conferences/2026/PosterInstructions). The dimensions describe the print format. The [original portrait layout](figures/poster.png) focuses on prior work and study design. The [landscape preview](figures/conference.png) places the test comparisons beside the evaluation procedure and a validation example.

The scheduled study is complete. Start with the [run ledger](../reports/progress.md), [paired test estimates](../reports/endpoints.md#paired-effects), [review of the complete matrix](../reports/reviews/38-completed-matrix.md), and the [independent scientific audit](../reports/reviews/42-independent-audit.md) with its [script-generated sensitivity tables](../reports/audit-sensitivity.md). The [seed comparison](figures/seed-gains.svg) contrasts monitored validation with the story test and displays per-seed uncertainty alongside the three-seed average. The [cost breakdown](../reports/compute.md#cost-of-completing-the-matrix) separates the first release from the runs completed after those scores became public. You can check all numbers from the saved evidence without retraining (`uv run --frozen python -m residual_lab.audit_sensitivity` and `uv run --frozen python -m pytest -q tests/test_audit_sensitivity.py`).

To try a checkpoint directly, [open chat in your browser](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html). The same page is available at [local chat](http://127.0.0.1:8765/chat.html) during `uv run reslab serve`. See [model selection, generation and browser verification](chat.md).

## Get the code and data

Install [Git](https://git-scm.com/downloads), [uv](https://docs.astral.sh/uv/getting-started/installation/) and the NVIDIA driver for a BF16-capable CUDA device. Use a Windows x64 checkout for the locked environment. The paper renderer looks for Microsoft Edge, a local Chromium browser, or Playwright's browser install. The full study was designed for a single RTX 5070 Laptop GPU. Expect substantial local storage for raw data, memory-mapped text, optimizer checkpoints, model weights, logs and evidence. Use the same hardware and software for timing comparisons.

```powershell
git clone https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm.git
Set-Location hyperconnections-attention-residuals-diffusion-llm
uv sync --frozen
Copy-Item .env.example .env
uv run reslab data
uv run reslab verify
```

Set `RESLAB_HOME` to a private project data directory and `RESLAB_DATA` to a shared dataset cache in `.env` before downloading the corpora. The [pinned shards](../config/sources.json) are public. The [preregistered source ranges](../reports/preregistration.md#data-boundaries) determine the initial splits. The data command verifies their digests, builds a cross-split index, fits one byte-level vocabulary on training stories, and writes the crop order and reasoning prompts. Hashes of text metadata use LF endings. The public [manifest](../results/data/manifest.json) records the exact source identities and local artifacts. Preserve it for verification.

The duplicate screen orders five-word hashes globally by approximate frequency and hash, then verifies candidate matches using the actual word sets. At a Jaccard threshold of 4/5, a qualifying pair has at most one fifth of each set unmatched. Its first common item is therefore in both prefixes of length ⌊n/5⌋ + 1. This is the [prefix filter](https://www.vldb.org/pvldb/vol6/p1-bouros.pdf#page=4). Finite hashes, normalization, corpus selection and undetected paraphrases limit this screen. Within training, a 128-bit hash excludes exact duplicates. Exact 50-word matches are verified on protected splits. The BPE training code uses [Tokenizers 0.22.1](https://github.com/huggingface/tokenizers/tree/v0.22.1), since [the 1.0 Python API lacks the same trainer](https://github.com/huggingface/tokenizers/issues/2526).

## Replay a published checkpoint

After cloning the project and running `uv sync --frozen`, a completed run can be checked without downloading either training or evaluation corpora. The following commands replay [the published T01 checkpoint](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T01) and try a custom prompt. Substitute another run ID from the [matrix](../README.md#ordered-run-matrix) to compare checkpoints.

```powershell
uv run python -m residual_lab.reproduce T01 --hub
uv run python -m residual_lab.reproduce T01 --hub --prompt "Tim heard a bird singing in the old tree. He picked up his drum and"
```

The [replay command](../src/residual_lab/reproduce.py) resolves one [Hub revision](https://huggingface.co/docs/huggingface_hub/guides/download), checks the configuration, validation examples and SHA-256 weight digest against the checkout, and loads only [Safetensors](https://huggingface.co/docs/safetensors/api/torch). Omit `--hub` to use the local training export. Supply `--revision` with a full Hub commit ID for a pinned download.

With no prompt, the command compares the first validation batch with the score archive and logs all continuations. A custom prompt receives a single 32-token sample with no retry. Use at most 96 study tokens, with a multiple of 16 for block diffusion. The command rejects overlong inputs instead of cropping them. Prompts are written to local logs. Avoid sensitive data. Use `--cpu` for the FP32 reference. Numerical differences or changed random streams can change the samples on other devices or software versions. See [PyTorch reproducibility](https://docs.pytorch.org/docs/stable/notes/randomness.html).

If a Hub transfer fails during a cache write, check free space and access to the destination. For a replay only, a temporary shell setting for `RESLAB_DATA` redirects the [Hub cache](https://huggingface.co/docs/huggingface_hub/guides/manage-cache) to `models/hub` beside that dataset directory. Keep the training configuration unchanged. The Hub also documents [how to disable Xet](https://huggingface.co/docs/huggingface_hub/en/package_reference/environment_variables#hfhubdisablexet). Retry the same revision and verify the receipt. See the [block hybrid replay](../reports/reviews/15-T09.md#can-the-released-weights-be-reused).

## Trace a masked continuation

To reproduce [all 32 steps for both models](../reports/token-replay.md), use a new file for each model.

```console
uv run python -m residual_lab.sampling_trace --hub --single T01 --record tmp/masked.json
uv run python -m residual_lab.sampling_trace --hub --single T09 --record tmp/block.json
```

These are real samples under the [paired display protocol](../reports/amendments.md#20-december-2026--paired-token-replay). The sampler picks the remaining blank whose most likely token has the largest probability, then draws a token from that position's distribution. The draw may differ from the most likely token. The next call sees that sampled token. In [block diffusion](https://arxiv.org/html/2503.09573v3#S3), each call sees only the active block and cached clean context. The first 16 draws complete one block and allow the next 16 masks to enter. The original continuation stays hidden.

Compare the output IDs, probabilities, sampler inputs and block commits against the released [T01](../results/examples/T01-confidence1.json) and [T09](../results/examples/T09-confidence1.json) records. Timestamps vary. The two CPU examples use the same starting random seed. They do not measure quality across prompts. Run `uv run reslab render` to rebuild [the paired animation](figures/token-replay.svg) and [all intermediate sentences](../reports/token-replay.md) without a model call.

### Four positions per round

The [display protocol](../reports/amendments.md#20-december-2026--illustrative-denoising-example) fixes the prefix, checkpoint and random seed before the demonstration. Run `uv run python -m residual_lab.sampling_trace --hub --record tmp/trace.json` with a fresh output name. Omit `--hub` to use the locally saved model. This uses the [same sampler](../src/residual_lab/score.py) as the experiment. It logs the prompt, each model input, the probabilities used to choose positions, the unedited output and an independent call with recording disabled. Only the prompt is passed to the generator.

The [saved trajectory](../results/examples/T01-confidence4.json) includes the input to each forward pass and the highest token probability at each remaining blank. The four largest such probabilities choose locations. A sampled token need not be the most probable token. The [renderer](../src/residual_lab/denoising_art.py) compares consecutive inputs, checks the chosen positions, then displays the saved tokens unchanged. Run `uv run reslab render` to rebuild the [animated SVG](figures/denoising.svg) without inference. The reference frame is for the reader. The entire ending is masked before generation begins.

The [interactive version](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/#denoising) supports pausing, moving by a single round and replaying. The README uses a [relative image path](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#images) and [CSS keyframes](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@keyframes). With [reduced motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion), the standalone image shows the completed sample and the interactive version waits for input.

## Rebuild the README and media

The [README](../README.md) is assembled from the [template](../templates/overview.md), the [study snapshot](study.json), [validation examples](examples.json) and each run’s evaluation record. Edit the template or the [table generator](../src/residual_lab/readme.py) to preserve changes on subsequent builds. Regeneration reads saved outputs and needs neither model weights nor training data.

Use the locked environment above. Install [FFmpeg](https://ffmpeg.org/download.html) with the [libx264 encoder](https://ffmpeg.org/ffmpeg-codecs.html#libx264_002c-libx264rgb) on your PATH. Use Microsoft Edge or install Chromium with `uv run playwright install chromium`. From the checkout root, run

```powershell
uv run --frozen python -m residual_lab.readme
uv run --frozen python -m pytest -q tests/test_readme.py tests/test_paired_animation.py tests/test_denoising_art.py
```

The [media exporter](../src/residual_lab/readme_media.py) uses [Playwright screenshots](https://playwright.dev/python/docs/screenshots) of the recorded states. The [GIF](figures/next-token.gif) shows the first-choice token and the probability of the original token for each masked model on the first shared validation prompt. Every model sees the original preceding tokens. The [MP4](figures/token-replay.mp4) reproduces the timed stages of the [two-model SVG](figures/token-replay.svg), including the starting masks and every sampled token. In that replay the models see only their own previous choices. The two displays answer different questions.

Use `uv run --frozen reslab render` for the whole publication. It also regenerates the source figures, dashboard data, paper and run reports. That command refreshes the reporting timestamp. To check the original evidence without changing the saved snapshot, use the test commands instead.

The [comparison code](../src/residual_lab/comparison_views.py) averages unrounded values, then identifies the lowest loss for each objective. GitHub and the Hub round the summary to four decimal places. The [interactive table](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/#scores) and the paper show five places. The [seed figure](figures/hybrid-by-seed.svg) uses paired differences before rounding. Choose **Web loss** for transfer or **Train time** for active minutes per model, including validation. The [full score table](../reports/endpoints.md) and [time measurements](../reports/compute.md) give the underlying values.

Run `uv run --frozen python -m pytest -q tests/test_research_views.py` to compare each cell with the run records and check the paper and model card. The [publication builder](../src/residual_lab/publication.py) also checks the website controls in a browser and checks the printed pages for overflow. Open [the local web paper](http://127.0.0.1:8765/paper.html) after starting the server below. The [publication review](../reports/reviews/41-publication.md) explains the checks, limitations and changes made after reviewing the first proofs.

## Run locally

```powershell
uv run pytest -q
uv run reslab serve
```

The second command serves [the read-only dashboard](http://127.0.0.1:8765/) from `docs` on loopback. Keep that terminal open. Set `RESLAB_PORT` in the local environment to change the port. No GPU is needed to serve a snapshot. To use the PDF renderer without an installed Edge browser, run `uv run playwright install chromium`.

In another terminal, `uv run reslab pilot` runs the masked-hybrid synthetic timing pilot only when no tier is locked. `uv run reslab run` executes the next registered training row. `uv run reslab diagnose` applies outstanding validation controls to a completed checkpoint. `uv run reslab queue` continues in the registered order. All these commands are local by default. Only `--publish` opts into GitHub and Hub writes. Read [failure and reporting rules](../reports/preregistration.md#failure-and-reporting-rules) first.

For an independent replication, use a separate clone and separate `RESLAB_HOME`. Preserve the published data manifest, settings and preregistration. Use the pre-execution Git tag `implementation-v1` for the original pipeline or the commit identified by the target checkpoint for its exact source. Archive prior run outputs outside the new clone. Use a fresh pilot for a new hardware study. To reproduce an existing tier, preserve its update count and source data while recording a fresh resource window in a separate protocol. Do not mix existing weights or optimizer files with a new run.

All training has random seeds fixed by [config/runs.csv](../config/runs.csv). `T01` is the first main method. A full update covers 64 windows. During training, the runner mirrors UTC events, prompts, sampled continuations and validation targets into `logs/` and the terminal. The dashboard reads `live.json` under `RESLAB_HOME`. For a graceful stop, create a file named `PAUSE` there. The active optimizer update finishes and its checkpoint is saved. Remove that marker and rerun the same command to continue. Unexpected interruption resumes from the latest verified state. A checksum, identity or nonfinite failure halts the run for investigation.

## Reading the evidence

The [independent contrast test](../tests/test_heldout_reproduction.py) reconstructs all paired story and web effects from the public compressed token records using bootstrap counts. Run `uv run pytest -q tests/test_heldout_reproduction.py` from a checkout. It needs no GPU, private data or model calls. The [exact overlap check](../reports/training-exposure.md#exact-continuation-overlap) uses the prepared local data. Run `uv run python -m residual_lab.target_overlap` to scan all eligible positions in each active seed’s training windows. This extra check followed the first test results and affects no scores.

The [first evaluation](../reports/amendments.md#evaluation-after-t24) covered every row through T24. The [initial freeze](../results/frozen-checkpoints.json) and [first results](../results/first-wave/analysis.json) remain available. The [continuation](../reports/amendments.md#completing-the-registered-matrix-after-seeing-test-scores) covers exactly the remaining rows of the registered matrix. It reuses the known panels and provides a check across seeds.

On the original training machine, `uv run reslab continue --publish` checks the [protected files](../config/continuation.json) and resumes from the first unfinished row. Each published checkpoint is verified using a validation batch downloaded from the Hub and a separate [browser check](../reports/browser-chat.md). The [second freeze](../src/residual_lab/evaluate.py) must include the complete continuation before any of its models are scored. Repeating the command skips completed models and evaluations. The original `queue` and `evaluate` commands remain limited to the first set. Omit `--publish` for local work without remote uploads or Hub replay.

The [model size audit](../reports/parameters.md) lists the weight tensors and their dimensions for each residual design. Run `uv run pytest -q tests/test_parameters.py` to check the totals and the published tables. With local checkpoint files, the same test verifies their hashes and reads each tensor shape directly. The shared input and output weights count once.

After evaluation, `uv run python -m residual_lab.score_audit all` replays each saved [held-out score archive](../src/residual_lab/score_audit.py) against the frozen local panels. It exits without opening panels when there are no completed evaluations. The command reconstructs document losses, intervals, forced-choice outcomes, original random guesses, timing denominators and repetition rates. It also checks the ordering of documents and legal reveal positions. It cannot certify that a stored confidence order was optimal from scores for unselected positions, which are not logged. It does not rerun inference. Each `score-check.json` binds these checks to the saved evidence. Later renders check those archive hashes.

After frozen validation interventions, the same integrity command checks the checkpoint hash, the expected controls and their stored predictions and log probabilities in `controls.jsonl.zst`. It reconstructs paired differences and percentile intervals with a separate [NumPy quantile](https://numpy.org/doc/stable/reference/generated/numpy.quantile.html) calculation. For the mask-role diagnostic it checks reconstruction aggregates and pairings from per-document scores. Standard residuals have no intervention archive. See the [control definitions](../reports/interventions.md) and [checks](../src/residual_lab/integrity.py).

On a published revision, run `uv run pytest -q tests/test_validation_archive.py` to check the [paired validation table](../reports/validation-effects.md) from the compressed public token records. This CPU check requires no private data or weights. It checks final step numbers, archive hashes, shared validation identity, seed coverage, signs, means, standard deviations and paired story intervals. The [first matched review](../reports/reviews/10-T37.md) explains what the comparison can establish.

Use the [paired comparisons](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/#effects) to switch among validation, the held-out story test and the two web panels. Choose **Across objectives** for the difference between diffusion and autoregressive gains. Each displayed comparison uses its available paired seeds. Dots are the mean effects and lines are conditional intervals over documents. The horizontal scale is shared within a view and recalculated when the selection changes. The [decision rule](../reports/preregistration.md#main-hypothesis-and-decision) requires the full set of seeds on the story test.

The [local training record](http://127.0.0.1:8765/#monitor) shows the recent optimizer log, the latest validation sample and a time estimate based on elapsed active training. Select any other run to inspect it, then use **Follow active run** to return. During diagnostics and evaluation a bounded [local display](../src/residual_lab/observer.py) replaces optimizer activity with weight loading, panel status, forced-choice scores and generated continuations. Generation timing excludes these display writes. The public website uses saved snapshots, with validation examples and control effects for completed runs.

Use `uv run python -m residual_lab.integrity all` for the CPU-only [training and validation audit](../src/residual_lab/integrity.py) after reconstructing the corpus. Substitute a run ID to check one model. Each finished run includes `predictions.jsonl.zst` for the top-one predictions, `validation.jsonl.zst` for reference log probabilities and `integrity.json` for the recomputed counts and archive hashes. This rechecks aggregation, target counts and decoded examples without running a model. It does not prove that the weights produced the logits. An unfinished run also needs local training logs and arrays.

- The [architecture](../reports/architecture.md) describes the two residual histories, the MSAR alternative and the three training objectives. The [original run matrix](../reports/runs.md) defines the primary runs, validation jobs, paired tests, controls and resource assumptions. [Progress](../reports/progress.md) separates planned allowances and achieved wall times.
- The [three-versus-two comparison](../reports/pairwise.md) is a follow-up to the registered analysis. `uv run reslab render` reads the frozen score vectors and writes [all paired tests](../results/pairwise.json) separately from the [registered estimates](../results/analysis.json). To check the numbers without loading a model, run `uv run --frozen python -m pytest -q tests/test_heldout_reproduction.py tests/test_pairwise.py`. The first test file reconstructs document losses from token log probabilities. The second checks the comparisons, significance tests and published tables.
- `results/T*/updates.jsonl.zst` contains per-step optimization and device readings. Read a compressed record stream with [python-zstandard](https://python-zstandard.readthedocs.io/en/latest/decompressor.html). `validation.jsonl.zst` contains per-token validation scores. The raw weights are in `checkpoints/T*/model.safetensors` on the [Hub](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm). They use the project-specific class in `src/residual_lab/model.py`. There is no remote Python code execution requirement.
- A training example is a crop from a single story. Loss curves show the same validation continuations for all models. Accuracy counts top-1 teacher-forced predictions. Free samples use categorical draws and can disagree with those predictions. A model can fit common syntax without following facts in paired questions.
- `uv run reslab evaluate` refuses to access held-out scoring until the registered checkpoint set is fixed. The first 128 story test windows supply the common generation and confidence-policy panel. Report paired reference losses, three timing repeats, throughput and repeated four-token spans. `uv run reslab render` rebuilds all current presentation artifacts from evidence. PDF, posters, plots and screenshot are generated locally with a headless browser.

### Inspect the direct sum

The [readout explorer](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/#reads) uses the [same records as the intervention tables](../reports/interventions.md#residual-routing-by-sublayer). Choose a hybrid and select a sublayer with the chart, slider or arrow keys. Home selects the first attention input and End selects the output head. The control link opens that checkpoint in the training record.

The [instrumented forward pass](../src/residual_lab/model.py) takes the Euclidean length of each vector and the [cosine similarity](https://docs.pytorch.org/docs/2.16/generated/torch.nn.functional.cosine_similarity.html) of each pair before summation. It averages each measure over tokens and examples. The [fixed batch](../src/residual_lab/diagnose.py) differs by training objective. The chart pools clean and corrupted positions for block diffusion. The [renderer](../src/residual_lab/profiles.py) uses a common length axis for all available hybrids and bounds floating-point cosine roundoff at the mathematical endpoints. The raw traces remain available at full precision in each run’s diagnostics file.

## Publishing

Publication uses [GitHub CLI](https://cli.github.com/manual/gh_auth_login), [Hub authentication](https://huggingface.co/docs/huggingface_hub/guides/cli) and the configured repository identities. Set up both clients outside the project. Only a maintainer with write access should run `uv run reslab queue --publish` or `uv run reslab upload`. The queue checks the Git remote, stages only study outputs, creates a branch and pull request for each milestone, merges to main and mirrors the public evidence plus checkpoint Safetensors to one Hub repository. Keep `.env`, caches, the local data tree and optimizer state outside publication. See [NOTICE](../NOTICE.md) for source terms.

The project files use [PyTorch SDPA](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html), [CUDA graphs](https://docs.pytorch.org/docs/stable/notes/cuda.html#cuda-graphs), [Triton reductions](https://triton-lang.org/main/getting-started/tutorials/02-fused-softmax.html), [Hugging Face uploads](https://huggingface.co/docs/huggingface_hub/guides/upload) and [Playwright PDF output](https://playwright.dev/python/docs/api/class-page#page-pdf).
