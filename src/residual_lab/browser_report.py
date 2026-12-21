"""Report the fixed browser check from saved records, without loading a model or accessing the network."""

from html import escape

from .art import LABELS
from .browser_chat import DEST, catalogue
from .context import RESULTS, ROOT, RUNS, digest, read
from .reports import PAGES, save, table


def publish():
    """Require the exact same model roster, order, published revisions and comparison prompt."""
    source = RESULTS / "browser-chat.json"
    if not source.exists():
        return
    record = read(source)
    rows = record["rows"]
    models = catalogue(RESULTS, RUNS)
    path = DEST / "catalogue.json"
    snapshot = read(path)
    if record["catalogue"] != digest(path) or len(snapshot["models"]) != len(models):
        raise ValueError("Browser evidence does not correspond to this catalogue")
    for style, sha in snapshot["graphs"].items():
        if digest(DEST / f"{style}.onnx") != sha:
            raise ValueError("Browser graph changed")
    if snapshot["tokenizer"] != digest(DEST / "tokenizer.json"):
        raise ValueError("Browser tokenizer changed")
    details = []
    for r, model, item in zip(rows, models, snapshot["models"], strict=True):
        if any(item[k] != value for k, value in model.items()):
            raise ValueError("Incorrect model metadata in catalogue")
        if r["id"] != model["id"] or r["sha256"] != model["sha256"]:
            raise ValueError("Wrong checkpoint in browser verification")
        identical = r["ids"] == r["reference_ids"] and r["order"] == r["reference_order"]
        if identical != r["exact_reply"] or sorted(r["order"]) != list(range(len(r["ids"]))):
            raise ValueError("Inconsistent greedy trajectory")
        details.append(
            [
                f"[{r['id']}]({PAGES}chat.html?run={r['id']})",
                LABELS[model["family"]],
                LABELS[model["residual"]],
                model["seed"],
                f"{r['top_matches']}/{r['rows']}",
                f"{r['max_abs']:.3g}",
                "Yes" if identical else "No",
                escape(r["output"]).replace("|", "&#124;").replace("\n", "<br>"),
            ]
        )
    total = sum(r["rows"] for r in rows)
    top = sum(r["top_matches"] for r in rows)
    replies = sum(r["exact_reply"] for r in rows)
    largest = max(r["max_abs"] for r in rows)
    text = [
        "# Browser inference verification",
        "[Chat with a checkpoint](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html) · [Guide](../docs/chat.md) · [Raw outputs and token IDs](../results/browser-chat.json) · [Verifier](../src/residual_lab/browser_verify.py)",
        f"Across checks recorded through {record['utc']}, Chromium {record['browser']} and CPU PyTorch {record['torch']} agreed on "
        f"{top} of {total} top-token choices at the inspected positions. The maximum absolute difference "
        f"between vocabulary scores before softmax was {largest:.6g} against a tolerance of {record['tolerance']}. "
        f"Generated tokens and reveal order agreed on {replies} of {len(rows)} greedy replies.",
        "The comparison uses a short prompt and a full context for vocabulary scores. It also checks "
        "a complete greedy reply to the short prompt. The browser uses its own tokenizer, attention mask "
        "and ONNX runtime. The CPU reference uses the original PyTorch network. These checks cover one "
        "dialogue prompt and do not establish parity for arbitrary text or estimate model quality.",
        "### Exact prompt",
        "```text\n" + record["prompt"] + "\n```",
        "The output column keeps the model's continuation, including stray punctuation and unfinished sentences. "
        "Top counts matching highest scores. Exact requires identical token IDs and order over the greedy reply.",
        table(details, ["Run", "Objective", "Residuals", "Seed", "Top", "Max error", "Exact", "Output"]),
    ]
    save(ROOT / "reports/browser-chat.md", "\n\n".join(text))
    return (
        f"Chromium and CPU PyTorch agreed on {top} of {total} top-token choices at the inspected "
        f"positions. The generated tokens and reveal order matched in {replies} of {len(rows)} "
        "greedy replies. This checks implementation agreement on a fixed prompt. It does not "
        "measure dialogue quality."
    )
