# AGENTS.md — Repository Guide for Automated Contributors

This file summarizes the architecture, immutable study invariants, verification commands, and publication workflow for `diffusion-hyperconnections-attention-residuals-llm` (`residual-lab`).

## 1. Repository Layout

- `config/` — Pinned study configuration (`study.json`, `sources.json`, `runs.csv`, `held-out-scope.json`, `continuation.json`).
- `src/residual_lab/` — Modular Python package:
  - **Model & kernels:** `model.py`, `residuals.py`, `objective.py`, `kernels.py` (Triton 4×4 Sinkhorn), `msar_gpu.py` (Triton MSAR depth/conv).
  - **Data, training & scoring:** `corpus.py`, `overlap.py`, `train.py`, `engine.py`, `score.py`, `evaluate.py`, `probes.py`, `diagnose.py`, `balance.py`.
  - **Statistics & independent audit:** `analysis.py` (preregistered contrasts), `pairwise.py` (post hoc Holm tests), `audit_sensitivity.py` (per-seed CIs, 3-seed $t$-tests, crossed-effects `SE_total`, FineWeb-Edu unseen-byte split, Sinkhorn breakdown, reasoning invariance).
  - **Publication & rendering:** `reports.py`, `publication.py`, `paper.py`, `conference.py`, `art.py`, `seed_plot.py`, `heldout_plot.py`, `readme.py`, `publish.py`.
- `templates/` — `overview.md` (`README.md` source template), `paper.css`, `paper.js`, `conference.css`.
- `results/` — Frozen evaluation outputs (`T01`–`T45`), `analysis.json`, `pairwise.json`, `audit-sensitivity.json`, and `data/` manifests (`tokenizer.json`, `manifest.json`, `transfer-unseen-mask.json`, `exposure.json`).
- `reports/` — Preregistration (`preregistration.md`), amendments (`amendments.md`), literature/methods reviews, `audit-sensitivity.md`, `paper.html` / `paper.pdf`, `poster.pdf`, per-run `experiments/`, and adversarial `reviews/`.
- `docs/` — GitHub Pages explorer (`index.html`, `chat.html`, `study.json`, `figures/*.svg|png|gif|mp4`, `inference/*.onnx`).
- `tests/` — Pytest verification suite (`tests/test_*.py`) and Node.js browser-inference tests (`tests/chat.test.js`).

## 2. Immutable Study Invariants

Never modify or overwrite any of the following frozen records:
- Trained model weights (`.runtime/models/` and Hugging Face Hub checkpoints) and weight manifests (`results/frozen-checkpoints.json`, `results/continuation-checkpoints.json`).
- Raw per-run archives (`results/T*/evaluation.json`, `*.jsonl.zst`, `train.json`, `balance.json`, `diagnostics.json`, `hub-replay.json`).
- Frozen protocol (`reports/preregistration.md`) and first-wave snapshot (`results/first-wave/analysis.json`).
- Preregistered contract keys in `results/analysis.json` (new post hoc diagnostics belong in `results/audit-sensitivity.json`).

## 3. Environment & Core Commands

Use [`uv`](https://docs.astral.sh/uv/) with the committed `uv.lock` (Python 3.13 on Windows x64). Never store secrets inside tracked files; use `.env` (gitignored).

```powershell
# Sync locked environment
uv sync --frozen

# Recompute independent audit sensitivity tables from frozen archives
uv run --frozen python -m residual_lab.audit_sensitivity

# Regenerate all figures, study.json, README.md, reports, paper.pdf, and poster.pdf in one command
uv run --frozen reslab render

# Rebuild README and media only (fast check after editing templates/overview.md)
uv run --frozen python -m residual_lab.readme

# Run full Python and browser-inference test suites
uv run --frozen python -m pytest -p no:cacheprovider -q
node --test tests/chat.test.js

# Serve the local read-only explorer (no GPU required)
uv run --frozen reslab serve
```

## 4. Reporting, Numeric Integrity & Attribution Rules

- **Zero hand-typed numbers:** Every metric in `README.md`, `paper.html`, `poster.pdf`, `docs/study.json`, `reports/audit-sensitivity.md`, and the Hugging Face model card must come from a script reading frozen files under `results/`.
- **Keep `README.md` synchronized:** Edit `templates/overview.md` or `src/residual_lab/readme.py`, never hand-edit `README.md` directly. Do not use `<details>` tags or duplicate image paths in `README.md`, and ensure every inline `docs/figures/*` image in `README.md` is also included via `readme.guide()` in `summary.md` and the Hugging Face model card.
- **No AI attribution in `README.md`, `docs/index.html`, model cards, Git commits, PRs, or issues.** The AI provenance statement belongs solely in the dedicated `AI statement` block at the bottom of `reports/paper.html` / `reports/paper.pdf`.
- **Workflow:** Make changes on a feature branch, split commits into clean functional units, verify `uv run --frozen reslab render` (zero PDF/poster overflow, zero browser errors) and all Python + Node.js tests pass, then merge via pull request.
