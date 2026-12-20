"""Check counterfactual labels by parsing the concrete questions, without any model calls.

Motivation: https://aclanthology.org/P19-1334/ and https://aclanthology.org/2020.acl-main.442/
"""

import hashlib
import json
import re
from collections import defaultdict

from tokenizers import Tokenizer

from .context import RESULTS, read, write
from .integrity import require
from .probes import questions
from .reports import REPORTS, save, table


def solve(prompt):
    """Recover the object's direct location or follow its container, with no answer list."""
    obj = re.search(r"The (\w+) was in the$", prompt)[1]
    direct = re.findall(r"\bleft the " + re.escape(obj) + r" in the (\w+)\.", prompt)
    if not direct:
        return None, 0
    require(len(direct) == 1, "Ambiguous placement")
    name = direct[0]
    if name not in ("bag", "basket", "box", "hat"):
        return name, 1
    destinations = re.findall(r"The " + re.escape(name) + r" was in the (\w+)\.", prompt)
    require(len(destinations) <= 1, "Conflicting container locations")
    return (destinations[0], 2) if destinations else (None, 0)


def inspect_pair(tokenizer, row):
    """Check both versions and the common removed-fact prompt independently."""
    answers = [a.strip() for a in row["answers"]]
    require(len(set(answers)) == 2 and sorted(row["correct"]) == [0, 1], "No label reversal")
    require(solve(row["removed"]) == (None, 0), "Decisive information remains after removal")
    ids = [tokenizer.encode(t).ids for t in row["prompts"]]
    require(sum(a != b for a, b in zip(*ids, strict=True)) == 1, "More than one token changes")
    require(len(ids[0]) % 16 == 0 and len(tokenizer.encode(row["removed"]).ids) % 16 == 0, "Alignment")
    require(all(len(tokenizer.encode(a).ids) == 1 for a in row["answers"]), "Answer span")
    both_present = 0
    for prompt, label in zip(row["prompts"], row["correct"], strict=True):
        answer, depth = solve(prompt)
        require(
            answer == answers[label] and depth == {"recall": 1, "deduction": 2}[row["task"]], "Invalid key"
        )
        words = set(re.findall(r"\b\w+\b", prompt.casefold()))
        require(answer in words, "Missing correct location")
        both_present += int(answers[1 - label] in words)
    return dict(both_present=both_present)


def structure():
    """Reconstruct the committed question sequence using only the public training tokenizer."""
    tokenizer = Tokenizer.from_file(str(RESULTS / "data/tokenizer.json"))
    rows = questions(tokenizer)
    encoded = (json.dumps(rows, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()
    identity = hashlib.sha256(encoded).hexdigest()
    require(
        identity == read(RESULTS / "data/manifest.json")["artifacts"]["questions.json"],
        "Unfrozen questions",
    )
    groups = defaultdict(list)
    for row in rows:
        groups[row["task"], row["change"]].append(row)
    summary = []
    for (task, change), records in groups.items():
        stats = [inspect_pair(tokenizer, r) for r in records]
        both = sum(s["both_present"] for s in stats)
        n = len(records)
        summary.append(
            dict(
                task=task,
                change=change,
                pairs=n,
                unique_prompts=len({p for r in records for p in r["prompts"]}),
                unique_removed=len({r["removed"] for r in records}),
                first_option_correct=sum(r["correct"][0] == 0 for r in records),
                one_candidate=2 * n - both,
                both_candidates=both,
            )
        )
    return dict(frozen_sha256=identity, groups=summary)


def publish_structure():
    """Keep design facts separate from model results and show the shortcut explicitly."""
    result = structure()
    write(RESULTS / "data/probe-structure.json", result)
    counts = table(
        [list(row.values()) for row in result["groups"]],
        [
            "Task",
            "Changed fact",
            "Pairs",
            "Distinct prompts",
            "Distinct removed prompts",
            "Option A correct in first context",
            "One candidate appears",
            "Both appear",
        ],
    )
    save(
        REPORTS / "reviews/06-reasoning-cues.md",
        f"""# Does answering the question require reasoning?

This descriptive audit was added [during T01 before any scoring on these tasks](../amendments.md). The [symbolic check](../../src/residual_lab/probe_check.py) rebuilds the exact [frozen prompt set](../../results/data/manifest.json) from the public tokenizer. It parses placements and container locations without access to the candidate list, then compares its conclusion to each recorded answer key. Resolving the object requires one or two links as specified. Each paired prompt changes a single study token. All candidates occupy one token. Removing the decisive fact breaks the chain.

{counts}

Counts in the last two columns are prompts. All other counts refer to the indicated unit. The [machine-readable audit](../../results/data/probe-structure.json) records the questionnaire digest. A removed prompt can occur in more than one pair, so the template cases should not be treated as independent samples of possible reasoning tasks.

The correct location appears in every intact prompt. When the alternate location is absent, a rule that prefers a mentioned candidate can succeed without connecting the facts. Both locations appear when the named container changes. This subset removes that particular shortcut. Other correlations in templates, positions or names can remain. Comparing the subsets is descriptive because they differ in several ways.

The language model scores the two candidates separately at the same next-token position. It does not see a multiple-choice list. A deterministic prediction on the common removed-fact prompt cannot answer both versions correctly because the labels reverse. This structural zero is an integrity check. Beating it does not establish reasoning. The independent random comparator has a different interpretation.

See [HANS](https://aclanthology.org/P19-1334/) for a related lexical heuristic in a different task, [CheckList](https://aclanthology.org/2020.acl-main.442/) for behavioral testing and [EWoK](https://aclanthology.org/2025.tacl-1.57/) for matched contexts. These local templates are independent of their official benchmarks. See [the unmodified primary endpoint and task rules](../preregistration.md) and [outcomes](../endpoints.md).
""",
    )
