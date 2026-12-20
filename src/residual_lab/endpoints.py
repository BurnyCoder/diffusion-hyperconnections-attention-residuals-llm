"""Report conditioning, uncertainty and generation costs for every sealed evaluation."""

import math

from .context import RESULTS, STUDY, read
from .reports import REPORTS, fmt, pct, save, table
from .scope import manifest

SPLITS = {"test": "TinyStories", "transfer": "FineWeb-Edu", "transfer_ascii": "FineWeb-Edu · ASCII"}
RULES = {"left": "Left to right", "confidence1": "Confidence × 1", "confidence4": "Confidence × 4"}


def validate_evaluation(e, expected, family):
    """Refuse mixed checkpoint results, missing controls and silently shortened panels."""
    if e["checkpoint"] != expected:
        raise ValueError("Mixed weights in the evaluation")
    for split in ("test", "transfer"):
        panel = e[split]
        values = panel["per_document"]
        if (
            not values
            or len(values) != panel["windows"]
            or not math.isclose(math.fsum(values) / len(values), panel["nll"])
        ):
            raise ValueError(f"Unmatched {split} losses")
    required = {"left"} if family == "ar" else set(RULES)
    if set(e["policies"]) != required:
        raise ValueError("Incomplete likelihood policies")
    jobs = [(v["rule"], v["batch"]) for v in e["generation"]]
    if sorted(jobs) != sorted((k, b) for k in required for b in (1, 8)):
        raise ValueError("Incomplete generation timing")
    tasks = {
        f"{kind}.{control}"
        for kind in ("recall", "deduction", "deduction_location", "deduction_container")
        for control in ("intact", "removed", "coin")
    }
    if set(e["reasoning"]) != tasks:
        raise ValueError("Missing reasoning baseline or control")
    for task, result in e["reasoning"].items():
        if result["both"] > result["individual"] or (task.endswith(".removed") and result["both"] != 0):
            raise ValueError(f"Inconsistent paired accuracy for {task}")


def ci(values, format_value=fmt):
    """Use a separate interval for each metric, retaining its original scale."""
    return " to ".join(format_value(x) for x in values)


def sections(evaluations, analysis):
    """Format every endpoint from frozen evidence, including zero scores and negative effects."""
    intro = [
        "# Held-out language modeling, reasoning and generation",
        "The [first freeze](../results/frozen-checkpoints.json) covers the ordered set through T24. "
        "The [remaining runs](amendments.md#completing-the-registered-matrix-after-seeing-test-scores) "
        "reuse the same panels after the first results became known. Only matched seeds enter each contrast. "
        "The [registered continuation metric](preregistration.md#primary-endpoint) averages the negative natural log probability of each reference token. "
        "Lower loss and perplexity are better. Higher accuracy and generated tokens per second are better. "
        "All 95% intervals condition on the trained checkpoints. Whole documents or complete question pairs are the resampling units.",
    ]
    if not evaluations:
        return "\n\n".join(
            intro
            + [
                "All held-out scores are pending. [Validation](validation.md) and [training costs](progress.md) are reported separately."
            ]
        )
    story, reasoning, speeds = [], [], []
    for name, e in evaluations:
        tag = f"[{name}](../results/{name}/evaluation.json)"
        for split in ("test", "transfer"):
            p = e[split]
            story.append(
                [
                    tag,
                    SPLITS[split],
                    p["windows"],
                    fmt(p["nll"], 5),
                    ci(p["ci"]),
                    fmt(p["ppl"]),
                    pct(p["accuracy"]),
                ]
            )
            if split == "transfer" and "ascii_nll" in p:
                story.append(
                    [
                        tag,
                        SPLITS["transfer_ascii"],
                        p["ascii_n"],
                        fmt(p["ascii_nll"], 5),
                        ci(p["ascii_ci"]),
                        fmt(math.exp(p["ascii_nll"])),
                        "—",
                    ]
                )
        for task, m in e["reasoning"].items():
            kind, control = task.split(".")
            reasoning.append(
                [
                    tag,
                    kind,
                    control,
                    m["pairs"],
                    pct(m["individual"]),
                    ci(m["individual_ci"], pct),
                    pct(m["both"]),
                    ci(m["both_ci"], pct),
                ]
            )
        for timing in e["generation"]:
            p = e["policies"][timing["rule"]]
            res = timing["resources"]
            speeds.append(
                [
                    tag,
                    RULES[timing["rule"]],
                    timing["batch"],
                    p["windows"],
                    fmt(p["nll"], 5),
                    ci(p["ci"]),
                    timing["samples"],
                    fmt(timing["p50_batch_s"] * 1000, 1),
                    fmt(timing["p90_batch_s"] * 1000, 1),
                    fmt(timing["tokens_per_second"], 1),
                    pct(timing["repeat4"]),
                    fmt(res["allocated_gib"], 3),
                    fmt(res["reserved_gib"], 3),
                ]
            )
    parts = intro + [
        "## Language modeling",
        "Each document supplies one continuation. Accuracy uses the most probable token at each teacher-forced step. "
        "The ASCII sensitivity analysis reports only losses, intervals and perplexity. It is a subset of the web panel.",
        table(story, ["Run", "Panel", "Documents", "Loss", "95% interval", "Perplexity", "Accuracy"]),
        "## Paired effects",
        "Use standard B, mHC M, AttnRes A and hybrid J. G = B − J. S = M + A − B − J measures gain above addition. "
        "D subtracts AR gain from masked gain. The three-way contrast subtracts AR S from masked S. "
        "J−MSAR and A−MSAR favor MSAR when positive. The MSAR difference compares J−MSAR in masked and AR models. "
        "The block prefix substitutes block diffusion for masked diffusion. Missing seeds are never imputed. "
        "The primary decision applies to TinyStories D alone. Secondary comparisons are descriptive.",
        "For each contrast average matching document differences across available seeds, then resample the documents. "
        "The sample standard deviation and range instead describe variation across observed training seeds. "
        "[Contrast definitions](../src/residual_lab/analysis.py) · [Estimates](../results/analysis.json)",
    ]
    for split, values in analysis.items():
        if not values:
            continue
        rows = []
        for key, v in values.items():
            items = {int(k): x for k, x in v["by_seed"].items()}
            rows.append(
                [
                    key,
                    v["documents"],
                    *[fmt(items.get(s), 5) for s in STUDY["seed_order"]],
                    fmt(v["mean"], 5),
                    fmt(v["sd"], 5),
                    ci(v["range"], lambda x: fmt(x, 5)),
                    ci(v["ci"], lambda x: fmt(x, 5)),
                ]
            )
        parts.extend(
            [
                f"### {SPLITS[split]}",
                table(
                    rows,
                    [
                        "Effect",
                        "Documents",
                        *map(str, STUDY["seed_order"]),
                        "Mean",
                        "SD",
                        "Seed range",
                        "95% interval",
                    ],
                ),
            ]
        )
    parts.extend(
        [
            "## Reasoning controls",
            "Recall asks for one stated fact. Deduction asks about two linked facts. The combined deduction score remains the registered measure. "
            "The additional deduction_location and deduction_container subsets separate prompts mentioning only the correct candidate from prompts mentioning both. "
            "See the [shortcut analysis](reviews/06-reasoning-cues.md). Individual accuracy counts correct prompts. "
            "Pair accuracy requires strict wins on both versions. Removed uses identical context for opposite labels. "
            "The independent fair coin has expected individual accuracy of one half and expected pair accuracy of one quarter. "
            "The coin rows show realized draws shared across checkpoints. The synthetic templates limit generalization.",
            table(
                reasoning,
                ["Run", "Task", "Condition", "Pairs", "Individual", "95% interval", "Both", "95% interval"],
            ),
            "## Generation and reveal policies",
            "Reference loss uses the same fixed subset for all policies. Samples come from untruncated categorical draws. "
            "Confidence chooses positions by highest model probability in groups of one or four. "
            "Batch latency covers the whole continuation, including prefix computation. "
            "Throughput uses the sum of synchronized durations across three full repeats, excluding warmup and logging. "
            "Repetition measures the share of four-token spans already seen in the same continuation. Memory includes live model weights.",
            table(
                speeds,
                [
                    "Run",
                    "Rule",
                    "Batch",
                    "Prefixes",
                    "Loss",
                    "95% interval",
                    "Samples",
                    "p50 ms",
                    "p90 ms",
                    "Tokens/s",
                    "Repeat",
                    "Allocated GiB",
                    "Reserved GiB",
                ],
            ),
            "[Timing protocol](preregistration.md#reasoning-and-efficiency) · [Raw scores and samples](../results/) · [Evaluation code](../src/residual_lab/evaluate.py)",
        ]
    )
    return "\n\n".join(parts)


def secondary_record(name, result):
    """Keep both deduction subsets and compare reveal policies at the same batch size."""
    pairs = result["reasoning"]
    row = dict(
        id=name,
        left_tps={
            str(j["batch"]): j["tokens_per_second"] for j in result["generation"] if j["rule"] == "left"
        },
        recall=pairs["recall.intact"]["both"],
        location=pairs["deduction_location.intact"]["both"],
        container=pairs["deduction_container.intact"]["both"],
        coin=pairs["deduction.coin"]["both"],
        removed=pairs["deduction.removed"]["both"],
    )
    rules = result["policies"]
    if "confidence4" in rules:
        rates = {j["rule"]: j["tokens_per_second"] for j in result["generation"] if j["batch"] == 1}
        row["speed"] = rates["confidence4"] / rates["confidence1"]
        row["penalty"] = rules["confidence4"]["nll"] - rules["confidence1"]["nll"]
    return row


def publish_endpoints(data):
    """Reject scores without the corresponding final freeze or under a different model hash."""
    from .score_audit import replay

    selected = []
    for row in data["runs"]:
        if row["stage"] != "evaluated":
            continue
        run = row["id"]
        frozen = read(RESULTS / manifest(run))["checkpoints"][run]
        if read(RESULTS / run / "train.json")["weights"]["sha256"] != frozen:
            raise ValueError(f"Checkpoint changed for {run}")
        result = read(RESULTS / run / "evaluation.json")
        validate_evaluation(result, frozen, row["family"])
        replay(row, result)
        selected.append((run, result))
    data["secondary"] = [secondary_record(*entry) for entry in selected]
    save(REPORTS / "endpoints.md", sections(selected, data["analysis"]))
