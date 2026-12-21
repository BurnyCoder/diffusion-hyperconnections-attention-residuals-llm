"""Opt-in milestone publication to the existing study targets only.

https://huggingface.co/docs/huggingface_hub/guides/upload
https://cli.github.com/manual/gh_pr_merge
"""

import hashlib
import logging
import os
import re
import subprocess
import time

from huggingface_hub import CommitOperationAdd, HfApi

from .brief import brief
from .combinations import markdown
from .comparisons import validation_table
from .completed_models import model_table
from .compute import hardware, pace
from .context import HOME, RESULTS, ROOT, RUNS, STUDY, digest, now, read, write
from .highlights import markdown_summary
from .interpretation import overview
from .pair_report import summary_table
from .parameters import span, summary
from .readme import HEADLINE, overview_table
from .reports import COLLECTION, HUB, PAGES, REPO, generate, inventory, results_table
from .seed_plot import seed_markdown
from .state import commit_id

PUBLISH_ROOTS = ["README.md", "reports", "results", "docs"]
README_MEDIA = {"docs/figures/next-token.gif", "docs/figures/token-replay.mp4"}


def command(*args):
    """Use argument arrays, an explicit working directory, and the authenticated Git credential helper."""
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GH_PROMPT_DISABLED="1")
    return subprocess.check_output(args, cwd=ROOT, env=env, encoding="utf-8").strip()


def git(*args):
    """Never put tokens in URLs or arguments."""
    return command(
        "git", "-c", "credential.helper=", "-c", "credential.helper=!gh auth git-credential", *args
    )


def check_paths(files):
    """Reject private materials and common credential formats before staging or uploading."""
    for name in files:
        p = ROOT / name
        if not p.is_file() or p.is_symlink() or not p.resolve().is_relative_to(ROOT.resolve()):
            raise ValueError(f"Unsafe publication path {name}")
        if (
            p.suffix.lower()
            not in {
                ".json",
                ".zst",
                ".html",
                ".css",
                ".svg",
                ".png",
                ".pdf",
                ".md",
                ".js",
                ".csv",
                ".toml",
                ".lock",
                ".py",
                ".txt",
                ".example",
            }
            and name != "docs/.nojekyll"
            and name not in README_MEDIA
            and not re.fullmatch(r"docs/inference/(standard|hybrid|msar|mhc|attnres)\.onnx", name)
        ):
            raise ValueError(f"Unexpected study artifact {name}")
        if p.suffix not in (".pdf", ".png", ".zst") and name not in README_MEDIA:
            if re.search(
                rb"\b(?:hf_[A-Za-z0-9]{28,}|gh[pousr]_[A-Za-z0-9]{28,}|github_pat_[A-Za-z0-9_]{40,}|sk-[A-Za-z0-9_-]{32,})\b",
                p.read_bytes(),
            ):
                raise ValueError(f"Possible credential in {name}")


def github(title):
    """One branch and merged pull request per publication unit."""
    if (
        git("remote", "get-url", "origin").removesuffix(".git") != REPO
        or git("branch", "--show-current") != "main"
    ):
        raise RuntimeError("Publication requires the configured project on main")
    if git("diff", "--cached", "--name-only"):
        raise RuntimeError("A staged change needs separate treatment")
    files = git("ls-files", "-mo", "--exclude-standard", "--", *PUBLISH_ROOTS).splitlines()
    if not files:
        return commit_id()
    check_paths(files)
    branch = f"evidence/{int(time.time())}"
    git("switch", "-c", branch)
    git("add", "--", *files)
    git("commit", "-m", title)
    git("push", "-u", "origin", branch)
    link = command(
        "gh",
        "pr",
        "create",
        "--base",
        "main",
        "--head",
        branch,
        "--title",
        title,
        "--body",
        "Publish the measured record, manuscript, figures and run status together. Keep pending endpoints explicit.",
    )
    logging.info("Milestone %s", link)
    command("gh", "pr", "merge", link, "--merge", "--delete-branch")
    if git("branch", "--show-current") != "main":
        git("switch", "main")
        git("pull", "--ff-only")
    revision = commit_id()
    if git("ls-remote", "origin", "refs/heads/main").split()[0] != revision:
        raise RuntimeError("Could not verify the merged milestone")
    return revision


def model_card(data, sha):
    """Use absolute provenance links on the Hub and never label a pending run as available."""
    links = [
        f"- [{r['id']} · {r['family']} · {r['residual']} · seed {r['seed']} · {r['parameters']:,} parameters]({HUB}/tree/main/checkpoints/{r['id']})"
        for r in data["runs"]
        if r["stage"] in ("trained", "evaluated")
    ]
    checkpoints = (
        "\n".join(links)
        or "The initial publication precedes training. Checkpoints will appear here as they finish."
    )
    return f"""---
language:
- en
tags:
- research
- diffusion
- text-generation
datasets:
- karpathy/tinystories-gpt4-clean
- HuggingFaceFW/fineweb-edu
---
# Residual architectures in text diffusion

Libor “Burny” Burian · Hypercurious Lab

{HEADLINE if data.get("completed_models") else ""}

Each model has **{span(data["sizes"])} parameters**. This study compares full masked diffusion, block diffusion and causal next-token prediction. The five residual paths are standard, manifold-constrained hyper-connections (mHC), Block Attention Residuals (AttnRes), their direct sum (hybrid) and Multi-Stream Attention Residuals. TinyStories supplies all training examples. FineWeb-Edu is for evaluation only.

Lower loss means better prediction of the original TinyStories ending. Bold marks the lowest mean loss in nats per token. Times are mean active training minutes per run, including validation. AR means autoregression. [All scores and times]({REPO}/blob/{sha}/README.md#completed-models-by-objective)

{overview_table(data)}

{summary_table(data, f"{REPO}/blob/{sha}/reports/")}

## Study progress

{brief(data)}

{overview(data)} [Paired results]({REPO}/blob/{sha}/reports/endpoints.md#paired-effects){seed_markdown(data, reports=f"{REPO}/blob/{sha}/reports/")}

**[Chat with the trained models]({PAGES}chat.html)** · Send a message or continue a story. Pick another checkpoint to retry the same prompt. The [browser interface]({REPO}/blob/{sha}/docs/chat.md) checks the selected weights and runs the model on your device. These small models learn story continuations and can invent facts.

{model_table(data, f"{REPO}/blob/{sha}/reports/")}

{summary(data, f"{REPO}/blob/{sha}/reports/")}

{markdown_summary(data["highlights"], f"{REPO}/blob/{sha}/reports/", data["analysis"])}

{pace(data)}

[Paper](reports/paper.pdf) · [Interactive results]({PAGES}) · [Preregistration]({REPO}/blob/{sha}/reports/preregistration.md) · [Code at this revision]({REPO}/tree/{sha}) · [Collection]({COLLECTION})

[![A real reply from T01 with token order and the inference log](docs/figures/chat.png)]({PAGES}chat.html)

[Compare example replies and inspect browser verification]({REPO}/blob/{sha}/reports/browser-chat.md)

### Predicting the original ending

![First choices and probability of the original token for five masked models, one token at a time](docs/figures/next-token.gif)

Each model sees the original words so far on the first shared validation story. Green marks a correct first choice and orange a miss. [Inspect any prediction]({PAGES}#stories) · [Read the full samples]({REPO}/blob/{sha}/README.md#what-happens-when-the-models-choose-their-own-words)

### Masked and block diffusion, one token per step

![All 32 steps of T01 masked diffusion and T09 block diffusion on the same story.](docs/figures/token-replay.svg)

[Play the video]({PAGES}figures/token-replay.mp4) · [Download the MP4]({HUB}/resolve/main/docs/figures/token-replay.mp4?download=true)

Both models read the same prompt. T01 can choose any blank. T09 finishes positions 1 through 16 before the second block appears. Orange shows the newest token, green shows earlier choices and purple marks positions unavailable to T09. At step 17 the masked model fills “s” and only at step 32 does it add “voice” to complete “voices”. [Choose a step]({PAGES}#token-replay) · [All decisions and probabilities]({REPO}/blob/{sha}/reports/token-replay.md)

### Four masked positions per round

![A real T01 sample. The model fills four blank positions per round.](docs/figures/denoising.svg)

Purple shows the original ending, hidden from the model. Orange tiles are new choices and green tiles stay fixed. The first validation sample uses a confidence-based reveal order for this illustration. It starts with a plausible word before losing coherence. [Step through it]({PAGES}#denoising) · [Read each round]({REPO}/blob/{sha}/reports/denoising.md)

{markdown()}

{validation_table(data)}

[Matched examples]({REPO}/blob/{sha}/reports/validation.md) · [Frozen control effects]({REPO}/blob/{sha}/reports/interventions.md) · [All held-out outcomes]({REPO}/blob/{sha}/reports/endpoints.md)

## Current measurements

{results_table(data)}

Loss is conditional negative log probability in nats per target token. Accuracy on a fact pair requires two correct decisions. The two tasks are short synthetic probes. Validation numbers are monitoring measurements. A dash indicates missing evidence.

{hardware(data)}

[How we estimate energy and time]({REPO}/blob/{sha}/reports/compute.md) · [Study progress and planned runs]({REPO}/blob/{sha}/reports/progress.md)

## Frozen models

{checkpoints}

Each completed checkpoint directory includes a config, a Safetensors file and validation continuations. After cloning [the code]({REPO}/tree/{sha}) and running `uv sync --frozen`, use `uv run python -m residual_lab.reproduce T01 --hub` for a completed T01. Substitute any other published checkpoint ID. The [replay guide]({REPO}/blob/{sha}/docs/guide.md#replay-a-published-checkpoint) covers custom prompts. The code checks the weights and [training-only tokenizer](results/data/tokenizer.json) against the local record before use.

## Limits

These research checkpoints learn from synthetic English stories and may produce inaccurate, repetitive or inappropriate text. There is no instruction tuning, safety alignment or broad capability validation. Do not rely on samples for factual or consequential decisions. Hardware costs differ across configurations. See the [design review]({REPO}/blob/{sha}/reports/reviews/01-design.md), [terms]({REPO}/blob/{sha}/NOTICE.md) and [data inventory](results/data/manifest.json).
"""


def upload(title="Publish study evidence and checkpoint index"):
    """Mirror tracked evidence and verified weights. Never upload local optimizer files."""
    data = read(ROOT / "docs/study.json")
    current = inventory()
    if any(data[key] != current[key] for key in ("runs", "sizes")):
        raise RuntimeError("Run ledger changed after rendering. Refresh the publication first.")
    sha = commit_id()
    api = HfApi()
    repo = STUDY["repo"]
    snapshot = HOME / "hub-snapshot.json"
    previous = read(snapshot) if snapshot.exists() else {}
    current = {}
    paths = git(
        "ls-files",
        "--",
        "reports",
        "results",
        "docs",
        "config",
        "src",
        "tests",
        "templates",
        "pyproject.toml",
        "uv.lock",
        "NOTICE.md",
    ).splitlines()
    check_paths(paths)
    if git("status", "--short", "--", *PUBLISH_ROOTS, "src", "config", "templates", "tests"):
        raise RuntimeError("Public evidence and tracked source must be committed before Hub upload")
    files = {path: ROOT / path for path in paths}
    files["README.md"] = model_card(data, sha).encode()
    for row in RUNS:
        run = row["id"]
        result = RESULTS / run / "train.json"
        if not result.exists():
            continue
        model = HOME / "models" / run
        measured = read(result)
        if digest(model / "model.safetensors") != measured["weights"]["sha256"]:
            raise ValueError(f"Changed public checkpoint {run}")
        for key in ("config.json", "model.safetensors"):
            files[f"checkpoints/{run}/{key}"] = model / key
        files[f"checkpoints/{run}/examples.json"] = (
            result.parent / "validation" / f"{measured['steps']}.json"
        )
    operations = []
    for name, value in files.items():
        sig = hashlib.sha256(value if isinstance(value, bytes) else value.read_bytes()).hexdigest()
        current[name] = sig
        if previous.get(name) != sig:
            operations.append(CommitOperationAdd(path_in_repo=name, path_or_fileobj=value))
    info = api.model_info(repo)
    if info.id != repo:
        raise RuntimeError("Unexpected Hub repository")
    if operations:
        output = api.create_commit(
            repo, operations=operations, commit_message=title, parent_commit=info.sha
        )
        logging.info("Hub commit %s", output.commit_url)
    info = api.model_info(repo, files_metadata=True)
    remote = {f.rfilename: f for f in info.siblings}
    for path in files:
        if path not in remote:
            raise RuntimeError(f"Missing remote file {path}")
        lfs = remote[path].lfs
        if lfs and lfs.sha256 != current[path]:
            raise RuntimeError(f"Hub content mismatch {path}")
    write(snapshot, current)
    logging.info("Verified %d project files at %s", len(files), info.sha)
    return info.sha


def milestone(title, external):
    """Render each public update before advancing. Record both remote revisions locally."""
    generate()
    if external:
        sha = github(title)
        hub = upload(title)
        write(HOME / "published.json", dict(utc=now(), title=title, github=sha, hub=hub))
