"""Rendering fixtures for endpoints that cannot be observed before the checkpoint set is sealed."""

from copy import deepcopy

import pytest

from residual_lab.endpoints import sections, validate_evaluation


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
