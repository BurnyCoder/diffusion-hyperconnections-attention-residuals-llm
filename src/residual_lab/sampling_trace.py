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


def original():
    """Use exactly the final scheduled checkpoint and the first already released validation prefix."""
    parent = RESULTS / RUN
    train = read(parent / "train.json")
    require(train["steps"] == read(RESULTS / "schedule.json")["updates"], "Incomplete training")
    require(
        digest(TOKENIZER) == read(RESULTS / "data/manifest.json")["artifacts"]["tokenizer.json"],
        "Tokenizer mismatch",
    )
    return train, read(parent / "validation" / f"{train['steps']}.json")[0]


def validate(data):
    """Check that the frames follow the trace, with no rewritten, skipped or leaked pieces."""
    train, example = original()
    require(train["weights"]["sha256"] == data["weights"], "Wrong checkpoint")
    require(example["prompt_ids"] == data["prompt_ids"], "Changed validation prompt")
    mask = STUDY["mask"]
    n = STUDY["context"] - STUDY["prefix"]
    output = data["output_ids"]
    require(len(output) == n and all(0 <= v < STUDY["text_vocab"] for v in output), "Invalid output")
    require(Tokenizer.from_file(str(TOKENIZER)).decode(output) == data["output"], "Edited sample")
    steps = data["steps"]
    require(len(steps) * 4 == n and steps[0]["before"] == [mask] * n, "Invalid mask schedule")
    frames = []
    for i, step in enumerate(steps):
        before, scores = step["before"], step["confidence"]
        after = steps[i + 1]["before"] if i + 1 < len(steps) else output
        require(len(before) == len(after) == len(scores) == n, "Inconsistent frame size")
        hidden = [j for j in range(n) if before[j] == mask]
        require(
            all(0 <= scores[j] <= 1 if j in hidden else scores[j] is None for j in range(n)),
            "Invalid confidence",
        )
        new = [j for j in range(n) if before[j] != after[j]]
        require(
            len(new) == 4 and all(j in hidden and after[j] == output[j] for j in new),
            "A revealed token changed or a group was skipped",
        )
        # Stable descending sort gives lower token positions priority on ties, as in score.locations.
        require(
            new == sorted(sorted(hidden, key=scores.__getitem__, reverse=True)[:4]),
            "Chosen positions disagree with recorded confidence",
        )
        frames.append(dict(new=new, tokens=after))
    return frames


def capture(hub):
    """Run one illustrative CPU sample and check its IDs against the uninstrumented policy."""
    import torch
    from safetensors.torch import load_file

    from .model import Transformer
    from .reproduce import checkpoint
    from .score import Policy
    from .train import log_example

    torch.set_num_threads(2)
    train, example = original()
    revision = read(RESULTS / RUN / "hub-replay.json")["hub_revision"]
    weights, _ = checkpoint(RUN, train, hub, revision)
    cfg = train["weights"]
    net = Transformer(cfg["residual"], int(cfg["seed"]), **cfg["backbone"]).eval()
    net.load_state_dict(load_file(weights, device="cpu"))
    tokenizer = Tokenizer.from_file(str(TOKENIZER))
    prefix = torch.tensor([example["prompt_ids"]], dtype=torch.long)
    steps = []

    class Observe(Policy):
        """Read inputs and confidence without changing the model, scores or sampler RNG."""

        def call(self, ids, mode, **kwargs):
            require(mode == "masked" and torch.equal(ids[:, : self.prefix], prefix), "Prefix changed")
            logits = super().call(ids, mode, **kwargs)
            before = ids[0, self.prefix :].tolist()
            maxima = logits[0].float().softmax(-1).amax(-1).tolist()
            confidence = [p if v == self.mask else None for v, p in zip(before, maxima, strict=True)]
            steps.append(dict(before=before, confidence=confidence))
            logging.info("Denoising input %d hidden=%s confidence=%s", len(steps), before, confidence)
            return logits

    def sample(policy):
        """Keep sampling separate from the reference, which is used only in the comparison caption."""
        torch.random.default_generator.manual_seed(SEED)
        return policy(net, "masked", 1, RULE).generate(prefix)[0].tolist()

    generated = sample(Observe)
    captured = log_example(
        tokenizer, "illustrative denoising", prefix[0], generated, example["reference_ids"]
    )
    direct = sample(Policy)
    log_example(tokenizer, "uninstrumented replay", prefix[0], direct)
    require(generated == direct, "Recording changed generation")
    captured.update(
        run=RUN,
        rule=RULE,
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
    parser.add_argument("--hub", action="store_true", help="Download the pinned public T01 weights.")
    parser.add_argument(
        "--record", type=Path, required=True, help="New JSON path, preserving the original."
    )
    args = parser.parse_args()
    if args.record.exists() or args.record.suffix != ".json":
        parser.error("Use a new JSON path.")
    setup_log("denoising")
    write(args.record, capture(args.hub))
