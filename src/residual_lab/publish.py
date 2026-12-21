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
from .comparison_views import HEADLINE, overview_table
from .comparisons import validation_table
from .completed_models import model_table
from .compute import hardware, pace
from .context import HOME, RESULTS, ROOT, RUNS, STUDY, digest, now, read, write
from .highlights import markdown_summary
from .interpretation import overview
from .pair_report import summary_table
from .parameters import span, summary
from .readme import audit_summary_markdown, guide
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
    ranking = (
        "**Lowest mean loss** · mHC in both diffusion families and AR with MSAR overall. "
        "**Fastest to train** · Plain in every family. "
        if data.get("completed_models")
        else ""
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

The models learn to finish [TinyStories](https://huggingface.co/datasets/karpathy/tinystories-gpt4-clean) and have **{span(data["sizes"])} parameters** each. Can two ways of carrying information between layers improve the same prediction? [Manifold-constrained hyper-connections (mHC)](https://arxiv.org/abs/2512.24880) keep several states. [Block Attention Residuals (AttnRes)](https://arxiv.org/abs/2603.15031) read earlier layers. The hybrid adds the two signals.

[Try a checkpoint]({PAGES}chat.html) · [Interactive results]({PAGES}#scores) · [Read the paper with animations]({PAGES}paper.html) · [PDF](reports/paper.pdf) · [Collection]({COLLECTION})

## Which model predicted the endings best?

Each cell shows **loss (training minutes)** on TinyStories, averaged across seeds. Lower loss means better predictions. Bold marks the lowest loss in nats per token. Times include validation. Plain uses standard residuals. AR means autoregression. MSAR means Multi-Stream Attention Residuals.

{overview_table(data)}

{ranking}[All scores and times]({REPO}/blob/{sha}/README.md#completed-models-by-objective)

{summary_table(data, f"{REPO}/blob/{sha}/reports/")}

## How to use these checkpoints

[Chat with the trained models]({PAGES}chat.html) or complete a story on your own machine. Each model learned English story continuations from scratch. FineWeb-Edu was used only for evaluation. The models can repeat themselves or invent facts. They received no instruction tuning. [Example continuations]({REPO}/blob/{sha}/README.md#what-happens-when-the-models-choose-their-own-words) · [How to load a checkpoint]({REPO}/blob/{sha}/docs/guide.md#replay-a-published-checkpoint)

To replay the first batch for the masked hybrid, install [Git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/getting-started/installation/) on Windows x64. These commands use the code revision for this card.

```powershell
git clone {REPO}.git
Set-Location {STUDY["github"].split("/")[-1]}
git checkout {sha}
uv sync --frozen
uv run --frozen python -m residual_lab.reproduce T01 --hub
```

The default path uses CUDA. Add `--cpu` to use full precision on a CPU. Samples may differ across devices. The program writes prompts and continuations to local logs. Keep private information out of prompts.

{guide(data, sha)}

## Study progress

{brief(data)}

{overview(data)} [Paired results]({REPO}/blob/{sha}/reports/endpoints.md#paired-effects){seed_markdown(data, reports=f"{REPO}/blob/{sha}/reports/")}

{model_table(data, f"{REPO}/blob/{sha}/reports/")}

{summary(data, f"{REPO}/blob/{sha}/reports/")}

{markdown_summary(data["highlights"], f"{REPO}/blob/{sha}/reports/", data["analysis"])}

{pace(data)}

[Interactive results]({PAGES}) · [Preregistration]({REPO}/blob/{sha}/reports/preregistration.md) · [Code at this revision]({REPO}/tree/{sha})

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

Each completed checkpoint directory includes a config, a Safetensors file and validation continuations. Substitute any published checkpoint ID for T01 in the replay command above. The [replay guide]({REPO}/blob/{sha}/docs/guide.md#replay-a-published-checkpoint) covers custom prompts. The [code]({REPO}/tree/{sha}) checks the weights and [training-only tokenizer]({REPO}/blob/{sha}/results/data/tokenizer.json) against the local record before use.

## Limits

These research checkpoints learn from synthetic English stories and may produce inaccurate, repetitive or inappropriate text. There is no instruction tuning, safety alignment or broad capability validation. Do not rely on samples for factual or consequential decisions. Hardware costs differ across configurations.

### Independent audit & sensitivity summary

{audit_summary_markdown(data, f"{REPO}/blob/{sha}/reports/")}

See the [independent scientific audit]({REPO}/blob/{sha}/reports/reviews/42-independent-audit.md), [deep forensic audit]({REPO}/blob/{sha}/reports/reviews/43-deep-scientific-audit.md), [audit sensitivity tables]({REPO}/blob/{sha}/reports/audit-sensitivity.md), [design review]({REPO}/blob/{sha}/reports/reviews/01-design.md), [terms]({REPO}/blob/{sha}/NOTICE.md) and [data inventory]({REPO}/blob/{sha}/results/data/manifest.json).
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
