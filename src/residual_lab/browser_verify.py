"""Check the real browser runtime on an independent prompt against the original FP32 modules.

Use the actual immutable Hub downloads, browser tokenizer and ONNX Runtime Web. The two
logit comparisons and a whole greedy trajectory are outside the registered evaluation.
https://playwright.dev/python/docs/evaluating and https://docs.pytorch.org/docs/stable/notes/numerical_accuracy.html
"""

import argparse
import logging
import subprocess
import sys
import threading

import numpy as np
import torch
from playwright.sync_api import sync_playwright
from safetensors.torch import load_file
from tokenizers import Tokenizer

from .browser_chat import DEST, export
from .context import HOME, RESULTS, ROOT, RUNS, digest, now, read, setup_log, write
from .model import Transformer
from .monitoring import exact_replay
from .publication import browser_for
from .score import locations
from .server import server

MESSAGE = "Where is my red ball?"
PROMPT = f'Lily said, "{MESSAGE}"\nTom replied, "'
# Compare all vocabulary scores for the selected positions. Do not equate exact token matches
# on this prompt with bitwise logit agreement or parity on every prompt.
TOLERANCE = 0.002


@torch.no_grad()
def reference(model, prefix):
    """Use the original PyTorch layout with no cache, no custom mask and no chat export code."""
    family = model["family"]
    run = model["id"]
    path = HOME / "models" / run / "model.safetensors"
    if digest(path) != model["sha256"]:
        raise ValueError(f"{run} changed")
    net = Transformer(model["residual"], int(model["seed"])).eval()
    net.load_state_dict(load_file(path), strict=True)
    mode = "prefix" if family == "block" else family
    panels = []
    for context in (prefix, (prefix * 128)[:96]):
        # A regular short input and a maximal length visibility mask.
        if family == "ar":
            ids = [net.vocab] + context
            if len(context) == 96:
                ids.extend((prefix * 32)[:31])
            indices = [len(ids) - 1]
        else:
            width = 32 if family == "masked" else 16 - len(context) % 16
            if family == "block" and len(context) == 96:
                context = context + (prefix * 16)[:16]
            ids = context + [net.vocab + 1] * width
            indices = sorted({len(context), len(ids) - 1})
        expected = net(torch.tensor([ids]), mode, select=torch.tensor([indices]))[0]
        panels.append((dict(ids=ids, indices=indices), expected.numpy()))

    # All greedy fills are recomputed by PyTorch, including each provisional block.
    ids = list(prefix)
    target = len(ids) + 16
    order = []
    if family == "ar":
        for i in range(16):
            logits = net(torch.tensor([[net.vocab, *ids]]), mode, select=slice(-1, None))
            ids.append(int(logits[0, 0].argmax()))
            order.append(i)
    else:
        mask = net.vocab + 1
        while len(ids) < target:
            count = 16 if family == "masked" else 16 - len(ids) % 16
            block = torch.tensor([ids + [mask] * count])
            unknown = block == mask
            unknown[:, target:] = False
            while unknown.any():
                logits = net(block, mode)
                pos = int(locations(logits, unknown, 1)[0, 0])
                block[0, pos] = logits[0, pos].argmax()
                unknown[0, pos] = False
                order.append(pos - len(prefix))
            ids = block[0].tolist()
    return panels, ids[len(prefix) : target], order


def verify_one(page, model, tokenizer):
    """Compare tokenization, selected logits and every position and output on a greedy reply."""
    prefix = tokenizer.encode(PROMPT).ids
    panels, tokens, order = reference(model, prefix)
    browser = page.evaluate(
        """async ({model, message, panels}) => {
          const {loadModel} = await import("./chat-runtime.js");
          const {contextText, generate} = await import("./chat-sampling.js");
          const catalogue = await (await fetch("inference/catalogue.json")).json();
          const runtime = await loadModel(catalogue, model, () => {});
          try {
            const text = contextText([], message, "dialogue");
            const encoding = runtime.tokenizer.encode(text);
            const prefix = Array.from(encoding.ids);
            encoding.free();
            const predictions = [];
            for (const {ids, indices} of panels) {
              const rows = await runtime.forward(ids, indices);
              predictions.push(rows.map(x=>Array.from(x)));
            }
            const order = [];
            const ids = await generate({family:model.family, prefix, length:16, rule:"confidence1", temperature:0},
              runtime.forward, (_,positions)=>order.push(...positions));
            return {text, prefix, predictions, order, ids, output:runtime.tokenizer.decode(Uint32Array.from(ids))};
          } finally {await runtime.close();}
        }""",
        dict(model=model, message=MESSAGE, panels=[p for p, _ in panels]),
    )
    if browser["prefix"] != prefix or browser["text"] != PROMPT:
        raise ValueError("Prompt encoding mismatch")
    if tokenizer.decode(browser["ids"]) != browser["output"]:
        raise ValueError("Browser decoding mismatch")
    differences = []
    hits = count = 0
    for (_, expected), found in zip(panels, browser["predictions"], strict=True):
        actual = np.asarray(found)
        if expected.shape != actual.shape or not np.isfinite(actual).all():
            raise ValueError("Missing or non-finite logits")
        differences.append(float(np.abs(actual - expected).max()))
        count += len(expected)
        hits += int((actual.argmax(1) == expected.argmax(1)).sum())
    record = dict(
        id=model["id"],
        sha256=model["sha256"],
        shapes=[len(p["ids"]) for p, _ in panels],
        rows=count,
        top_matches=hits,
        max_abs=max(differences),
        ids=browser["ids"],
        order=browser["order"],
        output=browser["output"],
        reference_ids=tokens,
        reference_order=order,
        exact_reply=tokens == browser["ids"] and order == browser["order"],
    )
    logging.info("Browser verification prompt=%r output=%r", PROMPT, record)
    return record


def capture(page, expected):
    """Use the real worker and controls for the screenshot. No synthetic chat contents."""
    page.set_viewport_size({"width": 1440, "height": 941})
    page.locator("#model:not([disabled])").wait_for()
    page.locator("#model").select_option(expected["id"])
    page.locator("#settings summary").click()
    page.locator("#length").select_option("16")
    page.locator("#temperature").fill("0")
    page.locator("#settings summary").click()
    page.locator("#input").fill(MESSAGE)
    page.locator("#send").click()
    page.wait_for_function(
        "document.querySelector('#state').textContent.includes('tokens in')", timeout=90000
    )
    if page.locator("#messages .reply p").text_content() != expected["output"]:
        raise ValueError("Worker reply does not match the direct browser check")
    page.screenshot(path=DEST.parent / "figures/chat.png", full_page=True)


def extend(name):
    """Verify a remote release using validation only, then reuse the existing graph files."""
    folder = RESULTS / name
    replay = folder / "hub-replay.json"
    if not replay.exists():
        # A separate process releases all CUDA graphs before the next training job.
        subprocess.run(
            [sys.executable, "-m", "residual_lab.reproduce", name, "--hub", "--record", str(replay)],
            cwd=ROOT,
            check=True,
        )
    if not exact_replay(folder, read(folder / "train.json"), read(replay)):
        raise ValueError(f"{name} validation replay differs from training")
    previous = read(RESULTS / "browser-chat.json")
    path = DEST / "catalogue.json"
    catalogue = read(path)
    if previous["catalogue"] != digest(path):
        # A failed browser check can be recovered by rechecking the whole catalogue.
        previous = {}
    graphs = read(RESULTS / "first-wave/catalogue.json")["graphs"]

    def unchanged(style, fields, path):
        if digest(path) != graphs[style]:
            raise ValueError(f"Changed {style} inference graph")

    export(unchanged)
    expanded = read(path)
    size = len(catalogue["models"])
    if expanded["models"][:size] != catalogue["models"] or expanded["tokenizer"] != catalogue["tokenizer"]:
        raise ValueError("Existing browser checkpoint or tokenizer changed")
    if name not in {r["id"] for r in expanded["models"]}:
        raise ValueError("New checkpoint absent from browser catalogue")
    return previous


def main():
    """Publish a complete verification record including any discrepancies."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extend", choices=[r["id"] for r in RUNS])
    args = parser.parse_args()
    setup_log("browser-verify")
    torch.set_num_threads(1)
    previous = extend(args.extend) if args.extend else {}
    catalogue = read(DEST / "catalogue.json")
    tokenizer = Tokenizer.from_file(str(DEST / "tokenizer.json"))
    with server(0) as web, sync_playwright() as pw:
        threading.Thread(target=web.serve_forever, daemon=True).start()
        browser = browser_for(pw)
        try:
            page = browser.new_page()
            page.goto(f"http://127.0.0.1:{web.server_port}/chat.html")
            rows = []
            if previous and (
                previous["browser"] == browser.version
                and previous["torch"] == str(torch.__version__)
                and previous["prompt"] == PROMPT
                and previous["tolerance"] == TOLERANCE
            ):
                for row in previous["rows"]:
                    rows.append({"utc": previous["utc"], **row})
            for model in catalogue["models"][len(rows) :]:
                rows.append(dict(utc=now(), **verify_one(page, model, tokenizer)))
            result = dict(
                utc=now(),
                browser=browser.version,
                torch=str(torch.__version__),
                prompt=PROMPT,
                tolerance=TOLERANCE,
                catalogue=digest(DEST / "catalogue.json"),
                rows=rows,
            )
            write(RESULTS / "browser-chat.json", result)
            if any(
                r["max_abs"] > TOLERANCE or r["rows"] != r["top_matches"] or not r["exact_reply"]
                for r in rows
            ):
                raise ValueError("Browser discrepancies recorded. Review before publishing.")
            if not previous:
                capture(page, rows[0])
        finally:
            browser.close()
            web.shutdown()


if __name__ == "__main__":
    main()
