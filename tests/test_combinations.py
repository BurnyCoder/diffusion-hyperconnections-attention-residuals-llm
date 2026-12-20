"""The headline table must enumerate the core factorial design, separately from its extensions."""

from itertools import product

from residual_lab.combinations import combinations, markdown
from residual_lab.context import RUNS


def test_all_eight_cells_are_matched():
    """Each three-bit pattern occurs once and has exactly its own three registered seed IDs."""
    rows = combinations()
    assert len(rows) == 8
    assert {tuple(row["flags"]) for row in rows} == set(product((False, True), repeat=3))
    assert rows[-1]["flags"] == [True, True, True]
    assert rows[-1]["ids"] == ["T01", "T13", "T25"]
    assert {k for r in rows for k in r["ids"]} == {
        r["id"] for r in RUNS if r["family"] != "block" and r["residual"] != "msar"
    }
    for row in rows:
        assert len(row["ids"]) == 3
        assert row["url"].startswith("https://")


def test_pair_table_limitations():
    """Variant evidence cannot be presented as a verified canonical gain."""
    text = markdown()
    assert "mHC-lite" in text and "Kairos" in text and "held-out" in text
    assert "1.861" in text and "3.5422" in text and "0.386" in text
    assert "never" not in text and "first ever" not in text


def test_linked_sources_and_runs_in_all_formats():
    """A missing row or link in any rendered edition would weaken the comparison."""
    from residual_lab.combinations import html_combinations
    from residual_lab.context import ROOT, read

    expected = combinations()
    assert read(ROOT / "docs/combinations.json")["rows"] == expected
    for path in ["README.md", "reports/combinations.md", "reports/summary.md"]:
        assert markdown() in (ROOT / path).read_text(encoding="utf-8")
    assert html_combinations() in (ROOT / "reports/paper.html").read_text(encoding="utf-8")
    for item in expected:
        assert item["url"] in html_combinations()
        assert all(run in html_combinations() for run in item["ids"])
