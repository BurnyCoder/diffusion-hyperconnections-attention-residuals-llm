"""Guard the sign and completeness of the exploratory validation comparison."""

from residual_lab.comparisons import grouped, signed, stories, validation_table


def toy(name, style, value, step=10, seed="17"):
    """Use one unambiguous story and a recognizable shared example."""
    return dict(
        id=name,
        seed=seed,
        family="masked",
        residual=style,
        parameters=1712 if style == "hybrid" else 1612,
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


def test_paper_examples_match_the_table():
    """Keep the original sample, including markup characters, until the target renderer escapes it."""
    import pytest

    from residual_lab.comparisons import matched_story
    from residual_lab.paper import html_table

    group = {"hybrid": toy("T01", "hybrid", 2.0), "standard": toy("T03", "standard", 3.0)}
    (prompt, reference), rows = matched_story(group)
    assert prompt == "a" and reference == "b"
    assert [row[0] for row in rows] == ["T03", "T01"]
    assert rows[-1][-1] == " |story\n<model>"
    assert "&lt;model&gt;" in html_table(["Run", "Method", "Loss", "Accuracy", "Text"], rows)
    group["hybrid"]["validation"][-1]["example"]["reference"] = "another ending"
    with pytest.raises(ValueError, match="Mismatched"):
        matched_story(group)


def test_status_by_design_never_promotes_a_partial_score():
    """Make all run IDs discoverable without filling in a final score from an earlier checkpoint."""
    completed = toy("T01", "hybrid", 2.0)
    partial = toy("T03", "standard", 7.77777, 9)
    partial["step"] = 9
    planned = dict(toy("T13", "hybrid", 0.0, seed="29"), stage="planned", validation=[], step=None)
    later = dict(planned, id="T25", seed="43", stage="postponed")
    text = validation_table(dict(updates=10, runs=[completed, partial, planned, later]))
    assert "T01<br>2.00000" in text
    assert "T03<br>90% saved" in text
    assert "T13<br>Planned" in text
    assert "T25<br>On hold" in text
    assert "| Seed<br>Objective |" in text
    assert "| 29<br>Masked |" in text
    assert all(line.count("|") == 9 for line in text.splitlines() if line.startswith("|"))
    assert "7.77777" not in text and "0.00000" not in text and "+5.77777" not in text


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
    assert "| T01 | Direct hybrid | 1,712 |" in text
    assert "| T03 | Standard | 1,612 |" in text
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
