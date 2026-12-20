"""Rendering fixtures for endpoints that cannot be observed before the checkpoint set is sealed."""

from copy import deepcopy

import pytest

from residual_lab.endpoints import secondary_record, sections, validate_evaluation
from residual_lab.outcomes import comparison, experiment, panel_markdown, primary
from residual_lab.validation_effects import display_rows


def test_headline_rates_pair_batch_one_and_the_same_confidence_policy():
    record = evaluation()
    assert "speed" not in secondary_record("ar", record)
    record["reasoning"]["deduction_location.intact"] = {"both": 0.8}
    record["reasoning"]["deduction_container.intact"] = {"both": 0.04}
    for rule, loss, speed in [("confidence1", 2.3, 5), ("confidence4", 2.8, 15)]:
        record["policies"][rule] = dict(nll=loss)
        record["generation"].extend(
            [
                dict(rule=rule, batch=1, tokens_per_second=speed),
                dict(rule=rule, batch=8, tokens_per_second=100),
            ]
        )
    row = secondary_record("masked", record)
    assert row["left_tps"] == {"1": 64, "8": 512}
    assert row["location"] == 0.8 and row["container"] == 0.04
    assert row["speed"] == 3 and row["penalty"] == pytest.approx(0.5)


def evaluation():
    """A two-document fixture with completely opposed target predictions."""
    pair = dict(individual=0.5, both=0.0, pairs=2, individual_ci=[0.0, 1.0], both_ci=[0.0, 0.0])
    panel = dict(
        nll=2.0,
        ppl=7.38905609893065,
        ci=[1.0, 3.0],
        per_document=[1.0, 3.0],
        accuracy=0.5,
        windows=2,
        ascii_nll=1.0,
        ascii_n=1,
        ascii_ci=[1.0, 1.0],
    )
    return dict(
        test=panel,
        transfer=panel,
        checkpoint="fixture",
        policies={"left": dict(nll=2.0, ci=[1.0, 3.0], windows=2)},
        reasoning={
            f"{kind}.{control}": pair
            for kind in ("recall", "deduction", "deduction_location", "deduction_container")
            for control in ("intact", "removed", "coin")
        },
        generation=[
            dict(
                rule="left",
                batch=batch,
                mean_batch_s=0.5,
                p50_batch_s=0.4,
                p90_batch_s=0.6,
                tokens_per_second=batch * 64,
                repeat4=0.125,
                samples=6,
                resources=dict(allocated_gib=1.0, reserved_gib=2.0),
            )
            for batch in (1, 8)
        ],
    )


def test_require_matching_final_weights_and_all_policies():
    """The report must never pair one weight file's scores to another checkpoint."""
    e = evaluation()
    validate_evaluation(e, "fixture", "ar")
    with pytest.raises(ValueError):
        validate_evaluation(e, "different", "ar")
    with pytest.raises(ValueError):
        validate_evaluation(e, "fixture", "masked")
    for key in ["generation", "policies", "reasoning"]:
        wrong = deepcopy(e)
        wrong[key].clear()
        with pytest.raises(ValueError):
            validate_evaluation(wrong, "fixture", "ar")


def test_report_preserves_null_controls_and_paired_uncertainty():
    """Check that the web subset, both context conditions, random comparator and speed all appear."""
    text = sections([("T02", evaluation())], {})
    assert "T02" in text and "ASCII" in text and "removed" in text and "coin" in text
    assert "512" in text and "0.0%" in text and "50.0%" in text
    assert "pending" in sections([], {})


def effect(by_seed, ci, decision="incomplete"):
    """Supply synthetic contrasts without accessing reserved test or web documents."""
    return dict(by_seed=by_seed, mean=sum(by_seed.values()) / len(by_seed), ci=ci, decision=decision)


def test_held_out_status_distinguishes_partial_and_complete():
    assert "unresolved" in primary({})
    partial = effect({"17": 0.02}, [0.01, 0.03])
    summary = primary({"D": partial})
    assert "1 of 3" in summary and "+0.02000" in summary and "unresolved" in summary
    result = effect({"17": -0.02, "29": 0.01, "43": -0.02}, [-0.03, 0.02], "mixed or uncertain")
    text = primary({"D": result, "masked.G": partial})
    assert "mixed or uncertain" in text and "−0.01000" in text and "+0.02000" in text
    assert "masked" in text.lower() and "autoregressive" in text


def test_each_panel_and_comparison_has_its_own_denominator():
    assert comparison({})["rows"] == []
    small = effect({"17": -0.005}, [-0.006, -0.004])
    larger = effect({"17": 0.02, "29": 0.0}, [-0.01, 0.03])
    source = {
        "test": {"masked.G": larger, "ar.G": small, "masked.J-MSAR": small},
        "transfer": {"masked.G": small},
        "transfer_ascii": {},
    }
    shown = comparison(source)
    assert len(shown["rows"]) == 3
    stories, web = shown["rows"][0], shown["rows"][2]
    assert stories[:3] == ["TinyStories", "Masked", "+0.01000 (2)"]
    assert stories[3] == "—" and "−0.00500 (1)" in stories
    assert web[:3] == ["FineWeb-Edu", "Masked", "−0.00500 (1)"]
    assert all(c == "—" for c in web[3:])
    markdown = panel_markdown(source, "../")
    assert "../endpoints.md" in markdown and "+0.01000 (2)" in markdown
    assert "FineWeb-Edu · ASCII" not in markdown
    # JSON serializes seed keys as strings. Compare parsed results with fresh in-memory estimates.
    numeric = dict(larger, by_seed={int(k): x for k, x in larger["by_seed"].items()}, sd=0.01)
    parsed = dict(larger, sd=0.01)
    assert list(display_rows({"D": numeric})) == list(display_rows({"D": parsed}))
    assert list(display_rows({"D": parsed}))[0][1:4] == ["+0.02000", "+0.00000", "—"]


def test_experiment_observation_and_timing_preserve_raw_output():
    record = evaluation()
    record["seconds"] = 120
    for r in record["generation"]:
        r["example"] = dict(prompt="One day", output=" a <little> bird.")
    note, detail = experiment(record)
    assert "2.00000" in note and "2.0 min" in note
    assert "0.0%" in detail and "50.0%" in detail and "1.00000" in detail
    assert " a &lt;little&gt; bird." in detail and "One day" in detail
    assert "512.0" in detail and "64.0" in detail
    assert "removed" in detail and "coin" in detail
