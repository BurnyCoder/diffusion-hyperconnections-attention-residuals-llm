"""Verify position selection and block boundaries without generating or scoring any text."""

import pytest
from tokenizers import Tokenizer

from residual_lab.context import RESULTS, STUDY, read
from residual_lab.sampling_trace import SEED, TOKENIZER, original, validate


def fixture(run):
    """Deliberately choose positions right to left inside each active window."""
    train, example = original(run)
    suffix = [0] * (STUDY["context"] - STUDY["prefix"])
    size = STUDY["block"] if run == "T09" else len(suffix)
    steps = []
    commits = []
    if run == "T09":
        commits.append(dict(after=0, ids=example["prompt_ids"]))
    for start in range(0, len(suffix), size):
        for i in range(size):
            blank = size - i
            steps.append(
                dict(
                    before=[STUDY["mask"]] * blank + [0] * i,
                    confidence=[0.1] * (blank - 1) + [0.5] + [None] * i,
                    probability=0.25,
                )
            )
        if run == "T09":
            commits.append(dict(after=start + size, ids=[0] * size))
    return dict(
        example,
        run=run,
        rule="confidence1",
        seed=SEED,
        split="validation",
        index=0,
        device="CPU FP32",
        weights=train["weights"]["sha256"],
        hub_revision=read(RESULTS / run / "hub-replay.json")["hub_revision"],
        steps=steps,
        commits=commits,
        output_ids=suffix,
        output=Tokenizer.from_file(str(TOKENIZER)).decode(suffix),
    )


@pytest.mark.parametrize("run", ["T01", "T09"])
def test_full_reverse_schedule(run):
    frames = validate(fixture(run))
    assert len(frames) == 32
    assert frames[0]["new"] == ([15] if run == "T09" else [31])
    assert frames[-1]["tokens"] == [0] * 32
    assert sorted(f["new"][0] for f in frames) == list(range(32))
    if run == "T09":
        assert frames[14]["tokens"][16:] == [None] * 16
        assert frames[15]["tokens"][16:] == [STUDY["mask"]] * 16
        assert frames[16]["new"] == [31]


@pytest.mark.parametrize("fault", ["wrong", "edit", "future", "commit", "probability", "prefix"])
def test_invalid_block_trace(fault):
    record = fixture("T09")
    if fault == "wrong":
        record["steps"][0]["confidence"][0] = 0.9
    elif fault == "edit":
        record["steps"][5]["before"][-1] = 1
    elif fault == "future":
        record["steps"][16]["before"][1] = 0
    elif fault == "commit":
        record["commits"][1]["after"] -= 1
    elif fault == "probability":
        record["steps"][5]["probability"] = 0.8
    else:
        record["prompt_ids"][0] += 1
    with pytest.raises(ValueError):
        validate(record)
