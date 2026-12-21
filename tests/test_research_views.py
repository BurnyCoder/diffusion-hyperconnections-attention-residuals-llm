"""Prevent the paper, dashboard, summary and model card from giving different answers."""

import re
import xml.etree.ElementTree as ET
from html import unescape
from statistics import mean

from pypdf import PdfReader

from residual_lab.context import RESULTS, ROOT, STUDY, read
from residual_lab.publish import model_card
from residual_lab.readme import overview_table

WEB = ROOT / "docs"
REPORTS = ROOT / "reports"
SNAPSHOT = WEB / "study.json"


def text(doc):
    return " ".join(unescape(re.sub(r"<[^>]*>", " ", doc)).split())


def test_model_card_vectors_have_intrinsic_dimensions():
    """A viewBox by itself can collapse to zero inside a shrink-to-fit Hub link."""
    for path in (WEB / "figures").glob("*.svg"):
        root = ET.parse(path).getroot()
        width, height = root.attrib["viewBox"].split()[-2:]
        assert root.get("width") == width and root.get("height") == height, path.name
        assert float(width) > 0 and float(height) > 0


def test_hidden_targets_and_minutes_are_recomputed_for_every_design():
    """Compute each cell separately from raw run records and check what the website highlights."""
    data = read(SNAPSHOT)
    views = data["comparison"]
    for field in ("test", "web", "minutes"):
        panel = views[field]
        for j, family in enumerate(("masked", "block", "ar")):
            values = []
            for row, design in zip(panel["rows"], views["designs"], strict=True):
                jobs = [r for r in data["runs"] if r["family"] == family and r["residual"] == design]
                assert [int(r["seed"]) for r in jobs] == STUDY["seed_order"]
                if field == "minutes":
                    value = mean(read(RESULTS / r["id"] / "train.json")["elapsed"] / 60 for r in jobs)
                    assert row[j + 1] == f"{value:.2f}"
                else:
                    split = "test" if field == "test" else "transfer"
                    value = mean(read(RESULTS / r["id"] / "evaluation.json")[split]["nll"] for r in jobs)
                    assert row[j + 1] == f"{value:.5f}"
                values.append(value)
            assert panel["best"][j] == values.index(min(values))


def test_publications_keep_the_verdict_early_and_the_original_examples():
    """Readers get the comparison before the operational history, with reference words kept intact."""
    data = read(SNAPSHOT)
    card = model_card(data, "revision")
    summary = (REPORTS / "summary.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    expected_images = set(re.findall(r"!\[[^\]]+\]\((?:\.\./)?docs/figures/([^)]+)\)", readme))
    for doc in (card, summary, readme):
        assert set(re.findall(r"!\[[^\]]+\]\((?:\.\./)?docs/figures/([^)]+)\)", doc)) == expected_images
        assert overview_table(data) in doc[:3000]
        assert "mHC alone trained faster" in doc[:1000]
        assert data["pairwise"]["answer"] in doc
        assert doc.index("next-token.gif") < doc.index("### Completed models by objective")
        for media in (
            "token-replay.mp4",
            "denoising.svg",
            "token-replay.svg",
            "hybrid.svg",
            "pipeline.svg",
        ):
            assert media in doc
        for run in ("T01", "T03", "T05", "T07", "T37", "T09", "T08"):
            item = read(RESULTS / run / "validation" / f"{data['updates']}.json")[0]
            assert item["output"].strip().replace("\n", "<br>") in doc
            assert item["reference"].strip() in doc
        assert "Random guesses" in doc and "Key fact removed" in doc
        assert "Remove depth read" in doc and "Uniform depth weights" in doc
    assert "Codex" not in card and "Codex" not in summary
    assert "](results/" not in card and "](results/" not in summary
    for anchor in (
        "Predicting the original ending",
        "Masked and block diffusion, one token per step",
        "Four masked positions per round",
    ):
        assert card.count("### " + anchor + "\n") == 1


def test_each_seed_cell_is_the_difference_of_two_frozen_scores():
    """Include both signs, all three reference pairs, both objectives and every seed."""
    data = read(SNAPSHOT)
    path = WEB / "figures/hybrid-by-seed.svg"
    labels = [node.text for node in ET.parse(path).findall("./{*}text")]
    cells = {
        (run["family"], run["residual"], int(run["seed"])): read(RESULTS / run["id"] / "evaluation.json")[
            "test"
        ]["nll"]
        for run in data["runs"]
    }
    signed = []
    for family in ("masked", "block"):
        for pair in ((family, "mhc"), (family, "attnres"), ("ar", "hybrid")):
            gains = [cells[*pair, s] - cells[family, "hybrid", s] for s in STUDY["seed_order"]]
            signed.extend(f"{d:+.5f}".replace("-", "−") for d in [*gains, mean(gains)])
    assert [v for v in labels if re.fullmatch(r"[+−]\d\.\d{5}", v)] == signed
    for doc in (ROOT / "README.md", WEB / "index.html", REPORTS / "paper.html", REPORTS / "pairwise.md"):
        assert path.name in doc.read_text(encoding="utf-8")


def test_paper_first_page_and_print_fallbacks():
    """The PDF has a usable answer and print equivalents even with no browser or network."""
    data = read(SNAPSHOT)
    paper = (REPORTS / "paper.html").read_text(encoding="utf-8")
    edition = (WEB / "paper.html").read_text(encoding="utf-8")
    assert paper.replace("../docs/figures/", "figures/") == edition
    assert data["pairwise"]["answer"] in paper.split("</section>")[0]
    assert "mHC alone trained faster" in text(paper.split("</section>")[0])
    pdf = PdfReader(REPORTS / "paper.pdf")
    first = pdf.pages[0].extract_text()
    for row in data["comparison"]["test"]["rows"]:
        assert all(value in first for value in row[1:])
    assert "Hypercurious Lab" in first and "burian.lib@gmail.com" in first
    assert "Codex" in pdf.pages[-1].extract_text()
    links = {a.get_object().get("/A", {}).get("/URI") for p in pdf.pages for a in p.get("/Annots", [])}
    for media in ("next-token.gif", "token-replay.mp4", "#denoising", "#token-replay"):
        assert media in paper
        assert any(media in (uri or "") for uri in links)
    plain = text(paper)
    assert "Random guesses" in plain and "Key fact removed" in plain
    assert "Uniform depth weights" in plain and "Remove depth read" in plain
    assert "Discussion" in plain and "Conclusion" in plain and "Introduction" in plain
    for field in ("probes", "interventions"):
        for row in data["comparison"][field]["rows"]:
            assert " ".join(row) in plain
    assert len(pdf.pages) == paper.count("</section>")
    assert pdf.outline


def test_conference_poster_records_the_comparison_at_actual_print_size():
    """Verify all means and the page dimensions against the 2026 main-conference format."""
    data = read(SNAPSHOT)
    pdf = PdfReader(REPORTS / "poster.pdf")
    assert len(pdf.pages) == 1
    page = pdf.pages[0]
    for points, cm in [(page.mediabox.width, 140), (page.mediabox.height, 90)]:
        assert abs(float(points) * 2.54 / 72 - cm) < 0.1
    poster = page.extract_text()
    for row in data["comparison"]["test"]["rows"]:
        assert all(value in poster for value in row[1:])
    mhc = data["pairwise"]["rows"][0]
    assert mhc[2] in poster and mhc[4] in poster
    # Chromium writes the small-cap affiliation in the PDF as uppercase glyphs.
    assert "hypercurious lab" in poster.casefold()
    assert "Libor" in poster and "Burian" in poster and "burian.lib@gmail.com" in poster
    assert "FineWeb-Edu" in poster
    for path in [WEB / "index.html", REPORTS / "paper.html", ROOT / "README.md"]:
        assert "poster.pdf" in path.read_text(encoding="utf-8")


def test_website_preserves_publication_navigation_and_motion_controls():
    """All original readers and diagrams remain available beside the new comparison."""
    index = (WEB / "index.html").read_text(encoding="utf-8")
    for feature in (
        "pairs",
        "design",
        "monitor",
        "token-replay",
        "denoising",
        "runs",
        "stories",
        "effects",
    ):
        assert index.count(f'id="{feature}"') == 1
    assert index.index('id="scoreGrid"') < index.index('id="highlights"')
    for media in (
        "token-replay.mp4",
        "next-token.gif",
        "paper.html",
        "poster.png",
        "social.png",
        "pipeline.svg",
    ):
        assert media in index
    assert "<video controls" in index and 'id="gifToggle"' in index
    assert 'id="probeRows"' in index and 'id="interventionRows"' in index
    assert "Codex" not in index
