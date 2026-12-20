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


def test_short_hub_paths_keep_revision_and_hash_checks(tmp_path, monkeypatch):
    """Avoid a second repo-name and revision directory on Windows. Verify all three artifacts."""
    from types import SimpleNamespace

    import huggingface_hub

    from residual_lab import reproduce

    monkeypatch.setattr(reproduce, "HOME", tmp_path)
    monkeypatch.setattr(reproduce, "RESULTS", tmp_path / "results")
    folder = tmp_path / "hf/checkpoints/T20"
    write(folder / "examples.json", [])
    write(tmp_path / "results/T20/validation/1.json", [])
    weights = folder / "model.safetensors"
    weights.write_bytes(b"fixture")
    training = dict(steps=1, weights=dict(sha256=digest(weights)))
    write(folder / "config.json", training["weights"])
    revision = "3" * 40
    api = SimpleNamespace(model_info=lambda repo, revision: SimpleNamespace(sha=revision))
    monkeypatch.setattr(huggingface_hub, "HfApi", lambda: api)

    def download(repo, path, **options):
        assert repo == reproduce.STUDY["repo"]
        assert options == {"revision": revision, "local_dir": tmp_path / "hf"}
        return options["local_dir"] / path

    monkeypatch.setattr(huggingface_hub, "hf_hub_download", download)
    assert reproduce.checkpoint("T20", training, True, revision) == (weights, revision)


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
