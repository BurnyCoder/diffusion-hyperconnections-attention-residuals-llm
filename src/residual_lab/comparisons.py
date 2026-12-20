"""Separate illustrative validation contrasts from the registered held-out hypotheses.

Only final scheduled checkpoints enter these tables. See reports/preregistration.md.
"""

from collections import defaultdict
from html import escape

from .art import LABELS
from .context import RESULTS, read
from .reports import REPORTS, fmt, pct, save, table

STYLES = ("standard", "mhc", "attnres", "hybrid", "msar")
CONTROLS = {
    "no_stream": "Remove stream read",
    "no_depth": "Remove depth read",
    "uniform": "Uniform depth weights",
    "identity": "Identity transport",
    "copies": "Copy the raw view",
    "average": "Average the views",
}


def grouped(data):
    """Match by seed and prediction objective. No partial run can stand in for a planned endpoint."""
    groups = defaultdict(dict)
    for row in data["runs"]:
        if row["stage"] not in ("trained", "evaluated"):
            continue
        if row["validation"][-1]["step"] != data["updates"]:
            raise ValueError(f"Unmatched endpoint {row['id']}")
        group = groups[row["seed"], row["family"]]
        if row["residual"] in group:
            raise ValueError("Duplicate seed, family and residual design")
        group[row["residual"]] = row
    return dict(groups)


def signed(group, left, right):
    """The difference is positive when the right-hand method has lower loss."""
    if left not in group or right not in group:
        return None
    return group[left]["validation"][-1]["nll"] - group[right]["validation"][-1]["nll"]


def delta(x):
    return "—" if x is None else f"{x:+.5f}"


def run_cell(run, updates):
    """Show at most one final score. Progress percentages never enter the paired contrasts."""
    if not run:
        return "—"
    state = run["stage"]
    if state in ("trained", "evaluated"):
        detail = fmt(run["validation"][-1]["nll"], 5)
    elif state == "partial" and updates and run.get("step") is not None:
        detail = f"{100 * run['step'] // updates}% saved"
    elif state == "postponed":
        # A breakable label keeps both effect estimates visible on narrow model cards.
        detail = "On hold"
    else:
        detail = state.capitalize()
    return f"{run['id']}<br>{detail}"


def validation_table(data):
    """Keep planned and unfinished jobs visible while matching only final measurements."""
    groups = grouped(data)
    scheduled = defaultdict(dict)
    for row in data["runs"]:
        scheduled[row["seed"], row["family"]][row["residual"]] = row
    rows = []
    for (seed, family), jobs in scheduled.items():
        group = groups.get((seed, family), {})
        scores = [run_cell(jobs.get(k), data["updates"]) for k in STYLES]
        rows.append(
            [
                f"{seed}<br>{LABELS[family]}",
                *scores,
                delta(signed(group, "standard", "hybrid")),
                delta(signed(group, "hybrid", "msar")),
            ]
        )
    return (
        "### Matched final validation loss\n\n"
        "Each model cell shows a run ID and its final loss or training status. A percentage counts saved "
        "updates in an unfinished run. On hold means postponed. Only completed runs contribute to the two differences. "
        "Each row compares the same validation stories, seed and number of training updates. "
        "Lower loss in nats per target token is better. A positive difference favors the method "
        "on the right of the subtraction sign. A dash means the comparison is pending. "
        "These descriptive validation results cannot settle the held-out hypothesis.\n\n"
        + table(
            rows, ["Seed<br>Objective", *[LABELS[k] for k in STYLES], "Standard − hybrid", "Hybrid − MSAR"]
        )
    )


def quoted(text):
    """Protect the Markdown table from free text, including newlines, pipes and formatting."""
    return (
        "<code>"
        + escape(text).replace("|", "&#124;").replace("`", "&#96;").replace("\n", "</code><br><code>")
        + "</code>"
    )


def matched_story(group):
    """Keep the original continuations until the paper or Markdown renderer escapes the text."""
    rows = []
    ref = None
    for name in STYLES:
        if name not in group:
            continue
        item = group[name]
        point = item["validation"][-1]
        example = point["example"]
        identity = (example["prompt"], example["reference"])
        if ref and ref != identity:
            raise ValueError("Mismatched validation example")
        ref = identity
        rows.append(
            [
                item["id"],
                LABELS[name],
                fmt(point["nll"], 5),
                pct(point["accuracy"]),
                example["output"],
            ]
        )
    return ref, rows


def stories(group):
    """Display the first preassigned validation example from every available model."""
    ref, rows = matched_story(group)
    sizes = {item["id"]: item["parameters"] for item in group.values()}
    for row in rows:
        row.insert(2, f"{sizes[row[0]]:,}")
        row[-1] = quoted(row[-1])
    return f"**Same prefix** {quoted(ref[0])}\n\n**Reference** {quoted(ref[1])}\n\n" + table(
        rows, ["Model", "Residuals", "Parameters", "Panel loss", "Panel accuracy", "Sampled continuation"]
    )


def validation_report(data):
    """Show the same sampled prefix for every completed checkpoint, with links to all other samples."""
    sections = [
        "# Validation examples and comparisons",
        "These are the first validation prompts in frozen order. Each model samples a continuation without the true suffix. "
        "Panel accuracy counts the most likely token when the true preceding tokens are provided. "
        "That score does not describe a single free sample. All prompts and outputs from each validation point "
        "are in the associated [raw records](../results/).",
        validation_table(data) or "No checkpoint has finished its complete schedule.",
    ]
    for (seed, family), group in grouped(data).items():
        sections.extend([f"## {LABELS[family]} · seed {seed}", stories(group)])
        sections.append(
            f"[Loss by source tokens](../docs/figures/nll-tokens-{seed}.svg) · "
            f"[Loss by time](../docs/figures/nll-minutes-{seed}.svg) · "
            f"[Accuracy by source tokens](../docs/figures/accuracy-tokens-{seed}.svg)"
        )
        links = [
            f"[{r['id']} samples](../results/{r['id']}/validation/{data['updates']}.json)"
            for r in group.values()
        ]
        sections.append(" · ".join(links))
    sections.extend(
        [
            "[Validation controls](interventions.md) · [Data and outcomes](preregistration.md) · [All training curves](../docs/figures/nll-tokens.svg)"
        ]
    )
    save(REPORTS / "validation.md", "\n\n".join(sections))


def bounds(item):
    """The archived interval is conditional on the fixed weights and paired validation documents."""
    return " to ".join(f"{n:+.5f}" for n in item["ci"])


def diagnostics(data):
    """Compare frozen controls with intact scores and check the definition of the role swap."""
    continuation = []
    reconstruction = []
    routes = []
    balances = []
    for r in data["runs"]:
        name = r["id"]
        path = RESULTS / name / "diagnostics.json"
        if not path.exists():
            continue
        d = read(path)
        if read(path.with_name("train.json"))["weights"]["sha256"] != d["checkpoint"]:
            raise ValueError(f"Diagnostic weights differ in {name}")
        tag = f"[{name}](../results/{name}/diagnostics.json)"
        audit = path.with_name("balance.json")
        if audit.exists():
            record = read(audit)
            if record["checkpoint"] != d["checkpoint"] or record["run"] != name:
                raise ValueError(f"Different balancing audit weights in {name}")
            actual = record["actual"]
            balances.append(
                [
                    f"[{name}](../results/{name}/balance.json)",
                    f"{record['count']:,}",
                    *(f"{actual[k]:.3g}" for k in ("median", "p95", "column_max")),
                    f"{actual['over_0.01']:,}",
                    f"{actual['over_0.1']:,}",
                    f"{record['kernel_max_abs']:.3g}",
                    *(f"{record['reference'][k]['column_max']:.3g}" for k in ("20", "100", "400")),
                    f"{record['product']['column_max']:.3g}",
                ]
            )
        for op, item in d["controls"].items():
            change = item["delta"]
            continuation.append(
                [
                    tag,
                    CONTROLS[op],
                    fmt(d["intact"], 5),
                    fmt(item["nll"], 5),
                    delta(change["mean"]),
                    bounds(change),
                    pct(item["accuracy"]),
                    len(change["per_document"]),
                ]
            )
        routing = d.get("routing")
        if not routing:
            continue
        if "masked_ce" in routing:
            losses = routing["masked_ce"]
            for method in ["global", "match", "swap", "swap_minus_match"]:
                if method == "swap_minus_match":
                    change = routing[method]
                    base, altered = "match", "swap"
                else:
                    change = routing["effects"][method]
                    base, altered = "intact", method
                reconstruction.append(
                    [
                        tag,
                        base,
                        altered,
                        fmt(losses[base], 5),
                        fmt(losses[altered], 5),
                        delta(change["mean"]),
                        bounds(change),
                        len(change["per_document"]),
                    ]
                )
        for i, (errors, spread) in enumerate(zip(routing["errors"], routing["spread"], strict=True)):
            reads = routing.get("reads")
            magnitudes = reads[i] if reads else [None] * 3
            routes.append(
                [
                    tag,
                    i + 1,
                    *[f"{v:.2e}" for v in errors],
                    fmt(spread, 5),
                    *[fmt(v, 4) for v in magnitudes],
                ]
            )
        if routing.get("reads"):
            routes.append([tag, "Head", "—", "—", "—", *[fmt(v, 4) for v in routing["reads"][-1]]])
    pending = "No applicable frozen checkpoint has been measured yet."
    sections = [
        "# Frozen validation interventions",
        "All comparisons use [prespecified inputs](preregistration.md#reasoning-and-efficiency) and [the same checkpoint](../src/residual_lab/diagnose.py) on both sides. "
        "A positive change means the intervention raised loss. The 95% intervals resample paired documents and condition on the trained weights. "
        "A large effect can reflect an unfamiliar input distribution after an intervention. The separate training runs answer what happens after retraining.",
        "## Continuation prediction",
        "Loss is in nats per token of a hidden continuation. Accuracy is teacher-forced top-one accuracy after the change. "
        "Disabled reads include the terminal read. Uniform depth attention, identity stream transport, raw view copies and equal fusion each change just one operation.",
        table(
            continuation,
            ["Run", "Change", "Intact", "Changed", "Difference", "95% interval", "Accuracy", "Stories"],
        )
        if continuation
        else pending,
        "## Visible and masked read gates",
        "This different task measures reconstruction in nats per masked token. Read gates use the average over the calibration sample, the matching role average or the swapped role average. "
        "The swap versus match row tests role assignment directly. A nonpositive change misses the prediction. This is separate from changing stream transport.",
        table(
            reconstruction,
            [
                "Run",
                "Reference",
                "Changed",
                "Reference loss",
                "Changed loss",
                "Difference",
                "95% interval",
                "Stories",
            ],
        )
        if reconstruction
        else pending,
        "## Finite normalization in mHC",
        "An [exploratory numerical audit](amendments.md) followed the first recorded column deviation. "
        "It uses the same fixed instrumented batch. For each token and sublayer, take the largest absolute deviation of any column sum from one. "
        "The counts use the indicated strict thresholds. The kernel gap is the largest entrywise difference from an independent 20-cycle FP64 calculation. "
        "FP64 columns show the maximum column error after the indicated number of cycles at fixed input scores. "
        "The last column reports the worst column error of the original stream transport matrices multiplied in model order for each token, "
        "with multiplication in FP64. This product leaves out learned writes and other paths. It cannot establish full-network stability. "
        "[Related analysis](https://arxiv.org/html/2601.05732v1#S4.SS3) · [Code](../src/residual_lab/balance.py)",
        table(
            balances,
            [
                "Run",
                "Matrices",
                "Median",
                "95th pct",
                "Max",
                "Count > 0.01",
                "Count > 0.1",
                "Kernel gap",
                "FP64 20",
                "FP64 100",
                "FP64 400",
                "Product max",
            ],
        )
        if balances
        else pending,
        "## Residual routing by sublayer",
        "The first fixed instrumented batch supplies the largest row and column deviations from unit sums, root mean square deviation from the stream mean, mean norms of the two reads and their average cosine similarity. "
        "Odd sublayers use attention and even sublayers use a feed-forward network. Head is the final read. A dash indicates a quantity with no corresponding operation.",
        table(
            routes,
            [
                "Run",
                "Sublayer",
                "Row error",
                "Column error",
                "Stream spread",
                "Stream norm",
                "Depth norm",
                "Cosine",
            ],
        )
        if routes
        else pending,
        "[All validation examples](validation.md) · [Results and controls by model](experiments/experiments.md)",
    ]
    save(REPORTS / "interventions.md", "\n\n".join(sections))
