"""Adversarial checks on saved evidence, run without constructing any Transformer."""

import math

import numpy as np
import pytest

from residual_lab.context import RESULTS, digest, read
from residual_lab.integrity import check_panel, check_updates, records, target_count


def test_block_msar_recovery():
    """Verify recorded training fields, keeping the older timings separate from the retained trajectory."""
    root = RESULTS / "attempts"
    recovery = read(root / "T43-storage.json")
    receipt = read(root / "T43-replay.json")
    old = root / "T43-discarded.jsonl.zst"
    assert digest(old) == recovery["discarded_archive_sha256"]
    before = list(records(old))
    after = list(records(root / "T43-retained.jsonl.zst"))
    assert len(before) == len(after) == receipt["steps"] == recovery["discarded_updates"]
    assert receipt["from_step"] == recovery["checkpoint"]["step"] + 1
    assert receipt["to_step"] == recovery["last_step_observed"]
    fields = ("objective", "grad_norm", "qkv_grad_norm", "lr", "targets", "processed", "microbatch")
    steps = range(receipt["from_step"], receipt["to_step"] + 1)
    for i, a, b in zip(steps, before, after, strict=True):
        assert a["step"] == b["step"] == i
        assert a["utc"] < recovery["utc"] < b["utc"] < receipt["utc"]
        assert all(a[key] == b[key] for key in fields)
    assert receipt["max_abs_delta"] == dict.fromkeys(fields, 0)
    assert receipt["exact_training_fields_match"] == len(before)
    assert sum(a["seconds"] for a in before) == pytest.approx(recovery["discarded_update_seconds"])
    # A live run has no final archive yet. Once exported, only the retained updates may remain.
    final = RESULTS / "T43/updates.jsonl.zst"
    if final.exists():
        assert [x for x in records(final) if x["step"] in steps] == after


def panel():
    """Provide one incorrect prediction whose reported probability is less than one half."""
    labels = np.array([[1, 1], [1, 1]])
    predictions = np.array([[1, 0], [1, 1]])
    logp = np.log([[0.55, 0.3], [0.6, 0.7]])
    loss = -logp.mean()
    summary = dict(nll=loss, ppl=math.exp(loss), accuracy=0.75)
    return labels, predictions, logp, summary


def test_recover_metrics():
    """Detect swapped labels, invalid probabilities, optimistic accuracy and a wrong reduction."""
    labels, pred, logp, point = panel()
    assert check_panel(labels, pred, logp, point)["correct"] == 3
    for tampered in (dict(accuracy=1), dict(ppl=1), dict(nll=0)):
        with pytest.raises(ValueError):
            check_panel(labels, pred, logp, {**point, **tampered})
    for scores in [logp[:1], -logp, logp * np.nan, np.flipud(logp)]:
        with pytest.raises(ValueError):
            check_panel(labels, pred, scores, point)


def test_paired_control_replay():
    """Keep the original document pairing, sign and lower and upper confidence limits."""
    from residual_lab.analysis import interval
    from residual_lab.integrity import check_change

    delta = np.linspace(-0.2, 0.1, 128)
    observed = dict(mean=delta.mean(), per_document=delta.tolist(), ci=interval(delta))
    check_change(delta, observed)
    for bad in (dict(mean=-delta.mean()), dict(per_document=delta[::-1].tolist()), dict(ci=[0, 0])):
        with pytest.raises(ValueError):
            check_change(delta, {**observed, **bad})


def test_reconstruction_audit():
    """Wrong sign on a swap and identical means with reordered documents must both fail."""
    from residual_lab.diagnose import paired_change
    from residual_lab.integrity import check_reconstruction

    x = np.arange(128, dtype=float) / 64
    loss = dict(intact=x, match=x + 0.1, swap=x + 0.05, **{"global": x + 0.08})
    r = dict(
        per_document=loss,
        masked_ce={k: v.mean() for k, v in loss.items()},
        effects={k: paired_change(v, x) for k, v in loss.items() if k != "intact"},
        swap_minus_match=paired_change(loss["swap"], loss["match"]),
    )
    check_reconstruction(r)
    with pytest.raises(ValueError):
        check_reconstruction({**r, "swap_minus_match": paired_change(loss["match"], loss["swap"])})
    with pytest.raises(ValueError):
        check_reconstruction({**r, "per_document": {**loss, "match": loss["match"][::-1]}})


def test_archive_replay(tmp_path):
    """The result decoder reads independent JSON lines across buffer boundaries."""
    from residual_lab.evaluate import dump_records

    path = tmp_path / "records.jsonl.zst"
    rows = [dict(step=i, loss=np.arange(128).tolist()) for i in range(500)]
    dump_records(path, rows)
    assert list(records(path)) == rows


def test_archived_control_pairing(tmp_path):
    """Reconstruct a complete uniform-attention control and reject a changed archive."""
    from residual_lab.context import digest
    from residual_lab.diagnose import paired_change
    from residual_lab.evaluate import dump_records
    from residual_lab.integrity import check_controls

    labels, pred, logp, summary = panel()
    path = tmp_path / "controls.jsonl.zst"
    item = dict(control="uniform", logp=logp.tolist(), predictions=pred.tolist())
    dump_records(path, [item])
    train = dict(row=dict(family="ar", residual="attnres"), weights=dict(sha256="model"))
    ref = np.array([0.3, 0.5])
    control = {**summary, "delta": paired_change(-logp.mean(1), ref)}
    info = dict(
        checkpoint="model", intact=ref.mean(), controls_sha256=digest(path), controls={"uniform": control}
    )
    check_controls(tmp_path, train, info, labels, ref)
    with pytest.raises(ValueError):
        check_controls(tmp_path, train, info, labels, ref[::-1])
    dump_records(path, [item, item])
    with pytest.raises(ValueError):
        check_controls(tmp_path, train, info, labels, ref)
    with pytest.raises(ValueError):
        check_controls(tmp_path, train, {**info, "controls_sha256": digest(path)}, labels, ref)


def test_missing_or_unpaired_predictions(tmp_path):
    """Two equal-length files may still disagree on validation coordinates."""
    from residual_lab.evaluate import dump_records
    from residual_lab.integrity import archived_arrays

    scores = [dict(step=x, logp=[[-1.0]]) for x in (0, 4)]
    pred = [dict(step=x, predictions=[[3]]) for x in (0, 4)]
    dump_records(tmp_path / "validation.jsonl.zst", scores)
    for wrong in [pred[::-1], pred[:1], pred + pred]:
        dump_records(tmp_path / "predictions.jsonl.zst", wrong)
        with pytest.raises(ValueError):
            list(archived_arrays(tmp_path))


@pytest.mark.parametrize("family", ["masked", "ar", "block"])
def test_mask_counts_and_updates(family):
    """A missing step, wrong target count, duplicate step or bad gradient cannot pass."""
    from residual_lab.objective import corrupt, learning_rate

    row = dict(family=family, seed="17")
    events = []
    for step in (1, 2):
        data, weight = corrupt(np.zeros((64, 128), dtype=np.int64), family, 17, step)
        n = int(np.count_nonzero(weight))
        assert target_count(row, step) == n
        events.append(
            dict(
                step=step,
                targets=n,
                processed=data.size,
                objective=2.3,
                qkv_grad_norm=1.0,
                lr=learning_rate(step, 2),
                grad_norm=1.0,
                seconds=0.1,
                microbatch=16,
            )
        )
    check_updates(events, row, 2)
    for wrong in [
        events[:1],
        events + events[-1:],
        events[::-1],
        [events[0], {**events[1], "qkv_grad_norm": float("nan")}],
        [{**events[0], "targets": 1}, events[1]],
    ]:
        with pytest.raises(ValueError):
            check_updates(wrong, row, 2)
