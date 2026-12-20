"""One source for the three binary architecture choices and their external evidence."""

from html import escape

from .context import RESULTS, RUNS, STUDY, read, write

TITLE = "Diffusion LLM + mHC + Attention Residuals"
LEAD = (
    "Can we improve text prediction by combining all three? Earlier work reports gains for two pairs, "
    "one using mHC-lite. For diffusion with depth attention, we found a related model but no controlled held-out gain."
)
KEY = (
    "Diffusion switches between full-sequence masked diffusion (Yes) and autoregressive next-token prediction (AR, No). "
    "mHC means manifold-constrained hyper-connections. AttnRes means Block Attention Residuals."
)
LIMIT = (
    "Compare numbers only within a source and metric. The earlier losses come from different corpora, "
    "scales and objectives. Run IDs follow seeds 17, 29 and 43. Block diffusion and Multi-Stream Attention "
    "Residuals (MSAR) are separate extensions."
)
SOURCE = "https://github.com/" + STUDY["github"] + "/blob/main/reports/literature-review.md"


def combinations():
    """Link the three switches to the actual registered IDs without changing queue order."""
    data = read(RESULTS / "literature/pairings.json")
    q, a, k = data["qin"], data["alimaskina"], data["kairos"]
    p = q["values"]
    d = a["values"]
    assert len(set(k["values"].values())) == 1
    small = k["values"]["4"]
    evidence = [
        ("ar", "standard", "AR baseline", q, "Qin", f"Pile loss {p['standard']:.3f}."),
        (
            "masked",
            "standard",
            "Masked diffusion",
            a,
            "Alimaskina",
            f"FineWeb-Edu validation reconstruction loss {d['standard']:.4f}.",
        ),
        (
            "ar",
            "mhc",
            "AR + mHC",
            q,
            "Qin",
            f"Pile loss {p['mhc']:.3f} vs {p['standard']:.3f} for standard residuals.",
        ),
        (
            "ar",
            "attnres",
            "AR + AttnRes",
            q,
            "Qin",
            f"Pile loss {p['attnres']:.3f} vs {p['standard']:.3f} for standard residuals.",
        ),
        (
            "ar",
            "hybrid",
            "mHC + AttnRes",
            q,
            "Qin",
            f"Direct sum achieved {p['hybrid']:.3f} Pile loss vs {p['attnres']:.3f} for AttnRes alone.",
        ),
        (
            "masked",
            "mhc",
            "Diffusion + mHC",
            a,
            "Alimaskina",
            f"Four-stream mHC-lite reduced reconstruction loss from {d['standard']:.4f} to {d['mhc_lite_four']:.4f}. The mixer differs.",
        ),
        (
            "masked",
            "attnres",
            "Diffusion + AttnRes",
            k,
            "Kairos",
            f"A related denoiser reached {small:.3f} training loss at all three block sizes. No held-out gain was established.",
        ),
        (
            "masked",
            "hybrid",
            "All three",
            {"url": SOURCE},
            "Review",
            "Our search found no verified text diffusion experiment combining both residual methods. This is our main test.",
        ),
    ]
    rows = []
    for family, style, name, paper, credit, claim in evidence:
        flags = [family == "masked", style in ("hybrid", "mhc"), style in ("hybrid", "attnres")]
        ids = [r["id"] for r in RUNS if r["family"] == family and r["residual"] == style]
        rows.append(dict(flags=flags, name=name, claim=claim, url=paper["url"], credit=credit, ids=ids))
    return rows


def markdown():
    """Rendered values are published measurements from the named papers, never local scores."""
    result = [
        f"## {TITLE}",
        "",
        LEAD,
        "",
        KEY,
        "",
        "| Diffusion LM | mHC | AttnRes | Architecture | Earlier evidence · lower loss is better | Our runs |",
        "| :---: | :---: | :---: | --- | --- | --- |",
    ]
    for row in combinations():
        mark = "**" if all(row["flags"]) else ""
        flags = " | ".join(("**Yes**" if state else "No") for state in row["flags"])
        result.append(
            f"| {flags} | {mark}{row['name']}{mark} | {row['claim']} [{row['credit']}]({row['url']}) | {mark}{', '.join(row['ids'])}{mark} |"
        )
    result.extend(
        [
            "",
            LIMIT,
            "",
            "**What we test.** Does adding both residual methods lower continuation loss more "
            "in masked diffusion than in autoregression? We also test whether the joint gain exceeds the "
            "sum of the individual gains.",
        ]
    )
    return "\n".join(result)


def html_combinations():
    """Keep the paper and poster aligned with the linked evidence in the README."""
    header = (
        "Diffusion",
        "mHC",
        "AttnRes",
        "Architecture",
        "Earlier evidence · lower loss is better",
        "Our runs",
    )
    head = "".join(f"<th scope='col'>{label}</th>" for label in header)
    body = []
    for row in combinations():
        flags = "".join(f"<td>{'Yes' if present else 'No'}</td>" for present in row["flags"])
        ref = f'<a href="{escape(row["url"])}">{escape(row["credit"])}</a>'
        body.append(
            f"<tr>{flags}<td>{escape(row['name'])}</td><td>{escape(row['claim'])} {ref}</td>"
            f"<td>{', '.join(row['ids'])}</td></tr>"
        )
    return f'<table class="combos"><thead><tr>{head}</tr></thead><tbody>{"".join(body)}</tbody></table>'


def publish_table(root):
    """Update the standalone evidence page, website data and persistent README template."""
    from .reports import save

    text = markdown()
    sources = read(RESULTS / "literature/pairings.json")
    template = root / "templates/overview.md"
    intro = template.read_text(encoding="utf-8")
    top = intro.split("<!-- combinations -->")[0].rstrip()
    rest = intro.split("<!-- /combinations -->", 1)[1].lstrip()
    save(template, top + "\n\n<!-- combinations -->\n" + text + "\n<!-- /combinations -->\n\n" + rest)
    write(
        root / "docs/combinations.json",
        dict(title=TITLE, lead=LEAD, key=KEY, limit=LIMIT, rows=combinations()),
    )
    a, k = sources["alimaskina"], sources["kairos"]
    detail = f"""# Eight architectures and their precedents

{text}

## Evidence boundaries

For the four autoregressive cells see [Qin et al., Table 2]({sources["qin"]["url"]}). The direct sum and MSAR are separate rows in that paper. Earlier Pile scores apply to a 10B mixture-of-experts setting. They cannot forecast the effect size here.

The diffusion baseline and four-stream reconstruction losses come from [Alimaskina et al., Appendix B, Table 4]({a["url"]}). Their [mHC-lite mixer]({a["implementation"]}) uses a mixture of permutations. Our four-stream method uses iterative Sinkhorn normalization.

[Kairos, Table 4]({k["url"]}) tested block sizes of {", ".join(k["values"])} in a four-layer model. Each size gave the same grouping. This did not compare the presence and absence of depth attention. A [related released checkpoint]({k["checkpoint"]}) documents training without a validation split.

The search covers papers and released text models through {sources["date_checked"]}. It cannot rule out unpublished work, different terminology or missed results. [Search notes](literature-review.md) · [Numeric source values](../results/literature/pairings.json) · [Preregistration](preregistration.md) · [Current scores](summary.md) · [All runs](../README.md#ordered-run-matrix)
"""
    save(root / "reports/combinations.md", detail)
