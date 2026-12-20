"""Local and public paths, atomic output, provenance and UTC logs."""

import csv
import hashlib
import json
import logging
import os
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")
HOME = Path(os.getenv("RESLAB_HOME", ROOT / ".runtime"))
DATA = Path(os.getenv("RESLAB_DATA", HOME / "datasets"))
CORPUS = HOME / "corpus"
RESULTS = ROOT / "results"
LOGS = ROOT / "logs"
STUDY = json.loads((ROOT / "config/study.json").read_text(encoding="utf-8"))
SOURCES = json.loads((ROOT / "config/sources.json").read_text(encoding="utf-8"))
RUNS = list(csv.DictReader((ROOT / "config/runs.csv").read_text().splitlines()))


def now():
    """Write all event clocks as ISO dates in UTC."""
    return datetime.now(UTC).isoformat(timespec="milliseconds")


def setup_log(name):
    """Mirror untruncated messages on the terminal and into a unique file."""
    LOGS.mkdir(exist_ok=True)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    logging.Formatter.converter = time.gmtime
    logging.basicConfig(
        level=logging.INFO,
        force=True,
        format="%(asctime)sZ %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(LOGS / f"{name}-{time.time_ns()}.log", encoding="utf-8"),
        ],
    )


def read(path):
    """Load a persisted JSON artifact."""
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, value):
    """Use a same-directory replacement so readers never see partial JSON."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(
        json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    # A Windows reader can briefly block replacement without FILE_SHARE_DELETE.
    # https://learn.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfilew
    for delay in (0, 0.01, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64):
        if delay:
            time.sleep(delay)
        try:
            os.replace(temp, path)
            return
        except PermissionError:
            if delay == 0.64:
                if path.name != "live.json":
                    raise
                logging.warning("Reader blocked live display update. Keeping prior snapshot.")


def digest(path):
    """Hash text with repository LF endings and hash binary checkpoints and datasets byte for byte."""
    if path.suffix in {".json", ".py", ".csv", ".lock"}:
        return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def source_path(entry):
    """Keep immutable Hub revisions in separate directories."""
    return DATA / entry["repo"] / entry["revision"][:7] / entry["file"]


def fetch():
    """Verify local data or fetch the two files at their recorded Hub revisions."""
    from huggingface_hub import hf_hub_download

    for source in SOURCES:
        path = source_path(source)
        if not path.exists():
            hf_hub_download(
                source["repo"],
                source["file"],
                repo_type="dataset",
                revision=source["revision"],
                local_dir=DATA / source["repo"] / source["revision"][:7],
            )
        if path.stat().st_size != source["bytes"] or digest(path) != source["sha256"]:
            raise ValueError(f"Dataset integrity check failed for {path}")
        logging.info("Verified %s at %s", source["repo"], source["revision"])
