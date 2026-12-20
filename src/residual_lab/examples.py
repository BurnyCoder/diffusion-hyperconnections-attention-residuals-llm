"""Make final validation examples inspectable without downloading a model or accessing any test panel.

Only the original, prespecified sample positions are displayed. Decode one-token tooltips using
https://huggingface.co/docs/tokenizers/api/tokenizer. Preserve whole strings for byte fallbacks.
"""

import numpy as np
from tokenizers import Tokenizer

from .context import RESULTS, digest, read, write
from .integrity import archived_arrays


def example_views(examples, logp, guesses):
    """Use the first recorded batch at this checkpoint, with matching document and token order."""
    if logp.shape != guesses.shape or logp.ndim != 2 or len(logp) < len(examples):
        raise ValueError("Missing or misaligned validation scores")
    if not (np.isfinite(logp).all() and (logp <= 0).all()):
        raise ValueError("Invalid reference log probability")
    originals, responses = [], []
    for i, example in enumerate(examples):
        if len(example["reference_ids"]) != logp.shape[1]:
            raise ValueError("Different token horizons")
        originals.append({k: example[k] for k in ("prompt", "prompt_ids", "reference", "reference_ids")})
        responses.append(
            dict(generated=example["output"], predicted=guesses[i].tolist(), logp=logp[i].tolist())
        )
    return originals, responses


def intervals(diagnostics):
    """Pair the stored conditional intervals to the monitor's existing intervention names."""
    effects = {k: v["delta"] for k, v in diagnostics.get("controls", {}).items()}
    swap = diagnostics.get("routing", {}).get("swap_minus_match")
    if swap is not None:
        effects["swap"] = swap
    return {k: dict(ci=v["ci"], n=len(v["per_document"])) for k, v in effects.items()}


def latest_batch(folder, row, updates):
    """Read precisely the final scheduled validation point from the same raw archives as the audit."""
    if row["validation"][-1]["step"] != updates:
        raise ValueError("Incomplete trajectory marked as final")
    audit = read(folder / "integrity.json")
    expected = read(RESULTS / "data" / "manifest.json")["artifacts"]["validation.npy"]
    if not audit["final"] or audit["validation_sha256"] != expected or audit["run"] != row["id"]:
        raise ValueError("Wrong validation panel or model")
    for path in ("validation.jsonl.zst", "predictions.jsonl.zst"):
        if digest(folder / path) != audit["archives"][path]:
            raise ValueError(f"Changed validation archive in {folder.name}")
    examples = read(folder / "validation" / f"{updates}.json")
    if len(examples) != 16 or examples[0] != row["validation"][-1]["example"]:
        raise ValueError("Inconsistent validation samples")
    for step, logp, guesses in archived_arrays(folder):
        if step == updates:
            return *example_views(examples, logp, guesses), -logp.mean(1)
    raise ValueError(f"No final validation scores in {folder.name}")


def snapshot(data, target):
    """Store references just once. Any change in prompts or targets across runs invalidates pairing."""
    tokenizer = Tokenizer.from_file(str(RESULTS / "data/tokenizer.json"))
    prompts, outputs, ranges, vectors = [], {}, {}, {}
    tokens = set()
    for row in data["runs"]:
        if row["stage"] not in ("trained", "evaluated"):
            continue
        run = row["id"]
        folder = RESULTS / run
        originals, outputs[run], vectors[run] = latest_batch(folder, row, data["updates"])
        if prompts and prompts != originals:
            raise ValueError(f"Different validation windows in {run}")
        prompts = originals
        for original, result in zip(prompts, outputs[run], strict=True):
            tokens.update(original["reference_ids"])
            tokens.update(result["predicted"])
        controls = folder / "diagnostics.json"
        if controls.exists():
            ranges[run] = intervals(read(controls))
    # For one piece of a multibyte character the byte-level vocabulary form is less misleading.
    vocabulary = {}
    for code in sorted(tokens):
        decoded = tokenizer.decode([code])
        vocabulary[str(code)] = (
            decoded if "\ufffd" not in decoded else f"[byte BPE {tokenizer.id_to_token(code)}]"
        )
    write(target, dict(prompts=prompts, outputs=outputs, intervals=ranges, vocabulary=vocabulary))
    return vectors
