"""Report held-out timing from evaluate.py, independently of training and the original allowances.

Timestamps mark panel starts. Elapsed seconds use https://docs.python.org/3/library/time.html#time.monotonic
and the median estimates typical gaps per https://docs.python.org/3/library/statistics.html#statistics.median.
"""

from collections import defaultdict
from datetime import datetime
from math import isfinite
from statistics import mean, median


def elapsed_gaps(done):
    """Derive gaps without treating missing timestamps or a wall-clock reversal as zero overhead."""
    if len(done) < 2 or not all(r.get("eval_started") for r in done):
        return None
    starts = [datetime.fromisoformat(r["eval_started"]) for r in done]
    gaps = [
        ((stop - start).total_seconds() - row["eval_seconds"]) / 60
        for start, stop, row in zip(starts[:-1], starts[1:], done[:-1], strict=True)
    ]
    return median(gaps) if min(gaps) >= 0 else None


def evaluation_timing(rows):
    """Substitute only exact objective and residual matches. Keep the fixed plan separately."""
    done = [r for r in rows if r["stage"] == "evaluated"]
    seconds = [r.get("eval_seconds") for r in done]
    if not done or any(t is None or t <= 0 or not isfinite(t) for t in seconds):
        return {}
    durations = defaultdict(list)
    for r in done:
        durations[r["family"], r["residual"]].append(r["eval_seconds"] / 60)
    matched, fallback = {}, 0.0
    for r in rows:
        if r["stage"] == "evaluated":
            continue
        if observations := durations.get((r["family"], r["residual"])):
            matched[r["id"]] = mean(observations)
        else:
            fallback += float(r["eval_minutes"])
    pending = len(rows) - len(done)
    gap = elapsed_gaps(done)
    queue = sum(matched.values()) + fallback
    if pending > 1:
        queue = queue + (pending - 1) * gap if gap is not None else None
    return dict(
        evaluation_timing=dict(
            measured_min=sum(seconds) / 60,
            pending=pending,
            matched_min=matched,
            fallback_min=fallback,
            median_gap_min=gap,
            queue_min=queue,
        )
    )


def timing_text(clock):
    """Keep the original allowance out of the measured subtotal and mention any unmeasured jobs."""
    if not clock:
        return ""
    text = f"Completed evaluations took {clock['measured_min']:.1f} min excluding gaps."
    if count := clock["pending"]:
        matched = len(clock["matched_min"])
        minutes = sum(clock["matched_min"].values()) + clock["fallback_min"]
        text += (
            f" About {minutes:.1f} min of evaluation remain using matched times for "
            f"{matched} of {count} jobs and planned minutes for the rest."
        )
        if count > 1 and clock["queue_min"] is not None:
            text += f" With typical gaps this is {clock['queue_min'] / 60:.2f} h from the next evaluation start."
    return text
