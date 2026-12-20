"""Pin public weights and refuse a silent prompt truncation or changed architecture."""

import pytest

from residual_lab.context import digest, write
from residual_lab.reproduce import check_files, prefix_ids


def test_reject_unverified_weight_files(tmp_path):
    """These fixtures contain dummy bytes. A file hash check runs before loading weights."""
    weights = tmp_path / "model.safetensors"
    config = tmp_path / "config.json"
    weights.write_bytes(b"frozen")
    entry = dict(seed="17", family="masked", sha256=digest(weights))
    write(config, entry)
    check_files(weights, config, entry)
    write(config, {**entry, "seed": "29"})
    with pytest.raises(ValueError):
        check_files(weights, config, entry)
    write(config, entry)
    weights.write_bytes(b"changed")
    with pytest.raises(ValueError):
        check_files(weights, config, entry)


def test_user_prefix():
    """The input length must leave room for all 32 generated positions."""

    class Codec:
        def encode(self, text):
            self.ids = list(text.encode())
            return self

    token = Codec()
    assert len(prefix_ids(token, "a" * 96, "masked")) == 96
    assert prefix_ids(token, "a", "ar") == [97]
    assert len(prefix_ids(token, "a" * 32, "block")) == 32
    for text, kind in [("", "ar"), ("a" * 97, "ar"), ("a" * 97, "masked"), ("a" * 31, "block")]:
        with pytest.raises(ValueError):
            prefix_ids(token, text, kind)
