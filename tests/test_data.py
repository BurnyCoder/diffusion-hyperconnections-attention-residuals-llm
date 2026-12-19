"""Independent fixtures for split safety, deterministic crops and prompt controls."""

import numpy as np
from tokenizers import Tokenizer

from residual_lab.corpus import encode_training, fit_tokenizer, make_order, text_windows
from residual_lab.overlap import Screen, normalize
from residual_lab.probes import questions


def words(lo, hi):
    """Use numbered words to make unintended shared shingles unlikely."""
    return " ".join(f"w{idx}" for idx in range(lo, hi))


def test_cross_split_screen():
    """Detect exact, overlapping and Jaccard matches, including short documents."""
    texts = [words(0, 100), "Bright, SUNNY!", words(200, 300), words(500, 530)]
    index = Screen(texts)
    assert index.find(["BRIGHT sunny."]) == [{1}]
    assert index.find([words(50, 150), words(51, 151)]) == [{0}, set()]
    near = words(200, 300).split()
    near[30], near[70] = "one", "two"
    # Two interior substitutions leave 86/106 common shingles and no 50-word match.
    assert index.find([" ".join(near)]) == [{2}]
    near[10] = "three"
    assert index.find([" ".join(near)]) == [set()]
    assert index.find([" ", "a", words(500, 530)]) == [set(), set(), {3}]
    assert normalize(" Straße!  A ?") == "strasse a"


def test_whole_pass_before_repeating():
    """Changing batch boundaries must preserve every sampled crop."""
    lengths = np.arange(128, 138)
    a = make_order(lengths, 17, 26)
    np.testing.assert_array_equal(a[:18], make_order(lengths, 17, 18))
    assert not np.array_equal(a, make_order(lengths, 29, 26))
    for start in [0, 10]:
        assert sorted(a[start : start + 10, 0]) == list(range(10))
    assert (a[:, 1] + 128 <= lengths[a[:, 0]]).all()


def test_training_only_bpe_and_crops(tmp_path):
    """Check special IDs cannot be emitted even by literal spellings."""
    docs = [words(i, i + 180) for i in range(50)]
    tokenizer = fit_tokenizer(docs, tmp_path / "t.json", size=300)
    again = Tokenizer.from_file(str(tmp_path / "t.json"))
    text = " café <MASK> 😀\n"
    ids = tokenizer.encode(text).ids
    assert max(ids) < 300 and again.decode(ids) == text
    info = encode_training([(10, docs[:3] + ["x"])], tokenizer, tmp_path)
    assert info["eligible"] == 3
    order = make_order(np.load(tmp_path / "lengths.npy"), 17, 3)
    windows = text_windows(tmp_path, order)
    assert windows.shape == (3, 128)
    for row, (ix, offset) in zip(windows, order, strict=True):
        assert row.tolist() == tokenizer.encode(docs[ix]).ids[offset : offset + 128]


def test_balanced_paired_reasons():
    """Use a whitespace tokenizer to check the design independent of the corpus."""

    class Words:
        def encode(self, text):
            class Encoded:
                ids = [hash(word) for word in text.split()]

            return Encoded()

    q = questions(Words())
    assert len(q) == 512
    for task in ("recall", "deduction"):
        examples = [row for row in q if row["task"] == task]
        assert len(examples) == 256
        assert sum(row["correct"][0] for row in examples) == 128
        for row in examples:
            assert sorted(row["correct"]) == [0, 1]
            assert len(set(row["answers"])) == 2
            assert len(set(row["prompts"])) == 2
            assert all(len(Words().encode(p).ids) % 16 == 0 for p in row["prompts"] + [row["removed"]])
