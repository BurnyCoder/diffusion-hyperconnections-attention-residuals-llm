"""Apply the disclosed change of order while retaining every row of the registered design.

The fixed prefix prevents selecting a subset by observed score. See reports/amendments.md
and the change-disclosure guidance at https://www.cos.io/initiatives/prereg.
"""

from .context import ROOT, RUNS, digest, read

SCOPE_PATH = ROOT / "config/held-out-scope.json"
SCOPE_HASH = digest(SCOPE_PATH)
SCOPE = read(SCOPE_PATH)
POSTPONED = {
    row["id"]
    for row in RUNS
    if any(all(row[k] == v for k, v in rule.items()) for rule in SCOPE["postponed"])
}
ACTIVE = [row for row in RUNS if row["id"] not in POSTPONED]
if not ACTIVE or ACTIVE != RUNS[: len(ACTIVE)] or ACTIVE[-1]["id"] != SCOPE["through"]:
    raise ValueError("The evaluation set must be the specified prefix of the original run order")


def included(rows):
    """Use active jobs for projections and retain postponed rows in the experiment inventory."""
    return [r for r in rows if r["stage"] != "postponed"]
