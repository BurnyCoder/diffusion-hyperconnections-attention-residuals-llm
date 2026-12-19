"""Counterfactual location tasks inspired by bAbI and EWoK.

See https://arxiv.org/abs/1502.05698 and https://aclanthology.org/2025.tacl-1.57/.
No model or held-out loss is used to select these strings.
"""

import itertools


def questions(tokenizer):
    """Build 256 independent pairs per task, with balanced correct candidate order."""

    def ids(text):
        return tokenizer.encode(text).ids

    def singles(words, n):
        """Require one study token, with the leading space, for each alternative."""
        valid = [word for word in words.split() if len(ids(" " + word)) == 1]
        if len(valid) < n:
            raise ValueError(f"Too few atomic alternatives: {valid}")
        return valid[:n]

    places = singles(
        "park garden kitchen room forest house yard school store shop woods beach bed lake hill street", 8
    )
    containers = singles("bag box basket hat cup pocket pot bowl car truck bed", 4)
    names = ["Lily", "Tom", "Ben", "Lucy", "Anna", "Jack", "Sam", "Mia"]
    objects = ["key", "toy", "ball", "book", "doll", "rock", "flower", "coin"]
    # Natural, semantically neutral lead-ins pad to a full block without a padding marker.
    openers = [
        "",
        "One day, ",
        "It was sunny. ",
        "Once upon a time, ",
        "The sun was shining. ",
        "It was a warm day. ",
        "The sky was very blue. ",
        "It was a nice day to play. ",
    ]
    clauses = [
        "",
        "The birds sang. ",
        "A bird flew by. ",
        "A bird sat on a tree. ",
        "A little bird sang a song. ",
        "A little bird was singing a happy song. ",
        "A little red bird was singing a very happy song. ",
        "The birds were all very happy. ",
    ]
    leads = sorted(
        {a + b for a, b in itertools.product(openers, clauses) if not a.endswith(", ") or not b},
        key=lambda v: (len(v), v),
    )
    # Add a neutral sentence when a rare combination of BPE lengths is missing.
    leads += ["It was quiet. " + p for p in leads]

    def align(strings):
        """Choose the same filler for both versions, independently align the removed control."""
        for prefix in leads:
            group = [prefix + s for s in strings]
            length = len(ids(group[0]))
            if length <= 112 and length % 16 == 0 and all(len(ids(s)) == length for s in group):
                return group
        raise ValueError(f"Unable to align: {strings}")

    records = []
    for task in ("recall", "deduction"):
        for i in range(256):
            row, reverse, reorder, change = i // 8, i % 2, (i // 2) % 2, (i // 4) % 2
            name, obj = (
                names[(row + 3 * reverse + change) % 8],
                objects[(row // 4 + 3 * reorder + change) % 8],
            )
            p = (row + 2 * reorder + change) % 8
            places2 = [places[p], places[(p + 1 + row // 8) % 8]]
            first = (row + reverse + 2 * change) % 4
            a, b = containers[first], containers[(first + 1 + reorder) % 4]
            target = f" The {obj} was in the"
            distractor = f"The {b} was in the {places[(p + 6) % 8]}."
            if task == "recall":
                facts = [f"{name} left the {obj} in the {loc}." for loc in places2]
                background = [distractor]
                kind = "location"
            elif change:
                facts = [f"{name} left the {obj} in the {c}." for c in (a, b)]
                background = [f"The {a} was in the {places2[0]}.", f"The {b} was in the {places2[1]}."]
                if (row + reverse) % 2:
                    background.reverse()
                kind = "container"
            else:
                facts = [f"The {a} was in the {loc}." for loc in places2]
                background = [distractor, f"{name} left the {obj} in the {a}."]
                kind = "location"
            rest = " ".join(background)
            prompts = align(
                [(f"{fact} {rest}" if reorder else f"{rest} {fact}") + target for fact in facts]
            )
            answers = [" " + loc for loc in (places2[::-1] if reverse else places2)]
            removed = align([rest + target])[0]
            for prompt in prompts + [removed]:
                for answer in answers:
                    assert ids(prompt + answer) == ids(prompt) + ids(answer)
            records.append(
                dict(
                    task=task,
                    pair=i,
                    change=kind,
                    prompts=prompts,
                    removed=removed,
                    answers=answers,
                    correct=[reverse, 1 - reverse],
                )
            )
    if len({tuple(row["prompts"]) for row in records}) != len(records):
        raise ValueError("Duplicate counterfactual pair")
    return records
