"""Check the direction of each headline and the publication of one common snapshot."""

from html import escape

from residual_lab.context import ROOT, read
from residual_lab.highlights import findings, highlights, takeaway
from residual_lab.publish import model_card


def effect(mean, lo, hi, *seeds):
    """Provide controlled document intervals without running any models."""
    return dict(mean=mean, ci=[lo, hi], by_seed={s: mean for s in seeds})


def test_reverse_sign_and_unmatched_seeds():
    """A positive joint minus MSAR loss must describe a disadvantage for the joint model."""
    effects = {
        "masked.G": effect(0.1, 0.02, 0.18, 17),
        "masked.J-MSAR": effect(0.02, -0.02, 0.06, 17, 29),
        "block.J-MSAR": effect(-0.02, -0.04, -0.01, 17),
        "masked.S": effect(-0.01, -0.02, 0, 17),
    }
    text = dict(findings(effects))
    assert "lower than standard" in text["Masked diffusion"]
    assert "higher than MSAR" in text["Masked diffusion"]
    assert "seeds 17, 29" in text["Masked diffusion"]
    assert "−0.02000 to +0.06000" in text["Masked diffusion"]
    assert "lower than MSAR" in text["Block diffusion"]
    assert "+0.01000 to +0.04000" in text["Block diffusion"]
    assert "sum" in text["Masked diffusion"]
    assert "Autoregression" not in text
    assert not findings({})


def test_one_snapshot_across_publications():
    """Check all public formats using the rendered snapshot, never a more recent live reading."""
    data = read(ROOT / "docs/study.json")
    summary = highlights(data, data["validation_effects"], data["budget"])
    assert data["highlights"] == summary
    paper = (ROOT / "reports/paper.html").read_text(encoding="utf-8")
    outputs = [model_card(data, "example")]
    for name in (
        "README.md",
        "reports/summary.md",
        "reports/progress.md",
        "reports/runs.md",
        "reports/experiments/experiments.md",
    ):
        outputs.append((ROOT / name).read_text(encoding="utf-8"))
    for label, statement in summary:
        assert escape(statement) in paper
        assert all(statement in body for body in outputs), label
    assert outputs[1].index(summary[0][1]) < outputs[1].index("<!-- combinations -->")
    assert outputs[1].count("### Matched final validation loss") <= 1


def test_plain_language_uses_matched_training_times():
    """Unpaired and unfinished runs cannot affect the relative update rate or turn a loss into a win."""
    data = {"updates": 100, "runs": []}
    for seed, design, duration in [(17, "standard", 5), (17, "hybrid", 20), (29, "hybrid", 90)]:
        data["runs"].append(
            dict(
                seed=str(seed),
                family="masked",
                residual=design,
                stage="trained",
                tps_seconds=duration,
                validation=[{"step": 100}],
            )
        )
    effects = {"masked.G": effect(-0.02, -0.07, 0.02, 17)}
    text = takeaway(data, effects)
    assert "higher average loss" in text and "uncertain" in text
    assert "25%" in text and "29" not in text
    assert not takeaway(data, {})


def test_display_keeps_the_held_out_decision_separate():
    """Positive validation effects never complete a pending test."""
    effects = {"D": effect(0.5, 0.3, 0.8, 17, 29, 43)}
    text = dict(findings(effects))["Gain by objective"]
    assert "seeds 17, 29, 43" in text and "on validation" in text
    assert "consistent positive" not in text


def test_replay_needs_the_entire_first_batch_and_exact_weights():
    """Counts, archived tokens, run identity and pinned release must agree before marking a replay exact."""
    from residual_lab.context import RESULTS
    from residual_lab.monitoring import exact_replay

    folder = RESULTS / "T01"
    train = read(folder / "train.json")
    record = read(folder / "hub-replay.json")
    assert exact_replay(folder, train, record)
    for wrong in (
        {"run": "T13"},
        {"sha256": "0" * 64},
        {"hub_revision": "main"},
        {"max_abs": 0.2},
        {"mean_abs": 0.2},
        {"identical_samples": 1},
        {"identical_predictions": 0},
        {"scores": 32, "identical_predictions": 32, "examples": 1, "identical_samples": 1},
    ):
        assert not exact_replay(folder, train, record | wrong)


def test_checkpoint_resources_are_separate_from_last_completed_run():
    """Use one frozen dashboard snapshot to verify hardware labels, missing metrics and replay counts."""
    from copy import deepcopy

    data = deepcopy(read(ROOT / "docs/study.json"))
    completed = [r for r in data["runs"] if r["stage"] in ("trained", "evaluated")]
    for index, row in enumerate(completed):
        row["replay_exact"] = index == 0
    partial = dict(
        completed[-1],
        id="T00",
        stage="partial",
        step=111,
        validation=[],
        gpu=88.3,
        cpu=0.73,
        vram=1.12,
        device=4.32,
        ram=2.54,
        host_ram=21.43,
    )
    data["runs"].insert(0, partial)
    status = dict(highlights(data, {}, data["budget"]))
    current = status["First unfinished training run"]
    assert "88.3%" in current and "0.73" in current
    assert "1.12" in current and "4.32" in current and "21.43" in current and "2.54" in current
    assert "T00" not in status["Last completed training"]
    assert f"1 of {len(completed)}" in status["Published weights"]
    partial.update(device=None)
    assert "None" not in dict(highlights(data, {}, data["budget"]))["First unfinished training run"]


def test_opposite_seed_signs_survive_an_informative_average():
    """A narrow document interval can coexist with disagreement across training seeds."""
    split = dict(mean=0.03, ci=[0.01, 0.05], by_seed={"17": -0.02, "29": 0.08})
    tied = dict(mean=0.01, ci=[-0.01, 0.03], by_seed={"17": 0.0, "29": 0.02})
    effects = {
        "masked.J-MSAR": split,
        "masked.M-J": tied,
        "block.S": split,
        "ar.B-A": split,
        "D": split,
        "block_D": tied,
    }
    text = dict(findings(effects))
    assert "higher than MSAR (ranking changed across seeds)" in text["Masked diffusion"]
    assert "mean hybrid loss" in text["Masked diffusion"]
    assert "mHC alone (ranking" not in text["Masked diffusion"]
    assert "changed sign across seeds" in text["Block diffusion"]
    assert "changed sign across seeds" in text["AttnRes alone"]
    assert "changed sign across seeds" in text["Gain by objective"]
    assert "changed sign" not in text["Block comparison"]
    assert "above zero" in text["Gain by objective"]


def test_held_out_prose_retains_matched_seeds_and_web_reversals():
    from residual_lab.highlights import held_out_findings

    measured = {
        "test": {
            "masked.G": effect(0.1, 0.02, 0.18, 17),
            "masked.J-MSAR": effect(0.02, -0.02, 0.06, 17, 29),
            "masked.S": effect(-0.02, -0.03, -0.01, 17),
            "block.M-J": effect(0.01, 0.01, 0.02, 17),
        },
        "transfer": {
            "masked.G": effect(0.15, 0.12, 0.18, 17),
            "masked.J-MSAR": effect(-0.09, -0.11, -0.07, 17, 29),
            "block.M-J": effect(-0.04, -0.06, -0.02, 17),
        },
    }
    rows = dict(held_out_findings(measured))
    masked = rows["Test · Masked diffusion"]
    assert "seed 17," in masked and "seeds 17, 29" in masked
    assert "higher than MSAR" in masked and "fell short" in masked
    assert "validation" not in masked
    web = rows["Test · FineWeb-Edu"]
    assert "0.15000" in web and "0.09000" in web
    assert "mHC − hybrid −0.04000" in web and web.count("reversed") == 2
    # Never report a ranking reversal that mixes seed sets.
    measured["transfer"]["masked.J-MSAR"] = effect(-0.09, -0.11, -0.07, 17)
    measured["transfer"]["block.M-J"] = effect(-0.04, -0.05, -0.03, 29)
    assert "reversed" not in dict(held_out_findings(measured))["Test · FineWeb-Edu"]
    assert not held_out_findings({})


def test_reasoning_and_timing_use_the_full_checked_set():
    from residual_lab.highlights import secondary_findings

    assert not secondary_findings([])
    first = dict(location=0.8, container=0.02, coin=0.24, recall=0.35, removed=0.0)
    rows = [
        dict(first, id="T01", speed=3, penalty=1.5),
        dict(first, id="T02", location=0.46, container=0.03),
        dict(first, id="T03", speed=4, penalty=-0.5),
    ]
    report = dict(secondary_findings(rows))
    assert "46.0% to 80.0%" in report["Test · Fact changes"]
    assert "2.0% to 3.0%" in report["Test · Fact changes"]
    assert "24.0%" in report["Test · Fact changes"]
    assert "1 of 2" in report["Test · Faster generation"]
    assert "3.00" in report["Test · Faster generation"] and "4.00" in report["Test · Faster generation"]
    assert "Test · Faster generation" not in dict(secondary_findings([rows[1]]))


def test_test_chart_reports_the_actual_matched_intervals():
    """Every row must give its own seed set and conditional interval, with no imputed comparisons."""
    from xml.etree import ElementTree

    from residual_lab.heldout_plot import forest

    assert forest({}) is None
    effects = {
        "masked.G": effect(0.1, 0.02, 0.18, 17, 29),
        "D": effect(-0.02, -0.07, 0.03, 17),
    }
    chart = forest(effects)
    root = ElementTree.fromstring("".join(chart.items + ["</svg>"]))
    labels = " ".join(root.itertext())
    assert "+0.10000" in labels and "−0.07000" in labels and "+0.03000" in labels
    assert "17, 29" in labels and "Block diffusion" not in labels
    assert len(root.findall(".//{*}circle")) == len(effects)
