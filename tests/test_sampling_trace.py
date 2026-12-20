"""Check the displayed generation path without invoking a trained network or opening a test split."""

import copy

import pytest

from residual_lab.context import RESULTS, STUDY, read
from residual_lab.sampling_trace import RULE, RUN, SEED, TRACE, original, validate


def fixture():
    """A synthetic execution whose first four chosen positions are the last four, in reverse order."""
    train, example = original()
    values = example["output_ids"]
    steps = []
    for stop in range(len(values), 0, -4):
        before = [STUDY["mask"]] * stop + values[stop:]
        scores = [(i + 1) / 40 if i < stop else None for i in range(len(values))]
        steps.append(dict(before=before, confidence=scores))
    return dict(
        example,
        run=RUN,
        rule=RULE,
        seed=SEED,
        device="CPU FP32",
        index=0,
        split="validation",
        hub_revision=read(RESULTS / RUN / "hub-replay.json")["hub_revision"],
        weights=train["weights"]["sha256"],
        steps=steps,
    )


def test_order_and_mask_history():
    """Recover the chosen positions from the changing input, independent of stored probabilities."""
    data = fixture()
    frames = validate(data)
    assert len(frames) == 8
    assert frames[0]["new"] == [28, 29, 30, 31]
    assert frames[0]["tokens"][:28] == [STUDY["mask"]] * 28
    assert frames[-1]["tokens"] == data["output_ids"]
    bad = copy.deepcopy(data)
    bad["steps"][0]["confidence"][0] = 1.0
    with pytest.raises(ValueError, match="confidence"):
        validate(bad)


def test_refuse_invented_or_edited_history():
    """Never accept a partially visible starting ending, changed checkpoint or hand-edited sample."""
    for key in ["weights", "output"]:
        data = fixture()
        data[key] += "!"
        with pytest.raises(ValueError):
            validate(data)
    data = fixture()
    data["steps"][0]["before"][1] = 3
    with pytest.raises(ValueError):
        validate(data)
    data = fixture()
    data["steps"][2]["before"][-1] += 1
    with pytest.raises(ValueError):
        validate(data)


@pytest.mark.parametrize("key", ["run", "device", "seed", "rule", "hub_revision", "reference_ids"])
def test_missing_trace_identity(key):
    """Reject incomplete metadata before drawing any frame."""
    data = fixture()
    del data[key]
    with pytest.raises(ValueError, match="metadata"):
        validate(data)


def test_saved_example_if_captured():
    """The animation can be rebuilt offline from the published trajectory."""
    if TRACE.exists():
        data = read(TRACE)
        assert data["rule"] == "confidence4" and data["run"] == "T01"
        assert data["seed"] == 65537
        assert validate(data)[-1]["tokens"] == data["output_ids"]
