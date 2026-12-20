"""Independent symbolic label checks for the fixed, template-based location probes."""

import pytest
from tokenizers import Tokenizer

from residual_lab.context import RESULTS
from residual_lab.probe_check import inspect_pair, solve


def test_pointer_chain_is_semantic():
    """Link the named object to its container before reading the corresponding location."""
    prefix = (
        "The box was in the yard. The hat was in the park. Lily left the key in the hat. The key was in the"
    )
    assert solve(prefix) == ("park", 2)
    assert solve(prefix.replace("in the hat.", "in the box.")) == ("yard", 2)
    assert solve("Tom left the key in the yard. The key was in the") == ("yard", 1)
    assert solve("The box was in the kitchen. The key was in the") == (None, 0)


def test_wrong_answer_key_and_absent_evidence():
    """An arbitrary swap of the two answers must fail even when lengths and counts match."""
    from residual_lab.probes import questions

    t = Tokenizer.from_file(str(RESULTS / "data/tokenizer.json"))
    row = questions(t)[-1]
    assert inspect_pair(t, row)["both_present"] == 2
    with pytest.raises(ValueError):
        inspect_pair(t, {**row, "correct": row["correct"][::-1]})
    with pytest.raises(ValueError):
        inspect_pair(t, {**row, "removed": row["prompts"][0]})
