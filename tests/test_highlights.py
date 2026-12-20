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
