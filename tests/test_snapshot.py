"""A live monitor reader must never stop training or hide a real checkpoint failure."""

from unittest.mock import patch

import pytest

from residual_lab.context import read, write


def test_transient_reader(tmp_path):
    """Emulate a Windows reader holding the existing file open across a rename."""
    import os

    target = tmp_path / "live.json"
    write(target, {"step": 1})
    original = os.replace
    calls = []

    def contend(tmp, destination):
        calls.append(True)
        if len(calls) < 3:
            assert read(destination) == {"step": 1}
            raise PermissionError("Reader still open")
        original(tmp, destination)

    with patch("residual_lab.context.os.replace", side_effect=contend):
        write(target, {"step": 2})
    assert len(calls) == 3 and read(target) == {"step": 2}


def test_permanent_failure_only_skips_monitor(tmp_path):
    """Critical evidence must fail loudly even when a telemetry sample is disposable."""
    with (
        patch("residual_lab.context.os.replace", side_effect=PermissionError("blocked")),
        patch("residual_lab.context.time.sleep"),
    ):
        write(tmp_path / "live.json", {"step": 2})
        with pytest.raises(PermissionError):
            write(tmp_path / "latest.json", {"step": 2})
