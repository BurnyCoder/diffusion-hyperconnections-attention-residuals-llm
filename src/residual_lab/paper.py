"""Build the dated research manuscript from measured records and the frozen protocol."""

from datetime import datetime
from html import escape

from .art import FIGURES, LABELS
from .combinations import KEY, LEAD, LIMIT, TITLE, html_combinations
from .comparisons import STYLES, grouped, matched_story
from .compute import HARDWARE_COLUMNS, HARDWARE_NOTE, SEED_COLUMNS, hardware_rows, seed_rows
from .context import RESULTS, ROOT, STUDY, read
from .denoising_art import TRACE, transcript
from .endpoints import SPLITS
from .interpretation import matched_answer
from .mechanisms import intervention_figure
from .pair_report import PATTERN
from .paired_animation import decisions
from .paired_animation import samples as paired_samples
from .paper_views import control_page, example_pages, opening_scores, reproducibility_page
from .parameters import span
from .reports import PAGES, REPO, REPORTS, fmt, pct, save
from .validation_effects import display_rows, signed


def html_table(labels, rows):
    """String-escape data cells and distinguish absent measurements."""
    head = "".join(f"<th>{escape(label)}</th>" for label in labels)
    body = "".join(
        "<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in row) + "</tr>" for row in rows
    )
    return f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"


def manuscript(data, validation=None, profiles=None):
    """Generate an inspectable HTML source as well as a print version."""
    day = datetime.now().astimezone().strftime("%d %B %Y")
    papers = [
        (
            "Qin et al. Multi-Stream Attention Residuals. §4.4 and Table 2.",
            "https://arxiv.org/html/2610.13630v1#S4.SS4",
        ),
        ("Xie et al. mHC: Manifold-Constrained Hyper-Connections. §4.", "https://arxiv.org/abs/2512.24880"),
        (
            "Kimi Team. Attention Residuals. Block form and depth weighting.",
            "https://arxiv.org/abs/2603.15031",
        ),
        (
            "Alimaskina et al. Residual streams in masked diffusion. Role interventions.",
            "https://arxiv.org/html/2610.18407v1#S5",
        ),
        (
            "Sahoo et al. Simple and Effective Masked Diffusion Language Models.",
            "https://arxiv.org/abs/2406.07524",
        ),
        (
            "Arriola et al. Block Diffusion. Clean and noisy views and caching.",
            "https://arxiv.org/abs/2503.09573",
        ),
        (
            "Zheng et al. Discrete mask-count objective and sampling precision.",
            "https://arxiv.org/abs/2409.02908",
        ),
        (
            "DUEL. Likelihood under deterministic position selection. §3 and Appendix D.",
            "https://arxiv.org/html/2603.01367v3#S3",
        ),
        (
            "Eldan and Li. TinyStories. Learning language at small model sizes.",
            "https://arxiv.org/abs/2305.07759",
        ),
        (
            "Lee et al. Deduplicating Training Data Makes Language Models Better.",
            "https://aclanthology.org/2022.acl-long.577/",
        ),
        (
            "FLARE. Block-aware local convolutions. Appendix A.3.1.",
            "https://arxiv.org/pdf/2606.01774v2#page=34",
        ),
        ("EWoK. Matched contexts and world knowledge.", "https://aclanthology.org/2025.tacl-1.57/"),
        (
            "Weston et al. Towards AI-Complete Question Answering. bAbI tasks.",
            "https://arxiv.org/abs/1502.05698",
        ),
        (
            "NextTransformer. Reference MSAR operations and grouping.",
            "https://github.com/Interactive-Active-AI/NextTransformer/commit/92e6f1c08b0f2a747b7de2a5886671bef685f438",
        ),
        (
            "NeurIPS. Paper checklist and reporting guidelines.",
            "https://neurips.cc/public/guides/PaperChecklist",
        ),
        (
            "Yang and Gao. mHC-lite. Per-token matrix statistics and finite normalization, §4.3.",
            "https://arxiv.org/html/2601.05732v1#S4.SS3",
        ),
        (
            "Bouthillier et al. Accounting for Variance in Machine Learning Benchmarks (MLSys 2021).",
            "https://arxiv.org/abs/2103.03098",
        ),
    ]

    def cite(*nums):
        return " ".join(f'<a href="{papers[n - 1][1]}">[{n}]</a>' for n in nums)

    def link(path, caption):
        return f'<a href="{REPO}/blob/main/{path}">{caption}</a>'

    pages = []

    def page(tag, body, css=""):
        style = f' class="{css}"' if css else ""
        pages.append(
            f'<section{style}><div class="running"><span>Hypercurious Lab</span><span>{tag}</span></div>'
            f'<div class="content">{body}</div><footer><span>Residual architectures in text diffusion</span>'
            f"<span>{day} &nbsp; / &nbsp; {len(pages) + 1}</span></footer></section>"
        )

    def fig(name, caption, small=False):
        css = "small" if small else ""
        return f'<figure><img class="{css}" src="../docs/figures/{name}.svg" alt="{name}"><figcaption>{caption}</figcaption></figure>'

    view = data.get("comparison")
    plan = data["plan"]
    settings = STUDY["models"][plan.get("size", "default")]
    sizes = data["sizes"]
    extra = sizes["hybrid"] - sizes["standard"]
    prefix = "Selected" if plan else "Proposed"
    deferred = sum(r["stage"] == "postponed" for r in data["runs"])
    size = len(data["runs"]) - deferred
    stage = f"{data['trained']}/{size} trained, {data['evaluated']}/{size} evaluated. The continuation reuses known panels."
    conclusion = escape(data["conclusion"])
    message = escape(matched_answer(data))
    pairs = data.get("pairwise")
    if pairs:
        primary = data["analysis"]["test"]["D"]
        audit = data.get("audit_sensitivity") or {}
        audit_d = audit.get("primary_D")
        seed_caveat = ""
        if audit_d:
            rp = audit["robust_p_seed"]
            p_sub = max(rp["masked.S"], rp["block.S"])
            seed_caveat = (
                f" Across seeds, D varied widely (SD {primary['sd']:.5f}, t₂ p = {audit_d['p_seed']:.3f}, "
                f"SE_total = {audit_d['se_total']:.5f}, 3-seed power {100 * audit_d['power_at_3']:.1f}%; "
                f"Seeds 29, 43 span zero), while sub-additivity (p_seed ≤ {p_sub:.3f}) and AR mHC−hybrid "
                f"(p_seed = {rp['ar.M-J']:.3f}) held across all 3 seeds."
            )
        message = (
            f"We evaluated {data['evaluated']} Transformers ({span(sizes)} parameters) combining mHC and "
            f"Block AttnRes across masked diffusion, block diffusion, and AR. {escape(pairs['answer'])} "
            "Fixed-model post hoc gains over AttnRes and losses to AR were significant; no 3-seed sign "
            f"test was significant. Relative to standard residuals, masked minus AR hybrid gain D was "
            f"{primary['mean']:.5f} nats/token (95% doc CI {primary['ci'][0]:.5f} to {primary['ci'][1]:.5f})."
            f"{seed_caveat} Wave-2 runs reused the test panels."
        )
    else:
        message = (
            f"We test three objectives and five residual paths in {span(sizes)}-parameter Transformers. "
            f"{stage} {message} {conclusion}"
        )
    external = read(RESULTS / "literature/pairings.json")
    pile = external["qin"]["values"]
    page(
        "Research report · completed study"
        if data.get("completed_models")
        else "Research report · rolling edition",
        f"""
    <h1 id="start">Do residual streams and depth attention help text diffusion more than autoregression?</h1>
    <div class="authors"><b>Libor “Burny” Burian</b> &nbsp;·&nbsp; Hypercurious Lab<br>burian.lib@gmail.com &nbsp;·&nbsp; {day} &nbsp;·&nbsp; {link("reports/preregistration.md", "Preregistration")}</div>
    <div class="abstract"><b>Abstract.</b> {message}</div>
    {opening_scores(view) if view else ""}""",
    )
    if pairs:
        story, web = pairs["panels"]
        page(
            "Direct comparisons · post hoc significance tests",
            f"""<h2 id="pairs">{pairs["title"]}</h2>
            <p class="callout">{pairs["answer"]}</p>
            <p>{pairs["key"]}</p>
            <h3>{story["title"]}</h3>
            {html_table(pairs["headings"], story["rows"])}
            <p>{pairs["caution"]}</p>
            <h3>{web["title"]}</h3>
            {html_table(pairs["headings"], web["rows"])}
            <p>{pairs["transfer"]}</p>
            <h3>Which differences are statistically significant?</h3>
            <p><b>Documents.</b> We average paired differences across seeds per document. Two-sided
            paired t tests assume independent documents and fixed weights. We apply Holm correction
            across {sum(len(panel["rows"]) for panel in pairs["panels"])} tests at {pairs["alpha"]:g}.
            Bootstrap confidence intervals (CI) are unadjusted.</p>
            <p><b>Training seeds.</b> Wins count seeds with lower hybrid loss. {pairs["seeds"]}</p>
            <p class="note">The within-diffusion contrasts were registered as secondary. Direct AR gaps
            and p-values are exploratory. {link("reports/pairwise.md", "All seed effects and methods")} ·
            {link("results/pairwise.json", "Test statistics")} ·
            <a href="https://stat.ethz.ch/R-manual/R-devel/library/stats/html/p.adjust.html">Holm correction</a> ·
            <a href="https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/signtest.htm">Sign test</a></p>""",
            "direct",
        )
    page(
        "Introduction · experimental design",
        f"""
    <h2>1 &nbsp; Introduction and motivation</h2>
    <p>A residual sum is cheap but compresses a layer's history into one state. Manifold-constrained hyper-connections (mHC) keep several states. Block Attention Residuals (AttnRes) retrieve earlier layers. Multi-Stream Attention Residuals (MSAR) construct several views of each source. {cite(1, 2, 3)}</p>
    <p>A denoiser must retain visible text while predicting missing tokens. The two paths might route evidence differently at these positions or duplicate each other. We test the hybrid's gain, whether it exceeds the sum of the separate gains and how both depend on the objective. {cite(4)}</p>
    <h3>Why matched baselines matter</h3>
    <p>Imagine asking a model to finish a story. A model can improve more than its rival and
    still make less accurate predictions if it started further behind. We therefore ask two
    questions. How much does each model improve over its own plain baseline? Which model assigns
    the highest probability to the actual ending?</p>
    <p>Our contribution is a matched comparison of residual designs under different training
    objectives. We vary the paths that carry earlier information through the network, keep the
    training text fixed within each seed and score the same hidden words in the same order.
    Running the single-path controls separately tests whether both paths are worth training.</p>
    {fig("pipeline", "Figure 1. Within each seed, input crops and evaluation continuations match. Objectives and prediction target counts differ.")}
    <p class="note">The <a href="{REPO}/tree/main/results">raw records</a> separate pilot timing, validation and held-out evidence.</p>""",
    )
    page(
        "Comparison design · published evidence",
        f"""
    <h2>{TITLE}</h2>
    <p>{LEAD}</p>
    <p>{KEY}</p>
    {html_combinations()}
    <p class="note"><b>Table 1.</b> {LIMIT} {link("reports/combinations.md", "Source tables and search limits")}</p>
    <h3>What would count as an improvement?</h3>
    <p>We first compare each hybrid with its standard residual control. The primary contrast asks whether that gain is larger for masked diffusion than for autoregression. A second comparison asks whether the joint gain exceeds the gains of the two individual components added together.</p>
    <div class="callout">The earlier results motivate a comparison. The four-stream diffusion precedent used a mixture of permutations. The depth-attention precedent tested memorization at different block sizes with the same grouping. Neither determines the outcome for this hybrid. {link("reports/literature-review.md", "Literature review")}</div>""",
    )
    page(
        "Residual architectures",
        f"""
    <h2>2 &nbsp; Related work and residual computation</h2>
    <p>Qin et al. report a direct sum of mHC and Block AttnRes on a larger autoregressive mixture-of-experts model. The combined improvement was smaller than the sum of the two gains in Table 1. Their separate MSAR model reached {pile["msar"]:.3f} Pile loss. These values motivate our controls. None measures transfer to our denoisers. {cite(1)}</p>
    <p>Prior masked diffusion work tested variants of stream mixing. Our {link("reports/literature-review.md", "literature review")} found related depth-attention systems and no verified evaluation of this exact three-way combination. This search cannot establish priority. {cite(4)}</p>
    <div class="cols">{fig("hybrid", "Figure 2. Hybrid. Read both histories, then distribute a common sublayer output to both.")}{fig("msar", "Figure 3. MSAR. Convolve each source, attend over depth within each view, then fuse.")}</div>
    <h3>2.1 &nbsp; Direct hybrid</h3>
    <p>At a token, let H hold four width-d states as rows. From an RMS-normalized flattened H, predict sigmoid read gates a, twice-sigmoid writes b and matrix logits. Normalize the exponentiated matrix by columns then rows for 20 cycles to obtain P. Let A be a softmax-weighted combination of raw depth sources using normalized keys and a learned query. {cite(1, 2, 3)}</p>
    <div class="eq">u = Hᵀa + A &nbsp;&nbsp; · &nbsp;&nbsp; Δ = F(RMSNorm(u)) &nbsp;&nbsp; · &nbsp;&nbsp; H′ = PH + bΔᵀ</div>
    <p>Each source is the embedding, a completed sum of four sublayer outputs, or the nonempty current sum. Append Δ to the running group. Our final read adds the mean stream to the last depth read. The mHC and AttnRes controls retain one history each. Finite normalization leaves measurable row and column residuals.</p>
    <h3>2.2 &nbsp; Alternative with temporal views</h3>
    <p>MSAR uses the identity and three causal channel-wise filters with 4, 8 and 12 taps. It fuses four independently retrieved vectors using sigmoid gates. Following the reference implementation, the first attention sees the embedding and the last MLP adds its output to its input. There is no persistent stream mixing. {cite(1, 14)}</p>""",
    )
    panels = data["panels"]
    page(
        "Methods and data",
        f"""
    <h2 id="methods">3 &nbsp; Matched experiment</h2>
    <h3>3.1 &nbsp; Data and sequence construction</h3>
    <p>The pinned TinyStories GPT-4 Clean source supplies {data["eligible"]:,} eligible training documents. We reserve the source test and validation rows before screening. Normalized exact matches, 50-word spans and five-word shingle Jaccard similarity of at least 0.8 trigger exclusions across splits. Hash candidates undergo word-level verification. The tokenizer fits the first 100,000 retained training stories. {cite(9, 10)} {link("results/data/manifest.json", "Data manifest")}</p>
    {html_table(["Panel", "Windows", "ASCII documents", "Full-doc bytes/token", "Domains"], [[k, v["windows"], v["ascii"], fmt(v["bytes_per_token"]), v["domains"] or "—"] for k, v in panels.items()])}
    <p>FineWeb-Edu transfer uses the first sample-10BT shard and one document per selected domain. A bounded candidate pool, length filter and tokenizer trained on stories constrain external validity. The ASCII-only sensitivity analysis uses a subset of the same panel.</p>
    <h3>3.2 &nbsp; Objectives</h3>
    <p>A causal Transformer sees a start symbol followed by the shifted text. Masked diffusion predicts hidden tokens bidirectionally. Block diffusion operates on eight 16-token blocks. For each denoising unit of length n, independently sample k uniformly from 1 through n and then k positions without replacement. Average within that set before averaging units. This time-independent estimator requires no additional inverse-time factor. {cite(5, 6, 7)}</p>
    <div class="eq">ℓ = − (1 / k) ∑<sub>i ∈ masked</sub> log p<sub>θ</sub>(x<sub>i</sub> | corrupted input, permitted context)</div>
    <p>A noisy block reads itself and strictly earlier clean blocks. A clean block reads itself and earlier clean blocks. Convolution lag taps must obey the same boundary. A noisy position reads the current noisy block and, for earlier lags, only clean history. We compare packed logits and derivatives to explicit clean-prefix computations. {cite(6, 11)}</p>
    <h3>3.3 &nbsp; Shared training recipe</h3>
    <p>{prefix} backbone of {settings["layers"]} layers, width {settings["width"]}, {settings["heads"]} attention heads, rotary positions, pre-RMSNorm, and a {settings["ffn"]}-unit SwiGLU. The tied output has 4,094 text classes. Start and mask symbols are input-only. AdamW uses β = (0.9, 0.95), a peak rate of 0.0006, 5% warm-up, cosine decay, norm clipping at one and 0.1 decay on dense branch weights. Each update uses 64 crops of 128 tokens. {link("reports/architecture.md", "Exact implementation choices")}</p>
    <p class="note">Counting the shared embedding once, the hybrid has {sizes["hybrid"]:,} parameters, {extra:,} more than standard (+{100 * extra / sizes["standard"]:.2f}%). Appendix A lists every model. {link("reports/parameters.md", "Checkpoint tensor counts")}</p>""",
    )
    page(
        "Endpoints and uncertainty",
        f"""
    <h2>4 &nbsp; Evaluation and falsification</h2>
    <h3>4.1 &nbsp; A common language-modeling outcome</h3>
    <p>Hide the final 32 tokens after a 96-token prefix. For each position, measure the probability assigned to the reference token before revealing it. Autoregression computes those terms in a shifted causal pass. A denoiser repeatedly fills the leftmost unknown position. Block diffusion recomputes each completed block with clean inputs before adding it to the cache. {cite(6, 8)}</p>
    <div class="eq">L = mean over documents of − (1 / 32) ∑<sub>t = 97…128</sub> log p<sub>θ</sub>(x<sub>t</sub> | x<sub>&lt;t</sub>, fixed horizon)</div>
    <p>We use natural logarithms and temperature one. Perplexity is exp(L). This likelihood describes a specific reveal policy. Confidence-ranked generation at one or four tokens per pass receives a separate score. Within a group we score every selected position before revealing any. Categorical samples use double-precision noise. {cite(7, 8)}</p>
    <h3>4.2 &nbsp; One primary comparison</h3>
    <p>Let B, M, A and J denote the losses for standard, mHC, AttnRes and joint residuals. For each seed compute the improvement G = B − J. We predict a larger improvement for full masked diffusion than for autoregression.</p>
    <div class="eq">D = G<sub>masked</sub> − G<sub>AR</sub> &nbsp;&nbsp;&nbsp; · &nbsp;&nbsp;&nbsp; S = M + A − B − J</div>
    <p>A mean D at or below zero misses the direction predicted. An absolute masked benefit also requires positive masked G. The separate interaction S measures gain above addition. The difference in S across objectives is the three-way interaction. MSAR is a separate secondary comparator.</p>
    <p>Average matched document differences over seeds first. Bootstrap documents 10,000 times with seed 2026 and report percentile limits. Consistent positive evidence requires all three seed differences and the full conditional interval above zero. Apply the mirror rule for reversal. A 1% perplexity ratio advantage corresponds to ln(1.01). Report the three seeds separately. The interval is conditional on the trained checkpoints.</p>
    <h3>4.3 &nbsp; Reasoning and mechanisms</h3>
    <p>Each task has 256 matched prompt pairs. A changed fact flips the correct single-token completion. Both strict wins are required for pair accuracy. Removed-fact and independent fair-coin controls expose shortcuts. Frozen interventions remove reads, force uniform attention, change mixing or replace gates by calibrated averages. {cite(4, 12, 13)} {link("reports/preregistration.md", "Analysis plan")}</p>
    <p class="note">{escape(data.get("target_overlap") or "")} {link("reports/training-exposure.md", "Training exposure and overlap")}</p>""",
    )
    if data.get("highlights"):
        # Keep the operational record and the longer scientific comparisons readable at full coverage.
        status, comparisons, tested, costs, secondary = [], [], [], [], []
        section = status
        for label, statement in data["highlights"]:
            if label in ("Training overlap", "Browser verification"):
                # These diagnostics appear alongside the endpoint and implementation checks.
                continue
            if label == "How to read validation":
                section = comparisons
            target = tested if label.startswith("Test · ") else section
            if label == "What we see on validation":
                target = comparisons
            if label in ("Test · Interaction", "Test · Size of the difference"):
                target = costs
            if label in ("Test · Fact changes", "Test · Faster generation", "Test · Generation"):
                target = secondary
            target.append(f"<p><b>{escape(label.removeprefix('Test · '))}</b> · {escape(statement)}</p>")
        breakdown = ""
        if waves := data.get("wave_costs"):
            breakdown = f"""<h3>Cost of completing the matrix</h3>
            <div class="hardware">{html_table(waves["columns"], waves["rows"])}</div>
            <p class="note">{escape(waves["note"])}</p>"""
        if note := data.get("seed_note"):
            effect = data["analysis"]["test"]["D"]
            web = data["analysis"]["transfer"]["D"]
            ascii_web = data["analysis"]["transfer_ascii"]["D"]
            page(
                "Primary comparison · variation across seeds",
                f"""<h2 id="results">5 &nbsp; Results</h2>
                <h3>How stable was the extra gain?</h3>
                <p>For each seed we subtract hybrid loss from standard loss in each family, then
                subtract the autoregressive gain from the masked gain. Zero means equal gains.
                The primary endpoint uses the story test. We monitored validation during training.</p>
                {fig("seed-gains", "Each row uses the same four trained models on two sets of stories. Each bar is a paired percentile interval for the mean across seeds.")}
                <p>{escape(note)}</p>
                <h3>What the comparison can establish</h3>
                <p>Applying the {link("reports/preregistration.md#main-hypothesis-and-decision", "registered rule")}
                to {effect["documents"]:,} stories gives “{escape(effect["decision"])}” for these checkpoints.
                We resumed the fixed schedule after the first results became public. Reusing the same
                test stories limits the evidence for independent replication.</p>
                <p>The analogous gain difference was {signed(web["mean"])} on {web["documents"]:,}
                FineWeb-Edu documents and {signed(ascii_web["mean"])} on the {ascii_web["documents"]:,}
                ASCII-only documents. The latter subset shares examples with the former.
                Neither comparison establishes generality across domains or scripts.</p>
                <p class="note">{link("reports/validation-effects.md", "Validation estimates")} ·
                {link("reports/endpoints.md#paired-effects", "Held-out estimates")} ·
                {link("reports/reviews/38-completed-matrix.md", "Checks and limitations")}</p>""",
            )
        if report := data.get("completed_models"):
            page(
                "Held-out results · model comparison",
                f"""<h2>{escape(report["title"])}</h2>
                <p>{escape(report["status"])}</p>
                <p class="note">{escape(report["note"])}</p>
                <div class="models">{html_table(report["columns"], report["rows"])}</div>
                <p>{escape(report["elapsed"])}</p>
                <h3>How to read the comparison</h3>
                <p>Each row describes one model design trained separately for each seed.
                The spread summarizes variation across training runs. The paired intervals elsewhere
                in this report resample documents while holding weights fixed.
                The registered decision uses the difference in gains over standard residuals.</p>
                <p class="note">{link("reports/endpoints.md#language-modeling", "Individual scores")} ·
                {link("reports/compute.md#cost-of-completing-the-matrix", "Measured costs")} ·
                {link("reports/reviews/38-completed-matrix.md", "Evidence review")} ·
                <a href="https://docs.python.org/3/library/statistics.html#statistics.stdev">Sample standard deviation</a></p>""",
            )
        if tested:
            page(
                "Held-out results · matched comparisons",
                f"""<h2>Which gains carry over to new stories?</h2>
                <div class="edition">{"".join(tested)}</div>
                <p class="note">The joint gain is standard loss minus hybrid loss. The sum adds the gains
                from each component trained separately. The web comparison uses a different domain.
                See {link("reports/endpoints.md", "all estimates, controls and intervals")} and the
                {link("reports/reviews/06-reasoning-cues.md", "question audit")}.</p>""",
            )
        if data.get("analysis", {}).get("test"):
            page(
                "Held-out results · TinyStories",
                f"""<h2>Matched differences at the scheduled checkpoint</h2>
                {fig("held-out", "Each dot marks a mean, each horizontal bar a paired 95% document interval. Each row uses only its matched seeds. The primary contrast is the hybrid gain for masked diffusion minus that for autoregression.")}
                <p>Gain beyond addition measures how much the joint gain exceeds the sum of the two individual gains. The last groups compare gains across objectives. The MSAR gain is hybrid loss minus MSAR loss.</p>
                <p class="note">{link("reports/endpoints.md", "Underlying estimates by seed")} ·
                {link("results/analysis.json", "Numeric record")}</p>""",
            )
        if paired := data.get("matched_costs", {}).get("rows"):
            # Training labels are shared within a family and seed. Show the real counts for each row.
            counts = []
            for family, seed, *_ in paired:
                work = {
                    (row["targets"], row["processed"])
                    for row in data["runs"]
                    if row["stage"] == "evaluated"
                    and row["seed"] == seed
                    and LABELS[row["family"]] == family
                }
                ((targets, positions),) = work
                counts.append(
                    [family, seed, f"{plan['common_tokens']:,}", f"{positions:,}", f"{targets:,}"]
                )
            page(
                "Held-out results · training and inference",
                f"""<h2>What did the hybrid gain and cost?</h2>
                <div class="edition">{"".join(costs)}</div>
                <h3>Prediction quality and speed</h3>
                <div class="hardware">{html_table(data["matched_costs"]["columns"], paired)}</div>
                <p>{escape(data["matched_costs"]["note"])}</p>""",
            )
            browser_checks = ""
            if verification := data.get("browser_checks"):
                browser_checks = f"""<h3>Can the published models reproduce the reference output?</h3>
                <p>{escape(verification)}</p>
                <p class="note">{link("reports/browser-chat.md", "Prompt and answers for each checkpoint")} ·
                {link("results/browser-chat.json", "Token records")} ·
                {link("docs/chat.md", "Browser implementation")}</p>"""
            page(
                "Held-out results · training exposure",
                f"""<h2>Equal training text leaves unequal supervision</h2>
                {html_table(["Family", "Seed", "Source tokens", "Processed positions", "Prediction targets"], counts)}
                <p>Each model trains on {plan["common_windows"]:,} distinct story crops.
                Denoisers predict corrupted positions. Block diffusion processes clean and noisy copies.
                Autoregression predicts every text token. Holding exposure fixed leaves differences in
                supervision, compute and parameter count.</p>
                <p class="note">{link("reports/progress.md", "Counts and costs")} ·
                {link("reports/training-exposure.md", "Overlap across seeds")} ·
                {link("reports/endpoints.md", "Effects and timings")} ·
                <a href="{PAGES}chat.html">Chat with the models</a></p>
                {browser_checks}""",
            )
        for index, seed in enumerate(
            dict.fromkeys(r["seed"] for r in data["runs"] if r["stage"] == "evaluated")
        ):
            page(
                "Secondary tests · matched questions and generation",
                f"""<h2>Fact changes and generation speed · seed {seed}</h2>
                <div class="edition">{"".join(secondary) if not index else ""}</div>
                <div class="secondary">{fig(f"paired-controls-{seed}", "Each row uses the same checkpoint for both question subsets. The speed and loss columns compare reveal policies within a model. Each group of four positions is selected before revealing any of them.")}</div>
                <p class="note">{link("reports/endpoints.md", "Accuracy intervals, random controls and both batch sizes")} ·
                {link("reports/reviews/06-reasoning-cues.md", "Lexical shortcut")} ·
                {link("reports/compute.md", "Hardware use")}</p>""",
            )
        if comparisons:
            page(
                "Validation · matched comparisons",
                f"""<h2>What changed on the monitored stories?</h2>
                <div class="edition">{"".join(comparisons)}</div>
                <p class="note">A gain equals standard loss minus hybrid loss. The interaction subtracts
                both individual gains from the joint gain. A difference of gains compares the objectives
                within matched seeds. The block comparison is secondary.
                {link("reports/validation-effects.md", "All estimates, intervals and signs")} ·
                {link("reports/preregistration.md", "Held-out decision rule")}</p>""",
            )
    if view:
        example_pages(page, view, link, html_table)
        control_page(page, view, link, html_table)
    prior = (
        f"Hardware calibration selected {data['updates']:,} updates per run. Tier selection uses the "
        f"measured 90th percentile of {plan['seconds'] * 1000:.1f} ms. The initial training projection is "
        f"{plan['projected_training_hours']:.2f} GPU hours before evaluation and publication."
        if plan
        else "The resource pilot has not yet locked the update count. The planned calibration measures fifty full updates after ten warm-ups. No timing assumption is a measured throughput result."
    )
    last = next((x for x in reversed(data["runs"]) if x["validation"]), None)
    observed = [x for x in data["runs"] if x["validation"]]
    if last:
        lastpoint = last["validation"][-1]
        example = lastpoint["example"]
        findings = (
            f"<h3>Latest available validation record · {last['id']}</h3><p>At update {lastpoint['step']:,}, "
            f"validation loss was {lastpoint['nll']:.4f} nats per token, with {100 * lastpoint['accuracy']:.2f}% "
            f"token accuracy. The initial loss was {last['validation'][0]['nll']:.4f}. "
            f"{link('results/' + last['id'] + '/status.json', 'Checkpoint evidence')}</p>"
            f'<div class="quote"><b>Prefix</b> {escape(example["prompt"])}<br><b>Sample</b> {escape(example["output"])}'
            f"<br><b>Reference</b> {escape(example['reference'])}</div>"
        )
    else:
        findings = "<p>No model outputs are available yet. Training loss, paired story loss, reasoning accuracy, latency and control effects remain unmeasured.</p>"
    check = data["tests"]
    tests = (
        f"Training preflight had {check['passed']} checks passed, {check['failed']} failed and {check['skipped']} skipped. "
        f"{link('results/verification.json', 'Test record')}"
        if check
        else "Model verification is pending."
    )
    page(
        "Results and interpretation",
        f"""
    <h2>6 &nbsp; Discussion</h2>
    <p class="callout"><b>{stage}</b> {conclusion}</p>
    <p>{tests} {prior} {link("reports/progress.md", "Resource ledger")}</p>
    {findings}
    <h3>What would distinguish the mechanisms?</h3>
    <p>Removing a read tests sensitivity to altered inputs. Separate training runs test the effect of omitting that pathway from the start. A nonpositive swapped-minus-matched gate effect fails the role-matching prediction.</p>
    <h3 id="limitations">Limitations</h3>
    {f"<p>{pairs['primary']}</p>" if pairs else ""}
    <p>Routing adds parameters. Target counts and block processing costs differ. Fixed order can confound speed with thermal drift. Synthetic fact pairs cannot establish general reasoning ability.</p>
    <p>Three matched seeds are required; continuation runs reuse known test panels. Appendix C gives all contrasts; Appendix D details the independent audits (seed SE_total, 3-seed power, Clean-128 unseen-byte transfer, zero-WD Sinkhorn breakdown, probe invariance, microbatch-8 VRAM). {link("reports/endpoints.md", "Scores")} · {link("reports/amendments.md", "Amendments")} · {link("reports/reviews/42-independent-audit.md", "Audit 1")} · {link("reports/reviews/43-deep-scientific-audit.md", "Audit 2")}</p>
    <p class="note">One local GPU, zero cloud rental. Device sensors measure power. Electricity cost is unknown. {link("reports/runs.md", "Resource assumptions")}</p>""",
    )
    if view:
        page(
            "Conclusion · implications and next experiments",
            f"""<h2>7 &nbsp; Conclusion</h2>
            <p class="callout">{escape(view["headline"])}</p>
            {fig("hybrid-by-seed", PATTERN)}
            <h3>When would we train the extra path?</h3>
            <p>For predicting TinyStories endings under either diffusion objective, mHC offers the better
            observed trade-off between loss and training time. The block models were especially close in
            loss. The data cannot establish that their performance is equivalent. If the objective is
            unrestricted, autoregressive MSAR had the lowest mean story loss in our comparison.
            {link("reports/endpoints.md", "All objective and residual means")}</p>
            <p>{escape(pairs["transfer"])} This difference between datasets warrants a test in
            other domains before drawing a general conclusion.</p>
            <h3>What still needs to be tested?</h3>
            <p>The document intervals quantify variation across passages for fixed models. Additional
            independent training seeds would test sensitivity to initialization and training order.
            A new, untouched evaluation panel would test how well the results survive reuse of the
            original panels. A future study should fix its model-selection rule before inspecting that panel.</p>
            <p>Equal text exposure gives the models different numbers of prediction targets. A study
            matching wall time or target counts could separate the effects of extra compute and
            supervision. Reasoning tests should balance candidate mentions so that changing the
            supporting fact is necessary to identify the correct answer.</p>
            <p class="note">{link("reports/pairwise.md", "Direct tests")} ·
            {link("reports/training-exposure.md", "Target counts")} ·
            {link("reports/reviews/06-reasoning-cues.md", "Reasoning controls")} ·
            {link("reports/amendments.md", "Panel reuse and deviations")}</p>""",
        )
    if data.get("highlights"):
        page(
            "Research progress · training and evaluation",
            f"""<h2>Progress and key results</h2><div class="edition">{"".join(status)}</div>
            <h3>Remaining training by seed</h3>
            {html_table(SEED_COLUMNS, seed_rows(data, data["budget"]))}
            {breakdown}
            <p class="note">The {link("reports/amendments.md#evaluation-after-t24", "first freeze")} ended at T24. The {link("reports/amendments.md#completing-the-registered-matrix-after-seeing-test-scores", "remaining runs")} were requested after the first scores became public.</p>
            <p class="note">{link("reports/progress.md", "Run ledger")} ·
            {link("reports/compute.md", "Time and energy assumptions")} ·
            {link("reports/validation-effects.md", "Matched validation contrasts")} ·
            {link("reports/endpoints.md", "Held-out endpoints")}</p>""",
            "progress",
        )
    for seed in STUDY["seed_order"]:
        subset = [r for r in data["runs"] if int(r["seed"]) == seed]
        rows = []
        for r in subset:
            p = r["validation"][-1] if r["validation"] else {}
            rows.append(
                [
                    r["id"],
                    LABELS[r["family"]],
                    LABELS[r["residual"]],
                    f"{sizes[r['residual']]:,}",
                    fmt(p.get("nll")) + ("*" if p and r["stage"] not in ("trained", "evaluated") else ""),
                    fmt(r["test"]),
                    fmt(r["web"]),
                    pct(r["recall"]),
                    pct(r["deduction"]),
                    fmt(r["hours"], 2),
                ]
            )
        page(
            f"Appendix A · Seed {seed}",
            f"""
        <h2>Checkpoint coverage &nbsp;·&nbsp; seed {seed}</h2>
        <p>The seed fixes initialization and document order. A dash means unmeasured. An asterisk marks partial validation.</p>
        {html_table(["ID", "Family", "Path", "Parameters", "Val.", "Story", "Web", "Recall", "Deduce", "Hours"], rows)}
        <p class="note">Validation, held-out story and educational web losses are in nats per token, lower is better. The two accuracy columns give the fraction of complete counterfactual pairs answered correctly, higher is better. Hours count active training including validation and exclude interruptions. {link("reports/experiments/experiments.md", "Evidence by checkpoint")}</p>
        <h3>Controls and interpretation</h3>
        <p>A deterministic prediction on the identical removed-fact prompt cannot get both right. Independent random choices have expected individual accuracy 50% and pair accuracy 25%. A strict tie counts as a miss. Pair bootstraps resample both contexts together.</p>
        <p>Only the correct candidate location appears in recall and in the two-fact location-change cases. A lexical preference can suffice. The container-change cases mention both candidate locations. We preserve the pooled result and show both subsets separately. {link("reports/reviews/06-reasoning-cues.md", "Prompt audit")}</p>
        <p class="note">{link("config/runs.csv", "Order and control codes")} · {link("reports/reviews/01-design.md", "Design review")} · {link("reports/amendments.md", "Amendments")}</p>""",
        )
    for seed in STUDY["seed_order"]:
        measured = list(hardware_rows(data, data["budget"], seed))
        if not measured:
            continue
        page(
            f"Appendix A · Hardware · Seed {seed}",
            f"""<h2>Training cost and hardware &nbsp;·&nbsp; seed {seed}</h2>
            <p>{HARDWARE_NOTE}</p>
            <div class="hardware">{html_table(HARDWARE_COLUMNS, measured)}</div>
            <p>Energy estimates multiply the duration-weighted mean GPU power in watts by time spent
            in synchronized optimizer updates in hours. These estimates cover activity on the device.
            No electricity tariff is assumed.</p>
            <p class="note">The GPU and host also serve other applications. Differences in thermal state,
            publication work and storage stalls can affect comparisons. The scheduled checkpoint is
            the final one even when an earlier measurement was better.
            {link("reports/compute.md", "Calculation and time budget")} ·
            {link("reports/progress.md", "Wall time and additional telemetry")} ·
            {link("reports/amendments.md", "Restart history")}</p>""",
        )
    if info := data.get("inference"):
        for start in range(0, len(info["rows"]), 13):
            part = info["rows"][start : start + 13]
            page(
                "Appendix A · Evaluation hardware",
                f"""<h2>Held-out evaluation and generation</h2>
                <p>{escape(info["note"])}</p>
                <div class="hardware">{html_table(info["columns"], part)}</div>
                <p>Each timed example generates the same number of tokens. A batch produces one
                elapsed time and one snapshot of resource use. Short batches can share a sensor
                reading. The estimated watt-hours exclude likelihood scoring, question answering,
                warmup, logging and idle time. They do not measure total evaluation energy.</p>
                <p class="note">{link("reports/compute.md#generation-by-policy-and-batch-size", "Per-policy measurements")} ·
                {link("results/inference-resources.json", "Batch counts and estimates")} ·
                {link("reports/endpoints.md", "Speed and quality")}</p>""",
            )
    if TRACE.exists():
        sample = read(TRACE)
        headers, path = transcript(sample)
        page(
            "Appendix A · Example of masked generation",
            f"""
        <h2 id="parallel">How a story continuation takes shape</h2>
        <p>We used the first T01 validation prompt. The masked hybrid received the prompt and
        {len(sample["output_ids"])} blanks. We defined confidence at a blank as the probability of its
        most likely token. The model sampled tokens at the four most confident positions per pass.
        Earlier choices stayed fixed. {link("src/residual_lab/score.py", "Sampler")}</p>
        <h3>Prompt shown to the model</h3>
        <p class="quote">{escape(sample["prompt"].strip())}</p>
        <div class="screen trace"><a href="{PAGES}figures/denoising.svg">Four tokens per round (SVG)</a>
        <button type="button" class="screen" data-replay="../docs/figures/denoising.svg">Play animation</button></div>
        <div class="samples">{html_table(headers, path)}</div>
        <p class="note">Each row follows one network pass. Positions count from the first blank.
        An ellipsis indicates one or more consecutive blanks. The last row is the unedited sample.</p>
        <h3>Original continuation, hidden during generation</h3>
        <p class="quote">{escape(sample["reference"].strip())}</p>
        <p>The first word fits the context, but the sun appears without explanation and the wording
        soon becomes incoherent. Both excerpts end at a fixed length. One example cannot establish
        how often these failures occur.</p>
        <p class="note">Post-registration illustration · {sample["device"]} · sampling seed {sample["seed"]}.
        The main likelihood calculation uses a different, left-to-right reveal order.
        <a href="{PAGES}#denoising">Interactive replay</a> · {link("reports/denoising.md", "Protocol and trace")}</p>
        """,
        )
    paired = paired_samples()
    headings, choices = decisions(paired)
    page(
        "Appendix A · One-token sampling",
        f"""
        <h2 id="steps">Which blank does each denoiser fill next?</h2>
        <p>Using the same validation prompt as the four-token example, both models choose
        one blank per pass. The block model finishes positions 1–16 before the next block opens.
        No reference token is supplied. {link("reports/amendments.md", "Display protocol")}</p>
        <div class="screen trace"><a href="{PAGES}figures/token-replay.svg">One token per step (SVG)</a>
        <button type="button" class="screen" data-replay="../docs/figures/token-replay.svg">Play animation</button></div>
        <div class="tokens">{html_table(headings, choices)}</div>
        <p class="note">Each row shows the position selected and the token drawn. A leading ␣ denotes a
        space. Max is the probability of the most likely token at that position. Draw is the probability
        of the sampled token. The order follows Max, with ties broken by position. T01 is the masked
        model and T09 the block model. Both used sampling seed {paired["T01"]["seed"]} on CPU in FP32.</p>
        <p>T01 adds the “s” at position 18 before “voice” at position 17. T09 fills “day” before “all”.
        These examples illustrate ordering. They cannot establish a quality advantage.
        <a href="{PAGES}#token-replay">Synchronized animation</a> · {link("reports/token-replay.md", "All intermediate sentences")}</p>
        """,
    )
    for (seed, family), group in grouped(data).items():
        if set(group) != set(STYLES):
            continue
        # Use the same first preassigned story across all seeds and objectives, including poor samples.
        (prompt, original), samples = matched_story(group)
        gains = {
            k: signed(validation[f"{family}.{k}"]["by_seed"][int(seed)])
            for k in ("B-M", "B-A", "G", "S", "B-MSAR")
        }
        page(
            f"Appendix A · Matched samples · {LABELS[family]} · seed {seed}",
            f"""<h2>One prefix, five continuations</h2>
        <p>At the final update each model draws 32 tokens from the same 96-token prefix of the first validation story. Fixed windows can cut sentences short.</p>
        <div class="quote"><b>Prefix</b> {escape(prompt)}<br><b>Original continuation</b> {escape(original)}</div>
        <div class="samples">{html_table(["ID", "Residuals", "Loss", "Top-1", "Sampled continuation"], samples)}</div>
        <p class="note">Loss (nats/token) and accuracy cover the full validation panel with the true preceding tokens. Samples use the model’s own words. Whitespace is normalized for printing.</p>
        <h3>Changes from standard residuals</h3>
        <p>Standard loss minus each model’s loss gives {gains["B-M"]} for mHC, {gains["B-A"]} for AttnRes, {gains["G"]} for the direct hybrid and {gains["B-MSAR"]} for MSAR. Positive values indicate lower loss.</p>
        <p>The hybrid gain minus both individual gains is <b>{gains["S"]}</b>. This interaction describes one seed on validation. The held-out test uses separate stories.</p>
        <p class="note">{link("reports/validation.md", "Matched samples")} · {link("reports/validation-effects.md", "Paired document intervals")} · {link("reports/amendments.md", "Exploratory analyses")}</p>""",
        )
    observed_seeds = sorted({x["seed"] for x in observed})
    for seed in observed_seeds:
        # A single seed also has a complete all-data figure, including in an older running renderer.
        name = "nll-tokens" if len(observed_seeds) == 1 else f"nll-tokens-{seed}"
        page(
            f"Appendix A · Validation trajectories · seed {seed}",
            f"""<h2>Validation loss over training · seed {seed}</h2>
        <p>Each point scores the same held-back validation continuations. The horizontal axis counts the original source tokens seen during training. It counts only one copy per source in block diffusion. The curves include initialization. Lower loss in nats per target token is better.</p>
        {fig(name, "Trajectories are shown through the latest saved validation checkpoint for each run. The legend lists all five planned residual paths. An absent path has no measurements yet. Axes can differ across panels.")}
        <h3>Reading these curves</h3>
        <p>Source tokens measure exposure. Updates differ in work and time. Following <a href="https://aclanthology.org/2026.babylm-main.68.pdf#page=5">Wang, Eq. 4</a>, we also subtract each alternative’s loss from standard loss at equal exposure. Our {link("reports/trajectories.md", "post hoc analysis")} records time to the first observed match of standard’s final loss. The primary comparison still requires paired test stories and three matched seeds.</p>
        <p class="note">{link("docs/figures/nll-tokens-zoom.svg", "Post-warmup zoomed loss curves (update ≥ 2,048)")} · {link("docs/figures/nll-minutes.svg", "Loss by elapsed time")} · {link("docs/figures/accuracy-tokens.svg", "Teacher-forced accuracy")} · {link("reports/validation.md", "Matched continuations")} · {link("reports/interventions.md", "Intervention intervals")}</p>""",
        )
        zoom_name = "nll-tokens-zoom" if len(observed_seeds) == 1 else f"nll-tokens-zoom-{seed}"
        if (FIGURES / f"{zoom_name}.svg").exists():
            page(
                f"Appendix A · Post-warmup convergence · seed {seed}",
                f"""<h2>Post-warmup validation loss (zoom) · seed {seed}</h2>
        <p>Because step-0 initialization (~8.35 nats/token) compresses late-training separation into under one pixel on a zero-based axis, this companion view restricts the horizontal axis to updates ≥ 2,048 (16.8M+ source tokens) on an explicitly non-zero vertical scale.</p>
        {fig(zoom_name, "Post-warmup validation trajectories (update ≥ 2,048) with a non-zero vertical axis so architecture separation during convergence is directly legible.")}
        <p class="note">{link("docs/figures/nll-minutes-zoom.svg", "Post-warmup loss by elapsed minutes")} · {link("reports/trajectories.md", "Equal-exposure gains and time to match")}</p>""",
            )
    for seed in observed_seeds:
        if not any(r.get("reserved") is not None and r["seed"] == seed for r in observed):
            continue
        page(
            f"Appendix A · Training efficiency · seed {seed}",
            f"""
        <h2>Training cost · seed {seed}</h2>
        <p>Source tokens per second use synchronized update time. Validation and publication are excluded. Both axes begin at zero. Each panel uses its own observed maximum. Only completed runs are shown.</p>
        {fig(f"training-efficiency-{seed}", "Source throughput counts each crop once even when block diffusion makes a second clean copy. Peak PyTorch tensor allocation differs from reserved or whole-device memory.")}
        <p>Hardware activity, clock speeds, thermal limits, the training microbatch and implementation-specific kernels also affect these measurements. Specifically, Block MSAR runs (T43, T44, T45, marked †) trained with microbatch 8 × 8 accumulation (same 64-crop batch), whereas all other 42 runs used 16 × 4; peak tensor VRAM scales with microbatch size and is not directly comparable across microbatch settings. The experiment controls data exposure. It does not impose equal elapsed time or arithmetic cost.</p>
        <p class="note">{link("reports/progress.md", "Timing, targets and memory")} · {link("reports/endpoints.md", "Held-out outcomes and generation latency")}</p>""",
        )
    pairs = list(display_rows(validation or {}))
    for first in range(0, len(pairs), 12):
        page(
            "Appendix A · Descriptive validation differences",
            f"""<h2>Matched validation loss differences</h2>
        <p>These are exploratory summaries of repeatedly monitored validation stories. Only final checkpoints contribute. The held-out test is separate. Values are nats per target token. A positive pair difference favors the model on the right. B−M, B−A and B−MSAR were added after the first AttnRes run.</p>
        {html_table(["Contrast", "17", "29", "43", "Mean", "Seed SD", "95% interval"], pairs[first : first + 12])}
        <p>B, M, A and J denote standard residuals, mHC, AttnRes and the hybrid. G = B − J. S = M + A − B − J measures improvement beyond addition. D compares G between masked diffusion and autoregression. The three-way contrast compares S. The MSAR difference compares J−MSAR. The block prefix substitutes block diffusion for full masking.</p>
        <p>Each row includes only seeds with all required models. The interval resamples documents paired across models after averaging over included seeds. It excludes training variation. A dash marks an unavailable seed or dispersion estimate. {link("reports/validation-effects.md", "Pairing and signs")} · {link("reports/amendments.md", "Post-registration status")}</p>""",
        )
    for start in range(0, len(observed), 12):
        subset = observed[start : start + 12]
        controls = []
        for r in subset:
            controls.append(
                [
                    r["id"],
                    *[
                        fmt(r["controls"].get(key), 4)
                        for key in ("no_stream", "no_depth", "uniform", "identity", "copies", "average")
                    ],
                    fmt(r["swap"], 4),
                ]
            )
        page(
            "Appendix B · Validation controls",
            f"""
        <h2>Frozen interventions</h2><p>Continuation columns show intervention minus intact loss in nats per target token. Swap compares two replacements on a separate masked-token task. Positive values mean the intervention worsened predictions. A dash means unavailable or inapplicable.</p>
        {html_table(["ID", "−stream", "−depth", "Uniform", "Identity", "Copies", "Mean", "Swap"], controls)}
        <p>Read removal at every sublayer includes the final read. Uniform uses equal weights over depth. Identity disables stream transport. Copies replace filtered views with the raw source. Mean replaces sigmoid fusion by averaging. Swap uses masked reconstruction and compares swapped role means against matched role means. Its scale differs from the continuation columns.</p>
        <p class="note">{link("reports/experiments/experiments.md", "Per-run files and observations")} · {link("reports/preregistration.md", "Controls and calibration data")}</p>""",
        )
    for row in observed:
        if row["residual"] != "hybrid" or row["family"] != "masked" or row.get("swap") is None:
            continue
        run = row["id"]
        intervention_figure(row)
        verdict = "higher" if row["swap"] > 0 else "no higher"
        page(
            f"Appendix B · Masked hybrid · {run}",
            f"""<h2>Which paths does the frozen model use?</h2>
        <p>We alter the stream read or depth read of a trained hybrid, including at the output. We also replace its depth weights by a uniform average or the mixing matrix by the identity. The upper panel compares each change with intact prediction on the same validation continuations.</p>
        {fig("interventions-" + run, "Dots show means of within-document changes. The intervals condition on this model and, for the role comparisons, the fitted calibration means. They do not measure variation across training seeds.")}
        <h3>Masked and visible positions</h3>
        <p>The lower panel uses a separate masked-token task. At each sublayer we average read gates over the first 64 validation stories, pooling positions or separating them by corruption status. We then apply the same gates to the next 128 stories. In the swapped condition, visible positions use the masked average and vice versa. {cite(4)}</p>
        <p>For {run}, swapping gave {verdict} reconstruction loss than matching. This comparison tests role assignment at fixed weights. A large loss increase after disabling a path can arise because the remaining inputs have an unfamiliar scale or direction. It does not show that training with the path improves performance.</p>
        <p class="note">{link("results/" + run + "/diagnostics.json", "Document scores and controls")} · {link("reports/interventions.md", "All intervals and routing traces")} · {link("reports/preregistration.md", "Calibration and analysis")}</p>""",
        )
    for seed in observed_seeds:
        runs = [r["id"] for r in observed if r["seed"] == seed and r["id"] in (profiles or {})]
        if not runs:
            continue
        plots = "".join(
            f'<img class="readouts" src="../docs/figures/readouts-{name}.svg" alt="{name} read lengths and cosine">'
            for name in runs
        )
        page(
            f"Appendix B · Hybrid readouts · seed {seed}",
            f"""<h2>Before the two vectors are added</h2>
        <p>For each token we measure both Euclidean lengths and the cosine of the angle between the two vectors. We average each quantity across positions in the first 16 validation stories. Odd sublayers use attention and even sublayers use feed-forward networks. The head uses the stream mean.</p>
        {plots}
        <p class="note">Masked inputs hide half the tokens. Block inputs also contribute the clean copy. AR inputs use shifted text. Lengths share a scale across checkpoints. A cosine of one indicates alignment. This batch describes the signals before normalization. It cannot measure their effect on prediction.</p>
        <p class="note">{link("reports/interventions.md", "Recorded values and controls")} · {link("src/residual_lab/model.py", "Read computation")} · {link("src/residual_lab/diagnose.py", "Batch definition")}</p>""",
        )
    balances = []
    for row in observed:
        path = RESULTS / row["id"] / "balance.json"
        if not path.exists():
            continue
        audit = read(path)
        actual = audit["actual"]
        balances.append(
            [
                row["id"],
                f"{audit['count']:,}",
                f"{actual['median']:.3g}",
                f"{actual['column_max']:.3g}",
                f"{audit['kernel_max_abs']:.2g}",
                *(f"{audit['reference'][k]['column_max']:.3g}" for k in ("20", "100", "400")),
                f"{audit['product']['column_max']:.3g}",
            ]
        )
    for first in range(0, len(balances), 10):
        page(
            "Appendix B · Numerical audit",
            f"""<h2>How close are the mixing matrices to unit sums?</h2>
        <p>This post hoc diagnostic followed the first observed column errors in T01. We collected the actual four-by-four matrices and their input scores at every token in the first instrumented validation batch. Each of the 20 normalization cycles scales columns and then rows. The last row scaling can move the column sums away from one. {cite(2, 16)}</p>
        <p>For each matrix, take the largest absolute difference of a column sum from one. The table shows its median and maximum. The kernel gap is the largest absolute entrywise difference from an independent log-space FP64 calculation using the same 20 cycles. The next three columns show maximum column errors as the iteration count changes at fixed input scores.</p>
        {html_table(["ID", "Matrices", "Median", "Max", "Kernel gap", "FP64 20", "100", "400", "Product"], balances[first : first + 10])}
        <p>The last column measures the largest column error after multiplying the observed matrices in model order for each token, using FP64 for the products. This isolates only transport. The model also writes new information to the streams at every sublayer.</p>
        <h3>Interpretation</h3>
        <p>If the FP64 calculation reproduces the error at the original cycle count and additional iterations reduce it, finite normalization is a sufficient explanation for that discrepancy on these inputs. This check neither establishes instability nor shows that additional iterations would improve language modeling. No rebalanced matrix was used to generate a study score.</p>
        <p class="note">{link("reports/amendments.md", "Reason for the additional audit")} · {link("reports/interventions.md", "Full per-model results")} · {link("src/residual_lab/balance.py", "Independent calculation")}</p>""",
        )
    if data.get("heldOut", {}).get("rows"):
        paired_summary = data["heldOut"]
        page(
            "Appendix C · Held-out results",
            f"""<h2>Which gains transfer beyond the monitoring set?</h2>
            <p class="callout">{conclusion}</p>
            <div class="hardware">{html_table(paired_summary["columns"], paired_summary["rows"])}</div>
            <p>{escape(paired_summary["note"])}</p>
            <p>Each comparison uses only its own matched seeds. The following tables show the seed-specific
            estimates and document intervals. Only the difference between masked and autoregressive gains
            on the TinyStories test panel determines the primary result. Transfer, interaction, MSAR and block
            comparisons are secondary. We do not select a winning model across these multiple comparisons.</p>
            <p>{link("reports/endpoints.md", "All language, reasoning and generation outcomes")} ·
            {link("reports/experiments/experiments.md", "Per-model observations and samples")}</p>""",
        )
    for split, title in SPLITS.items():
        entries = list(display_rows(data["analysis"].get(split, {})))
        for i in range(0, len(entries), 12):
            tab = html_table(
                ["Contrast", "Seed 17", "Seed 29", "Seed 43", "Mean", "Seed SD", "95% interval"],
                entries[i : i + 12],
            )
            page(
                "Appendix C · Paired effects",
                f"""<h2>{title} · held-out likelihood contrasts</h2>{tab}
                <p>All values are nats per token. The standard deviation describes training seeds. Intervals
                describe paired document uncertainty for fixed checkpoints. Missing values are shown as dashes.</p>
                <p>Positive G means lower hybrid loss than standard. S measures the joint gain beyond addition.
                D compares G between masked and autoregressive models. The three-way contrast compares S.
                Positive J−MSAR favors MSAR. The MSAR difference compares J−MSAR across the two objectives.
                A block prefix substitutes block diffusion for masked diffusion.</p>
                <p class="note">{link("results/analysis.json", "Full analysis including web sensitivity")} ·
                {link("reports/endpoints.md", "Denominators, seed ranges, accuracy and speed")}</p>""",
            )
    if (RESULTS / "audit-sensitivity.json").exists():
        audit_full = read(RESULTS / "audit-sensitivity.json")
        test_au = audit_full["contrasts"]["test"]
        key_rows = []
        for cname in ("D", "block_D", "three_way", "masked.G", "masked.M-J", "masked.A-J", "masked.S", "block.M-J", "block.S", "ar.M-J"):
            if cname not in test_au:
                continue
            item = test_au[cname]
            s17, s29, s43 = (item["per_seed"][str(s)] for s in STUDY["seed_order"])
            n80 = item["seeds_for_80pct_power"]
            key_rows.append(
                [
                    cname,
                    f"{signed(s17['mean'])} ({'ns' if s17['spans_zero'] else 'sig'})",
                    f"{signed(s29['mean'])} ({'ns' if s29['spans_zero'] else 'sig'})",
                    f"{signed(s43['mean'])} ({'ns' if s43['spans_zero'] else 'sig'})",
                    f"{item['se_total']:.5f} ({item['se_ratio']:.2f}×)",
                    "<0.001" if item["p_seed"] < 0.001 else f"{item['p_seed']:.3f}",
                    f"{100 * item['power_at_n']:.1f}% ({n80 if n80 is not None else '>500'})",
                    "<0.001" if item["p_wilcoxon"] < 0.001 else f"{item['p_wilcoxon']:.3f}",
                ]
            )
        min_bh_q = min(v["bh_q_seed"] for v in test_au.values() if "bh_q_seed" in v)
        page(
            "Appendix D · Independent audit · seed uncertainty",
            f"""<h2>Post hoc hierarchical uncertainty, power &amp; seed sensitivity</h2>
            <p>Preregistered intervals fix the trained weights (SE_doc). Combining seed and document variance via crossed random effects (SE_total {cite(17)}) separates seed-consistent effects from contrasts driven by Seed 17. Per-seed tags mark whether each seed’s 95% paired document CI excludes zero (sig) or spans zero (ns). Pow(3) (N80) gives exact two-sided t₂ power at n = 3 and minimum seeds for 80% power.</p>
            <div class="hardware">{html_table(["Contrast", "Seed 17", "Seed 29", "Seed 43", "SE_total (ratio)", "Seed p", "Pow(3) (N80)", "Wilcoxon p"], key_rows)}</div>
            <p>On primary contrast D, Seed 17 accounts for <b>{100 * test_au['D']['per_seed']['17']['mean'] / (3 * test_au['D']['mean']):.1f}%</b> of the three-seed sum while continuation seeds 29 and 43 span zero individually (t₂ p = {test_au['D']['p_seed']:.3f}; seed 95% CI {signed(test_au['D']['seed_ci'][0])} to {signed(test_au['D']['seed_ci'][1])}; Pow(3) = {100 * test_au['D']['power_at_n']:.1f}%, N80 = {test_au['D']['seeds_for_80pct_power']}; masked.M-J N80 = {test_au['masked.M-J']['seeds_for_80pct_power']}). Across all 21 core contrasts, 0/21 clear seed-level BH-FDR at n = 3 (min q = {min_bh_q:.4f}), though sub-additivity (masked.S, three_way, block.S) and AR mHC−hybrid show unadjusted p_seed ≤ {max(test_au['masked.S']['p_seed'], test_au['three_way']['p_seed'], test_au['block.S']['p_seed'], test_au['ar.M-J']['p_seed']):.3f} and 3/3 consistent signs. Trimmed means, medians and Wilcoxon tests confirm zero outlier distortion.</p>
            <p class="note">{link("reports/reviews/42-independent-audit.md", "Audit 1")} · {link("reports/reviews/43-deep-scientific-audit.md", "Deep forensic audit")} · {link("reports/audit-sensitivity.md", "Full 21-contrast audit tables")} · {link("results/audit-sensitivity.json", "Machine record")}</p>""",
        )
        tb = audit_full["transfer_bytes"]
        sk = audit_full["sinkhorn"]["by_design"]
        ri = audit_full["reasoning_invariance"]
        tp = audit_full["training_protocol"]
        seen_pct = 100.0 * (1.0 - tb["target_tokens_unseen_fraction"])
        unseen_pct = 100.0 * tb["target_tokens_unseen_fraction"]
        tb_rows = []
        for cname in ("masked.M-J", "masked.A-J", "block.M-J", "block.A-J", "D", "block_D"):
            c = tb["contrasts"][cname]
            cw = c["clean_target_windows"]
            c128 = c["clean_128_windows"]
            tb_rows.append(
                [
                    cname,
                    f"{signed(c['overall']['mean'])} ({c['overall']['positive_seeds']}/3)",
                    f"{signed(c['seen_byte_tokens']['mean'])} ({c['seen_byte_tokens']['positive_seeds']}/3)",
                    f"{signed(c['unseen_byte_tokens']['mean'])} ({c['unseen_byte_tokens']['positive_seeds']}/3)",
                    f"{signed(cw['mean'])} ({cw['positive_seeds']}/3)",
                    f"{signed(c128['mean'])} ({c128['positive_seeds']}/3)",
                ]
            )
        page(
            "Appendix D · Independent audit · confounders",
            f"""<h2>Transfer Clean-128, zero-WD Sinkhorn &amp; probe diagnostics</h2>
            <p><b>FineWeb-Edu unseen-byte &amp; prefix confounder.</b> TinyStories training exposed only {tb['seen_byte_values']} of 256 bytes ({tb['unseen_byte_values']} untrained output classes). On FineWeb-Edu, {tb['documents_full_unseen_gt0']}/{tb['documents_total']} full docs ({tb['documents_ascii_with_full_unseen']}/{tb['documents_ascii']} in ASCII) contain unseen bytes; {tb['target_tokens_unseen']}/{tb['target_tokens_total']} ({unseen_pct:.2f}%) target tokens average {tb['mean_unseen_token_nll']:.2f} nats vs. {tb['mean_seen_token_nll']:.2f} on seen bytes, and {tb['windows_prefix_unseen_only']} additional windows carry unseen prefix bytes, leaving {tb['windows_clean_128']} truly clean 128-token windows (Clean-128):</p>
            <div class="hardware">{html_table(["Contrast", "Overall", f"Seen ({seen_pct:.2f}%)", f"Unseen ({unseen_pct:.2f}%)", f"Clean tgt ({tb['windows_clean_target']})", f"Clean-128 ({tb['windows_clean_128']})"], tb_rows)}</div>
            <p><b>Zero-WD Sinkhorn breakdown.</b> Because objective.py omits weight decay on mixers.*, Sinkhorn logit ranges grow to <b>{sk['mhc']['max_score_range']:.2f}</b> in mHC alone ({sk['mhc']['max_score_range_run']}) vs. {sk['hybrid']['max_score_range']:.2f} in hybrids ({sk['hybrid']['max_score_range_run']}), driving 20-cycle column errors to <b>{sk['mhc']['max_column_error']:.6f}</b> ({sk['mhc']['max_column_error_run']}; {sk['mhc']['max_over_0_1_count']:,} matrices / {sk['mhc']['max_over_0_1_pct']:.2f}% &gt; 0.1 in {sk['mhc']['max_over_0_1_run']}) vs. {sk['hybrid']['max_column_error']:.6f} in hybrids.</p>
            <p><b>Reasoning invariance &amp; training recipe.</b> On deduction_container, models repeat the identical location across flips <b>{100 * ri['overall_constant_choice_min']:.1f}%–{100 * ri['overall_constant_choice_max']:.1f}%</b> of the time (mean {100 * ri['overall_constant_choice_mean']:.1f}%). All prompts tokenize to {ri['prompt_tokens_max']} tokens (masked eval length {ri['masked_eval_tokens']}); causal GPU checks on T01/T03/T07/T09 confirm padding to 128 does not rescue deduction_container (0.0%–3.9%). Under LR 6e-4, {tp['peak_gradient_run']['id']} peaked at grad norm {tp['peak_gradient_run']['max_grad_norm']:.2f}, T39 degraded to {tp['masked_msar_by_seed']['29']['test_nll']:.5f}, and seed pairs share {tp['cross_seed_shared_stories_pct']:.1f}% of stories.</p>
            <p class="note">{link("reports/audit-sensitivity.md", "Complete confounder tables")} · {link("reports/reviews/42-independent-audit.md", "Audit 1")} · {link("reports/reviews/43-deep-scientific-audit.md", "Deep forensic audit")} · {link("reports/amendments.md", "Overlap screen reconciliation")}</p>""",
        )
    if view:
        reproducibility_page(page, view, link)
    refs = "".join(f'<li><a href="{url}">{escape(title)}</a></li>' for title, url in papers)
    page(
        "References and disclosure",
        f"""
    <h2 id="references">References and reproducibility</h2>
    <ol class="refs">{refs}</ol>
    <p class="note">See the {link("reports/literature-review.md", "literature review")}, {link("reports/state-of-the-art-review.md", "state of the art")}, {link("reports/standardized-methods-review.md", "methods review")}, {link("reports/reviews/42-independent-audit.md", "independent audit")}, {link("reports/reviews/43-deep-scientific-audit.md", "deep forensic audit")} and {link("docs/guide.md", "reproduction guide")} for further sources, exact software versions, model code and source data. Review the {link("NOTICE.md", "licenses and data terms")} before redistribution.</p>
    <h3>AI statement</h3>
    <p>Codex wrote the initial codebase and paper from the human’s specification; Antigravity conducted the independent scientific audit, added sensitivity diagnostics, and applied the resulting revisions. Human cleanup and rewriting are in progress.</p>""",
    )
    css = (ROOT / "templates/paper.css").read_text(encoding="utf-8")
    script = (ROOT / "templates/paper.js").read_text(encoding="utf-8")
    contents = (
        '<a href="#pairs">Comparisons</a><a href="#methods">Methods</a>'
        '<a href="#results">Results</a><a href="#examples">Examples</a>'
        if view
        else '<a href="#methods">Methods</a>'
    )
    edition = (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        "<title>Residual architectures in text diffusion — Libor “Burny” Burian</title>"
        f"<style>{css}</style></head><body>"
        f'<nav class="screen" aria-label="Paper"><a href="{PAGES}">Study</a>'
        f'<a href="#start">Abstract</a>{contents}<a href="#limitations">Limitations</a>'
        f'<a href="#references">References</a><a href="{REPO}/blob/main/reports/paper.pdf">PDF</a></nav>'
        + "<main>"
        + "".join(pages)
        + "</main>"
        + f"<script>{script}</script></body></html>"
    )
    save(REPORTS / "paper.html", edition)
    save(ROOT / "docs/paper.html", edition.replace("../docs/figures/", "figures/"))
