"""Replay a public checkpoint or sample from a new prompt without downloading training texts.

https://huggingface.co/docs/huggingface_hub/guides/download
https://huggingface.co/docs/safetensors/api/torch
"""

import argparse
import logging
from pathlib import Path

import numpy as np
from tokenizers import Tokenizer

from .context import HOME, RESULTS, RUNS, STUDY, digest, now, read, setup_log, write
from .integrity import records


def check_files(weights, config, expected):
    """Use the local committed training log as the trust anchor for both remote files."""
    if read(config) != expected or digest(weights) != expected["sha256"]:
        raise ValueError("Weight digest or exported configuration differs from the training record")


def checkpoint(run, train, hub, revision):
    """Resolve the Hub branch once, then use a fixed revision for all files."""
    if hub:
        from huggingface_hub import HfApi, hf_hub_download

        repo = STUDY["repo"]
        revision = HfApi().model_info(repo, revision=revision).sha
        logging.info("Downloading %s from %s at %s", run, repo, revision)

        def get(name):
            return Path(
                hf_hub_download(
                    repo,
                    f"checkpoints/{run}/{name}",
                    revision=revision,
                    # Preserve the remote filenames without appending a second copy of
                    # the long repo name and revision under the Windows checkout.
                    local_dir=HOME / "hf",
                )
            )
    else:

        def get(name):
            return HOME / "models" / run / name

    config = get("config.json")
    weights = get("model.safetensors")
    check_files(weights, config, train["weights"])
    if hub:
        snapshot = RESULTS / run / "validation" / f"{train['steps']}.json"
        if read(get("examples.json")) != read(snapshot):
            raise ValueError("Mismatched validation samples in checkpoint directory")
    logging.info("Verified %s weight digest %s", run, train["weights"]["sha256"])
    return weights, revision


def prefix_ids(tokenizer, prompt, family):
    """No truncation or padding. Block-history replay accepts whole blocks only."""
    ids = tokenizer.encode(prompt).ids
    if not 1 <= len(ids) <= 96 or (family == "block" and len(ids) % 16):
        raise ValueError(f"Got {len(ids)} tokens. Use 1–96, in multiples of 16 for block diffusion.")
    return ids


def execute(args):
    """Either reconstruct the first validation batch or sample once from user-provided text."""
    import torch
    from safetensors.torch import load_file

    from .model import Transformer
    from .score import Policy
    from .train import log_example

    row = next(r for r in RUNS if r["id"] == args.run)
    folder = RESULTS / args.run
    if not (folder / "train.json").exists():
        raise ValueError(f"No finished checkpoint for {args.run} in this checkout")
    train = read(folder / "train.json")
    if row != train["row"] or train["steps"] != read(RESULTS / "schedule.json")["updates"]:
        raise ValueError("Unexpected checkpoint row or training horizon")
    path = RESULTS / "data/tokenizer.json"
    if digest(path) != read(RESULTS / "data/manifest.json")["artifacts"]["tokenizer.json"]:
        raise ValueError("Changed tokenizer")
    tokenizer = Tokenizer.from_file(str(path))
    weights, revision = checkpoint(args.run, train, args.hub, args.revision)
    device = (
        "cuda" if not args.cpu and torch.cuda.is_available() and torch.cuda.is_bf16_supported() else "cpu"
    )
    logging.info("Loading %s on %s", args.run, device)
    torch.set_num_threads(2)
    net = Transformer(row["residual"], int(row["seed"]), **train["weights"]["backbone"])
    net.load_state_dict(load_file(weights, device="cpu"), strict=True)
    net.fast = net.amp = device == "cuda"
    net = net.to(device).eval()
    family = row["family"]
    if args.prompt is not None:
        ids = prefix_ids(tokenizer, args.prompt, family)
        policy = Policy(net, family, 1, prefix=len(ids), graph=False)
        torch.manual_seed(args.seed)
        output = policy.generate(torch.tensor([ids], device=device))[0].tolist()
        log_example(tokenizer, "custom prompt", ids, output)
        return
    examples = read(folder / "validation" / f"{train['steps']}.json")
    windows = torch.tensor([e["prompt_ids"] + e["reference_ids"] for e in examples], device=device)
    policy = Policy(net, family, len(examples))
    logp, predictions, _ = policy.score(windows)
    torch.manual_seed(65537)
    samples = policy.generate(windows[:, :96]).tolist()
    for example, sample in zip(examples, samples, strict=True):
        log_example(tokenizer, "replay", example["prompt_ids"], sample, example["reference_ids"])
    expected = next(r for r in records(folder / "validation.jsonl.zst") if r["step"] == train["steps"])
    difference = np.abs(logp.cpu().numpy() - np.asarray(expected["logp"])[: len(examples)])
    match = sum(a == e["output_ids"] for a, e in zip(samples, examples, strict=True))
    report = dict(
        utc=now(),
        run=args.run,
        device=device,
        hub_revision=revision,
        sha256=train["weights"]["sha256"],
        examples=len(examples),
        identical_samples=match,
        scores=difference.size,
        max_abs=float(difference.max()),
        mean_abs=float(difference.mean()),
    )
    archived = folder / "predictions.jsonl.zst"
    if archived.exists():
        guesses = next(r for r in records(archived) if r["step"] == train["steps"])
        comparison = predictions.cpu().numpy() == np.asarray(guesses["predictions"])[: len(examples)]
        report["identical_predictions"] = int(comparison.sum())
    logging.info("Validation batch replay %s", report)
    if args.record:
        write(args.record, report)


def main():
    """A fresh checkout needs only the public code, tokenizer, score archives and verified weights."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", choices=[r["id"] for r in RUNS])
    parser.add_argument("--hub", action="store_true", help="Fetch the published model and examples")
    parser.add_argument("--revision", help="Optional Hub revision, otherwise resolve the current one")
    parser.add_argument("--cpu", action="store_true", help="FP32 reference path. Results can differ.")
    parser.add_argument("--prompt", help="Sample a continuation instead of replaying the validation batch")
    parser.add_argument("--seed", type=int, default=65537, help="Sampling seed for a custom prompt")
    parser.add_argument("--record", type=Path, help="Save numeric replay errors in a JSON file")
    args = parser.parse_args()
    if args.revision and not args.hub:
        parser.error("--revision requires --hub")
    if args.record and (args.prompt is not None or args.record.exists() or args.record.suffix != ".json"):
        parser.error("--record needs a fresh JSON path and a replay without --prompt")
    setup_log("reproduce")
    execute(args)


if __name__ == "__main__":
    main()
