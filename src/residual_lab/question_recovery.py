"""Verify the one affected T01 reasoning archive against the original, timestamped log.

Reproduce with `python -m residual_lab.question_recovery` after rebuilding the frozen corpus.
Only the initial conversion needs the original queue log. No network or model calls.
"""

import shutil
from collections import defaultdict

from tokenizers import Tokenizer

from .context import CORPUS, LOGS, RESULTS, digest, read, write
from .integrity import records
from .numeric_checks import require
from .score_audit import check_questions


def restore(original, archived, lines, tokenizer):
    """Match repr-formatted log entries in evaluator batch order, then restore the field names."""
    groups = defaultdict(list)
    fixed = []
    for question, entry in zip(original, archived, strict=True):
        # Before the change the control prompt and its decisions shared a dictionary key.
        # https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
        require(set(entry) == set(question) | {"intact", "scores", "coin"}, "Unexpected original schema")
        require(all(entry[k] == v for k, v in question.items() if k != "removed"), "Input mismatch")
        decisions = {key: entry[key] for key in ("intact", "removed", "coin")}
        texts = [*question["prompts"], question["removed"]]
        for text, scores in zip(texts, entry["scores"], strict=True):
            groups[len(tokenizer.encode(text).ids)].append(
                f"Reasoning prompt={text!r} alternatives={question['answers']!r} logp={scores!r}"
            )
        fixed.append({**question, "scores": entry["scores"], "wins": decisions})
    expected = [item for group in groups.values() for item in group]
    require([line.partition("Z ")[2] for line in lines] == expected, "Timestamped reasoning log mismatch")
    return fixed


def verify():
    """Never overwrite the original compressed bytes, score report or earlier audit evidence."""
    root, attempts = RESULTS / "T01", RESULTS / "attempts"
    evidence = root / "evaluation.json"
    target = root / "reasoning.jsonl.zst"
    source = attempts / "T01-reasoning-original.jsonl.zst"
    log = attempts / "T01-reasoning-log.txt"
    record = attempts / "T01-reasoning.json"
    original = CORPUS / "questions.json"
    tokens = CORPUS / "tokenizer.json"
    expected = read(RESULTS / "data/manifest.json")["artifacts"]
    require(all(digest(p) == expected[p.name] for p in (original, tokens)), "Prepared data changed")
    if not source.exists():
        # These digests were recorded before any conversion or change to the result schema.
        require(
            digest(target) == "7466799023fd1de448dac3de0b2ddced5b68685cacf2ba585f003f669cc5d52d",
            "Wrong original archive",
        )
        shutil.copyfile(target, source)
    require(
        digest(evidence) == "4dcb98f92bd67f0555a7145df6453975b2403c627296cbeb687f3e91dcab3e66",
        "Evaluation summary changed",
    )
    if not log.exists():
        raw = LOGS / "queue-1797797107477837400.log"
        require(
            digest(raw) == "c1018170b81149a8eb60095ad3b570bda54140aff8becf95c1e39e3c4cdf36d3",
            "Wrong queue log",
        )
        matched = [s for s in raw.read_text(encoding="utf-8").splitlines() if "Z Reasoning prompt=" in s]
        log.write_text("\n".join(matched) + "\n", encoding="utf-8", newline="\n")
    lines = log.read_text(encoding="utf-8").splitlines()
    questions = read(original)
    rows = restore(questions, records(source), lines, Tokenizer.from_file(str(tokens)))
    check_questions(questions, rows, read(evidence)["reasoning"])
    if digest(target) == digest(source) and not record.exists():
        from .evaluate import dump_records

        temp = target.with_suffix(".tmp")
        dump_records(temp, rows)
        require(list(records(temp)) == rows, "Serialization failure")
        temp.replace(target)
    require(list(records(target)) == rows, "Changed recovered archive")
    proof = dict(
        run="T01",
        pairs=len(rows),
        matching_log_lines=len(lines),
        sha256={p.name: digest(p) for p in (source, original, log, evidence, target)},
    )
    if record.exists():
        require(read(record) == proof, "Recovery evidence changed")
    else:
        write(record, proof)
    print(proof)


if __name__ == "__main__":
    verify()
