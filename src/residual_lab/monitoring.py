"""Persist the trainer's own summary at a validation boundary for offline reproduction."""

from .context import HOME, RESULTS, RUNS, read, write


def matching_status(status, summary):
    """Discard a provisional reading if a different checkpoint is already visible."""
    keys = ("run", "identity", "step", "total", "utc")
    if summary and all(status.get(k) == summary.get(k) for k in keys):
        return summary["sensors"]
    return {}


def capture():
    """Only sample the exact durable prefix, leaving the active model and private state alone."""
    for row in RUNS:
        run = row["id"]
        folder = RESULTS / run
        if (folder / "train.json").exists() or not (folder / "status.json").exists():
            continue
        status = read(folder / "status.json")
        path = folder / "monitoring.json"
        if not status["step"] or not (HOME / "metrics" / run / "1.json").exists():
            continue
        if path.exists() and matching_status(status, read(path)):
            continue
        # The same duration weighting and sensor definitions as in the final training record.
        from .integrity import interim_updates
        from .train import summarize

        events = list(interim_updates(run, status["step"]))
        if len(events) != status["step"] or any(e["step"] != i for i, e in enumerate(events, 1)):
            raise ValueError(f"{run} incomplete sensor prefix")
        info = {key: status[key] for key in ("run", "identity", "step", "total", "utc")}
        write(path, dict(info, sensors=summarize(events)))
