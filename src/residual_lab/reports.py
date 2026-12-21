"""Assemble the current record once and regenerate all public summaries from recorded evidence."""

import html
from datetime import datetime
from statistics import mean

from .art import LABELS, figures
from .context import RESULTS, ROOT, RUNS, STUDY, now, read
from .monitoring import exact_replay, matching_status
from .parameters import counts, span, summary
from .scope import included

REPORTS = ROOT / "reports"
REPO = "https://github.com/" + STUDY["github"]
PAGES = (
    "https://" + STUDY["github"].split("/")[0].lower() + ".github.io/" + STUDY["github"].split("/")[1] + "/"
)
HUB = "https://huggingface.co/" + STUDY["repo"]
COLLECTION = "https://huggingface.co/collections/" + STUDY["collection"]


def save(path, text):
    """Use deterministic line endings and no repeated stale template regions."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")


def optional(path):
    return read(path) if path.exists() else {}


def fmt(x, digits=3):
    return "—" if x is None else f"{x:.{digits}f}"


def pct(x):
    return "—" if x is None else f"{100 * x:.1f}%"


def inventory():
    """Never use a validation result as a test measurement or turn an absent run into zero."""
    from .outcomes import primary

    schedule = optional(RESULTS / "schedule.json")
    analysis = optional(RESULTS / "analysis.json")
    test_stats = analysis.get("test", {})
    n = schedule.get("updates")
    rows = []
    for config in RUNS:
        folder = RESULTS / config["id"]
        training = optional(folder / "train.json")
        validation = optional(folder / "status.json")
        observed = training or matching_status(validation, optional(folder / "monitoring.json"))
        diagnostics = optional(folder / "diagnostics.json")
        evaluation = optional(folder / "evaluation.json")
        stage = (
            "evaluated" if evaluation else "trained" if training else "partial" if validation else "planned"
        )
        if (folder / "halt.json").exists():
            stage = "halted"
        panels = training.get("validation", validation.get("panels", []))
        for point in panels[:-1]:
            point.pop("example", None)
        seconds = training.get("elapsed", validation.get("elapsed"))
        wall = (
            (
                datetime.fromisoformat(training["utc"]) - datetime.fromisoformat(training["started"])
            ).total_seconds()
            if training
            else None
        )
        expected = (
            n * schedule["seconds"] * (2.5 if config["family"] == "block" else 1) / 60
            if n
            else 8192 * (1 if config["family"] == "block" else 0.4) / 60
        )
        row = dict(
            **config,
            stage=stage,
            step=training.get("steps", validation.get("step")),
            parameters=training.get("parameters"),
            projected_min=expected,
            hours=None if seconds is None else seconds / 3600,
            wall_hours=None if wall is None else wall / 3600,
            started=training.get("started"),
            exported=training.get("utc"),
            validation=panels,
            test=evaluation.get("test", {}).get("nll"),
            web=evaluation.get("transfer", {}).get("nll"),
            recall=evaluation.get("reasoning", {}).get("recall.intact", {}).get("both"),
            deduction=evaluation.get("reasoning", {}).get("deduction.intact", {}).get("both"),
            tps=observed.get("source_tps"),
            gpu=observed.get("gpu_pct", {}).get("mean"),
            cpu=observed.get("cpu_cores", {}).get("mean"),
            vram=observed.get("allocated_gib", {}).get("peak"),
            reserved=observed.get("reserved_gib", {}).get("peak"),
            device=observed.get("device_gib", {}).get("peak"),
            temperature=observed.get("temp_c", {}).get("peak"),
            power=observed.get("power_w", {}).get("mean"),
            ram=observed.get("ram_gib", {}).get("peak"),
            host_ram=observed.get("host_ram_gib", {}).get("peak"),
            tps_seconds=observed.get("seconds"),
            targets=training.get("targets"),
            processed=training.get("processed"),
            micro=validation.get("microbatch", int(config["microbatch"])),
            controls={k: x["delta"]["mean"] for k, x in diagnostics.get("controls", {}).items()},
            swap=diagnostics.get("routing", {}).get("swap_minus_match", {}).get("mean"),
            intervention_seconds=diagnostics.get("seconds"),
            eval_seconds=evaluation.get("seconds"),
        )
        if evaluation:
            row["eval_started"] = evaluation["utc"]
        if training and (replay := optional(folder / "hub-replay.json")):
            row["replay_exact"] = exact_replay(folder, training, replay)
        rows.append(row)
    trained = sum(r["stage"] in ("trained", "evaluated") for r in rows)
    evaluated = sum(r["stage"] == "evaluated" for r in rows)
    seen = [r["id"] for r in rows if r["validation"]]
    pending = next((r["id"] for r in included(rows) if r["stage"] not in ("trained", "evaluated")), None)
    tested = [r["id"] for r in rows if r["stage"] == "evaluated"]
    current = ((seen if trained > evaluated else tested) or seen or [rows[0]["id"]])[-1]
    conclusion = primary(test_stats)
    manifest = read(RESULTS / "data/manifest.json")
    return dict(
        utc=now(),
        runs=rows,
        sizes=counts(rows),
        trained=trained,
        evaluated=evaluated,
        updates=n,
        repo=REPO,
        collection=COLLECTION,
        conclusion=conclusion,
        analysis=analysis,
        current=current,
        pending=pending,
        plan=schedule,
        eligible=manifest["training"]["eligible"],
        panels=manifest["panels"],
        tests=optional(RESULTS / "verification.json"),
    )


def forecast(data):
    """Apply observed active minutes only to matching objectives and residual paths."""
    training = evaluation = 0.0
    for r in included(data["runs"]):
        if r["stage"] != "evaluated":
            evaluation += float(r["eval_minutes"])
        if r["stage"] in ("trained", "evaluated"):
            continue
        minutes = [
            60 * t["hours"]
            for t in data["runs"]
            if t["stage"] in ("trained", "evaluated")
            and t["family"] == r["family"]
            and t["residual"] == r["residual"]
        ]
        fraction = (r["step"] or 0) / data["updates"] if data["updates"] else 0
        training += (1 - fraction) * (mean(minutes) if minutes else r["projected_min"])
    return training, evaluation


def schedule_note(data):
    """Keep the original pilot estimate next to the protocol, separate from the current forecast."""
    plan = data["plan"]
    if plan:
        return (
            f"The [pilot](results/pilot/{plan['pilot']}/timing.json) measured {plan['seconds'] * 1000:.1f} ms "
            f"at the 90th percentile. The [locked schedule](results/schedule.json) uses "
            f"{plan['updates']:,} updates and {plan['common_tokens']:,} source tokens per run. "
            f"The initial projection including overhead was {plan['projected_training_hours'] + plan['overhead_hours']:.2f} hours."
        )
    return "The common training tier awaits hardware calibration."


def table(rows, heading):
    """Compact table for columns with common units."""
    return "\n".join(
        [
            "| " + " | ".join(heading) + " |",
            "| " + " | ".join(["---"] * len(heading)) + " |",
            *["| " + " | ".join(str(item) for item in row) + " |" for row in rows],
        ]
    )


def matrix(data):
    """Keep order and stable ID as separate columns, with planning uncertainty explicit."""

    def measured(seconds):
        return "—" if seconds is None else f"{seconds / 60:.2f} / {seconds / 3600:.3f}"

    body = []
    for r in data["runs"]:
        minutes = r["projected_min"] + float(r["eval_minutes"])
        body.append(
            [
                r["order"],
                r["id"],
                r["seed"],
                LABELS[r["family"]],
                LABELS[r["residual"]],
                f"{data['sizes'][r['residual']]:,}",
                r["stage"],
                fmt(data["budget"]["hours_left"].get(r["id"]), 2),
                fmt(r["projected_min"], 1),
                r["eval_minutes"],
                f"{minutes:.1f} / {minutes / 60:.2f}",
                f"{r['micro']} × {64 // r['micro']}",
                r["vram_gib"],
                r["extras"] or "—",
                measured(r["hours"] * 3600 if r["hours"] is not None else None),
                measured(r["eval_seconds"]),
            ]
        )
    return table(
        body,
        [
            "Order",
            "Run",
            "Seed",
            "Family",
            "Residuals",
            "Parameters",
            "Status",
            "Train h left",
            "Train min est.",
            "Eval min est.",
            "Total min / h est.",
            "Batch",
            "VRAM GiB est.",
            "Extras",
            "Train min / h¹",
            "Eval min / h¹",
        ],
    )


def results_table(data, all_rows=False):
    """Present all finished or partially measured checkpoints in one comparison."""
    rows = []
    browser = optional(ROOT / "docs/inference/catalogue.json")
    available = {item["id"] for item in browser.get("models", [])}
    for r in data["runs"]:
        if not r["validation"] and not all_rows:
            continue
        p = r["validation"][-1] if r["validation"] else {}
        name = r["id"]
        if name in available and r.get("replay_exact"):
            name = f"[{name}]({PAGES}chat.html?run={name})"
        rows.append(
            [
                name,
                r["seed"],
                LABELS[r["family"]],
                LABELS[r["residual"]],
                f"{data['sizes'][r['residual']]:,}",
                "—" if r["step"] is None else r["step"],
                fmt(p.get("nll"), 4),
                pct(p.get("accuracy")),
                fmt(r["test"], 4),
                fmt(r["web"], 4),
                pct(r["recall"]),
                pct(r["deduction"]),
                fmt(r["tps"], 0),
                fmt(r["vram"], 2),
            ]
        )
    if not rows:
        return "No validation or test scores have been measured. The run matrix lists every pending cell."
    return table(
        rows,
        [
            "Model · chat",
            "Seed",
            "Family",
            "Residuals",
            "Parameters",
            "Update",
            "Val. NLL ↓",
            "Val. acc. ↑",
            "Test NLL ↓",
            "Web NLL ↓",
            "Recall pair ↑",
            "Deduction pair ↑",
            "Source tok/s",
            "Peak GiB",
        ],
    )


def records(data):
    """Write individual experiment notes only for actual runs."""
    from .completed_models import model_table
    from .compute import hardware, pace
    from .highlights import markdown_summary
    from .interpretation import overview
    from .outcomes import experiment
    from .pair_report import summary_table
    from .seed_plot import seed_markdown

    base = REPORTS / "experiments"
    items = []
    learnings = []
    for r in data["runs"]:
        if not r["validation"]:
            continue
        run = r["id"]
        p = r["validation"][-1]
        example = p["example"]
        label = f"{run} · {LABELS[r['family']]} · {LABELS[r['residual']]} · seed {r['seed']}"
        items.append(f"- [{label}]({run}/experiment.md) · [Observations]({run}/learnings.md)")
        change = p["nll"] - r["validation"][0]["nll"]
        observation = (
            f"Validation loss changed by {change:+.5f} nats per token from initialization to update "
            f"{p['step']:,}. This describes one checkpoint trajectory. A difference between residual "
            "designs needs the matched comparator."
        )
        if r["controls"]:
            observation += (
                "\n\nFrozen validation loss changes after intervention include "
                + ", ".join(f"{key} {value:+.5f}" for key, value in r["controls"].items())
                + "."
            )
        if r["swap"] is not None:
            observation += (
                f" Swapped minus matched role-gate loss was {r['swap']:+.5f} nats per masked token."
            )
        held = note = ""
        if r["stage"] == "evaluated":
            # The frozen weights, scores, prompt order and paired controls were checked before rendering.
            note, held = experiment(read(RESULTS / run / "evaluation.json"))
            observation += f"\n\n{note} [Paired controls and generation](experiment.md#held-out-evidence)"
        learnings.append(f"- [{run}]({run}/learnings.md) · {observation.splitlines()[0]} {note}".rstrip())
        directory = base / run
        save(
            directory / "learnings.md",
            f"# Observations · {label}\n\n{observation}\n\n[Evidence](../../../results/{run}/)",
        )
        detail = table(
            [
                [
                    x["step"],
                    fmt(x["nll"], 5),
                    fmt(x["ppl"], 3),
                    pct(x["accuracy"]),
                    fmt(x["elapsed"] / 60, 2),
                ]
                for x in r["validation"]
            ],
            ["Update", "Loss", "Perplexity", "Token accuracy", "Elapsed min"],
        )
        artifact = (
            f"[Full checkpoint artifacts]({HUB}/tree/main/checkpoints/{run})"
            if r["stage"] in ("trained", "evaluated")
            else "Final weights pending"
        )
        if (RESULTS / run / "integrity.json").exists():
            artifact += (
                f" · [Recomputed validation and update counts](../../../results/{run}/integrity.json)"
            )
        if "replay_exact" in r:
            result = "exact match" if r["replay_exact"] else "check mismatch"
            artifact += f" · [First-batch replay, {result}](../../../results/{run}/hub-replay.json)"
            if r["replay_exact"] and (RESULTS / "browser-chat.json").exists():
                artifact += f" · [Chat with {run}]({PAGES}chat.html?run={run})"
        text = f"""# {label}

Status **{r["stage"]}** · [{data["sizes"][r["residual"]]:,} parameters](../../parameters.md) · [Machine record](../../../results/{run}/) · [Settings](../../architecture.md) · [Analysis rules](../../preregistration.md).

{observation}

The microbatch contains {r["micro"]} windows, accumulated {64 // r["micro"]} times. A shared learning rate and backbone isolate the assigned residual design as far as the different parameter counts allow. This is a fixed recipe, with no search over these scores. The [methods review](../../standardized-methods-review.md) explains the objectives.

{detail}

## Validation example

The generated continuation is sampled without reference answers. Its tokens can differ from the most likely teacher-forced predictions used to calculate accuracy.

**Prefix** {html.escape(example["prompt"])}

**Sample** {html.escape(example["output"])}

**Reference** {html.escape(example["reference"])}

{artifact} · [Experiment index](../experiments.md).
"""
        save(directory / "experiment.md", text + ("\n" + held if held else ""))
    common = "Loss is the mean negative log probability of the hidden reference tokens. A pair counts as correct only when both answers follow the changed fact. A dash means unmeasured."
    save(
        base / "experiments.md",
        "# Experiment index\n\n"
        + data.get("completed_models", {}).get("status", "")
        + "\n\n"
        + overview(data)
        + seed_markdown(data, "../../", "../")
        + "\n\n"
        + summary_table(data, "../")
        + "\n\n"
        + model_table(data, "../")
        + "\n\n"
        + markdown_summary(data["highlights"], "../", data["analysis"])
        + "\n\n"
        + pace(data)
        + "\n\n"
        + hardware(data)
        + "\n\n"
        + common
        + "\n\n"
        + results_table(data)
        + "\n\n"
        + ("\n".join(items) or "No study weights have been trained.")
        + "\n\n[Eight core combinations](../combinations.md) · [Schedule](../runs.md) · [Hyperparameters and objectives](../architecture.md) · [Data](../../results/data/manifest.json)",
    )
    save(
        base / "learnings.md",
        "# Research observations\n\n[Earlier work](../literature-review.md) establishes the residual mechanisms individually. The [design review](../reviews/01-design.md) identifies hidden-state leakage and conditional uncertainty. The local trainer needs the [pre-1.0 Tokenizers API](https://github.com/huggingface/tokenizers/issues/2526) and explicit UTF-8 bytes for comparison hashes. The tokenizer uses the referenced release in the lock file.\n\n"
        + (
            "## Lessons across experiments\n\n"
            + overview(data)
            + seed_markdown(data, "../../", "../")
            + "\n\nThe [matched test comparisons](../endpoints.md#paired-effects) separate gains over standard residuals "
            "from gains over mHC alone. The [fixed-weight interventions](../interventions.md) ask a different "
            "question about removing a path after learning. The [held-out review](../reviews/36-held-out-evidence.md) "
            "examines ranking reversals, unequal target counts, transfer and question shortcuts. "
            "The [archive recovery](../amendments.md#preserving-context-removed-prompts-during-evaluation) shows "
            "why keeping independent prompt logs matters. See [browser replies](../browser-chat.md) for a separate "
            "check of the interactive sampler.\n\n## Observations by run\n\n"
            if data.get("evaluated")
            else ""
        )
        + ("\n".join(learnings) or "There are no measured checkpoint comparisons yet."),
    )


def generate():
    """Regenerate the public site, auditable research records, README and paper from the same data."""
    from .brief import brief, outlook
    from .browser_report import publish as publish_chat
    from .combinations import markdown, publish_table
    from .comparisons import diagnostics, validation_report, validation_table
    from .completed_models import model_table
    from .compute import cost_table, hardware, pace
    from .denoising_art import draw
    from .endpoints import publish_endpoints
    from .exposure import publish_exposure
    from .highlights import markdown_summary
    from .inference_resources import summary as inference_summary
    from .interpretation import overview as answer
    from .monitoring import capture
    from .pair_report import summary_table
    from .paired_animation import draw_pair
    from .parameters import publish as publish_parameters
    from .probe_check import publish_structure
    from .publication import render
    from .seed_plot import seed_markdown

    capture()
    data = inventory()
    publish_parameters(data)
    data["browser_checks"] = publish_chat()
    publish_table(ROOT)
    validation_report(data)
    diagnostics(data)
    publish_endpoints(data)
    data["target_overlap"] = publish_exposure()
    publish_structure()
    draw()
    draw_pair()
    figures(data)
    render(data)
    records(data)
    short = schedule_note(data)
    at_a_glance = brief(data)
    update = "\n\n".join(
        [
            summary_table(data, ""),
            at_a_glance + seed_markdown(data, "../", ""),
            model_table(data, ""),
            markdown_summary(data["highlights"], "", data["analysis"]),
            pace(data),
            summary(data, ""),
        ]
    )
    # Keep the original allowances and ordered schedule intact below the changing summary.
    path = REPORTS / "runs.md"
    marker = "<!-- original matrix -->"
    _, original = path.read_text(encoding="utf-8").split(marker, 1)
    save(path, f"# Single run matrix\n\n{update}\n\n{hardware(data)}\n\n{marker}{original}")
    intro = (ROOT / "templates/overview.md").read_text(encoding="utf-8")
    top = f"""## Evidence and figures

{short}

[Interactive explorer]({PAGES}) · [Paper](reports/paper.pdf) · [All experiments](reports/experiments/experiments.md) · [Data inventory](results/data/manifest.json)

[Plot the paired differences]({PAGES}#effects) · [Seed estimates and 95% document intervals](reports/validation-effects.md) · [First matched review](reports/reviews/10-T37.md)

![Masked diffusion validation comparisons with matched seeds and paired document intervals](docs/figures/effects.png)

[Same prompt across checkpoints](reports/validation.md) · [Intervention effects and intervals](reports/interventions.md) · [Held-out scores, paired effects, reasoning and generation](reports/endpoints.md)

{results_table(data)}

![Study summary and evidence](docs/figures/social.png)

[Full-size conference poster](docs/figures/poster.png) · [Interactive residual paths]({PAGES}#design)

![The study from screening through paired scoring](docs/figures/pipeline.svg)

![Dashboard screenshot](docs/figures/dashboard.png)

[Validation loss by source tokens](docs/figures/nll-tokens.svg) · [Loss by elapsed minutes](docs/figures/nll-minutes.svg) · [Token accuracy](docs/figures/accuracy-tokens.svg)

"""
    if any(row["validation"] for row in data["runs"]):
        top += "![Validation learning curves](docs/figures/nll-tokens.svg)\n\n"
        top += "[Matched validation inputs, samples and references](reports/experiments/experiments.md)\n"
    if data["trained"]:
        top += "\n![Measured training throughput and peak tensor allocation](docs/figures/training-efficiency.svg)\n\n"
    time_note = (
        "Train h left uses observed rates for unfinished runs. The other estimates retain the original "
        "timing scenario. Completed runs have a dash in the remaining-time column. "
        "¹ The last two columns give measured minutes and hours. Training includes validation and "
        "checkpointing. Evaluation includes scoring, controls and generation after model loading. "
        "Both exclude publication gaps and discarded work. The estimates use the planned allowances "
        "and locked training tier. See [measurements](reports/progress.md) for GPU, CPU and RAM. "
        "A dash indicates missing evidence. See [evaluation codes](reports/runs.md#extra-checks)."
    )
    lead = "\n\n".join(
        [
            model_table(data),
            markdown_summary(data["highlights"], analysis=data["analysis"]),
            validation_table(data),
            pace(data),
            summary(data),
        ]
    )
    headline = answer(data)
    overview = (
        intro.replace("{{SIZES}}", span(data["sizes"]))
        .replace("{{PAIRWISE}}", summary_table(data))
        .replace("{{TRAINED}}", "x" if data["trained"] == len(included(data["runs"])) else " ")
        .replace("{{EVALUATED}}", "x" if data["evaluated"] == len(included(data["runs"])) else " ")
        .replace(
            "{{OVERVIEW}}",
            at_a_glance
            + (
                f"\n\n**[What we found](reports/endpoints.md#paired-effects)** · {headline}"
                + seed_markdown(data)
                if headline
                else ""
            ),
        )
        .replace("{{HARDWARE}}", hardware(data))
        .replace("{{STATUS}}", top)
        .replace("<!-- combinations -->", lead + "\n\n<!-- combinations -->")
    )
    overview += (
        """\n## Running the study

Follow the [reproduction guide](docs/guide.md) for setup, checkpoint recovery, local monitoring, testing and publication. Use `uv run reslab render` to rebuild all evidence views. Running the dashboard locally with `uv run reslab serve` shows live examples and telemetry on [localhost](http://127.0.0.1:8765/). The public website uses the latest published snapshot.

## Ordered run matrix

"""
        + time_note
        + "\n\n"
        + matrix(data)
    )
    save(ROOT / "README.md", overview)
    resources = table(
        [
            [
                r["id"],
                r["stage"],
                fmt(r["wall_hours"], 3),
                fmt(r["hours"], 3),
                fmt(r["tps"], 0),
                fmt(r["gpu"], 1),
                fmt(r["vram"], 2),
                fmt(r["reserved"], 2),
                fmt(r["device"], 2),
                fmt(r["cpu"], 2),
                fmt(r["ram"], 2),
                fmt(r["host_ram"], 2),
                fmt(data["budget"]["watt_hours"].get(r["id"]), 2),
                fmt(r["temperature"], 0),
                fmt(r["power"], 1),
                fmt(r["intervention_seconds"], 1),
                fmt(r["eval_seconds"], 1),
            ]
            for r in data["runs"]
        ],
        [
            "Run",
            "Status",
            "Wall h",
            "Active h",
            "Tok/s",
            "GPU %",
            "Peak allocated GiB",
            "Reserved GiB",
            "Device GiB",
            "CPU cores",
            "Peak RSS GiB",
            "System RAM GiB",
            "GPU Wh",
            "Peak °C",
            "Mean W",
            "Controls s",
            "Final eval s",
        ],
    )
    active = included(data["runs"])
    remaining = sum(r["projected_min"] for r in active if r["stage"] not in ("trained", "evaluated"))
    remaining += sum(float(r["eval_minutes"]) for r in active if r["stage"] != "evaluated")
    train_min, eval_min = forecast(data)
    finished = [r for r in data["runs"] if r["stage"] in ("trained", "evaluated")]
    work = (
        table(
            [
                [
                    r["id"],
                    f"{r['parameters']:,}",
                    r["step"] * 8192,
                    r["processed"],
                    r["targets"],
                    fmt(r["tps_seconds"] / 60, 2),
                    fmt(60 * r["hours"], 2),
                    fmt(60 * r["wall_hours"], 2),
                ]
                for r in finished
            ],
            [
                "Run",
                "Parameters",
                "Source tokens",
                "Processed tokens",
                "Prediction targets",
                "Update min",
                "Active min",
                "Wall min",
            ],
        )
        if finished
        else "No training run has reached its scheduled endpoint."
    )
    progress = f"""# Research progress

Snapshot {data["utc"]}. [Local monitor](http://127.0.0.1:8765/) · [Published explorer]({PAGES})

The [first analysis](../results/first-wave/analysis.json) was available before the researcher requested [all remaining runs](amendments.md#completing-the-registered-matrix-after-seeing-test-scores). The same panels are reused. The joint estimate is conditional on the trained checkpoints.

{update}

## Scheduling assumptions

{short.replace("](results/", "](../results/")}

Using observed active time for completed runs of the same family and residual design when available, the remaining training estimate is **{train_min:.1f} minutes ({train_min / 60:.2f} h)**. Other rows retain the pilot estimate. This scales partial rows by their remaining update fraction. Add a separate allowance of {eval_min:.1f} minutes ({eval_min / 60:.2f} h) for evaluations still pending. Publication, restarts and review take additional time. No run count or token budget is changed by this estimate.

The sum of planning allowances for unfinished training and evaluations is {remaining:.1f} minutes ({remaining / 60:.2f} hours), excluding shared work. This is a scenario, with complete allowances retained for partially finished rows. {"The runner proceeds after checkpoint and publication checks." if remaining else "All registered runs are complete. There is no scheduled wait or further training."} The local dashboard refreshes every four seconds.

One local GPU. Cloud rental is $0. Electricity and network costs are unmeasured. Device activity, memory, temperature and power include other processes. Allocation measures live tensors and reservation includes the PyTorch cache. Memory columns are measured peaks. CPU reports process-tree logical cores. RSS is resident system memory. See [method notes](standardized-methods-review.md) and [raw records](../results/).

{outlook(data)}## Processed examples and elapsed time

Update time covers synchronized optimizer steps. Active time includes validation and checkpoint intervals on the retained trajectory. Wall time runs from the initial training state to final weight export, including interruptions. It excludes initial construction, final archiving, diagnostics and publication. Block diffusion processes clean and noisy copies of the same source. Only corrupted positions supply diffusion targets. See [interruption records](amendments.md).

{work}

## Resources per run

{cost_table(data)}System RAM covers all processes. GPU Wh estimates whole-device energy during synchronized optimizer updates. [Time and energy calculations](compute.md) separate partial runs from completed ones.

{resources}

{inference_summary(data)}

[Timings and hardware for each reveal rule and batch size](compute.md#generation-by-policy-and-batch-size)

[Ordered training and evaluation matrix](../README.md#ordered-run-matrix) · [Original timing assumptions](runs.md) · [Study ledger](experiments/experiments.md)
"""
    save(REPORTS / "progress.md", progress)
    save(
        REPORTS / "summary.md",
        "# Study summary\n\n"
        + update
        + "\n\n"
        + short.replace("](results/", "](../results/")
        + "\n\n"
        + markdown()
        + "\n\n"
        + validation_table(data)
        + "\n\n"
        + hardware(data)
        + "\n\n[Matched examples](validation.md) · [Validation control intervals](interventions.md) · [All held-out outcomes](endpoints.md)"
        + "\n\n## Current measurements\n\n"
        + results_table(data)
        + "\n\n[Paper](paper.pdf) · [Hypotheses and limits](preregistration.md) · [Evidence](../results/)",
    )
    return data
