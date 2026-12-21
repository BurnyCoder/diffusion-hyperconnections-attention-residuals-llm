"""Rebuild the README from the same frozen results used in the paper and explorer."""

from statistics import mean

from .art import LABELS
from .brief import brief
from .comparisons import CONTROLS, STYLES, bounds, delta, grouped, validation_table
from .completed_models import model_table
from .compute import hardware, pace
from .context import RESULTS, ROOT, STUDY, read
from .highlights import FAMILIES, markdown_summary
from .interpretation import overview
from .numeric_checks import require
from .pair_report import summary_table
from .parameters import span, summary
from .readme_media import DESIGNS, MASKED, SEED, export
from .reports import PAGES, matrix, pct, results_table, save, schedule_note, table
from .scope import included
from .seed_plot import seed_markdown

NAMES = {**LABELS, "standard": "Plain", "hybrid": "Hybrid"}
HEADLINE = (
    "On TinyStories, **the hybrid (diffusion + mHC + AttnRes) beat plain diffusion and diffusion + AttnRes.** "
    "In both diffusion variants, **mHC alone trained faster and scored slightly better than the hybrid.** "
    "Neither loss difference against mHC alone was statistically significant after correcting "
    "for multiple comparisons."
)


def overview_table(data):
    """Keep the average loss and cost on the same roster of completed, matched training runs."""
    if not data.get("completed_models"):
        return ""
    groups = grouped(data)
    losses, times = {}, {}
    for family in FAMILIES:
        losses[family], times[family] = {}, {}
        for design in STYLES:
            runs = [groups[str(seed), family][design] for seed in STUDY["seed_order"]]
            losses[family][design] = mean(r["test"] for r in runs)
            times[family][design] = 60 * mean(r["hours"] for r in runs)
    # Fail closed if the plain-language conclusions no longer describe the underlying evidence.
    for family in ("masked", "block"):
        loss = losses[family]
        require(
            loss["mhc"] < loss["hybrid"] < min(loss["standard"], loss["attnres"], loss["msar"])
            and times[family]["mhc"] < times[family]["hybrid"],
            f"Review the {family} headline and timing claim",
        )
    require(
        all(min(times[f], key=times[f].get) == "standard" for f in FAMILIES)
        and losses["ar"]["msar"] == min(min(values.values()) for values in losses.values()),
        "Review the fastest and lowest-loss results",
    )
    rows = []
    for design in STYLES:
        row = [NAMES[design]]
        for family in FAMILIES:
            value = losses[family][design]
            # Keep each time paired with its loss when a phone wraps the cell to two lines.
            score = f"{value:.4f}"
            if value == min(losses[family].values()):
                score = f"**{score}**"
            row.append(f"{score} ({times[family][design]:.2f})")
        rows.append(row)
    return table(rows, ["Path", *[f"{LABELS[f]} loss" for f in FAMILIES]])


def story_table(data):
    """Show the same full sample window for all masked designs and both other hybrids."""
    examples = read(ROOT / "docs/examples.json")
    story = examples["prompts"][0]
    groups = grouped(data)
    jobs = [groups[str(SEED), "masked"][design] for design in DESIGNS]
    jobs += [groups[str(SEED), f]["hybrid"] for f in ("block", "ar")]
    rows = [["Original ending", story["reference"].strip()]]
    for job in jobs:
        run = job["id"]
        label = f"{LABELS[job['family']]} · {LABELS[job['residual']]}"
        link = f"results/{run}/validation/{data['updates']}.json"
        sample = examples["outputs"][run][0]["generated"].strip().replace("\n", "<br>")
        rows.append([f"[{run}]({link}) {label}", sample])
    return f"> {story['prompt'].splitlines()[-1]}\n\n" + table(
        rows, ["Source", f"Next {len(story['reference_ids'])} tokens"]
    )


def probe_table():
    """Include the observed random guesses and fact deletion alongside all intact masked models."""
    rows = []
    for design in DESIGNS:
        run = MASKED[design]
        path = f"results/{run}/evaluation.json"
        record = read(ROOT / path)["reasoning"]
        for control in ("intact", "removed", "coin") if run == MASKED["hybrid"] else ("intact",):
            name = {"intact": "Full story", "removed": "Key fact removed", "coin": "Random guesses"}[
                control
            ]
            row = [f"[{run}]({path}) {LABELS[design]}", name]
            for task in ("recall", "deduction", "deduction_container"):
                row.append(f"{record[f'{task}.{control}']['both']:.1%}")
            rows.append(row)
    return table(rows, ["Masked model", "Condition", "Recall", "Deduction", "Both locations present"])


def intervention_table():
    """Reproduce the fixed-checkpoint estimates from the full intervention report."""
    record = read(RESULTS / MASKED["hybrid"] / "diagnostics.json")
    rows = []
    for name, result in record["controls"].items():
        change = result["delta"]
        rows.append(
            [
                CONTROLS[name],
                f"{result['nll']:.5f}",
                delta(change["mean"]),
                bounds(change),
                pct(result["accuracy"]),
            ]
        )
    return (
        f"With both paths intact, the masked hybrid scored **{record['intact']:.5f}** nats per token "
        "on validation. Here we change one operation after training. Positive changes mean worse predictions. "
        "The intervals resample the same stories with the model weights fixed.\n\n"
        + table(rows, ["Change to T01", "Loss", "Loss increase", "95% interval", "First choice correct"])
    )


def render_markdown(data):
    """Assemble visible examples, the full results tables and the original run order."""
    result = overview(data)
    status = brief(data)
    if result:
        status += (
            f"\n\n**[What we found](reports/endpoints.md#paired-effects)** · {result}" + seed_markdown(data)
        )
    details = [
        model_table(data),
        markdown_summary(data["highlights"], analysis=data["analysis"]),
        validation_table(data),
        pace(data),
        summary(data),
    ]
    complete = data.get("completed_models")
    fields = {
        "HEADLINE": HEADLINE if complete else "",
        "PAGES": PAGES,
        "SIZES": span(data["sizes"]),
        "SEEDS": str(len(STUDY["seed_order"])),
        "SEED": str(SEED),
        "PREFIX": str(STUDY["prefix"]),
        "TARGETS": str(STUDY["context"] - STUDY["prefix"]),
        "TEST": f"{STUDY['test']:,}",
        "RUNS": str(len(data["runs"])),
        "SCORES": overview_table(data),
        "PAIRWISE": summary_table(data),
        "SAMPLES": story_table(data) if complete else "",
        "PROBES": probe_table() if complete else "",
        "INTERVENTIONS": intervention_table() if complete else "",
        "OVERVIEW": status,
        "LEAD": "\n\n".join(details),
        "HARDWARE": hardware(data),
        "SCHEDULE": schedule_note(data),
        "RESULTS_TABLE": results_table(data),
        "TRAINED": "x" if data["trained"] == len(included(data["runs"])) else " ",
        "EVALUATED": "x" if data["evaluated"] == len(included(data["runs"])) else " ",
        "MATRIX": matrix(data),
    }
    doc = (ROOT / "templates/overview.md").read_text(encoding="utf-8")
    for name, value in fields.items():
        doc = doc.replace("{{" + name + "}}", value)
    require("{{" not in doc, "Unresolved README template field")
    return doc.rstrip() + "\n"


def publish_readme(data):
    """Rebuild the public Markdown and its two downloadable replays without new inference."""
    doc = render_markdown(data)
    if data.get("completed_models"):
        export()
    save(ROOT / "README.md", doc)


if __name__ == "__main__":
    publish_readme(read(ROOT / "docs/study.json"))
