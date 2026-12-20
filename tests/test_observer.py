"""Evaluation telemetry is local, read-only and excluded from measured generation latency."""

from residual_lab.context import read
from residual_lab.observer import Observer


def test_event_labels_and_throttling(tmp_path):
    """High frequency examples should not displace a checkpoint or trigger unbounded writes."""
    path = tmp_path / "live.json"
    watch = Observer("T01", path=path)
    watch.update("Loading final weights")
    watch.update("Scoring stories", progress="16 / 32", scores={"Story loss": 2.1})
    prior = read(path)
    assert prior["phase"] == "Scoring stories" and len(prior["events"]) == 2
    watch.update("Scoring stories", progress="17 / 32", immediate=False)
    assert read(path) == prior
    for i in range(10):
        watch.update(f"Phase {i}", sample={"prompt": "a", "output": "b", "reference": "c"})
    last = read(path)
    assert last["run"] == "T01" and last["sample"]["reference"] == "c"
    assert len(last["events"]) == 6 and "Phase 9" in last["events"][-1]
    assert "scores" not in last and "panels" not in last


def test_reasoning_observation_does_not_choose_ties(tmp_path):
    """Only provide a target where the prompt contains a unique decisive fact."""
    path = tmp_path / "live.json"
    watch = Observer("T01", path=path)
    row = {"answers": [" hall", " shed"], "correct": [1, 0], "task": "deduction"}
    watch.reasoning(row, 0, "The key was in the", [-1.0, -1.0], 1, 2)
    sample = read(path)["sample"]
    assert sample["reference"] == " shed" and "tie" in sample["output"].lower()
    watch.update("Next item")
    watch.reasoning(row, 2, "The key was in the", [-1.0, -2.0], 2, 2)
    sample = read(path)["sample"]
    assert "hall" in sample["output"] and "removed" in sample["reference"]
