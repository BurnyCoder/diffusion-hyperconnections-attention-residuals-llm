"""Freeze the shared tokenizer, document inventory and crop coordinates.

Source definitions and priority order: reports/preregistration.md, config/sources.json.
Parquet streaming: https://arrow.apache.org/docs/python/generated/pyarrow.parquet.ParquetFile.html
"""

import hashlib
import logging
import os
import time

import numpy as np
import pyarrow.parquet as pq
import tldextract
import xxhash
from tokenizers import Tokenizer, decoders, models, pre_tokenizers, trainers

from .context import CORPUS, RESULTS, SOURCES, STUDY, digest, fetch, now, read, source_path, write
from .overlap import Screen, normalize
from .probes import questions

os.environ.setdefault("RAYON_NUM_THREADS", "6")
BATCH = 4096
SPLIT = 20_000
TRAIN_DOCS_FOR_BPE = 100_000


def rank(split, idx, purpose="order"):
    """Use domain-separated SHA-256 digests for a stable order and offset."""
    data = f"residual-study/v1/{split}/{idx}/{purpose}".encode()
    return int.from_bytes(hashlib.sha256(data).digest()[:8], "big")


def stories(start=0, stop=None):
    """Stream source row ranges without crossing document boundaries."""
    file = pq.ParquetFile(source_path(SOURCES[0]))
    limit = min(file.metadata.num_rows, stop or file.metadata.num_rows)
    cursor = 0
    for batch in file.iter_batches(batch_size=BATCH, columns=["text"]):
        end = cursor + batch.num_rows
        if end > start:
            lo, hi = max(start, cursor), min(end, limit)
            yield lo, batch.column(0).slice(lo - cursor, hi - lo).to_pylist()
        cursor = end
        if cursor >= limit:
            break


def web_pool():
    """Limit to one article per registrable domain using the pinned offline suffix list."""
    extract = tldextract.TLDExtract(suffix_list_urls=(), cache_dir=None)
    file = pq.ParquetFile(source_path(SOURCES[1]))
    batch = next(file.iter_batches(batch_size=32768, columns=["url", "text", "id"]))
    pool = {}
    for idx in sorted(range(batch.num_rows), key=lambda k: rank("transfer", k)):
        body = batch.column("text")[idx].as_py()
        if 512 <= len(body) <= 8192:
            domain = extract(batch.column("url")[idx].as_py()).top_domain_under_public_suffix
            if domain and domain not in pool:
                pool[domain] = (idx, body, domain, batch.column("id")[idx].as_py())
                if len(pool) == 4096:
                    break
    return list(pool.values())


def screen(held, web):
    """Drop lower-priority conflicts even when a higher-priority copy is later excluded."""
    index = Screen(held + [item[1] for item in web])
    dropped = set()
    for lo in range(0, len(index.texts), BATCH):
        for j, matches in enumerate(index.find(index.texts[lo : lo + BATCH], normalized=True), lo):
            if any(k < j for k in matches):
                dropped.add(j)
    logging.info("Within protected panel removed %d duplicates", len(dropped))
    total = pq.ParquetFile(source_path(SOURCES[0])).metadata.num_rows
    keep = np.zeros(total, bool)
    seen = set()
    duplicate = overlap = 0
    started = time.monotonic()
    for lo, texts in stories(SPLIT):
        norms = [normalize(t) for t in texts]
        for j, (norm, matches) in enumerate(
            zip(norms, index.find(norms, normalized=True), strict=True), lo
        ):
            dropped.update(k for k in matches if k >= SPLIT)
            if any(k < SPLIT for k in matches):
                overlap += 1
                continue
            fingerprint = xxhash.xxh3_128_intdigest(norm.encode("utf-8"))
            if not norm or fingerprint in seen:
                duplicate += 1
                continue
            seen.add(fingerprint)
            keep[j] = True
        if lo % (BATCH * 20) == 0 or lo + len(texts) == total:
            logging.info(
                "Screened %d/%d stories, %d cross-split matches, %.1f s",
                lo + len(texts),
                total,
                overlap,
                time.monotonic() - started,
            )
    np.save(CORPUS / "keep.npy", keep)
    report = dict(
        held_excluded=sorted(dropped),
        train_total=total - SPLIT,
        train_overlap=overlap,
        train_duplicate_or_empty=duplicate,
        train_retained=int(keep.sum()),
        web_considered=len(web),
        keep_digest=digest(CORPUS / "keep.npy"),
    )
    write(CORPUS / "screen.json", report)
    return report


def retained(keep, limit=None):
    """Select training rows in source order. Keep explicit source IDs across pruning."""
    count = 0
    for start, batch in stories(SPLIT):
        valid = [(i, s) for i, s in enumerate(batch, start) if keep[i]]
        if limit is not None:
            valid = valid[: limit - count]
        if valid:
            ids, texts = zip(*valid, strict=True)
            yield ids, list(texts)
        count += len(valid)
        if count == limit:
            return


def fit_tokenizer(documents, output, size=4094):
    """Byte BPE following https://huggingface.co/docs/tokenizers/api/trainers."""
    token = Tokenizer(models.BPE())
    token.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
    token.decoder = decoders.ByteLevel()
    trainer = trainers.BpeTrainer(
        vocab_size=size, initial_alphabet=pre_tokenizers.ByteLevel.alphabet(), show_progress=False
    )
    token.train_from_iterator(documents, trainer=trainer)
    if token.get_vocab_size() != size:
        raise ValueError("Unexpected text vocabulary")
    token.save(str(output))
    return token


def encode_training(batches, token, folder):
    """Flatten eligible rows into a memory map. Never join the end of one story to another."""
    starts = [0]
    ids = []
    sizes = 0
    count = 0
    observed = np.zeros(256, bool)
    with (folder / "train.bin").open("wb") as stream:
        for index, texts in batches:
            indices = range(index, index + len(texts)) if isinstance(index, int) else index
            tokens = token.encode_batch_fast(texts)
            output = []
            for source, enc, text in zip(indices, tokens, texts, strict=True):
                row = enc.ids
                if len(row) >= 128:
                    output.extend(row)
                    starts.append(starts[-1] + len(row))
                    ids.append(source)
                    sizes += len(text.encode())
            if not np.all(observed):
                observed[np.frombuffer("".join(texts).encode(), dtype=np.uint8)] = True
            np.asarray(output, dtype=np.uint16).tofile(stream)
            count += len(texts)
            if count % 100000 < len(texts):
                logging.info("Encoded %d stories, %d eligible", count, len(ids))
    np.save(folder / "lengths.npy", np.diff(starts).astype(np.int32))
    np.save(folder / "ids.npy", np.asarray(ids, dtype=np.int32))
    np.save(folder / "starts.npy", np.asarray(starts[:-1], dtype=np.int64))
    return dict(
        eligible=len(ids),
        short=count - len(ids),
        tokens=starts[-1],
        bytes_per_token=sizes / starts[-1],
        byte_values=np.flatnonzero(observed).tolist(),
    )


def make_order(lengths, seed, samples):
    """Independent permutation and per-pass crop streams keep shorter schedules prefix stable."""
    if len(lengths) == 0 or min(lengths) < 128:
        raise ValueError("Expected nonempty eligible training pool")
    rows = []
    for epoch in range((samples + len(lengths) - 1) // len(lengths)):
        order = np.random.default_rng([seed, epoch, 1]).permutation(len(lengths))
        coords = np.random.default_rng([seed, epoch, 2]).integers(lengths[order] - 127)
        rows.append(np.column_stack([order, coords]).astype(np.int32))
    return np.concatenate(rows)[:samples]


def text_windows(folder, order):
    """Gather exactly 128 text tokens from each prespecified position."""
    store = np.memmap(folder / "train.bin", np.uint16, mode="r")
    starts = np.load(folder / "starts.npy", mmap_mode="r")
    x = starts[order[:, 0]] + order[:, 1]
    return store[x[:, None] + np.arange(128)]


def panel(name, candidates, count, tokenizer, byte_values):
    """Freeze document IDs and crops. Round-trip every selected document before acceptance."""
    all_ids = []
    records = []
    seen = set(byte_values)
    for idx, text, domain, source_id in sorted(candidates, key=lambda x: rank(name, x[0])):
        ids = tokenizer.encode(text).ids
        if len(ids) < 128:
            continue
        if tokenizer.decode(ids) != text or max(ids) >= STUDY["text_vocab"]:
            raise ValueError(f"Failed round trip at {name}/{idx}")
        pos = rank(name, idx, "crop") % (len(ids) - 127)
        window = ids[pos : pos + 128]
        byte_count = len(text.encode())
        records.append(
            dict(
                row=idx,
                offset=pos,
                domain=domain,
                source_id=source_id,
                ascii=text.isascii(),
                doc_bytes=byte_count,
                doc_tokens=len(ids),
                unseen=sum(x not in seen for x in text.encode()),
            )
        )
        all_ids.append(window)
        if len(records) == count:
            break
    if not records:
        raise ValueError(f"No eligible {name} rows")
    np.save(CORPUS / f"{name}.npy", np.asarray(all_ids, dtype=np.uint16))
    write(RESULTS / "data" / f"{name}.json", records)
    return dict(
        windows=len(records),
        ascii=sum(x["ascii"] for x in records),
        domains=len({x["domain"] for x in records if x["domain"]}),
        unseen_bytes=sum(x["unseen"] for x in records),
        bytes_per_token=sum(x["doc_bytes"] for x in records) / sum(x["doc_tokens"] for x in records),
        manifest=digest(RESULTS / "data" / f"{name}.json"),
    )


def prepare():
    """Persist restart points after screening and tokenization, then seal artifact hashes."""
    CORPUS.mkdir(parents=True, exist_ok=True)
    begun = time.monotonic()
    fetch()
    held = [s for _, texts in stories(0, SPLIT) for s in texts]
    web = web_pool()
    logging.info("Protected %d stories and %d web domains", len(held), len(web))
    path = CORPUS / "screen.json"
    stats = read(path) if path.exists() else screen(held, web)
    if stats["keep_digest"] != digest(CORPUS / "keep.npy"):
        raise ValueError("Invalid training mask")
    keep = np.load(CORPUS / "keep.npy")
    excluded = set(stats["held_excluded"])
    path = CORPUS / "tokenizer.json"
    if not path.exists():
        logging.info("Fitting byte-level vocabulary on %s screened training stories", TRAIN_DOCS_FOR_BPE)
        fit_tokenizer((t for _, batch in retained(keep, TRAIN_DOCS_FOR_BPE) for t in batch), path)
    tokenizer = Tokenizer.from_file(str(path))
    train = CORPUS / "training.json"
    if not train.exists():
        write(train, encode_training(retained(keep), tokenizer, CORPUS))
    training = read(train)
    lengths = np.load(CORPUS / "lengths.npy")
    schedules = {}
    for seed in STUDY["seed_order"]:
        order = make_order(lengths, seed, max(STUDY["tiers"]) * STUDY["windows_per_update"])
        np.save(CORPUS / f"order-{seed}.npy", order)
        schedules[seed] = dict(total=len(order), unique=int(np.unique(order[:, 0]).size))
    panels = {}
    for name, lo in [("test", 0), ("validation", 10000), ("transfer", 20000)]:
        docs = web if name == "transfer" else [(i, held[i], None, i) for i in range(lo, lo + 10000)]
        eligible = [r for j, r in enumerate(docs, lo) if j not in excluded]
        panels[name] = panel(name, eligible, STUDY[name], tokenizer, training["byte_values"])
        panels[name]["excluded"] = len(docs) - len(eligible)
        logging.info("Frozen %s: %s", name, panels[name])
    write(CORPUS / "questions.json", questions(tokenizer))
    artifacts = {
        p.name: digest(p)
        for p in sorted(CORPUS.iterdir())
        if p.is_file() and p.suffix in {".npy", ".bin", ".json"}
    }
    results = dict(
        utc=now(),
        elapsed_s=time.monotonic() - begun,
        sources=SOURCES,
        artifacts=artifacts,
        screen=stats,
        training=training,
        max_schedule=schedules,
        panels=panels,
    )
    frozen = RESULTS / "data" / "manifest.json"
    if frozen.exists():
        old = read(frozen)
        if old["artifacts"] != artifacts or old["panels"] != panels:
            raise ValueError(
                "Reconstructed corpus differs from the frozen study. Check source and version."
            )
    else:
        write(frozen, results)
    (RESULTS / "data/tokenizer.json").write_bytes((CORPUS / "tokenizer.json").read_bytes())
    logging.info(
        "Corpus ready. %d eligible stories. Manifest %s",
        len(lengths),
        digest(RESULTS / "data/manifest.json"),
    )


def verify():
    """Refuse to evaluate or train with a changed inventory."""
    file = RESULTS / "data/manifest.json"
    manifest = read(file)
    for name, expected in manifest["artifacts"].items():
        if digest(CORPUS / name) != expected:
            raise ValueError(f"Invalid data file {name}")
    for name, info in manifest["panels"].items():
        if digest(RESULTS / "data" / f"{name}.json") != info["manifest"]:
            raise ValueError(f"Invalid panel manifest {name}")
    return digest(file)


if __name__ == "__main__":
    from .context import setup_log

    setup_log("data")
    prepare()
