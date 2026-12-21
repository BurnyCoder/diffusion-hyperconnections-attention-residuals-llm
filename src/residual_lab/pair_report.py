"""Use one set of direct comparisons for the paper, README, model card and explorer."""

from .art import INK, LABELS, SVG
from .context import RESULTS, STUDY, write
from .endpoints import ci
from .numeric_checks import require
from .pairwise import PANELS, compare
from .reports import REPORTS, save, table
from .validation_effects import signed

PAIRS = {"mhc": "Diffusion + mHC", "attnres": "Diffusion + AttnRes", "ar": "mHC + AttnRes (AR)"}
PATTERN = (
    "With either diffusion objective, the hybrid beat AttnRes alone on every seed. "
    "Against mHC alone the result depended on the seed. In block diffusion, "
    "one loss outweighed two smaller wins."
)


def probability(p):
    """Keep tiny probabilities distinct from zero and use the exact values for decisions."""
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def presentation(record, test):
    """Publish specific interpretations only when all their underlying signs still agree."""
    alpha, rows = record["alpha"], record["rows"]
    cells = {(r["panel"], r["family"], r["pair"]): r for r in rows}
    grid, panels = [], []
    for pair, label in PAIRS.items():
        line = [label]
        for family in ("masked", "block"):
            item = cells["test", family, pair]
            line.extend([signed(item["mean"]), probability(item["holm_p"])])
        grid.append(line)
    for panel, name in PANELS.items():
        details = []
        for r in (r for r in rows if r["panel"] == panel):
            details.append(
                [
                    LABELS[r["family"]],
                    PAIRS[r["pair"]],
                    signed(r["mean"]),
                    ci(r["ci"], signed),
                    probability(r["holm_p"]),
                    f"{r['wins']}/{r['non_ties']}",
                    f"{r['seed_p']:.2f}",
                ]
            )
        panels.append(dict(title=f"{name} · {STUDY[panel]:,} documents", rows=details))
    # Guard the prose against stale directions, altered multiplicity or a different seed roster.
    for r in rows:
        key = (r["panel"], r["family"], r["pair"])
        benefit = r["pair"] == "attnres" if r["panel"] == "test" else r["family"] == "masked"
        direction = -1 if r["pair"] == "ar" else int(benefit)
        detected = (1 if r["mean"] > 0 else -1) if r["holm_p"] < alpha else 0
        require(detected == direction, f"Update interpretation for {key}")
        require(r["non_ties"] == len(STUDY["seed_order"]) and r["seed_p"] >= alpha, "Check seed tests")
    mhc, web = (cells[p, "masked", "mhc"] for p in PANELS)
    n = len(STUDY["seed_order"])
    require(mhc["mean"] < 0 and mhc["raw_p"] < alpha and mhc["ci"][1] < 0, "Review mHC interval")
    require(
        test["D"]["mean"] > 0 and max(test[k]["mean"] for k in ("three_way", "block_three_way")) < 0,
        "Review interaction",
    )
    return dict(
        title="Did combining all three beat the pairs?",
        pattern=PATTERN,
        answer=(
            "On TinyStories, adding mHC to diffusion + AttnRes helped. Adding AttnRes to diffusion "
            "+ mHC gave no statistically significant gain. Autoregressive mHC + AttnRes beat both "
            "diffusion hybrids."
        ),
        columns=["Two-component model", "Masked gain", "Masked p (adj.)", "Block gain", "Block p (adj.)"],
        rows=grid,
        key=(
            "Gain is pair loss minus hybrid loss in nats per token. Positive favors all three. "
            "We match the masked or block objective within diffusion. AR means autoregression."
        ),
        docs=(
            "With the trained models fixed, the gains over diffusion + AttnRes and the losses to "
            f"the AR pair were statistically significant. The post hoc paired tests use "
            f"{STUDY['test']:,} stories and a {alpha:g} threshold after Holm correction across "
            f"all {len(rows)} story and web comparisons."
        ),
        seeds=(
            f"No difference was statistically significant across training seeds. With {n} matched "
            f"seeds, even {n} wins out of {n} give a two-sided exact sign-test p of {2 / 2**n:.2f}. "
            "This small sample cannot establish equivalence."
        ),
        caution=(
            f"Against diffusion + mHC, the masked hybrid won on {mhc['wins']} of {n} seeds. "
            f"Its unadjusted interval excludes zero in favor of mHC. The document p-value rises "
            f"from {probability(mhc['raw_p'])} to {probability(mhc['holm_p'])} after correction."
        ),
        transfer=(
            f"On FineWeb-Edu, the masked hybrid beat both diffusion pairs, gaining "
            f"{signed(web['mean'])} over mHC ({web['wins']}/{n} seeds). The block hybrid had "
            "no significant gain over either pair."
        ),
        primary=(
            f"Relative to each model’s standard residual baseline, masked diffusion improved by "
            f"{signed(test['D']['mean'])} nats per token more than autoregression. This registered "
            "comparison measures the size of the improvement. The AR hybrid still had lower final loss."
        ),
        alpha=alpha,
        headings=["Hybrid", "Pair", "Gain", "95% document CI", "Holm p", "Wins", "Seed p"],
        panels=panels,
    )


def seed_grid(record):
    """Encode the direction of each difference twice, with a sign and a categorical color.

    All cells use unrounded matched differences, including the mean. The colors encode
    direction only, so the larger AR gaps do not obscure small within-objective effects.
    """
    rows = [r for r in record["rows"] if r["panel"] == "test"]
    seeds = [str(n) for n in STUDY["seed_order"]]
    require(len(seeds) == 3 and len(rows) == 6, "Review the dimensions of the paired figure")
    chart = SVG(1160, 420, "TinyStories loss differences for each matched training seed")
    chart.box(0, 0, 1160, 420, "#f7f9f7", radius=14)
    chart.label(24, 42, "Did the hybrid win on every seed?", 31, INK, 700, "start")
    chart.label(
        24, 77, "TinyStories  ·  Pair loss minus hybrid loss in nats per token", 21, INK, 400, "start"
    )
    chart.label(838, 53, "+ Hybrid better", 23, "#00665c", 700)
    chart.label(1049, 53, "− Pair better", 23, "#993a20", 700)
    chart.label(24, 125, "Hybrid", 21, INK, 650, "start")
    chart.label(159, 125, "Compared with", 21, INK, 650, "start")
    for j, caption in enumerate([*(f"Seed {s}" for s in seeds), "Mean", "Wins"]):
        chart.label(469 + j * 155, 125, caption, 21, INK, 650)
    for i, row in enumerate(rows):
        y = 138 + 43 * i + (8 if i >= 3 else 0)
        chart.label(24, y + 27, LABELS[row["family"]], 22, INK, 600, "start")
        chart.label(159, y + 27, PAIRS[row["pair"]], 22, INK, 500, "start")
        values = [row["by_seed"][s] for s in seeds]
        for j, value in enumerate([*values, row["mean"]]):
            x = 469 + j * 155
            bg, color = ("#d5efe6", "#00564e") if value > 0 else ("#fce4d9", "#8a341f")
            if value == 0:
                bg, color = "#e5ebeb", INK
            chart.box(x - 73, y, 146, 38, bg, radius=6)
            chart.label(x, y + 27, signed(value), 23, color, 700 if j == len(seeds) else 550)
        chart.label(1089, y + 27, f"{row['wins']} / {len(seeds)}", 22, INK, 600)
        # A directional explanation depends on the full-precision values and the win counts.
        wins = {"attnres": 3, "ar": 0, "mhc": 1 if row["family"] == "masked" else 2}
        require(row["wins"] == wins[row["pair"]], "Review which seeds favored each model")
        if row["pair"] == "mhc":
            require(row["mean"] < 0, "Review the average against mHC")
    return chart


def seed_illustration(figures):
    """Keep the text interpretation next to the figure, including in non-graphical readers."""
    return (
        "![Positive values favor the hybrid. The autoregressive pair beat both diffusion hybrids "
        f"on every seed.]({figures}hybrid-by-seed.svg)\n\n{PATTERN}"
    )


def summary_table(data, reports="reports/", figures="docs/figures/"):
    """Use a short table in the opening, with all uncertainty estimates one link away."""
    if not (info := data.get("pairwise")):
        return ""
    return (
        f"## {info['title']}\n\n**{info['answer']}**\n\n{info['key']}\n\n"
        + table(info["rows"], info["columns"])
        + f"\n\n**Across stories.** {info['docs']}\n\n**Across seeds.** {info['seeds']}\n\n"
        + f"**Transfer.** {info['transfer']}\n\n{info['primary']}\n\n"
        + f"[Intervals, seed results and FineWeb-Edu]({reports}pairwise.md) · "
        + f"[Registered comparison]({reports}preregistration.md#main-hypothesis-and-decision)"
        + "\n\n"
        + seed_illustration(figures)
    )


def publish_pairs(data):
    """Record all tests, including non-significant ones, outside the registered analysis file."""
    if not (record := compare(data)):
        return {}
    info = presentation(record, data["analysis"]["test"])
    write(RESULTS / "pairwise.json", record)
    seed_grid(record).save("hybrid-by-seed")
    sections = [f"# {info['title']}", info["answer"], info["key"], info["docs"], info["seeds"]]
    for panel, detail in zip(info["panels"], (info["caution"], info["transfer"]), strict=True):
        sections += [f"## {panel['title']}", table(panel["rows"], info["headings"]), detail]
    sections += [
        "## What the tests measure",
        "The three components are diffusion, manifold-constrained hyper-connections (mHC) and "
        "Block Attention Residuals (AttnRes). The AR comparison changes the training objective, "
        "attention pattern and supervision. All models score the same reference continuation "
        "in the [same left-to-right order](preregistration.md#primary-endpoint). These results "
        "concern that policy. They do not measure free-form generation or reasoning.",
        info["primary"] + " The [three-way interaction](endpoints.md#paired-effects) instead asks "
        "how much the joint gain exceeds the sum of the individual gains in diffusion versus AR. "
        "It was negative for both diffusion objectives on the story test.",
        f"**Documents.** Average matched seed differences within each document before computing "
        f"the mean. The pointwise 95% confidence intervals (CI) use {record['draws']:,} "
        "[paired percentile bootstrap draws](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html). "
        "The Holm p column uses [two-sided paired t tests](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_rel.html) "
        "of zero mean gain with a [familywise adjustment](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/p.adjust.html). "
        "The intervals are unadjusted. A pointwise interval can exclude zero even when the adjusted test is inconclusive. "
        "The tests rely on independent documents and a large-sample approximation for mean differences. "
        "Shared story templates could make uncertainty look too small. "
        "[Dror et al., §§3–5](https://aclanthology.org/P18-1128/)",
        "**Training seeds.** Wins count positive seed means on the fixed panel. Seed p is an "
        "unadjusted [exact sign test](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/signtest.htm) "
        "of equally likely directions among independent non-tied seeds. It ignores effect sizes. "
        "The seed tests and the document tests answer different questions. Neither accounts for "
        "both sources of uncertainty at once.",
        "**Scope.** The within-diffusion effects and their intervals were registered secondary comparisons. "
        "The direct AR gaps and significance tests are [post hoc](amendments.md#direct-comparisons-after-all-scores-were-public). "
        "The correction covers these document tests only. We resumed training after the first results "
        "were public and reused both panels. This limits independent confirmation.",
        "## Differences by training seed",
        seed_illustration("../docs/figures/"),
        table(
            [
                [
                    PANELS[r["panel"]],
                    LABELS[r["family"]],
                    PAIRS[r["pair"]],
                    *(signed(d) for d in r["by_seed"].values()),
                    probability(r["raw_p"]),
                    probability(r["holm_p"]),
                ]
                for r in record["rows"]
            ],
            ["Panel", "Hybrid", "Pair", *map(str, STUDY["seed_order"]), "Raw document p", "Holm p"],
        ),
    ]
    tb = (data.get("audit_sensitivity") or {}).get("transfer_bytes") or {}
    unseen_clause = (
        f" (where {tb['target_tokens_unseen_pct']:.2f}% unseen-byte targets and "
        f"{tb['windows_prefix_unseen_only']} unseen-prefix windows confound raw web means; "
        f"{tb['windows_clean_128']} Clean-128 windows)"
        if tb
        else ""
    )
    sections += [
        "Run `uv run reslab render` from the [project root](../README.md#running-the-study). "
        f"For numerical underflow, the [machine record](../results/pairwise.json) flags conservative "
        f"upper bounds using a raw p floor of {record['p_floor']:g}. "
        "For per-seed intervals, 3-seed t-tests, crossed-effects SE_total, statistical power, and the FineWeb-Edu "
        f"seen-byte / Clean-128 decomposition{unseen_clause}, see "
        "[audit sensitivity diagnostics](audit-sensitivity.md), the "
        "[independent audit](reviews/42-independent-audit.md), and the "
        "[deep forensic audit](reviews/43-deep-scientific-audit.md). "
        "[Calculation](../src/residual_lab/pairwise.py) · [Frozen roster](../config/runs.csv) · "
        "[Matched losses](endpoints.md) · [Independent checks](reviews/39-three-vs-two.md)",
    ]
    save(REPORTS / "pairwise.md", "\n\n".join(sections))
    return info
