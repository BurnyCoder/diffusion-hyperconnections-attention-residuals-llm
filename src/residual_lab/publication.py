"""Render the dashboard, camera-ready figures and paper without executing a language model."""

import os
import threading
from datetime import datetime
from html import escape
from pathlib import Path

from playwright.sync_api import sync_playwright
from pypdf import PdfReader

from .art import FIGURES, LABELS
from .audit_sensitivity import publish as publish_audit
from .combinations import KEY, LIMIT, TITLE, html_combinations
from .comparison_views import comparison
from .completed_models import completed_models
from .compute import publish_resources
from .conference import print_poster
from .context import STUDY, write
from .examples import snapshot
from .heldout_plot import forest
from .highlights import highlights
from .interpretation import control_figure
from .outcomes import comparison as held_out_comparison
from .pair_report import publish_pairs
from .paper import manuscript
from .parameters import span
from .profiles import publish as publish_profiles
from .readme_media import export
from .reports import REPORTS
from .seed_plot import seed_figure, seed_note
from .server import server
from .trajectories import publish_trajectories
from .validation_effects import publish_validation


def poster(data, tall):
    """Use one measured coverage statement on both the social graphic and the large poster."""
    width, height = (1440, 2620) if tall else (1600, 900)
    deferred = sum(r["stage"] == "postponed" for r in data["runs"])
    active = len(data["runs"]) - deferred
    stage = f"{data['trained']}/{active} trained · {data['evaluated']}/{active} tested"
    caption = escape(data["conclusion"])
    # Allow comfortable vertical headroom for the completed-study decision and summary bar.
    chart_height = 250 if tall else 178 if data["analysis"].get("test", {}).get("D") else 243
    row = next((r for r in reversed(data["runs"]) if r["validation"]), None)
    view = data.get("comparison")
    audit = data.get("audit_sensitivity") or {}
    completed = bool(data.get("completed_models"))
    day = datetime.now().astimezone().strftime("%d %B %Y")
    if completed:
        stage += f" &nbsp; · &nbsp; {day} &nbsp; · &nbsp; Completed study &amp; independent audit"
    elif row:
        p = row["validation"][-1]
        stage += f" &nbsp; · &nbsp; Validation {row['id']} at {p['step']:,} updates &nbsp; · &nbsp; {p['nll']:.4f} nats/token"
    measurement = ""
    if tall and completed and audit:
        pd = audit["primary_D"]
        tb = audit["transfer_bytes"]
        sk = audit["sinkhorn"]
        rp = audit["robust_p_seed"]
        p_rep = max(rp["masked.S"], rp["three_way"], rp["ar.M-J"])
        measurement = (
            f"<h2>Independent audit &amp; key caveats · {day}</h2>"
            f"<p>Primary D = {pd['mean']:+.5f} is led by Seed 17 ({pd['seed17_share_pct']:.1f}%; "
            f"Seeds 29 &amp; 43 span zero; 3-seed p = {pd['p_seed']:.3f}, SE_total = {pd['se_total']:.5f}, "
            f"3-seed power {100 * pd['power_at_3']:.1f}% / N80 = {pd['seeds_for_80pct_power']}); "
            f"sub-additivity &amp; AR mHC−hybrid hold across 3/3 seeds (p ≤ {p_rep:.3f}). FineWeb-Edu Clean-128 "
            f"(n = {tb['windows_clean_128']}) halves masked mHC−hybrid to {tb['masked_mj_clean128_mean']:+.5f}; "
            f"zero-WD Sinkhorn errors reach {sk['mhc_max_col']:.4f} in mHC alone vs. {sk['hybrid_max_col']:.4f} in hybrids.</p>"
        )
    elif tall and row:
        p = row["validation"][-1]
        measurement = f"""<h2>Latest validation · {row["id"]} · {LABELS[row["family"]]} · {LABELS[row["residual"]]} · seed {row["seed"]}</h2>
        <p>With the true preceding tokens supplied, the model predicted {100 * p["accuracy"]:.2f}% of the hidden tokens correctly. At initialization its loss was {row["validation"][0]["nll"]:.4f} nats per token. This trajectory alone cannot identify a gain over another architecture.</p>"""
    updates = f"{data['updates']:,} updates per run" if data["updates"] else "Training tier pending"
    title = (
        "The hybrid beat plain diffusion on TinyStories"
        if view
        else "Can earlier layers help fill missing words?"
    )
    decision = (
        "<p class='decision'><b>mHC alone trained faster.</b> Neither diffusion loss advantage over the hybrid "
        "was significant after Holm correction or across training seeds.</p>"
        if view
        else ""
    )
    dimensions = (
        f"{len(view['test']['best'])} objectives × {len(view['designs'])} designs × {view['seeds']} seeds"
        if view
        else "Matched design"
    )
    extra = (
        f"""<h2>{TITLE}</h2><p class="key">{KEY}</p>{html_combinations()}<p class="key">{LIMIT}</p>
    <h2>One experiment, three ways to predict text</h2><img class="pipeline" src="figures/pipeline.svg">
    <div class="columns"><div><h2>What would count as a gain?</h2>
    <p>For each seed, subtract hybrid loss from standard loss. Then subtract the AR gain from the masked diffusion gain. A positive difference favors the hypothesis. An absolute masked benefit requires a positive masked gain, too.</p></div>
    <div><h2>How do we check it?</h2>
    <p>Compare the same story continuations, report every seed and resample documents in pairs. Probe frozen routes, test educational web text, flip facts in paired stories and time generation on one GPU.</p></div></div>"""
        if tall
        else ""
    )
    return (
        f"""<!doctype html><meta charset="utf-8"><style>
    *{{box-sizing:border-box}}body{{width:{width}px;height:{height}px;overflow:hidden;padding:{"64px" if tall else "44px 65px"};margin:0;font:24px/1.35 "Segoe UI",sans-serif;color:#172e35;background:#f7f8f3}}
    header,footer,.columns{{display:flex;justify-content:space-between;align-items:center;gap:32px}}
    header,footer{{font:600 19px/1.4 Consolas,monospace;letter-spacing:1px;color:#007b73}}
    h1{{font:normal {"62" if tall else "64"}px/1.04 Georgia;letter-spacing:-2.1px;margin:16px 0 13px}}
    .decision{{color:#184e4b;font-size:{"21" if tall else "23"}px}}
    h2{{font:600 30px "Segoe UI";margin:19px 0 10px}}p{{margin:9px 0}}.columns{{margin:24px 0;align-items:stretch}}
    .columns>div{{width:50%}}article{{background:white;padding:18px 28px;border:1px solid #d5dfd9;border-radius:20px;width:50%}}
    article h2{{margin:0;font-size:26px}}article img{{width:100%;height:{chart_height}px;display:block;margin:10px auto}}
    article p{{font-size:21px}}.bar{{color:white;background:#16343a;border-radius:15px;padding:20px 29px;font-size:23px;margin-top:24px}}
    .bar strong{{display:block;color:#a7e7cf;font:600 19px Consolas,monospace;margin-bottom:8px}}
    .combos{{border-collapse:collapse;font:20px/1.28 "Segoe UI";width:100%;margin:16px 0}}
    .combos th,.combos td{{padding:10px 12px;border-bottom:1px solid #cddcd8;text-align:left}}
    .combos th{{background:#16343a;color:white;font-size:18px}}
    .combos :is(td,th):nth-child(-n+3){{text-align:center}}.combos td:nth-child(4){{width:19%;font-weight:600}}
    .combos td:last-child{{font:18px Consolas;width:15%}}.combos tbody tr:last-child{{background:#c9eee4}}
    .combos a{{color:#006e66}}.key{{color:#40575e;font-size:20px}}
    .pipeline{{width:100%}}footer{{position:absolute;bottom:30px;left:64px;right:64px;border-top:1px solid #aebeba;padding-top:12px;font-size:17px}}
    </style><main><header><span>HYPERCURIOUS LAB &nbsp; / &nbsp; CAN EARLIER LAYERS HELP FILL MISSING WORDS?</span><span>{updates}</span></header>
    <h1>{title}</h1>{decision}
    <p>{dimensions}. Models with {span(data["sizes"])} parameters share story crops within each seed.</p>
    <div class="columns"><article><h2 style="color:#007b73">Direct hybrid &nbsp; / &nbsp; mHC + AttnRes</h2>
    <img src="figures/hybrid.svg"><p>Four persistent streams and a weighted read of earlier layers supply one shared sublayer.</p></article>
    <article><h2 style="color:#6751ae">Multi-Stream Attention Residuals</h2>
    <img src="figures/msar.svg"><p>Keep a raw view and three filtered views. Each one attends over depth before the model combines them.</p></article></div>
    {extra}{measurement}<div class="bar"><strong>{stage}</strong>{caption}</div></main>
    <footer><span>Libor “Burny” Burian &nbsp; · &nbsp; Hypercurious Lab</span><span>{STUDY["prefix"]} visible tokens &nbsp; / &nbsp; {STUDY["context"] - STUDY["prefix"]} scored tokens &nbsp; / &nbsp; TinyStories</span></footer>""",
        width,
        height,
    )


def browser_for(playwright):
    """Use the host browser when available and Playwright's own Chromium otherwise."""
    candidates = [
        os.getenv("RESLAB_BROWSER"),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    ]
    binary = next((str(p) for p in candidates if p and Path(p).exists()), None)
    return playwright.chromium.launch(headless=True, executable_path=binary, args=["--disable-gpu"])


def check_comparisons(page, view):
    """Exercise all display options after loading the run matrix can update its labels."""
    for metric, label in (("web", "Web loss"), ("minutes", "Train time"), ("test", "Story loss")):
        button = page.locator(f'[data-metric-view="{metric}"]')
        assert button.inner_text() == label
        button.click()
        cells = page.locator("#scoreGrid tbody td")
        expected = [v for row in view[metric]["rows"] for v in row]
        assert cells.all_text_contents() == expected
        assert page.locator("#scoreGrid .lowest").count() == len(view[metric]["best"])
        for column, row in enumerate(view[metric]["best"], 1):
            assert cells.nth(row * len(view[metric]["columns"]) + column).get_attribute("class") == "lowest"
    for key, name in (("probes", "probeRows"), ("interventions", "interventionRows")):
        actual = page.locator(f"#{name} tbody td").all_text_contents()
        assert actual == [value for row in view[key]["rows"] for value in row]
    gif = page.locator("#choiceGif")
    for frame in ("next-token.gif", "original-token.png"):
        page.locator("#gifToggle").click()
        gif.evaluate("img=>img.decode()")
        assert gif.get_attribute("src") == "figures/" + frame
    page.locator("#toggleMovie").click()
    assert page.locator("#replayMovie video").is_visible()
    page.locator("#toggleMovie").click()
    assert page.locator("#pair-sequence").is_visible()
    page.evaluate("window.scrollTo(0,0)")


def render(data):
    """Reject overflowing pages, missing local images, browser errors and omitted disclosures."""
    vectors = snapshot(data, FIGURES.parent / "examples.json")
    validation = publish_validation(data, vectors, REPORTS.parent)
    data["validation_effects"] = validation
    publish_trajectories(data, REPORTS.parent)
    budget = publish_resources(data, REPORTS.parent)
    data["highlights"] = highlights(data, validation, budget)
    data["heldOut"] = held_out_comparison(data["analysis"])
    data["completed_models"] = completed_models(data)
    data["audit_sensitivity"] = publish_audit(data)
    data["pairwise"] = publish_pairs(data) if data["completed_models"] else {}
    data["comparison"] = comparison(data)
    if plot := seed_figure(data):
        plot.save("seed-gains")
        data["seed_note"] = seed_note(data)
    else:
        data.pop("seed_note", None)
    if plot := forest(data["analysis"].get("test", {})):
        plot.save("held-out")
    if plot := control_figure(data):
        plot.save("paired-controls")
        for seed in STUDY["seed_order"]:
            if subset := control_figure(data, seed):
                subset.save(f"paired-controls-{seed}")
    # One atomic snapshot keeps dashboard intervals synchronized with the paper's seed coverage.
    profiles = publish_profiles(data)
    render_edition(data, validation, profiles, budget)


def render_edition(data, validation, profiles, budget):
    """Print the existing HTML source and capture interactive evidence at the same revision."""
    if data.get("comparison"):
        # Generate the paper's stills from the actual GIF and video frames before typesetting.
        export()
    write(
        FIGURES.parent / "study.json",
        dict(data, readouts=profiles, budget=budget),
    )
    manuscript(data, validation, profiles)
    with server(0) as site, sync_playwright() as pw:
        thread = threading.Thread(target=site.serve_forever, daemon=True)
        thread.start()
        browser = browser_for(pw)
        page = browser.new_page(viewport={"width": 1440, "height": 1080}, reduced_motion="reduce")
        failures = []
        page.on("pageerror", lambda e: failures.append(str(e)))
        page.goto(f"http://127.0.0.1:{site.server_port}/?snapshot")
        page.wait_for_selector("#rows tr")
        assert page.locator("#rows tr").count() == len(data["runs"])
        available = [r["id"] for r in data["runs"] if r.get("replay_exact")]
        if page.locator("#rows a").evaluate_all("links => links.map(a => a.getAttribute('href'))") != [
            f"chat.html?run={name}" for name in available
        ]:
            raise ValueError("Run matrix chat links differ from the verified checkpoints")
        if page.locator("#rows [data-size]").all_text_contents() != [
            f"{data['sizes'][row['residual']]:,}" for row in data["runs"]
        ]:
            raise ValueError("The dashboard parameter counts differ from the weight inventory")
        if page.locator("#edition dd").all_text_contents() != [s for _, s in data["highlights"]]:
            raise ValueError("The dashboard highlights differ from the saved evidence")
        if data.get("seed_note") and (
            page.locator("#seedNote").text_content() != data["seed_note"]
            or not page.locator("#seedChart").is_visible()
        ):
            raise ValueError("The per-seed result is missing from the dashboard")
        if data.get("secondary"):
            page.wait_for_selector("#probeChart")
            for record in data["runs"]:
                if record["stage"] != "evaluated":
                    continue
                page.select_option("#choose", record["id"])
                resources = page.locator("#resources").text_content()
                for label, key in [("Story test", "test"), ("Web test", "web")]:
                    if f"{label} {record[key]:.5f} nats" not in resources:
                        raise ValueError(f"{record['id']} {label} differs from the evaluation")
                if page.locator("#chatRun").get_attribute("href") != "chat.html?run=" + record["id"]:
                    raise ValueError("Chat URL differs from the selected checkpoint")
            page.select_option("#choose", data["current"])
        for key, target in [
            ("hardware", "hardwareRows"),
            ("pairwise", "pairRows"),
            ("completed_models", "completedRows"),
            ("wave_costs", "waveRows"),
            ("matched_costs", "costRows"),
            ("inference", "generationRows"),
            ("coverage", "seedProgress"),
            ("heldOut", "heldRows"),
        ]:
            expected = [str(x) for row in data.get(key, {}).get("rows", []) for x in row]
            if page.locator(f"#{target} td").all_text_contents() != expected:
                raise ValueError(f"{key} table differs from the saved evidence")
        page.wait_for_selector("#combinations tbody tr")
        assert page.locator("#combinations tbody tr").count() == 8
        if data.get("comparison"):
            check_comparisons(page, data["comparison"])
        page.wait_for_function("() => Array.from(document.images).every(i=>i.complete && i.naturalWidth)")
        page.screenshot(path=FIGURES / "dashboard.png")
        page.locator("#combinations").screenshot(path=FIGURES / "combinations.png")
        # An output-head lookup must use the chosen run's archived values, never the prior selection.
        if profiles:
            for name, trace in profiles.items():
                page.select_option("#readRun", name)
                page.locator("#readStep").press("End")
                values = page.locator("#readSummary b").all_text_contents()
                if values[0] != "Output head" or any(
                    abs(float(shown) - measured) > 0.000051
                    for shown, measured in zip(values[1:], trace[-1], strict=True)
                ):
                    raise ValueError(f"{name} profile differs from archived head")
                page.locator("#readStep").press("Home")
        # A pending split must never reuse the previous graph. Verify each selectable group.
        page.select_option("#effectPanel", "validation")
        page.locator("#effects").screenshot(path=FIGURES / "effects.png")
        for panel in ("test", "transfer", "transfer_ascii", "validation"):
            expected = validation if panel == "validation" else data["analysis"].get(panel, {})
            page.select_option("#effectPanel", panel)
            for group in ("ar", "block", "across", "masked"):
                page.select_option("#effectGroup", group)
                keys = page.locator("#effectRows [data-effect]").evaluate_all(
                    "rows => rows.map(row => row.dataset.effect)"
                )
                wanted = {k for k in expected if (k.split(".")[0] if "." in k else "across") == group}
                if set(keys) != wanted or len(keys) != len(wanted):
                    raise ValueError(f"{panel} / {group} chart differs from evidence")
        if data["trained"]:
            page.wait_for_selector("#reader:not([hidden])")
            for side in "AB":
                name = page.locator("#model" + side).input_value()
                if name:
                    row = next(r for r in data["runs"] if r["id"] == name)
                    answer = page.locator("#answer" + side).inner_text()
                    assert f"{row['parameters']:,} parameters" in answer
            page.locator("#stories").screenshot(path=FIGURES / "stories.png")
            page.select_option("#storyIndex", "15")
            page.locator("#strips button").nth(31).click()
            assert page.locator("#inspection b").inner_text().startswith("Position 32 ")
            assert page.locator("#strips button").count() == 32 * min(2, data["trained"])
        page.locator("#combinations button", has_text="T13").click()
        assert page.locator("#choose").input_value() == "T13"
        page.select_option("#family", "block")
        page.locator("#tokens button").nth(9).click()
        assert page.locator("#tokens button").count() == 32
        # Await each diagram before navigating away, keeping MSAR selected for the phone preview.
        # https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/decode
        route = page.locator("#route")
        for design in sorted(data["sizes"], key=lambda name: name == "msar"):
            page.select_option("#style", design)
            route.evaluate("image => image.decode()")
            assert route.get_attribute("src") == f"figures/{design}.svg"
            size = data["sizes"][design]
            assert f"{size:,} parameters" in page.locator("#explain").inner_text()
        page.select_option("#seed", "17")
        assert page.locator("#rows tr").count() == 15
        for width in (1380, 1051, 1050, 768, 560, 320, 390):
            page.set_viewport_size({"width": width, "height": 844})
            page.evaluate("window.scrollTo({top:0, behavior:'instant'})")
            if page.evaluate("document.documentElement.scrollWidth>document.documentElement.clientWidth"):
                raise ValueError(f"Horizontal dashboard overflow at {width}px")
            if data.get("comparison") and page.locator("#scoreGrid").evaluate(
                "el => el.scrollWidth > el.parentElement.clientWidth"
            ):
                raise ValueError(f"The score grid is clipped at {width}px")
            if data.get("completed_models") and page.locator("#completedModels .table").evaluate(
                "el => el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1"
            ):
                raise ValueError(f"Completed scores require a nested scroll area at {width}px")
        page.screenshot(path=FIGURES / "phone.png")
        # Test the screen layout separately. The print edition fixes the page size to A4.
        if data.get("comparison"):
            page.goto(f"http://127.0.0.1:{site.server_port}/paper.html")
            for width in (320, 390, 768, 1440):
                page.set_viewport_size({"width": width, "height": 900})
                if page.evaluate("document.documentElement.scrollWidth>innerWidth") or page.locator(
                    ".front-grid"
                ).evaluate("t=>t.scrollWidth>t.parentElement.clientWidth"):
                    raise ValueError(f"Web paper width exceeded at {width}px")
            frame = page.locator("#token-gif")
            for name in ("next-token.gif", "original-token.png"):
                page.locator("#movie-switch").click()
                frame.evaluate("img=>img.decode()")
                assert frame.get_attribute("src") == "figures/" + name
            for button in page.locator("button[data-replay]").all():
                button.click()
                page.locator(".trace img").evaluate("img=>img.decode()")
                button.click()
                assert page.locator(".trace img").count() == 0
        for tall, name in [(False, "social"), (True, "poster")]:
            content, width, height = poster(data, tall)
            page.set_viewport_size({"width": width, "height": height})
            page.set_content(content)
            page.wait_for_function(
                "() => Array.from(document.images).every(i=>i.complete && i.naturalWidth)"
            )
            gap = page.evaluate(
                "document.querySelector('footer').getBoundingClientRect().top-document.querySelector('main').getBoundingClientRect().bottom"
            )
            if gap < 6:
                raise ValueError(f"{name} footer margin {gap}")
            page.screenshot(path=FIGURES / f"{name}.png")
        if data.get("comparison"):
            print_poster(page, data)
        page.emulate_media(media="print")
        page.goto((REPORTS / "paper.html").as_uri())
        if page.locator(".models").count() and page.locator(".models").evaluate(
            "el => el.scrollWidth > el.clientWidth + 1"
        ):
            raise ValueError("Completed model columns exceed the paper margins")
        page.wait_for_function("() => Array.from(document.images).every(i=>i.complete && i.naturalWidth)")
        lengths = page.locator(".content").evaluate_all(
            "els=>els.map(el=>Math.max(el.scrollHeight-el.clientHeight,el.scrollWidth-el.clientWidth))"
        )
        if max(lengths) > 1:
            raise ValueError(f"Paper overflow, pixels {lengths}")
        # Chromium derives the PDF outline from the same semantic headings used for web navigation.
        # https://playwright.dev/python/docs/api/class-page#page-pdf
        page.pdf(
            path=REPORTS / "paper.pdf",
            print_background=True,
            prefer_css_page_size=True,
            tagged=True,
            outline=True,
        )
        browser.close()
        site.shutdown()
        thread.join()
    pdf = PdfReader(REPORTS / "paper.pdf")
    last_text = pdf.pages[-1].extract_text()
    if len(pdf.pages) != len(lengths) or "Codex" not in last_text or "Antigravity" not in last_text or failures:
        raise ValueError(f"Invalid rendering {len(pdf.pages)} pages, {failures}")
