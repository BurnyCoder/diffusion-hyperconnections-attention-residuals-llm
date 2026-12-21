"""Describe only the frozen evaluations already checked by endpoints.publish_endpoints.

The registered contrasts and paired intervals are computed once in analysis.py.
These views must keep the units, matched seeds and test/transfer distinction visible.
https://neurips.cc/public/guides/PaperChecklist
"""

from html import escape

from .art import LABELS
from .context import STUDY
from .endpoints import RULES, SPLITS, ci
from .reports import pct, table
from .validation_effects import signed

TERMS = ("G", "M-J", "A-J", "S", "J-MSAR", "A-MSAR")
HEADINGS = ["Panel", "Objective", "B − J", "M − J", "A − J", "S", "J − MSAR", "A − MSAR"]
READING = (
    "Values are mean held-out loss differences in nats per token. Parentheses count matched "
    "training seeds. Positive differences favor the second design. B is standard, M is mHC, "
    "A is AttnRes and J is the hybrid. S is the joint gain minus the sum of the two separate "
    "gains. The ASCII subset reuses web documents. Dashes mark missing comparisons."
)


def primary(test):
    """Keep the original main decision unresolved until every required training seed is scored."""
    d = test.get("D")
    if not d:
        return (
            "The primary comparison is unresolved. It requires masked and autoregressive standard "
            "and hybrid checkpoints for all three seeds."
        )
    estimate = (
        f"Masked minus autoregressive hybrid gain on held-out stories was {signed(d['mean'])} "
        f"nats per token (paired 95% document interval {ci(d['ci'], signed)})."
    )
    target = len(STUDY["seed_order"])
    matched = len(d["by_seed"])
    if matched != target or d["decision"] == "incomplete":
        return f"{estimate} With {matched} of {target} matched seeds the primary decision is unresolved."
    seed, closest = min(d["by_seed"].items(), key=lambda pair: abs(pair[1]))
    return (
        f"{estimate} The registered rule gives “{d['decision']}”. "
        f"The masked gain alone was {signed(test['masked.G']['mean'])}. "
        f"The difference was closest to zero on seed {seed} ({signed(closest)})."
    )


def comparison(analysis):
    """Keep each denominator with its effect. A replication can finish one contrast before another."""
    rows = []
    for split, label in SPLITS.items():
        panel = analysis.get(split, {})
        for family in ("masked", "block", "ar"):
            cells = []
            for term in TERMS:
                record = panel.get(f"{family}.{term}")
                cells.append(f"{signed(record['mean'])} ({len(record['by_seed'])})" if record else "—")
            if any(cell != "—" for cell in cells):
                rows.append([label, LABELS[family], *cells])
    return dict(columns=HEADINGS, rows=rows, note=READING)


def panel_markdown(analysis, reports):
    """Supply the same table in the README, reports and model card."""
    info = comparison(analysis)
    if not info["rows"]:
        return ""
    graph = ""
    if analysis.get("test"):
        # README, model card, reports and nested experiment records share a repository-relative figure.
        root = "" if reports == "reports/" or reports.startswith("https://") else reports + "../"
        graph = f"\n\n![Held-out TinyStories differences by matched seed set with paired 95% document intervals]({root}docs/figures/held-out.svg)"
        graph += (
            "\n\n### Fact changes and generation speed\n\n"
            f"![Accuracy on both questions when the location or container changes, with generation speed ratios and loss differences]({root}docs/figures/paired-controls.svg)"
            f"\n\n[All controls, paired intervals and generation settings]({reports}endpoints.md) · "
            f"[Why one subset permits a shortcut]({reports}reviews/06-reasoning-cues.md)"
        )
    return (
        "\n\n### Held-out gains by objective\n\n"
        + READING
        + f" [Per-seed effects, 95% document intervals and controls]({reports}endpoints.md)\n\n"
        + table(info["rows"], HEADINGS)
        + graph
    )


def experiment(record):
    """Report one evaluation without treating the monitored story as a held-out example."""
    note = (
        f"Held-out evaluation took {record['seconds'] / 60:.1f} min. "
        f"TinyStories loss was {record['test']['nll']:.5f} and FineWeb-Edu loss was "
        f"{record['transfer']['nll']:.5f} nats per token. "
        f"Both answers were correct for {pct(record['reasoning']['recall.intact']['both'])} "
        f"of recall pairs and {pct(record['reasoning']['deduction.intact']['both'])} of deduction pairs."
    )
    controls = []
    for task, r in record["reasoning"].items():
        kind, control = task.split(".")
        controls.append(
            [kind, control, r["pairs"], pct(r["individual"]), pct(r["both"]), ci(r["both_ci"], pct)]
        )
    reference = []
    for split in ("test", "transfer"):
        row = record[split]
        reference.append(
            [SPLITS[split], row["windows"], f"{row['nll']:.5f}", ci(row["ci"]), pct(row["accuracy"])]
        )
        if split == "transfer" and "ascii_nll" in row:
            reference.append(
                [
                    SPLITS["transfer_ascii"],
                    row["ascii_n"],
                    f"{row['ascii_nll']:.5f}",
                    ci(row["ascii_ci"]),
                    "—",
                ]
            )
    speeds, examples = [], []
    for run in record["generation"]:
        rule = run["rule"]
        speeds.append(
            [
                RULES[rule],
                run["batch"],
                f"{record['policies'][rule]['nll']:.5f}",
                f"{1000 * run['p50_batch_s']:.1f}",
                f"{1000 * run['p90_batch_s']:.1f}",
                f"{run['tokens_per_second']:.1f}",
                pct(run["repeat4"]),
            ]
        )
        if run["batch"] == 1:
            example = run["example"]
            examples.append(f"**{RULES[rule]}**\n\n<pre>{escape(example['output'])}</pre>")
    prompt = escape(record["generation"][0]["example"]["prompt"])
    return note, "\n\n".join(
        [
            "## Held-out evidence",
            "The 95% intervals resample complete documents or complete question pairs for these fixed weights. "
            "The ASCII sensitivity analysis uses a subset of the same FineWeb-Edu documents.",
            table(reference, ["Panel", "Windows", "Loss", "95% interval", "Token accuracy"]),
            "### Paired reasoning",
            "A pair requires both answers to be correct. Intact uses the facts. Removed uses identical context "
            "for opposite answers. Coin is a simulated fair guess on each question. The location and container "
            "rows subdivide the deduction task. See the [shortcut analysis](../../reviews/06-reasoning-cues.md).",
            table(controls, ["Task", "Condition", "Pairs", "Individual", "Both", "95% interval for both"]),
            "### Generation",
            "Loss uses the fixed timing subset of reference continuations. Latencies cover a full batch. "
            "Repeat measures the share of four-token spans already seen in the same continuation.",
            table(speeds, ["Rule", "Batch", "Loss", "p50 ms", "p90 ms", "Tokens/s", "Repeat"]),
            "First prompt and unedited batch-one continuations from the first timed repeat for each policy.",
            f"<pre>{prompt}</pre>",
            *examples,
            "[All panels, matched effects and memory](../../endpoints.md) · [Evaluation protocol](../../preregistration.md#reasoning-and-efficiency)",
        ]
    )
