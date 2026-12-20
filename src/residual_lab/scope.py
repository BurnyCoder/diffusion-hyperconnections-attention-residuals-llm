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

# The historical names above describe the first freeze permanently. The next freeze has
# its own signed-off roster, so the first receipts never have to be regenerated.
CONTINUATION_PATH = ROOT / "config/continuation.json"
CONTINUATION_HASH = digest(CONTINUATION_PATH)
PROTOCOL = read(CONTINUATION_PATH)
CONTINUATION = RUNS[len(ACTIVE) :]
if [r["id"] for r in CONTINUATION] != PROTOCOL["remaining"] or set(PROTOCOL["remaining"]) != POSTPONED:
    raise ValueError("Continuation must cover every deferred run in the original order")


def manifest(name):
    """Route a run to exactly one freeze, including during independent archive replay."""
    if name in POSTPONED:
        return "continuation-checkpoints.json"
    if any(r["id"] == name for r in ACTIVE):
        return "frozen-checkpoints.json"
    raise ValueError("Unregistered checkpoint")


def check_origin(results):
    """Refuse to resume if the already published training, panels or scores have changed."""
    for relative, expected in PROTOCOL["protected"].items():
        path = results / relative
        if not path.is_file() or digest(path) != expected:
            raise ValueError(f"Missing or changed protected evidence {relative}")
    if read(results / "frozen-checkpoints.json")["scope"] != SCOPE_HASH:
        raise ValueError("Changed original evaluation scope")


def included(rows):
    """Use active jobs for projections and retain postponed rows in the experiment inventory."""
    return [r for r in rows if r["stage"] != "postponed"]
