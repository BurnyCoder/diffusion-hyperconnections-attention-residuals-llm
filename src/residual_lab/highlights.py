"""Write the same dated progress and evidence summary into every edition.

Only the paired comparisons in validation_effects.py describe monitoring data.
The preregistered verdict comes separately from the held-out analysis in reports.inventory.
"""

from .art import LABELS
from .comparisons import grouped
from .evaluation_time import timing_text
from .interpretation import matched_answer, practical_size
from .scope import included
from .validation_effects import signed

FAMILIES = {"masked": "Masked diffusion", "block": "Block diffusion", "ar": "Autoregression"}


def takeaway(data, effects):
    """Translate the baseline comparison, keeping speed and quality on the same matched runs."""
    gain = effects.get("masked.G")
    if not gain:
        return ""
    groups = grouped(data)
    pairs = [groups[str(seed), "masked"] for seed in gain["by_seed"]]
    outcome = "lower" if gain["mean"] > 0 else "higher"
    if gain["mean"] == 0:
        outcome = "equal"
    lines = [
        f"On {seed_label(gain)}, the masked hybrid had {outcome} average loss "
        "on the reference continuations compared with the standard masked model."
    ]
    if gain["ci"][0] <= 0 <= gain["ci"][1]:
        lines.append("The direction of that difference is uncertain.")
    if all(g[name].get("tps_seconds") for g in pairs for name in ("hybrid", "standard")):
        ratio = sum(g["standard"]["tps_seconds"] for g in pairs) / sum(
            g["hybrid"]["tps_seconds"] for g in pairs
        )
        lines.append(
            f"It processed {100 * ratio:.0f}% as many source tokens per second as that baseline during training updates."
        )
    mhc = effects.get("masked.M-J")
    if mhc and mhc["ci"][0] <= 0 <= mhc["ci"][1]:
        lines.append("Whether it improved on mHC alone remains unclear.")
    interaction = effects.get("masked.S")
    if interaction and interaction["by_seed"].keys() == gain["by_seed"].keys():
        if interaction["ci"][1] < 0:
            lines.append("The combined gain fell short of adding the two separate gains.")
        elif interaction["ci"][0] > 0:
            lines.append("The combined gain exceeded the sum of the two separate gains.")
    return " ".join(lines)


def seed_label(item):
    """Report the actual matched seeds when later runs have finished only some comparisons."""
    seeds = list(map(str, item["by_seed"]))
    return ("seed " if len(seeds) == 1 else "seeds ") + ", ".join(seeds)


def opposite_signs(item):
    """Compare unrounded matched seed effects. A tie alone cannot reverse the direction."""
    values = item["by_seed"].values()
    return min(values) < 0 < max(values)


def difference(item, reverse=False):
    """Give the interval for the direction described in words, reversing both bounds if needed."""
    lo, hi = item["ci"]
    if reverse:
        lo, hi = -hi, -lo
    return f"{abs(item['mean']):.5f} ({signed(lo)} to {signed(hi)})"


def family_findings(effects):
    """Always show the same comparators, even when the hybrid loses or the interval covers zero."""
    rows = []
    for family, label in FAMILIES.items():
        by_seeds = {}
        for term, name in (
            ("G", "standard residuals"),
            ("M-J", "mHC alone"),
            ("A-J", "AttnRes alone"),
            ("J-MSAR", "MSAR"),
            ("S", "the sum"),
        ):
            item = effects.get(f"{family}.{term}")
            if not item:
                continue
            value = item["mean"]
            if term == "S":
                verb = "exceeded" if value > 0 else "fell short of"
                phrase = (
                    f"The joint gain {verb} the sum of the separate gains by {difference(item, value < 0)}."
                )
                if value == 0:
                    phrase = f"The joint gain matched the sum of the separate gains (difference {difference(item)})."
                if opposite_signs(item):
                    phrase += " The interaction changed sign across seeds."
            else:
                # The stored J-MSAR difference has the opposite orientation to G, M-J and A-J.
                gain = -value if term == "J-MSAR" else value
                direction = "lower" if gain > 0 else "higher"
                phrase = f"{difference(item, value < 0)} {direction} than {name}"
                if gain == 0:
                    phrase = f"equal to {name} (difference {difference(item)})"
                if opposite_signs(item):
                    phrase += " (ranking changed across seeds)"
            by_seeds.setdefault(seed_label(item), []).append((term, phrase))
        sentences = []
        for seeds, parts in by_seeds.items():
            comparisons = [phrase for term, phrase in parts if term != "S"]
            if comparisons:
                body = (
                    ", ".join(comparisons[:-1]) + " and " + comparisons[-1]
                    if len(comparisons) > 1
                    else comparisons[0]
                )
                sentences.append(f"For {seeds}, mean hybrid loss was {body}.")
            for term, phrase in parts:
                if term == "S":
                    sentences.append(
                        phrase if comparisons else f"For {seeds}, {phrase[0].lower()}{phrase[1:]}"
                    )
        if sentences:
            rows.append([label, " ".join(sentences)])
    return rows


def findings(effects):
    """Describe monitored validation alone. Its additional comparisons are exploratory."""
    rows = family_findings(effects)
    single = []
    for family, label in FAMILIES.items():
        if item := effects.get(f"{family}.B-A"):
            lo, hi = item["ci"]
            note = " (changed sign across seeds)" if opposite_signs(item) else ""
            single.append(
                f"{label} ({seed_label(item)}) {signed(item['mean'])} ({signed(lo)} to {signed(hi)}){note}"
            )
    if single:
        rows.append(
            [
                "AttnRes alone",
                "Standard loss minus AttnRes loss on validation. Positive favors AttnRes. "
                + ". ".join(single)
                + ".",
            ]
        )
    for key, title, comparison in (
        ("D", "Gain by objective", "masked gain minus the autoregressive gain"),
        ("block_D", "Block comparison", "block gain minus the autoregressive gain"),
        ("three_way", "Three-way interaction", "masked interaction minus the autoregressive interaction"),
        ("block_three_way", "Block interaction", "block interaction minus the autoregressive interaction"),
    ):
        if not (item := effects.get(key)):
            continue
        lo, hi = item["ci"]
        direction = (
            "The direction is uncertain."
            if lo <= 0 <= hi
            else (
                "The document interval is above zero." if lo > 0 else "The document interval is below zero."
            )
        )
        if opposite_signs(item):
            direction += " The difference changed sign across seeds."
        rows.append(
            [
                title,
                f"On {seed_label(item)}, the {comparison} was "
                f"{signed(item['mean'])} ({signed(lo)} to {signed(hi)}) on validation. "
                f"{direction}",
            ]
        )
    return rows


def held_out_findings(analysis):
    """Keep the test and web panels separate. Compare rankings only within identical seed sets."""
    test, web = analysis.get("test", {}), analysis.get("transfer", {})
    rows = []
    if stories := family_findings(test):
        rows.append(
            [
                "Test · How to read the results",
                "Lower loss in nats per token means more probability on the real continuation. "
                "The next comparisons use held-out TinyStories. Parentheses give paired 95% document "
                "intervals at fixed weights. A range spanning zero leaves the direction uncertain. "
                "Check the seeds for each comparison. Secondary intervals are descriptive.",
            ]
        )
        rows.extend([f"Test · {label}", text] for label, text in stories)
    interactions = []
    for key, name in (("three_way", "masked diffusion"), ("block_three_way", "block diffusion")):
        if not (item := test.get(key)):
            continue
        lo, hi = item["ci"]
        direction = " The direction is uncertain." if lo <= 0 <= hi else ""
        interactions.append(
            f"On {seed_label(item)}, {name} minus autoregression was {signed(item['mean'])} "
            f"({signed(lo)} to {signed(hi)}).{direction}"
        )
    if interactions:
        rows.append(
            [
                "Test · Interaction",
                "Subtract the separate gains from the joint gain in each family, then compare "
                "these differences. A negative value means less gain beyond addition for diffusion. "
                + " ".join(interactions),
            ]
        )
    transfer = []
    for family, label in FAMILIES.items():
        matched = {}
        for term, name in (
            ("G", "standard − hybrid"),
            ("M-J", "mHC − hybrid"),
            ("A-J", "AttnRes − hybrid"),
            ("J-MSAR", "hybrid − MSAR"),
        ):
            key = f"{family}.{term}"
            if not (item := web.get(key)):
                continue
            story = test.get(key)
            same = story and set(map(str, story["by_seed"])) == set(map(str, item["by_seed"]))
            flip = same and item["mean"] * story["mean"] < 0
            detail = " (mean ranking reversed from stories)" if flip else ""
            if opposite_signs(item):
                detail += " (ranking changed across seeds)"
            matched.setdefault(seed_label(item), []).append(f"{name} {signed(item['mean'])}{detail}")
        for seeds, pieces in matched.items():
            transfer.append(f"{label} ({seeds}), " + ", ".join(pieces) + ".")
    if transfer:
        rows.append(["Test · FineWeb-Edu", "Positive favors the second design. " + " ".join(transfer)])
    return rows


def secondary_findings(records):
    """Describe every available checkpoint and the same benchmark settings, including losses."""
    if not records:
        return []

    def span(field):
        scores = [r[field] for r in records]
        lo, hi = min(scores), max(scores)
        return f"{lo:.1%} to {hi:.1%}" if lo != hi else f"{lo:.1%}"

    probes = (
        f"Across {len(records)} evaluated models, both answers were correct for {span('recall')} "
        f"of recall pairs. On two-fact questions, models scored {span('location')} when just one "
        f"candidate location appeared and {span('container')} when both appeared. "
        f"The pooled deduction controls scored {span('coin')} with independent guesses and "
        f"{span('removed')} with the decisive fact hidden. Mentioning only the correct candidate "
        "allows a shortcut. These prompts cannot establish general reasoning ability."
    )
    rows = [["Test · Fact changes", probes]]
    grouped = [r for r in records if "speed" in r]
    if grouped:
        speeds = [r["speed"] for r in grouped]
        delta = [r["penalty"] for r in grouped]
        rates = f"{min(speeds):.2f}× to {max(speeds):.2f}×" if len(grouped) > 1 else f"{speeds[0]:.2f}×"
        cost = f"{signed(min(delta))} to {signed(max(delta))}" if len(grouped) > 1 else signed(delta[0])
        rows.append(
            [
                "Test · Faster generation" if min(speeds) > 1 else "Test · Generation",
                f"At batch size one, revealing four high-confidence positions per pass produced {rates} "
                "as many tokens per second as revealing one. Reference loss rose for "
                f"{sum(x > 0 for x in delta)} of {len(grouped)} diffusion models "
                f"(change {cost} nats per token on the fixed timing subset). "
                "The main score always reveals one position at a time from left to right.",
            ]
        )
    return rows


def description(row):
    """Expand stable IDs so a reader can identify the objective, residual method and seed."""
    return f"{row['id']} ({FAMILIES[row['family']].lower()}, {LABELS[row['residual']]}, seed {row['seed']})"


def hardware_summary(row):
    """Keep process and device totals separate. Missing readings must never become zeros."""
    if any(row.get(k) is None for k in ("gpu", "cpu", "vram", "device", "ram", "host_ram")):
        return ""
    return (
        f" Updates averaged {row['gpu']:.1f}% GPU use and {row['cpu']:.2f} CPU cores. "
        f"Peaks in GiB were {row['vram']:.2f} for GPU tensors, {row['device']:.2f} for the whole GPU, "
        f"{row['ram']:.2f} for process RAM and {row['host_ram']:.2f} for system RAM."
    )


def highlights(data, effects, budget):
    """Keep live updates distinct from saved progress and partial checkpoints out of comparisons."""
    active = included(data["runs"])
    total = len(active)
    postponed = len(data["runs"]) - total
    complete = [r for r in active if r["stage"] in ("trained", "evaluated")]
    checks = sum(r.get("intervention_seconds") is not None for r in complete)
    progress = (
        f"{len(complete)} of {total} active runs trained, {checks} checked, "
        f"{data['evaluated']} of {total} held-out evaluations complete."
    )
    active_total = budget.get("active_total", budget["total"])
    if active_total:
        progress += f" Saved {budget['updates']:,} of {active_total:,} updates ({100 * budget['updates'] / active_total:.2f}%)."
    if postponed:
        progress += (
            f" {postponed} of the original {len(data['runs'])} runs are postponed. "
            "The researcher moved evaluation to after T24, leaving only seed 17 for the primary contrast."
        )
    if total and data["evaluated"] == total:
        progress += " The active queue is complete. No further runs are scheduled."
    if not postponed and data["evaluated"]:
        progress += " The continuation reuses the first test panels after scores became public."
    rows = [[data["utc"][:16].replace("T", " ") + " UTC", progress]]
    evaluated = [r for r in complete if r["stage"] == "evaluated"]
    if evaluated:
        recent = evaluated[-1]
        if answer := matched_answer(data):
            rows.append(["Test · In plain language", answer])
        rows.append(["Held-out question", data["conclusion"]])
        if primary := data.get("analysis", {}).get("test", {}).get("D"):
            rows.append(["Test · Size of the difference", practical_size(primary)])
        rows.extend(held_out_findings(data.get("analysis", {})))
        rows.extend(secondary_findings(data.get("secondary", [])))
        rows.append(
            [
                "Latest held-out scores",
                f"{description(recent)} reached {recent['test']:.5f} nats per token on TinyStories "
                f"and {recent['web']:.5f} on FineWeb-Edu. Both answers were correct for "
                f"{100 * recent['recall']:.1f}% of recall pairs and {100 * recent['deduction']:.1f}% of deduction pairs.",
            ]
        )
    if plain := takeaway(data, effects):
        rows.append(["What we see on validation", plain])
    replays = [r["replay_exact"] for r in complete if "replay_exact" in r]
    if replays:
        rows.append(
            [
                "Published weights",
                f"Replayed {len(replays)} of {len(complete)} trained checkpoints from Hugging Face. "
                f"First-batch validation scores, top predictions and sampled text matched exactly for "
                f"{sum(replays)} of {len(replays)} replays.",
            ]
        )
    if note := data.get("browser_checks"):
        rows.append(["Browser verification", note])
    if note := data.get("target_overlap"):
        rows.append(["Training overlap", note])
    pending = [r for r in active if r["stage"] not in ("trained", "evaluated")]
    if pending:
        r = pending[0]
        work = description(r)
        if r["step"] is not None:
            work += f" has {r['step']:,} saved updates"
            if r["validation"]:
                latest = r["validation"][-1]
                work += (
                    f". At update {latest['step']:,}, validation loss was {latest['nll']:.5f} "
                    f"and token accuracy was {100 * latest['accuracy']:.2f}%"
                )
        if r["id"] in budget["hours_left"]:
            work += f". Estimated training left for this run is {60 * budget['hours_left'][r['id']]:.1f} minutes"
        work += "." + hardware_summary(r)
        if len(pending) > 1:
            work += f" Next in order is {description(pending[1])}."
        rows.append(["First unfinished training run", work])
    elif data["evaluated"] < total:
        remaining = next(r for r in complete if r["stage"] != "evaluated")
        rows.append(
            [
                "First pending evaluation",
                description(remaining) + f". {total - data['evaluated']} evaluations left.",
            ]
        )
    if complete:
        r = complete[-1]
        point = r["validation"][-1]
        last = (
            f"{description(r)} reached {point['nll']:.5f} validation loss and "
            f"{100 * point['accuracy']:.2f}% token accuracy in {60 * r['hours']:.1f} active minutes."
        )
        rows.append(["Last completed training", last + hardware_summary(r)])
    cost = f"{budget['active']:.2f} active hours across completed runs. Local GPU, $0 cloud rental."
    if budget["kwh"] is not None:
        cost += f" GPU energy during completed runs’ updates was about {budget['kwh']:.3f} kWh."
    if budget["partial_kwh"] is not None:
        cost += f" Partial runs add about {budget['partial_kwh']:.3f} kWh through their saved steps."
    if pending and budget.get("forecast_kwh") is not None:
        cost += f" Matched runs suggest about {budget['forecast_kwh']:.3f} kWh for remaining updates."
    if info := data.get("inference"):
        cost += f" Timed generation took {info['seconds'] / 60:.2f} min within the evaluations"
        if info["wh"] is not None:
            cost += f" and used an estimated {info['wh']:.2f} GPU Wh"
        cost += ". This excludes scoring and warmups."
    rows.append(["Time and cost", cost])
    if duration := timing_text(budget.get("evaluation_timing")):
        rows.append(["Held-out timing", duration])
    timing = []
    if pending:
        timing.append(f"About {budget['remaining']:.1f} h of active training remain.")
        if round(budget["pilot_fallback"], 1) != round(budget["remaining"], 1):
            timing.append(
                f"Using pilot estimates for unmeasured designs gives {budget['pilot_fallback']:.1f} h."
            )
        if budget.get("median_gap") is not None and len(pending) > 1:
            timing.append(
                f"Including the median {budget['median_gap']:.1f} min between runs gives about "
                f"{budget['queue_hours']:.1f} h to the last training export."
            )
    if budget["evaluation"]:
        timing.append(
            f"The original evaluation allowance is {budget['evaluation']:.1f} h. Do not add it to the matched forecast. Final review takes additional time."
        )
    if timing:
        rows.append(["Time remaining", " ".join(timing)])
    if not evaluated:
        rows.append(["Held-out question", data["conclusion"]])
    matched = findings(effects)
    if matched:
        rows.append(
            [
                "How to read validation",
                "Lower loss in nats per token is better. Parentheses give paired 95% intervals across "
                "repeatedly monitored stories. An interval spanning zero leaves the direction uncertain. "
                "These intervals exclude retraining uncertainty.",
            ]
        )
        rows.extend(matched)
    return rows


def markdown_summary(rows, reports="reports/", analysis=None):
    """Keep the text synchronized and route evidence links relative to each publication."""
    from .outcomes import panel_markdown

    text = "\n\n".join(f"**{label}** · {statement}" for label, statement in rows)
    refs = " · ".join(
        f"[{label}]({reports}{filename}.md)"
        for label, filename in [
            ("Progress and hardware", "progress"),
            ("Model sizes", "parameters"),
            ("Time assumptions", "compute"),
            ("Paired validation scores", "validation-effects"),
            ("All held-out results", "endpoints"),
            ("Training overlap", "training-exposure"),
            ("Browser verification", "browser-chat"),
            ("Evaluation amendment", "amendments"),
            ("First held-out review", "reviews/36-held-out-evidence"),
            ("Completed matrix review", "reviews/38-completed-matrix"),
            ("Independent audit", "reviews/42-independent-audit"),
            ("Audit sensitivity tables", "audit-sensitivity"),
        ]
    )
    return f"## Progress and key results\n\n{text}\n\n{refs}" + panel_markdown(analysis or {}, reports)
