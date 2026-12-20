"""Observe the registered sampler on the first public validation prompt.

The denoising loop lives in score.Policy. This records its actual input at every call.
For related demonstrations see https://github.com/ML-GSAI/LLaDA/blob/main/generate.py .
The location criterion here is max token probability, followed by categorical sampling.
"""

import argparse
import logging
from pathlib import Path

from tokenizers import Tokenizer

from .context import RESULTS, STUDY, digest, read, setup_log, write
from .numeric_checks import require

RUN, RULE, SEED = "T01", "confidence4", 65537
TRACE = RESULTS / "examples" / "T01-confidence4.json"
TOKENIZER = RESULTS / "data/tokenizer.json"
FAMILIES = {"T01": "masked", "T09": "block"}
SINGLES = {run: TRACE.with_name(f"{run}-confidence1.json") for run in FAMILIES}


def original(run=RUN):
    """Use exactly the final scheduled checkpoint and the first already released validation prefix."""
    require(run in FAMILIES, "Unexpected model")
    parent = RESULTS / run
    train = read(parent / "train.json")
    require(train["weights"]["family"] == FAMILIES[run], "Unexpected objective")
    require(train["steps"] == read(RESULTS / "schedule.json")["updates"], "Incomplete training")
    require(
        digest(TOKENIZER) == read(RESULTS / "data/manifest.json")["artifacts"]["tokenizer.json"],
        "Tokenizer mismatch",
    )
    return train, read(parent / "validation" / f"{train['steps']}.json")[0]


def protocol(data):
    """Bind the example to the preselected first validation story and public checkpoint."""
    required = {
        "run",
        "rule",
        "seed",
        "split",
        "index",
        "device",
        "weights",
        "hub_revision",
        "prompt",
        "prompt_ids",
        "reference",
        "reference_ids",
        "output",
        "output_ids",
        "steps",
    }
    require(required.issubset(data), "Missing example metadata")
    run = data["run"]
    train, example = original(run)
    require(data["rule"] in (("confidence1", RULE) if run == RUN else ("confidence1",)), "Wrong policy")
    require(
        (data["seed"], data["split"], data["index"], data["device"]) == (SEED, "validation", 0, "CPU FP32"),
        "Wrong sampling setup",
    )
    require(
        data["hub_revision"] == read(RESULTS / run / "hub-replay.json")["hub_revision"], "Wrong revision"
    )
    require(train["weights"]["sha256"] == data["weights"], "Wrong checkpoint")
    for key in ("prompt", "reference"):
        require(all(example[k] == data[k] for k in (key, key + "_ids")), f"Changed validation {key}")
    n = STUDY["context"] - STUDY["prefix"]
    output = data["output_ids"]
    require(len(output) == n and all(0 <= v < STUDY["text_vocab"] for v in output), "Invalid output")
    require(Tokenizer.from_file(str(TOKENIZER)).decode(output) == data["output"], "Edited sample")
    unit = STUDY["block"] if FAMILIES[run] == "block" else n
    group = 4 if data["rule"] == RULE else 1
    require(len(data["steps"]) * group == n, "Invalid mask schedule")
    commits = []
    if unit < n:
        # A future block can see earlier output only after a fresh clean forward pass.
        # https://arxiv.org/html/2503.09573v3#S3
        commits.append(dict(after=0, ids=data["prompt_ids"]))
        for end in range(unit, n + 1, unit):
            commits.append(dict(after=end // group, ids=output[end - unit : end]))
    require(data.get("commits", []) == commits, "Incorrect clean context or block boundary")
    return n, unit, group


def validate(data):
    """Check every input against a reconstruction of what the sampler had already seen."""
    n, unit, group = protocol(data)
    mask = STUDY["mask"]
    output = data["output_ids"]
    # None means this position has never been presented to the block model, even as a mask.
    state = [mask] * unit + [None] * (n - unit)
    frames = []
    for i, step in enumerate(data["steps"]):
        begin = i * group // unit * unit
        before, scores = step["before"], step["confidence"]
        require(
            before == state[begin : begin + unit] and len(scores) == unit,
            "Sampler input is inconsistent with earlier confidence selections",
        )
        hidden = [j for j in range(unit) if before[j] == mask]
        require(
            all(0 <= scores[j] <= 1 if j in hidden else scores[j] is None for j in range(unit)),
            "Invalid confidence",
        )
        # Stable descending sort gives lower token positions priority on ties, as in score.locations.
        chosen = sorted(hidden, key=scores.__getitem__, reverse=True)[:group]
        if group == 1:
            require(0 <= step["probability"] <= scores[chosen[0]], "Invalid probability of sampled token")
        new = sorted(begin + j for j in chosen)
        for pos in new:
            state[pos] = output[pos]
        if (i + 1) * group == begin + unit and begin + unit < n:
            state[begin + unit : begin + 2 * unit] = [mask] * unit
        frames.append(dict(new=new, tokens=state.copy()))
    require(state == output, "Incomplete continuation")
    return frames


def capture(hub, run=RUN, rule=RULE):
    """Run one illustrative CPU sample and check its IDs against the uninstrumented policy."""
    import torch
    from safetensors.torch import load_file

    from .model import Transformer
    from .reproduce import checkpoint
    from .score import Policy
    from .train import log_example

    torch.set_num_threads(2)
    train, example = original(run)
    family = FAMILIES[run]
    revision = read(RESULTS / run / "hub-replay.json")["hub_revision"]
    weights, _ = checkpoint(run, train, hub, revision)
    cfg = train["weights"]
    net = Transformer(cfg["residual"], int(cfg["seed"]), **cfg["backbone"]).eval()
    net.load_state_dict(load_file(weights, device="cpu"))
    tokenizer = Tokenizer.from_file(str(TOKENIZER))
    prefix = torch.tensor([example["prompt_ids"]], dtype=torch.long)
    steps, commits, selected = [], [], []

    class Observe(Policy):
        """Read inputs and confidence without changing the model, scores or sampler RNG."""

        def call(self, ids, mode, **kwargs):
            if family == "masked":
                require(mode == "masked" and torch.equal(ids[:, : self.prefix], prefix), "Prefix changed")
            else:
                require(mode == "prefix" and kwargs.get("cached"), "Block cache bypassed")
                if kwargs.get("commit"):
                    commits.append(dict(after=len(steps), ids=ids[0].tolist()))
                    logging.info("Cached clean input %s", commits[-1])
                    return super().call(ids, mode, **kwargs)
            logits = super().call(ids, mode, **kwargs)
            before = ids[0, -self.unit :].tolist()
            probabilities = logits[0].float().softmax(-1)
            maxima = probabilities.amax(-1).tolist()
            confidence = [p if v == self.mask else None for v, p in zip(before, maxima, strict=True)]
            if self.group == 1:
                j = max((j for j, v in enumerate(before) if v == self.mask), key=maxima.__getitem__)
                begin = len(steps) // self.unit * self.unit
                selected.append((begin + j, probabilities[j].clone()))
            steps.append(dict(before=before, confidence=confidence))
            logging.info("Denoising input %d hidden=%s confidence=%s", len(steps), before, confidence)
            return logits

    def sample(policy):
        """Keep sampling separate from the reference, which is used only in the comparison caption."""
        torch.random.default_generator.manual_seed(SEED)
        return policy(net, family, 1, rule).generate(prefix)[0].tolist()

    generated = sample(Observe)
    captured = log_example(
        tokenizer, "illustrative denoising", prefix[0], generated, example["reference_ids"]
    )
    direct = sample(Policy)
    log_example(tokenizer, "uninstrumented replay", prefix[0], direct)
    require(generated == direct, "Recording changed generation")
    for i, (pos, probs) in enumerate(selected):
        steps[i]["probability"] = probs[generated[pos]].item()
        logging.info(
            "Step %s position=%s id=%s probability=%s",
            i + 1,
            pos + 1,
            generated[pos],
            steps[i]["probability"],
        )
    if commits:
        captured["commits"] = commits
    captured.update(
        run=run,
        rule=rule,
        weights=cfg["sha256"],
        hub_revision=revision,
        seed=SEED,
        split="validation",
        index=0,
        device="CPU FP32",
        torch_version=str(torch.__version__),
        steps=steps,
    )
    validate(captured)
    return captured


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hub", action="store_true", help="Download the pinned public weights.")
    parser.add_argument("--single", choices=FAMILIES, help="Record every one-token reveal for this hybrid.")
    parser.add_argument(
        "--record", type=Path, required=True, help="New JSON path, preserving the original."
    )
    args = parser.parse_args()
    if args.record.exists() or args.record.suffix != ".json":
        parser.error("Use a new JSON path.")
    setup_log("denoising")
    write(args.record, capture(args.hub, args.single, "confidence1") if args.single else capture(args.hub))
