"""Give the loopback monitor a bounded stream of inference progress, without exposing raw web text.

All complete prompts and outputs remain in the timestamped logs, including skipped display frames.
https://docs.python.org/3/library/time.html#time.monotonic
"""

import logging
import time
from collections import deque

from .context import HOME, now, write


class Observer:
    """Keep short status messages and one complete example outside the public directory."""

    def __init__(self, run, path=None):
        self.run = run
        self.path = path or HOME / "live.json"
        self.last = 0.0
        self.events = deque(maxlen=6)
        self.phase = None

    def update(self, phase, *, immediate=True, **values):
        """Telemetry is best-effort and never part of a timed model call."""
        tick = time.monotonic()
        if not immediate and tick - self.last < 2 and phase == self.phase:
            return
        self.last = tick
        utc = now()
        if phase != self.phase or immediate:
            message = f"{utc[11:19]} UTC  {phase}"
            self.events.append(message)
            self.phase = phase
            logging.info("%s %s", self.run, phase)
        write(self.path, dict(run=self.run, utc=utc, phase=phase, events=list(self.events), **values))

    def reasoning(self, row, index, text, scores, completed, total):
        """Report a forced choice as such, including both log scores and tied responses."""
        answers = row["answers"]
        selected = "Tie" if scores[0] == scores[1] else answers[int(scores[1] > scores[0])]
        target = answers[row["correct"][index]] if index < 2 else "Decisive fact removed"
        evidence = " · ".join(
            f"{word.strip()} {score:.5f}" for word, score in zip(answers, scores, strict=True)
        )
        sample = dict(
            kind="Forced choice",
            prompt=text,
            output=f"{selected}\nLog probabilities · {evidence}",
            reference=target,
        )
        self.update(
            "Evaluating " + row["task"],
            progress=f"{completed} / {total} prompts",
            sample=sample,
            immediate=completed == total,
        )
