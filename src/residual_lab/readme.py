"""Rebuild the README from the same frozen results used in the paper and explorer."""

import re

from .brief import brief
from .comparison_views import HEADLINE, intervention_table, overview_table, probe_table, story_table
from .comparisons import validation_table
from .completed_models import model_table
from .compute import hardware, pace
from .context import ROOT, STUDY, read
from .highlights import markdown_summary
from .interpretation import overview
from .numeric_checks import require
from .pair_report import summary_table
from .parameters import span, summary
from .readme_media import SEED, export
from .reports import HUB, PAGES, REPO, matrix, results_table, save, schedule_note
from .scope import included
from .seed_plot import seed_markdown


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


def guide(data, sha=None):
    """Share the illustrated walkthrough, examples and controls without copying their prose.

    Relative image URLs let the Hub serve the media from the same model revision. Source
    and evidence links point at the matching Git revision. In the report use local files.
    """
    if not data.get("completed_models"):
        return ""
    doc = render_markdown(data)

    def excerpt(first, following):
        start = doc.index("\n" + first + "\n") + 1
        end = doc.index("\n" + following + "\n", start)
        return doc[start:end].rstrip()

    sections = [
        excerpt("## What did we measure?", "### What would count as evidence?"),
        excerpt("### First three-way checkpoint on validation", "### Can a better prediction save time?"),
        "### Validation gains at equal training exposure\n\n"
        "Each curve compares a design with the plain baseline at the same number of training "
        "tokens. Positive values indicate lower loss. [Training record](reports/trajectories.md)\n\n"
        "![Changes in validation loss relative to plain residuals](docs/figures/validation-gains.svg)",
        excerpt("### Learning curves and training cost", "## Time, hardware and energy"),
        "## Exploring the data\n\n"
        f"[Interactive results]({PAGES}#scores) · [Training monitor]({PAGES}#monitor) · "
        "[Installation, training and replay](docs/guide.md) · [Run order](reports/runs.md)\n\n"
        "![Study dashboard with the scores for all residual paths](docs/figures/dashboard.png)",
        excerpt("### Future work", "## Detailed results"),
    ]
    base = f"{REPO}/blob/{sha}/" if sha else "../"
    if sha:
        # Keep the fragment identifiers of the original Hub card for inbound replay links.
        for heading, original in (
            ("See the predictions one token at a time", "Predicting the original ending"),
            ("Watch the model fill the gaps", "Masked and block diffusion, one token per step"),
            ("What if the model fills four blanks at once?", "Four masked positions per round"),
        ):
            sections[0] = sections[0].replace("### " + heading + "\n", "### " + original + "\n")

    def resolve(match):
        target = match[1]
        if target.startswith("#"):
            target = "README.md" + target
        if sha and target.startswith("docs/figures/"):
            if target.endswith(".mp4"):
                return f"]({HUB}/resolve/main/{target}?download=true)"
            return match[0]
        return f"]({base}{target})"

    paths = r"\]\(((?:docs/|config/|reports/|results/|src/|tests/|#)[^)]+)\)"
    return re.sub(paths, resolve, "\n\n".join(sections))


def publish_readme(data):
    """Publish the same text used for the illustrated Hub and report sections."""
    save(ROOT / "README.md", render_markdown(data))


if __name__ == "__main__":
    snapshot = read(ROOT / "docs/study.json")
    if snapshot.get("completed_models"):
        export()
    publish_readme(snapshot)
