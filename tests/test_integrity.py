"""Adversarial checks on saved evidence, run without constructing any Transformer."""

import math

import numpy as np
import pytest

from residual_lab.integrity import check_panel, check_updates, records, target_count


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


def test_archive_replay(tmp_path):
    """The result decoder reads independent JSON lines across buffer boundaries."""
    from residual_lab.evaluate import dump_records

    path = tmp_path / "records.jsonl.zst"
    rows = [dict(step=i, loss=np.arange(128).tolist()) for i in range(500)]
    dump_records(path, rows)
    assert list(records(path)) == rows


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
