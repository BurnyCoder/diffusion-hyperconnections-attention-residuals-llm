"""Check timing totals independently from the devices that originally generated them."""

import pytest

from residual_lab.inference_resources import measure


def example():
    job = dict(
        rule="left", batch=2, samples=4, elapsed_s=3.0, resources=dict(allocated_gib=1.5, reserved_gib=2)
    )
    readings = []
    for rep, time, gpu, power in [(-1, 100, 100, 1000), (0, 1, 50, 36), (1, 2, 80, 72)]:
        sensor = dict(
            utc=str(rep),
            gpu_pct=gpu,
            cpu_cores=0.5,
            ram_gib=2,
            host_ram_gib=16,
            device_gib=4,
            power_w=power,
        )
        for i in range(job["batch"]):
            readings.append(dict(rep=rep, prompt_index=i, batch_s=time, sensors=dict(sensor)))
    return job, readings


def test_each_batch_once_and_no_warmup():
    """Only three measured seconds and 180 watt-seconds in total, even with repeated metadata."""
    job, items = example()
    result = measure(job, items)
    assert result["seconds"] == 3 and result["calls"] == 2
    assert result["gpu"] == 70 and result["cpu"] == 0.5
    assert result["wh"] == pytest.approx(0.05)
    assert result["vram"] == 1.5 and result["reserved"] == 2
    assert result["device"] == 4 and result["process"] == 2 and result["system"] == 16


def test_telemetry_is_not_imputed_or_counted_as_independent():
    job, items = example()
    for row in items:
        row["sensors"]["utc"] = "fixed"
        row["sensors"]["power_w"] = None
    r = measure(job, items)
    assert r["wh"] is None and r["readings"] == 1
    with pytest.raises(ValueError):
        measure(job, items[:-1])
    items[-1]["sensors"]["gpu_pct"] = -1
    with pytest.raises(ValueError):
        measure(job, items)


def test_published_time_is_reconciled_to_benchmark_jobs():
    """The same measured batch seconds must support the policy and run summaries."""
    from residual_lab.context import RESULTS, ROOT, read

    dashboard = read(ROOT / "docs/study.json")
    evaluated = [r["id"] for r in dashboard["runs"] if r["stage"] == "evaluated"]
    if not evaluated:
        assert "inference" not in dashboard
        return
    page = dashboard["inference"]
    record = read(RESULTS / "inference-resources.json")
    assert [row[0] for row in page["rows"]] == list(record["runs"]) == evaluated
    total = 0.0
    for name in evaluated:
        evaluation = read(RESULTS / name / "evaluation.json")
        observed = record["runs"][name]
        assert observed["summary"]["eval_min"] == evaluation["seconds"] / 60
        for job, actual in zip(evaluation["generation"], observed["jobs"], strict=True):
            assert job["rule"] == actual["rule"] and job["batch"] == actual["batch"]
            assert job["elapsed_s"] == pytest.approx(actual["seconds"])
            total += job["elapsed_s"]
    assert page["seconds"] == record["seconds"] == pytest.approx(total)
    for filename in ["README.md", "reports/progress.md", "reports/runs.md", "reports/compute.md"]:
        assert page["note"] in (ROOT / filename).read_text(encoding="utf-8")
