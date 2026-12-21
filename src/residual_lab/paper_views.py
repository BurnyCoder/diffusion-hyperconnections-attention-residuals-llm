"""Paired examples, controls and reproducibility information for the paper and its HTML edition."""

from html import escape

from .context import ROOT, STUDY, read
from .reports import HUB, PAGES, REPO


def score_grid(view):
    """Align each mean test loss with its training cost, marking minima before rounding."""
    panel = view["test"]
    rows = []
    for i, row in enumerate(panel["rows"]):
        cells = [f'<th scope="row">{row[0]}</th>']
        for j, loss in enumerate(row[1:]):
            best = i == panel["best"][j]
            minutes = view["minutes"]["rows"][i][j + 1]
            score = f"<strong>{loss}</strong>" if best else loss
            cells.append(f"<td>{score} <span>({minutes})</span></td>")
        rows.append("<tr>" + "".join(cells) + "</tr>")
    headers = "".join(f'<th scope="col">{c}</th>' for c in panel["columns"])
    return (
        f'<table class="front-grid"><thead><tr>{headers}</tr></thead><tbody>{"".join(rows)}</tbody></table>'
    )


def opening_scores(view):
    """Put the practical result above the more detailed significance tables."""
    return f"""<h2>Which model predicted the endings best?</h2>
    <p class="note">TinyStories · {view["documents"]:,} held-out stories · {view["seeds"]} training seeds.
    Each cell shows mean loss in nats per token (training minutes per run). Lower is better.
    Bold marks the lowest loss within each objective. AR denotes autoregression.</p>
    {score_grid(view)}
    <p class="callout"><b>What we found.</b> In both diffusion variants, <b>mHC alone trained faster</b>
    and had slightly lower mean loss than the hybrid. Neither loss gap against mHC alone was
    statistically significant after adjusting for multiple comparisons. Plain residuals trained fastest.
    AR with MSAR had the lowest mean loss overall.</p>
    <p class="note">Plain denotes a single residual sum. The hybrid combines mHC and AttnRes.
    MSAR denotes Multi-Stream Attention Residuals. Training includes validation. The next page
    gives direct comparisons, intervals and adjusted tests.
    <a href="{REPO}/blob/main/reports/endpoints.md">Scores</a> ·
    <a href="{REPO}/blob/main/reports/compute.md">Timings</a> ·
    <a href="{PAGES}#scores">Interactive results</a> ·
    <a href="{PAGES}paper.html#examples">Animations</a></p>"""


def example_pages(page, view, link, table):
    """Print recorded stills and transcripts. The digital paper also offers motion controls."""
    examples = read(ROOT / "docs/examples.json")
    first = examples["prompts"][0]
    sample = first["prompt"].splitlines()[-1]
    rows = [["Original", first["reference"].strip()]]
    for run in ("T01", "T03", "T07", "T05", "T37", "T09", "T08"):
        record = examples["outputs"][run][0]
        rows.append([run, record["generated"].strip()])
    page(
        "Worked example · scoring and sampling",
        f"""<h2 id="examples">Which words did the models predict?</h2>
        <p>On the first validation story, we score the original next token and then reveal it.
        All five masked models guessed “drum”. None guessed “more” next. Later the hybrid
        correctly predicted “a” when the standard model chose “Tim”. The next word reversed the result.</p>
        <figure class="prediction"><img src="../docs/figures/original-token.png"
        data-motion="../docs/figures/next-token.gif" id="token-gif"
        alt="Only the standard masked model chose the original word great. The hybrid chose loud.">
        <figcaption>Bars show the probability of the original token.
        <a href="{PAGES}figures/next-token.gif">All predictions (GIF)</a> ·
        <a href="{PAGES}#stories">Inspect scores</a>
        <button type="button" class="screen" id="movie-switch" aria-controls="token-gif">Play animation</button></figcaption></figure>
        <h3>What each model wrote on its own</h3>
        <p class="quote">{escape(sample)}</p>
        <div class="answers">{table(["Source", f"Next {len(first['reference_ids'])} tokens"], rows)}</div>
        <p class="note">Seed {view["seed"]}. We show the last prompt line. Each model sees its own draws.
        The first five models appear in the chart. T09 and T08 use the block and AR hybrids.
        Samples can end mid-sentence.
        {link("reports/validation.md", "Prompts, samples and references")}</p>""",
        "example-page",
    )
    page(
        "Worked example · masked and block generation",
        f"""<h2>What if the model chooses the next blank?</h2>
        <p>From the same prefix each hybrid finds the blank with the highest top-token probability,
        then draws a token there. Neither model receives the true ending. Masked diffusion can
        choose any remaining blank. Block diffusion completes one block before starting the next.</p>
        <figure class="replay">
        <img class="print-still" src="../docs/figures/block-boundary.png"
        alt="The two sampled continuations when block diffusion first opens its second block.">
        <video controls playsinline class="screen" poster="../docs/figures/block-boundary.png"
        preload="none" src="../docs/figures/token-replay.mp4" aria-label="All decisions in the two generated continuations"></video>
        <figcaption>Orange indicates a new token. Green indicates earlier draws. The original
        continuation is printed for comparison. <a href="{PAGES}figures/token-replay.mp4">Watch the MP4</a>
        · <a href="{PAGES}#token-replay">Step through the draws</a> ·
        {link("reports/token-replay.md", "All steps in text")}</figcaption></figure>
        <h3>What changes with parallel decoding?</h3>
        <p>The <a href="{PAGES}#denoising">four-position replay</a> samples the most confident blanks together
        on each pass. The masked hybrid starts with “drum” and then loses the thread of the story.
        Appendix A records every intermediate sentence and both one-token trajectories. These
        illustrations use different sampling policies from the main left-to-right likelihood test.</p>
        <p class="note">{link("results/examples/T01-confidence1.json", "Masked trace")} ·
        {link("results/examples/T09-confidence1.json", "Block trace")} ·
        {link("results/examples/T01-confidence4.json", "Four-position trace")} ·
        {link("docs/guide.md#trace-a-masked-continuation", "Reproduction")}</p>""",
        "example-page",
    )


def control_page(page, view, link, table):
    """Keep empirical random controls distinct from fixed-checkpoint interventions."""
    probes = view["probes"]
    controls = view["interventions"]
    page(
        "Secondary results · controlled comparisons",
        f"""<h2>Which tests did the models fail?</h2>
        <h3>Change a fact and require both answers to be correct</h3>
        <p class="quote">The bag was in the hall. The box was in the shed. Jo left the key in the <b>bag</b>.<br>The key was in the <b>hall</b>. Changing the last fact to <b>box</b> changes the answer to <b>shed</b>.</p>
        <p>This illustration shows the structure of the paired questions. Recall requires one stated fact.
        Deduction connects an object, its container and a location. We score {STUDY["reasoning_pairs_per_task"]}
        pairs per task. The last column isolates the deduction pairs with both location candidates in the text.</p>
        {table(probes["columns"], probes["rows"])}
        <p>On seed {view["seed"]}, every masked model scored below the observed random guesses
        when both candidate locations appeared. With just one candidate present, choosing a mentioned
        location could suffice. Removing the decisive fact produces identical prompts with opposite labels,
        so a deterministic response cannot answer both correctly. The random row uses independent draws.</p>
        <h3>Disable part of the trained masked hybrid</h3>
        <p>T01 scored {controls["intact"]} nats per token on validation before any change. An increase
        means worse prediction. The intervals resample paired stories with this checkpoint held fixed.</p>
        {table(controls["columns"], controls["rows"])}
        <p>Removing either read hurt the trained hybrid. This shows reliance on a learned path.
        A separately trained mHC model can learn without the depth read. The comparison in the opening
        table estimates the effect of training each design from scratch.</p>
        <p class="note">{link("reports/reviews/06-reasoning-cues.md", "Template audit")} ·
        {link("reports/endpoints.md", "All seeds and controls")} ·
        {link("results/T01/diagnostics.json", "Frozen checkpoint data")} ·
        {link("reports/interventions.md", "Full intervention results")}</p>""",
        "control-study",
    )


def reproducibility_page(page, view, link):
    """Give the reader concrete entry points for replication without launching new experiments."""
    page(
        "Appendix · Reproducibility and model access",
        f"""<h2>How to inspect the evidence</h2>
        <p>{escape(view["recipe"])}</p>
        <figure><img src="../docs/figures/dashboard.png" alt="Published dashboard showing story loss, training time controls and the matched design">
        <figcaption>The <a href="{PAGES}">interactive study</a> exposes the same estimates as the paper.
        Use <a href="{PAGES}#effects">paired differences</a> to inspect uncertainty, or
        <a href="{PAGES}#monitor">the monitor</a> for checkpoint trajectories and resource measurements.</figcaption></figure>
        <h3>Reconstruct the numerical comparisons</h3>
        <p>Use a Windows x64 checkout with Python 3.13 and uv. These commands read the saved token
        probabilities, ordered positions and score records. They require no model calls.</p>
        <pre>uv sync --frozen
uv run --frozen python -m pytest -q tests/test_heldout_reproduction.py tests/test_pairwise.py
uv run --frozen reslab serve</pre>
        <p>Each <a href="{HUB}">checkpoint</a> includes the configuration, weights and sample
        continuations. The <a href="{PAGES}chat.html">browser interface</a> uses ONNX Runtime Web
        locally. These models generate fictional continuations and can contradict the input.
        Browsing a checkpoint is separate from collecting study evidence.</p>
        <p class="note"><a href="{REPO}">Source code</a> · {link("docs/guide.md", "Installation, training and replay")} ·
        {link("reports/runs.md", "Ordered schedule")} ·
        {link("results/data/manifest.json", "Data inventory")} ·
        <a href="{PAGES}figures/poster.png">Study design</a> · <a href="{PAGES}figures/social.png">Summary graphic</a> ·
        {link("reports/poster.pdf", "Conference poster")}</p>""",
        "replication",
    )
