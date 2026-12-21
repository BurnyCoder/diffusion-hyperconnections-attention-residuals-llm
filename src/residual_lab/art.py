"""Vector architecture diagrams and measured curves for the website, README and paper."""

from html import escape

from .context import ROOT

FIGURES = ROOT / "docs/figures"
INK, GREEN, VIOLET, ORANGE = "#172e35", "#007b73", "#6751ae", "#b94d2c"
COLORS = dict(hybrid=ORANGE, msar=VIOLET, standard=INK, mhc=GREEN, attnres="#286cb3")
LABELS = dict(
    hybrid="Direct hybrid",
    msar="MSAR",
    standard="Standard",
    mhc="mHC",
    attnres="AttnRes",
    ar="AR",
    masked="Masked",
    block="Block",
)


class SVG:
    """Small reusable subset of SVG for diagrams that remain legible as vector art."""

    def __init__(self, width, height, description):
        # A shrink-to-fit image link on the Hub needs intrinsic dimensions. Keep the
        # matching viewBox so the same drawing can scale to a phone or a printed page.
        # https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/svg
        self.items = [
            f'<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg" '
            f'viewBox="0 0 {width} {height}" role="img">',
            f"<title>{escape(description)}</title>",
            "<style>text{font-family:Segoe UI,Arial,sans-serif;font-variant-numeric:tabular-nums}"
            ".flow{stroke-dasharray:6 6;animation:pass 2s linear infinite}"
            "@keyframes pass{to{stroke-dashoffset:-24}}"
            "@media(prefers-reduced-motion:reduce){.flow{animation:none}}</style>",
        ]

    def label(self, x, y, txt, size=16, color=INK, weight=500, anchor="middle"):
        self.items.append(
            f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" '
            f'font-size="{size}" font-weight="{weight}">{escape(str(txt))}</text>'
        )

    def box(self, x, y, w, h, fill, border="none", radius=10):
        self.items.append(
            f'<rect x="{x}" y="{y}" rx="{radius}" width="{w}" height="{h}" '
            f'fill="{fill}" stroke="{border}" stroke-width="1.5"/>'
        )

    def line(self, path, color=INK, animated=False, thick=2):
        style = ' class="flow"' if animated else ""
        self.items.append(f'<path d="{path}" stroke="{color}" fill="none" stroke-width="{thick}"{style}/>')

    def dot(self, x, y, r, color):
        self.items.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')

    def save(self, name):
        (FIGURES / f"{name}.svg").write_text(
            "\n".join(self.items + ["</svg>"]), encoding="utf-8", newline="\n"
        )


def diagram(style):
    """Show read, shared computation and residual update as separate operations."""
    doc = SVG(620, 300, LABELS[style] + " residual path")
    blocks = {
        "hybrid": [
            ("Four streams", "Sigmoid read", "4 × 4 transport"),
            ("Depth groups", "Softmax read", "Sum raw outputs"),
        ],
        "msar": [
            ("Source history", "Raw + 3 filters", "Widths 4, 8, 12"),
            ("Four views", "Depth softmax", "One per view"),
        ],
        "standard": [("One state", "Identity read", "Carry forward")],
        "mhc": [("Four streams", "Sigmoid read", "4 × 4 transport")],
        "attnres": [("Depth groups", "Softmax read", "Sum raw outputs")],
    }[style]
    for i, (name, read, update) in enumerate(blocks):
        y = 33 + i * 128 if len(blocks) == 2 else 97
        c = VIOLET if name in ("Four views", "Depth groups") else GREEN
        fill = "#f3effc" if c == VIOLET else "#e2f5ef"
        doc.label(78, y - 11, name, 16, c, 650)
        doc.box(6, y, 144, 74, fill, c)
        if name == "Depth groups":
            for j, h in enumerate((26, 34, 48, 20)):
                doc.box(26 + j * 28, y + 58 - h, 19, h, c, radius=4)
        else:
            for j in range(4 if name != "One state" else 1):
                y1 = y + (13 + 16 * j if name != "One state" else 37)
                doc.line(f"M24 {y1} H132", c, False, 4)
                doc.dot(42 + 21 * j, y1, 5, c)
        doc.line(f"M150 {y + 37} H172", c, True)
        doc.box(172, y + 9, 145, 56, fill)
        doc.label(244, y + 33, read, 16, c, 650)
        doc.label(244, y + 52, update, 13, INK)
        if style == "msar":
            if i == 0:
                doc.line("M317 70 H340 V132 H3 V198 H6", c, True)
            else:
                doc.line("M317 198 H345 V134 H355", c, True)
        else:
            doc.line(f"M317 {y + 37} H346 V134 H355", c, True)
    fusion = {"hybrid": "+", "msar": "Gate"}.get(style, "→")
    doc.dot(382, 134, 27, INK)
    doc.label(382, 141, fusion, 17 if style == "msar" else 24, "white", 700)
    doc.line("M409 134 H441", ORANGE, True)
    doc.box(441, 83, 172, 102, "#fff0e6", ORANGE)
    doc.label(527, 111, "RMSNorm", 17, ORANGE, 650)
    doc.label(527, 138, "Attention or", 17, INK, 600)
    doc.label(527, 160, "SwiGLU", 17, INK, 600)
    doc.line("M527 185 V239", ORANGE, True)
    doc.box(344, 237, 270, 48, "#fff0e6")
    footer = {
        "hybrid": "One delta → both histories",
        "msar": "Refresh group sum and views",
        "mhc": "Gated write to four streams",
        "standard": "Add delta to input",
        "attnres": "Append to current sum",
    }[style]
    doc.label(479, 267, footer, 16, ORANGE, 650)
    doc.save(style)


def pipeline(data):
    """Show the experimental unit and where the models differ in their targets."""
    doc = SVG(1200, 374, "Training and matched continuation evaluation")
    doc.box(0, 0, 1200, 374, "#f7f8f3")
    for x, label in [(33, "01   DATA"), (341, "02   TRAINING"), (766, "03   FIXED EVALUATION")]:
        doc.label(x, 38, label, 17, INK, 700, "start")
    doc.box(28, 66, 253, 218, "#dff4eb")
    doc.label(154, 108, "TinyStories", 28, GREEN, 650)
    for i, txt in enumerate(
        ["Overlap screening", "Training-only BPE", "One crop per story", "Shared seed order"]
    ):
        doc.label(154, 151 + 30 * i, txt, 19)
    for idx, (title, desc, c) in enumerate(
        [
            ("Masked", "Uniform positive mask count", GREEN),
            ("Block", "Clean history + noisy block", VIOLET),
            ("AR", "Shift input by one position", ORANGE),
        ]
    ):
        y = 63 + 78 * idx
        doc.line(f"M281 170 H305 V{y + 33} H336", c, True)
        doc.box(336, y, 363, 65, "white", c)
        doc.label(350, y + 24, title, 18, c, 700, "start")
        doc.label(350, y + 48, desc, 17, INK, 500, "start")
        doc.line(f"M699 {y + 33} H729 V170 H757", c, True)
    doc.box(757, 66, 415, 218, "#e8e7f7")
    doc.label(964, 109, "96 visible  +  32 hidden", 24, VIOLET, 700)
    for j in range(16):
        doc.box(782 + j * 23, 132, 19, 30, GREEN if j < 12 else "#fff", GREEN if j < 12 else VIOLET, 4)
    doc.label(964, 199, "Score one true token, then reveal it.", 19)
    doc.label(964, 234, "Pair losses by document and seed.", 19)
    doc.label(
        30,
        337,
        f"Shared design   /   {len(data['runs'])} schedules   ·   three seeds   ·   five residual paths   ·   one tokenizer",
        21,
        INK,
        600,
        "start",
    )
    doc.save("pipeline")


def curves(data, metric="nll", axis="tokens", seed=None):
    """Facet by family and seed to prevent crossing unrelated learning curves."""
    yname = {"nll": "Validation loss · nats/token", "accuracy": "Token accuracy · %"}[metric]
    rows = [r for r in data["runs"] if r["validation"] and (seed is None or r["seed"] == seed)]
    groups = list(dict.fromkeys((r["family"], r["seed"]) for r in rows))
    groups = groups or [(None, None)]
    height = 112 + 236 * len(groups)
    doc = SVG(1080, height, yname)
    doc.box(0, 0, 1080, height, "#fff")
    doc.label(28, 39, yname, 23, INK, 650, "start")
    for i, (style, color) in enumerate(COLORS.items()):
        doc.dot(425 + i * 128, 33, 6, color)
        doc.label(437 + i * 128, 39, LABELS[style], 15, color, 600, "start")
    for n, (family, panel_seed) in enumerate(groups):
        top = 78 + 236 * n
        if not family:
            doc.box(28, top, 1024, 180, "#f3f6f1")
            doc.label(540, top + 88, "No validation measurements yet", 24, INK, 600)
            doc.label(540, top + 124, "The first curve appears with the initial checkpoint.", 18)
            continue
        members = [r for r in rows if r["family"] == family and r["seed"] == panel_seed]
        points = [p for r in members for p in r["validation"]]
        doc.label(28, top + 21, LABELS[family], 19, INK, 650, "start")
        doc.label(28, top + 45, "Seed " + str(panel_seed), 16, INK, 500, "start")

        def xval(p):
            return p["step"] * 8192 / 1e6 if axis == "tokens" else p["elapsed"] / 60

        def yval(p):
            return p[metric] * (100 if metric == "accuracy" else 1)

        high = max(1, max(map(xval, points)))
        ceil = max(1, max(map(yval, points)) * 1.07)
        for k in range(5):
            y = top + 168 - 39 * k
            doc.line(f"M177 {y} H1044", "#e0e8e4", thick=1)
            doc.label(165, y + 5, f"{ceil * k / 4:.2f}", 14, INK, 500, "end")
            doc.label(177 + k * 216, top + 191, f"{high * k / 4:.1f}", 14)
        doc.label(610, top + 218, "Million source tokens" if axis == "tokens" else "Elapsed minutes", 16)
        for r in members:
            pts = [(177 + xval(p) * 864 / high, top + 168 - yval(p) * 156 / ceil) for p in r["validation"]]
            color = COLORS[r["residual"]]
            doc.line("M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in pts), color, thick=2.5)
            for x, y in pts:
                doc.dot(x, y, 3.8, color)
    doc.save(f"{metric}-{axis}" + (f"-{seed}" if seed else ""))


def efficiency(data, seed=None):
    """Zero-based axes for update throughput and maximum tensor allocation on completed runs."""
    rows = [r for r in data["runs"] if r["tps"] is not None and (seed is None or r["seed"] == seed)]
    if not rows:
        return
    height = 112 + len(rows) * 40
    doc = SVG(1080, height, "Measured training throughput and peak tensor allocation")
    doc.box(0, 0, 1080, height, "white")
    doc.label(22, 34, "Model · seed · objective", 19, INK, 600, "start")
    doc.label(330, 34, "Source tokens per second", 19, INK, 600, "start")
    doc.label(740, 34, "Peak tensor memory · GiB", 19, INK, 600, "start")
    scales = [("tps", 330, 292, 0), ("vram", 740, 244, 2)]
    for metric, x, width, digits in scales:
        high = max(r[metric] for r in rows)
        doc.label(x, 61, "0", 13, INK, 500, "start")
        doc.label(x + width, 61, f"{high:,.{digits}f}", 13, INK, 500, "end")
    for i, r in enumerate(rows):
        y = 86 + i * 40
        shade = COLORS[r["residual"]]
        doc.label(
            22,
            y + 5,
            f"{r['id']}  ·  {r['seed']}  ·  {LABELS[r['family']]}  ·  {LABELS[r['residual']]}",
            16,
            shade,
            600,
            "start",
        )
        for metric, x, width, digits in scales:
            maximum = max(row[metric] for row in rows)
            doc.box(x, y - 8, width, 16, "#edf1ee", radius=3)
            doc.box(x, y - 8, width * r[metric] / maximum, 16, shade, radius=3)
            doc.label(x + width + 14, y + 5, f"{r[metric]:,.{digits}f}", 15, INK, 600, "start")
    doc.save("training-efficiency" + (f"-{seed}" if seed else ""))


def figures(data):
    """Everything is produced from the same structured record as the public tables."""
    FIGURES.mkdir(parents=True, exist_ok=True)
    for style in COLORS:
        diagram(style)
    pipeline(data)
    efficiency(data)
    for seed in sorted({r["seed"] for r in data["runs"] if r["tps"] is not None}):
        efficiency(data, seed)
    for metric, axis in [("nll", "tokens"), ("nll", "minutes"), ("accuracy", "tokens")]:
        curves(data, metric, axis)
        for seed in sorted({r["seed"] for r in data["runs"] if r["validation"]}):
            curves(data, metric, axis, seed=seed)
