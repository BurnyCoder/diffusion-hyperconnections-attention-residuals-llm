"""Print a one-page study poster at the 2026 main-conference dimensions.

See https://neurips.cc/Conferences/2026/PosterInstructions for the physical size.
The portrait study graphic and share image are rendered separately in publication.py.
"""

from datetime import datetime
from html import escape

from .art import FIGURES
from .context import ROOT
from .numeric_checks import require
from .paper_views import score_grid
from .parameters import span
from .reports import PAGES, REPO, REPORTS
from .validation_effects import signed


def layout(data):
    """Reuse the actual published table, contrasts and charts, including the negative evidence."""
    view, pairs = data["comparison"], data["pairwise"]
    contrast = data["analysis"]["test"]["D"]
    audit = data.get("audit_sensitivity") or {}
    mhc, attnres, _ = pairs["rows"]
    require(attnres[2] == attnres[4] == "<0.001", "Review the two reported AttnRes tests")
    css = (ROOT / "templates/conference.css").read_text(encoding="utf-8")
    seed_line = ""
    if pd := audit.get("primary_D"):
        seed_line = (
            f"<br><small>3-seed p = {pd['p_seed']:.3f} · SE_total = {pd['se_total']:.5f} "
            f"({pd['se_ratio']:.2f}×); Seeds 29, 43 span zero</small>"
        )
    transfer_line = pairs["transfer"]
    if tb := audit.get("transfer_bytes"):
        transfer_line += (
            f" ({tb['target_tokens_unseen_pct']:.2f}% unseen-byte targets; Clean-128 n={tb['windows_clean_128']}: "
            f"masked mHC−hybrid {signed(tb['masked_mj_clean128_mean'])} [{tb['masked_mj_clean128_pos']}/3], "
            f"block {signed(tb['block_mj_clean128_mean'])})."
        )
    day = datetime.now().astimezone().strftime("%d %B %Y")
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
    <title>Do two residual paths help text diffusion? · Hypercurious Lab</title>
    <style>{css}</style></head>
    <body><header>
      <div class="topline"><b>Hypercurious Lab &nbsp; / &nbsp; Language modeling &nbsp; · &nbsp; {day}</b>
      <span>Libor “Burny” Burian &nbsp; · &nbsp; burian.lib@gmail.com</span></div>
      <h1>Do two residual paths help text diffusion?</h1>
      <p>On TinyStories, the hybrid beat the plain and AttnRes baselines in both masked and block diffusion.<br>
      <strong>mHC alone trained faster.</strong> Neither loss advantage over the hybrid was significant after Holm correction or across seeds.</p>
    </header>
    <main>
    <section>
      <h2><span>01</span> What changes inside a layer?</h2>
      <p>Plain residuals keep one running sum. Manifold-constrained hyper-connections
      (<b>mHC</b>) mix several states. Block Attention Residuals (<b>AttnRes</b>) select
      earlier outputs. <b>The hybrid adds the two reads.</b></p>
      <img src="figures/hybrid.svg" alt="The stream and depth reads feed the same sublayer">
      <p class="note">Multi-Stream Attention Residuals (MSAR) instead build several views of
      earlier outputs on demand. We tested all five designs.</p>
      <h3>One prediction task for every model</h3>
      <img src="figures/pipeline.svg" alt="Matching training crops and scoring the true continuation in order">
      <p>Masked diffusion fills blanks throughout a passage. Block diffusion completes one group
      at a time. Autoregression (AR) predicts the next token from its prefix.</p>
      <p>We trained <b>{len(data["runs"])} Transformers</b> with {span(data["sizes"])} parameters.
      Training text matched within each seed. Compute and counts of prediction targets differed.</p>
    </section>
    <section class="primary">
      <h2><span>02</span> Which model scored best?</h2>
      <p><b>Lower loss is better.</b> Mean nats per token on {view["documents"]:,} stories
      across {view["seeds"]} training seeds. Parentheses show training minutes per run, including validation.</p>
      {score_grid(view)}
      <p class="note">Bold marks each column minimum. AR with MSAR had the lowest mean loss.
      Plain residuals trained fastest for every objective.</p>
      <img src="figures/hybrid-by-seed.svg" alt="{escape(pairs["pattern"])}">
      <p>Against mHC alone, adjusted <i>p</i> was <b>{mhc[2]}</b> for masked and <b>{mhc[4]}</b> for
      block diffusion. Both gains over AttnRes were significant (<i>p</i>&nbsp;{escape(attnres[2])}).</p>
      <p class="note">Post hoc paired tests across documents, with weights fixed.
      Holm correction covers both datasets. No exact test across seeds reached significance.</p>
    </section>
    <section>
      <h2><span>03</span> What did the hybrid gain?</h2>
      <p>Relative to each plain baseline, the hybrid improved masked diffusion more than
      autoregression. <b>The AR hybrid still predicted the endings better.</b></p>
      <img src="figures/seed-gains.svg" alt="Masked gain minus AR gain by training seed on validation and test stories">
      <p class="stat"><strong>{signed(contrast["mean"])}</strong> nats per token<br>
      <small>Paired 95% story interval &nbsp; {signed(contrast["ci"][0])} to {signed(contrast["ci"][1])}</small>{seed_line}</p>
      <p class="note">Registered relative gain; test panels were reused after Wave 1.</p>
      <h3>One prediction the hybrid missed</h3>
      <img class="token" src="figures/original-token.png" alt="The plain model predicted great. The hybrid predicted loud.">
      <p class="note">Plain alone guessed “great” (validation prompt; each original token scored before reveal).</p>
    </section>
    </main>
    <footer><p><b>Transfer</b> &nbsp; {escape(transfer_line)}</p>
    <div><a href="{PAGES}paper.html">Read the paper</a>
    <a href="{REPO}/blob/main/reports/pairwise.md">Compare all seeds</a>
    <a href="{PAGES}">{PAGES.removeprefix("https://").rstrip("/")}</a></div></footer>
    </body></html>"""


def print_poster(page, data):
    """Reject missing images or clipped columns before exporting either poster format."""
    page.set_viewport_size({"width": 2800, "height": 1800})
    page.set_content(layout(data))
    page.wait_for_function("() => Array.from(document.images).every(i=>i.complete && i.naturalWidth)")
    page.evaluate("document.fonts.ready")
    overflow = page.locator("header,section,footer").evaluate_all(
        "els=>els.map(e=>Math.max(e.scrollWidth-e.clientWidth, e.scrollHeight-e.clientHeight))"
    )
    if max(overflow) > 1:
        raise ValueError(f"Conference poster overflow in pixels {overflow}")
    page.screenshot(path=FIGURES / "conference.png")
    page.pdf(path=REPORTS / "poster.pdf", print_background=True, prefer_css_page_size=True, tagged=True)
