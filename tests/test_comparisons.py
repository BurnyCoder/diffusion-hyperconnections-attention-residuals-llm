"""Guard the sign and completeness of the exploratory validation comparison."""

from residual_lab.comparisons import grouped, signed, stories


def toy(name, style, value, step=10, seed="17"):
    """Use one unambiguous story and a recognizable shared example."""
    return dict(
        id=name,
        seed=seed,
        family="masked",
        residual=style,
        stage="trained" if step == 10 else "partial",
        validation=[
            dict(
                step=step,
                nll=value,
                accuracy=0.5,
                example=dict(prompt="a", reference="b", output=" |story\n<model>"),
            )
        ],
    )


def test_completion_required_at_identical_seed():
    """Never use the last measurement of another seed or an unfinished baseline as a control."""
    data = dict(
        updates=10,
        runs=[
            toy("T01", "hybrid", 2.0),
            toy("T03", "standard", 3.0, 9),
            toy("T15", "standard", 4.0, seed="29"),
        ],
    )
    groups = grouped(data)
    assert len(groups) == 2 and "standard" not in groups["17", "masked"]
    assert signed(groups["17", "masked"], "standard", "hybrid") is None
    data["runs"][1] = toy("T03", "standard", 3.0)
    group = grouped(data)["17", "masked"]
    assert signed(group, "standard", "hybrid") == 1.0
    assert signed(group, "hybrid", "standard") == -1.0
    assert signed(group, "mhc", "hybrid") is None


def test_examples_share_a_reference_and_preserve_markdown():
    """Untrusted generated text must not inject table cells or embedded HTML."""
    group = grouped(dict(runs=[toy("T01", "hybrid", 2.0), toy("T03", "standard", 3.0)], updates=10))
    text = stories(group["17", "masked"])
    assert "T01" in text and "T03" in text and "<model>" not in text and " |story" not in text


def test_reject_mixed_prefixes():
    """A public comparison should not silently put two prompts under one reference."""
    import pytest

    rows = [toy("T01", "hybrid", 1.0), toy("T03", "standard", 3.0)]
    rows[0]["validation"][-1]["example"]["prompt"] = "different"
    with pytest.raises(ValueError):
        stories(grouped(dict(runs=rows, updates=10))["17", "masked"])


def test_curve_files_refresh_independently(tmp_path, monkeypatch):
    """A seed-specific panel must never overwrite the chart covering all available seeds."""
    from residual_lab import art

    monkeypatch.setattr(art, "FIGURES", tmp_path)
    data = dict(runs=[toy("T01", "hybrid", 2.0), toy("T13", "hybrid", 3.0, seed="29")])
    art.curves(data)
    art.curves(data, seed="17")
    all_seeds = (tmp_path / "nll-tokens.svg").read_text(encoding="utf-8")
    panel = (tmp_path / "nll-tokens-17.svg").read_text(encoding="utf-8")
    assert "Seed 29" in all_seeds and "Seed 17" in all_seeds
    assert "Seed 29" not in panel and "Seed 17" in panel
