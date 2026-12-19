"""Cross-split near-duplicate screening using exact-verified candidate matches.

Prefix filter background: https://www.vldb.org/pvldb/vol6/p1-bouros.pdf
Contiguous substring check: https://aclanthology.org/2022.acl-long.577/
Fingerprint hashes are for searching only. A hash hit never deletes a row on its own.
"""

import re
from collections import defaultdict

import numpy as np
from numba import njit

WORD = re.compile(r"\w+")
MULT = np.uint64(0x9E3779B185EBCA87)
BINS = (1 << 21) - 1


def normalize(text):
    """Case-fold and collapse delimiters only in the comparison copy."""
    return " ".join(WORD.findall(text.casefold()))


@njit(cache=True)
def _features(data, count):
    """Hash words and all contiguous 5- and 50-word substrings in one batch."""
    offsets = np.zeros(count + 1, np.int64)
    words = np.empty(len(data), np.uint64)
    n = doc = 0
    h = np.uint64(1)
    for x in data:
        if x == 32 or x == 10:
            if h != 1:
                words[n] = h
                n += 1
            h = np.uint64(1)
            if x == 10:
                doc += 1
                offsets[doc] = n
        else:
            h = MULT * h + np.uint64(x)
    grams = np.zeros(n, np.uint64)
    spans = np.zeros(n, np.uint64)
    for d in range(count):
        a, b = offsets[d], offsets[d + 1]
        for width, out in ((5, grams), (50, spans)):
            if b - a < width:
                continue
            power = np.uint64(1)
            rolling = np.uint64(0)
            for i in range(a, a + width):
                rolling = rolling * MULT + words[i]
                power = power * MULT
            out[a] = rolling
            for i in range(a + width, b):
                rolling = rolling * MULT + words[i] - power * words[i - width]
                out[i - width + 1] = rolling
    return offsets, grams, spans


def fingerprints(norms):
    """Normalized words contain no newlines. Use one byte buffer to bound allocation."""
    data = ("\n".join(norms) + "\n").encode()
    return _features(np.frombuffer(data, np.uint8), len(norms))


@njit(cache=True)
def _rank(offsets, grams, frequency):
    """Use one global order, placing common shingles later to shorten candidate lists."""
    sizes = np.zeros(len(offsets) - 1, np.int32)
    for i in range(len(sizes)):
        a, b = offsets[i], offsets[i + 1] - 4
        if b <= a:
            continue
        for j in range(a, b):
            k = grams[j]
            rank = np.uint64(min(255, frequency[k & BINS]))
            grams[j] = (rank << np.uint64(56)) | (k & np.uint64(0x00FFFFFFFFFFFFFF))
        grams[a:b].sort()
        cursor = a
        for j in range(a, b):
            if cursor == a or grams[cursor - 1] != grams[j]:
                grams[cursor] = grams[j]
                cursor += 1
        sizes[i] = cursor - a
    return sizes


@njit(cache=True)
def _postings(keys, offsets, sizes, bits):
    """Compact linked lists for a static index over the protected documents."""
    heads = np.full(1 << bits, -1, np.int32)
    links = np.empty(sizes.sum(), np.int32)
    owners = np.empty(len(links), np.int32)
    tokens = np.empty(len(links), np.uint64)
    idx = 0
    for doc in range(len(sizes)):
        for j in range(offsets[doc], offsets[doc] + sizes[doc]):
            k = keys[j]
            bucket = k & (len(heads) - 1)
            links[idx] = heads[bucket]
            heads[bucket] = idx
            owners[idx] = doc
            tokens[idx] = k
            idx += 1
    return heads, links, owners, tokens


@njit(cache=True)
def _near(a, b):
    """Intersection must contain at least 4/9 of the sum of both cardinalities."""
    need = (4 * (len(a) + len(b)) + 8) // 9
    i = j = 0
    while need > 0 and min(len(a) - i, len(b) - j) >= need:
        if a[i] < b[j]:
            i += 1
        elif a[i] > b[j]:
            j += 1
        else:
            i += 1
            j += 1
            need -= 1
    return need == 0


@njit(cache=True)
def _candidates(data, sizes, ref, gram_index, span_index):
    """At Jaccard >= .8 the first common element is among the first floor(n/5)+1."""
    offsets, grams, spans = data
    ref_offsets, ref_grams, ref_sizes = ref
    seen = np.full(len(ref_sizes), -1, np.int32)
    result = []
    for doc in range(len(sizes)):
        start, stop = offsets[doc], offsets[doc + 1]
        n = sizes[doc]
        for kind in range(2):
            keys = spans if kind == 0 else grams
            count = stop - start - 49 if kind == 0 else min(n, n // 5 + 1)
            heads, links, owners, tokens = span_index if kind == 0 else gram_index
            for pos in range(start, start + count):
                key = keys[pos]
                idx = heads[key & (len(heads) - 1)]
                while idx >= 0:
                    other = owners[idx]
                    if tokens[idx] == key and seen[other] != doc:
                        seen[other] = doc
                        origin = ref_offsets[other]
                        m = ref_sizes[other]
                        if kind == 0 or _near(grams[start : start + n], ref_grams[origin : origin + m]):
                            result.append((doc, other))
                    idx = links[idx]
    return result


def shingles(text, size):
    """Independently verify using the actual normalized word strings."""
    word = text.split()
    return {" ".join(word[i : i + size]) for i in range(len(word) - size + 1)}


def duplicate(x, y):
    """Exact, long shared span, or at least .8 Jaccard on five-word sets."""
    if x == y or not shingles(x, 50).isdisjoint(shingles(y, 50)):
        return True
    a, b = shingles(x, 5), shingles(y, 5)
    return bool(a and b and 5 * len(a & b) >= 4 * len(a | b))


class Screen:
    """Compare queries with a protected set, including within-set queries."""

    def __init__(self, documents):
        self.texts = list(map(normalize, documents))
        self.exact = defaultdict(set)
        for i, t in enumerate(self.texts):
            self.exact[t].add(i)
        offsets, grams, spans = fingerprints(self.texts)
        self.frequency = np.bincount((grams & BINS).astype(np.int32), minlength=BINS + 1)
        sizes = _rank(offsets, grams, self.frequency)
        self.ref = offsets, grams, sizes
        self.gram_index = _postings(grams, offsets, np.minimum(sizes, sizes // 5 + 1), 20)
        self.span_index = _postings(spans, offsets, np.maximum(0, np.diff(offsets) - 49), 22)

    def find(self, texts, normalized=False):
        """Return all protected row numbers for every input, including short exact matches."""
        if not texts:
            return []
        norms = texts if normalized else list(map(normalize, texts))
        output = [set(self.exact.get(s, ())) for s in norms]
        data = fingerprints(norms)
        sizes = _rank(data[0], data[1], self.frequency)
        for i, j in _candidates(data, sizes, self.ref, self.gram_index, self.span_index):
            if j not in output[i] and duplicate(norms[i], self.texts[j]):
                output[i].add(j)
        return output
