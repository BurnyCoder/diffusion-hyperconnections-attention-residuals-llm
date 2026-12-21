"""Shared loss, cost and control comparisons for print, web, Markdown and the Hub.

See reports/preregistration.md for the common reveal order and reports/pairwise.md
for the distinction between fixed-document and fixed-checkpoint uncertainty.
"""

from statistics import mean

from .art import LABELS
from .comparisons import CONTROLS, STYLES, bounds, delta, grouped
from .context import RESULTS, ROOT, STUDY, read
from .highlights import FAMILIES
from .numeric_checks import require
from .parameters import span
from .readme_media import DESIGNS, MASKED, SEED
from .reports import HUB, pct, table

NAMES = {**LABELS, "standard": "Plain", "hybrid": "Hybrid"}
HEADLINE = (
    "On TinyStories, **the hybrid (diffusion + mHC + AttnRes) beat plain diffusion and diffusion + AttnRes.** "
    "In both diffusion variants, **mHC alone trained faster and scored slightly better than the hybrid.** "
    "Neither loss difference against mHC alone was statistically significant after correcting "
    "for multiple comparisons."
)


def _scores(data):
    """Match the roster before averaging. A training minute always includes validation."""
    groups = grouped(data)
    scores = {key: {} for key in ("test", "web", "minutes")}
    for family in FAMILIES:
        for design in STYLES:
            runs = [groups[str(seed), family][design] for seed in STUDY["seed_order"]]
            for key, values in scores.items():
                values[family, design] = mean(r["hours"] * 60 if key == "minutes" else r[key] for r in runs)
    return scores


def _grid(values, digits):
    """Select the minimum at full precision before formatting for each medium."""
    rows = [[NAMES[d], *(f"{values[f, d]:.{digits}f}" for f in FAMILIES)] for d in STYLES]
    best = [min(range(len(STYLES)), key=lambda i: values[f, STYLES[i]]) for f in FAMILIES]
    return dict(columns=["Path", *[LABELS[f] for f in FAMILIES]], rows=rows, best=best)


def _validate(values):
    """Require the comparisons described by the shared summary to hold at full precision."""
    losses = values["test"]
    times = values["minutes"]
    for f in ("masked", "block"):
        require(
            losses[f, "mhc"]
            < losses[f, "hybrid"]
            < min(losses[f, d] for d in ("standard", "attnres", "msar"))
            and times[f, "mhc"] < times[f, "hybrid"],
            f"Review the {f} headline and timing claim",
        )
    require(
        all(times[f, "standard"] == min(times[f, d] for d in STYLES) for f in FAMILIES)
        and losses["ar", "msar"] == min(losses.values()),
        "Review the fastest and lowest-loss results",
    )


def comparison(data):
    """Withhold full-matrix headlines while a job is missing and verify each plain-language claim."""
    if not data.get("completed_models"):
        return {}
    values = _scores(data)
    _validate(values)
    return dict(
        headline=HEADLINE.replace("**", ""),
        seed=SEED,
        hub=HUB,
        recipe=(
            f"We trained {len(data['runs'])} models with {span(data['sizes'])} parameters each. "
            f"All designs for a seed read the same {data['plan']['common_tokens']:,} TinyStories "
            f"tokens. At test time the models read {STUDY['prefix']} tokens and predict the next "
            f"{STUDY['context'] - STUDY['prefix']}. FineWeb-Edu was used only for evaluation."
        ),
        designs=list(STYLES),
        seeds=len(STUDY["seed_order"]),
        documents=STUDY["test"],
        transfer=STUDY["transfer"],
        test=_grid(values["test"], 5),
        web=_grid(values["web"], 5),
        minutes=_grid(values["minutes"], 2),
        probes=probe_results(),
        interventions=intervention_results(),
    )


def overview_table(data):
    """Use four decimal places and paired times to fit GitHub's narrow mobile column."""
    if not data.get("completed_models"):
        return ""
    values = _scores(data)
    # Check the result even if the embedded website snapshot was built before a local edit.
    _validate(values)
    grid = _grid(values["test"], 4)
    for i, row in enumerate(grid["rows"]):
        for j, family in enumerate(FAMILIES):
            loss = row[j + 1]
            score = f"**{loss}**" if grid["best"][j] == i else loss
            row[j + 1] = f"{score} ({values['minutes'][family, STYLES[i]]:.2f})"
    return table(grid["rows"], ["Path", *[f"{LABELS[f]} loss" for f in FAMILIES]])


def results_opening(data, reports=""):
    """Keep the operating ledgers short and link the score interpretation to its evidence."""
    if not data.get("completed_models"):
        return ""
    return (
        HEADLINE
        + "\n\nDiffusion fills gaps in text. [Manifold-constrained hyper-connections (mHC)]"
        + "(https://arxiv.org/abs/2512.24880) keep several states. [Block Attention Residuals (AttnRes)]"
        + "(https://arxiv.org/abs/2603.15031) retrieve earlier layers. The hybrid adds both signals.\n\n"
        + f"[Mean TinyStories loss]({reports}endpoints.md) in nats per token "
        + f"([training minutes]({reports}compute.md), including validation) across "
        + f"{len(STUDY['seed_order'])} seeds. Lower is better. Bold marks each column minimum. "
        + "AR means autoregression. MSAR means Multi-Stream Attention Residuals.\n\n"
        + overview_table(data)
        + "\n\n"
    )


def story_table(data, root=""):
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
        link = f"{root}results/{run}/validation/{data['updates']}.json"
        sample = examples["outputs"][run][0]["generated"].strip().replace("\n", "<br>")
        rows.append([f"[{run}]({link}) {label}", sample])
    return f"> {story['prompt'].splitlines()[-1]}\n\n" + table(
        rows, ["Source", f"Next {len(story['reference_ids'])} tokens"]
    )


def probe_results():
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
            row = [f"{run} {LABELS[design]}", name]
            for task in ("recall", "deduction", "deduction_container"):
                row.append(f"{record[f'{task}.{control}']['both']:.1%}")
            rows.append(row)
    return dict(
        columns=["Masked model", "Condition", "Recall", "Deduction", "Both locations present"], rows=rows
    )


def probe_table(root=""):
    """Preserve direct links from the controls to the original evaluation results."""
    grid = probe_results()
    for row in grid["rows"]:
        run, label = row[0].split(" ", 1)
        row[0] = f"[{run}]({root}results/{run}/evaluation.json) {label}"
    return table(grid["rows"], grid["columns"])


def intervention_results():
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
    return dict(
        intact=f"{record['intact']:.5f}",
        columns=["Change to T01", "Loss", "Loss increase", "95% interval", "First choice correct"],
        rows=rows,
    )


def intervention_table():
    """Name the checkpoint and the population to which uncertainty applies."""
    grid = intervention_results()
    return (
        f"With both paths intact, the masked hybrid scored **{grid['intact']}** nats per token "
        "on validation. Here we change one operation after training. Positive changes mean worse predictions. "
        "The intervals resample the same stories with the model weights fixed.\n\n"
        + table(grid["rows"], grid["columns"])
    )
