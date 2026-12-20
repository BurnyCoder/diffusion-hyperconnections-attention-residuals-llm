"""Small command-line entry point. Expensive stages are imported only when requested."""

import argparse
import logging
import subprocess
import sys
import time
from xml.etree import ElementTree

from .context import HOME, LOGS, RESULTS, ROOT, now, read, setup_log, write
from .scope import ACTIVE, CONTINUATION, check_origin, manifest


def verify_project():
    """Run offline references and CUDA gates, preserving test names and durations."""
    from .corpus import verify
    from .state import commit_id, source_identity

    manifest = verify()
    target = LOGS / "checks.xml"
    started = time.perf_counter()
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "--tb=short", f"--junitxml={target}"], cwd=ROOT
    )
    tests = []
    tree = ElementTree.parse(target)
    for check in tree.iter("testcase"):
        outcome = (
            "failed"
            if any(e.tag in ("error", "failure") for e in check)
            else ("skipped" if check.find("skipped") is not None else "passed")
        )
        tests.append(
            dict(
                name=check.attrib["classname"] + "." + check.attrib["name"],
                seconds=float(check.attrib["time"]),
                outcome=outcome,
            )
        )
    record = dict(
        utc=now(),
        commit=commit_id(),
        source=source_identity(),
        corpus=manifest,
        tests=tests,
        seconds=time.perf_counter() - started,
        exit_code=result.returncode,
    )
    for outcome in ("passed", "failed", "skipped"):
        record[outcome] = sum(t["outcome"] == outcome for t in tests)
    write(RESULTS / "verification.json", record)
    if result.returncode or record["skipped"] or not tests:
        write(RESULTS / "attempts" / f"verification-{time.time_ns()}.json", record)
        raise RuntimeError("Preflight failed. Inspect the logged test output before any pilot.")


def check_verification():
    """A changed training implementation must pass the same gates again."""
    from .state import source_identity

    record = read(RESULTS / "verification.json")
    if (
        record["failed"]
        or record["skipped"]
        or record["exit_code"]
        or record["source"] != source_identity()
    ):
        raise RuntimeError("Preflight missing, failed or stale. Run reslab verify.")


def execute(stage, external):
    """Within each wave, finish every scheduled job and freeze the roster before evaluation."""
    import torch

    from .analysis import aggregate
    from .balance import inspect_balance
    from .diagnose import diagnose
    from .engine import free
    from .evaluate import evaluate, seal
    from .integrity import audit
    from .publish import milestone
    from .train import LOCK, calibrate, locked, train

    torch.set_num_threads(2)
    check_verification()
    continuation = stage == "continue"
    rows = CONTINUATION if continuation else ACTIVE
    target = RESULTS / manifest(rows[0]["id"])
    if continuation:
        check_origin(RESULTS)
        stage = "queue"
        if not target.exists() and any((RESULTS / r["id"] / "evaluation.json").exists() for r in rows):
            raise ValueError("Missing second freeze after evaluation")
    elif target.exists() and all((RESULTS / r["id"] / "evaluation.json").exists() for r in rows):
        check_origin(RESULTS)
        logging.info("First wave complete. The separate continuation command handles the remaining rows.")
        return
    if stage == "pilot" or (stage == "queue" and not LOCK.exists()):
        if not LOCK.exists():
            plan = calibrate()
            milestone(f"Lock the {plan['updates']}-update common training schedule", external)
        if stage == "pilot":
            return
    plan = locked()
    if stage in ("run", "queue", "diagnose") and not target.exists():
        for row in rows:
            name = row["id"]
            folder = RESULTS / name
            if (HOME / "PAUSE").exists():
                logging.info("PAUSE marker detected")
                return
            if time.time() >= plan["deadline"]:
                logging.info("Registered resource window ended")
                break
            if not (folder / "train.json").exists():
                if stage == "diagnose":
                    return
                result = train(row)
                free()
                if result is None:
                    milestone(f"Record an interrupted {name} checkpoint", external)
                    return
                audit(row, publish=True)
                milestone(f"Publish {name} final training weights and validation trajectory", external)
                if stage == "run":
                    return
            elif not (folder / "integrity.json").exists():
                # First run started before this independent archive check was added.
                audit(row, publish=True)
            needs_diagnostic = not (folder / "diagnostics.json").exists()
            check_chat = (
                continuation
                and external
                and name not in {item["id"] for item in read(RESULTS / "browser-chat.json")["rows"]}
            )
            check_transport = (
                row["residual"] in ("hybrid", "mhc") and not (folder / "balance.json").exists()
            )
            if (needs_diagnostic or check_transport or check_chat) and stage in ("diagnose", "queue"):
                if needs_diagnostic:
                    diagnose(row)
                    free()
                if check_transport:
                    inspect_balance(row)
                free()
                if check_chat:
                    subprocess.run(
                        [sys.executable, "-m", "residual_lab.browser_verify", "--extend", name],
                        cwd=ROOT,
                        check=True,
                    )
                milestone(f"Report {name} validation controls and frozen checkpoint checks", external)
                if stage == "diagnose":
                    return
    if stage in ("evaluate", "queue"):
        fresh = not target.exists()
        ids = seal(continuation=continuation)
        if fresh:
            label = "continuation" if continuation else "first"
            milestone(f"Freeze the {label} checkpoint set before held-out evaluation", external)
        for row in rows:
            name = row["id"]
            if name in ids and not (RESULTS / name / "evaluation.json").exists():
                if (HOME / "PAUSE").exists():
                    return
                evaluate(row)
                free()
                aggregate()
                milestone(f"Report {name} held-out likelihood, paired reasoning and efficiency", external)
                if stage == "evaluate":
                    return


def main():
    """Expose data preparation, publication, offline checks and the ordered experiment loop."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "stage",
        choices=[
            "data",
            "render",
            "serve",
            "upload",
            "verify",
            "pilot",
            "run",
            "diagnose",
            "evaluate",
            "queue",
            "continue",
        ],
    )
    parser.add_argument(
        "--publish", action="store_true", help="Publish each experiment milestone to both remotes"
    )
    args = parser.parse_args()
    setup_log(args.stage)
    try:
        if args.stage == "data":
            from .corpus import prepare

            prepare()
        elif args.stage == "render":
            from .reports import generate

            generate()
        elif args.stage == "serve":
            from .server import serve

            serve()
        elif args.stage == "upload":
            from .publish import upload

            upload()
        elif args.stage == "verify":
            verify_project()
        else:
            execute(args.stage, args.publish)
    except Exception:
        logging.exception("Stopped in stage %s", args.stage)
        raise


if __name__ == "__main__":
    main()
