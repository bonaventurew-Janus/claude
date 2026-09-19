#!/usr/bin/env python3
"""
Janus Digital — Competitor charts v2 (19 Sep 2026)
Three-page 16:9 deck: positioning graph · six-theme comparison · categories.
Page 2 replaces the June seven-capability grid with the six themes from
"Competitor comparison themes and definitions" (docx, Sep 2026).

Scores are 0–3 or NE per the docx; the page shows MARKS ONLY (11 Sep decision):
  3 = ● full   1–2 = ◐ half   0 = ○ empty   NE = ◌ dashed hollow (not established, not zero)
Outcome alignment and System & vendor independence show the LOWER of their two components.

Edit SCORES below and re-run:  python3 janus-competitor-charts-v2_build.py
Outputs: janus-competitor-charts-v2.html + .pdf next to this script.
"""
import json, os, re, sys, html as H

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, ".swept", "janus-competitor-charts.html")          # June source (styles, logo, pages 1 & 3)
RESEARCH = os.path.join(HERE, "charts-v2-build", "research")                          # group*.json from the 19 Sep scoring pass
OUT_HTML = os.path.join(HERE, "JanusDigital_Global_CompetitorComparison_Charts_v2_19.09.26.html")
OUT_PDF = os.path.join(HERE, "JanusDigital_Global_CompetitorComparison_Charts_v2_19.09.26.pdf")

THEMES = [("physics", "Physics-based<br>modelling"),
          ("bim", "Operational<br>BIM"),
          ("cross_system", "Cross-system<br>intelligence"),
          ("independence", "System and vendor<br>independence"),
          ("outcome", "Outcome<br>alignment"),
          ("autonomous", "Autonomous<br>operation")]

# Row order = the June deck. (display name, subtitle, research-vendor key or None for Janus)
ROWS = [
    ("Janus Digital", "Generative Cognitive Twin · autonomous building operation", None),
    ("PassiveLogic", "Physics-based autonomy (Hive / Quantum)", "PassiveLogic"),
    ("BrainBox AI", "Cloud ML HVAC optimisation + ARIA · Trane Technologies", "BrainBox AI"),
    ("Demand Logic", "BMS analytics and actions platform · read-only", "Demand Logic"),
    ("Honeywell", "Forge building suite / Advance Control BMS", "Honeywell"),
    ("Johnson Controls", "OpenBlue / Metasys BAS", "Johnson Controls"),
    ("Azbil", "savic-net G5 building automation · ESCO", "Azbil"),
    ("75F", "IoT BMS for commercial HVAC / lighting · Carrier", "75F"),
    ("Smart IoT*", "Connected-sensor / edge building category", "Smart IoT"),
    ("Siemens Simcenter", "Engineering simulation (CAE) + PhysicsAI", "Siemens Simcenter"),
    ("Altair", "Engineering simulation + PhysicsAI · now Siemens", "Altair"),
    ("Nvidia", "Compute + PhysicsNeMo / Omniverse infrastructure", "Nvidia"),
    ("Palantir", "Horizontal data & AI platform (Foundry / AIP)", "Palantir"),
    ("OpenAI", "General-purpose foundation models (GPT)", "OpenAI"),
]

# Janus row: scored against Janus's own positioning per the 11 Sep decision (filled mark on all six).
JANUS = {k: 3 for k, _ in THEMES}


def load_scores():
    scores, evidence = {}, {}
    for f in sorted(os.listdir(RESEARCH)):
        if not f.endswith(".json"):
            continue
        for v in json.load(open(os.path.join(RESEARCH, f), encoding="utf-8")):
            key = v["vendor"].split(" (")[0].strip()
            scores[key] = {k: v["themes"][k]["score"] for k, _ in THEMES}
            evidence[key] = v
    return scores, evidence


SVG = '<svg class="mk" viewBox="0 0 20 20" width="15" height="15" aria-label="{t}">{body}</svg>'
MARKS = {
    "full": SVG.format(t="Meets the theme", body='<circle cx="10" cy="10" r="8" fill="#013A7D"/>'),
    "part": SVG.format(t="In part", body='<circle cx="10" cy="10" r="8" fill="none" stroke="#013A7D" stroke-width="1.6"/><path d="M10 2 A8 8 0 0 0 10 18 Z" fill="#013A7D"/>'),
    "none": SVG.format(t="Not met", body='<circle cx="10" cy="10" r="8" fill="none" stroke="#C5D0D8" stroke-width="1.6"/>'),
    "ne":   SVG.format(t="Not established in published material", body='<circle cx="10" cy="10" r="8" fill="none" stroke="#8FA8C4" stroke-width="1.6" stroke-dasharray="3 2.5"/>'),
}


def mark(score):
    if score == "NE":
        return MARKS["ne"]
    s = int(score)
    return MARKS["full"] if s == 3 else MARKS["none"] if s == 0 else MARKS["part"]


def build_table(scores):
    head = '<th class="firstcol">Platform</th>' + "".join(f"<th>{lbl}</th>" for _, lbl in THEMES)
    body = []
    for name, sub, key in ROWS:
        sc = JANUS if key is None else scores[key]
        cls = ' class="janus"' if key is None else ""
        cells = "".join(f"<td>{mark(sc[k])}</td>" for k, _ in THEMES)
        body.append(f'<tr{cls}>\n          <td class="name">{H.escape(name)} <span>{H.escape(sub)}</span></td>\n          {cells}\n        </tr>')
    return head, "\n        ".join(body)


PAGE2_LEDE = ("Six themes, each a single claim, marked against the vendor's own published material. "
              "Janus Digital™ is the only platform that meets all six — physics, live BIM, every system read together, "
              "no equipment vendor behind it, paid on verified outcomes, and operating the building itself.")

LEGEND = (f'<span>{MARKS["full"]} &nbsp;Meets the theme</span>\n'
          f'      <span>{MARKS["part"]} &nbsp;In part</span>\n'
          f'      <span>{MARKS["none"]} &nbsp;Not met</span>\n'
          f'      <span>{MARKS["ne"]} &nbsp;Not established in published material</span>\n'
          '      <span style="font-style:italic;">* Smart IoT is a category, not a single vendor</span>')

FOOT2 = ("Outcome alignment and System and vendor independence each show the lower of two components "
         "(operational and commercial). Competitor material reviewed 19 September 2026.")

EXTRA_CSS = """
  .footer-note { bottom: 6.6vh; }
  .slide.p2 { padding-top: 6.5vh; }
  .slide.p2 .copyright { bottom: 0.7rem; }
  .slide.p2 .cap-note { margin-bottom: 1.2rem; }
  .slide.p2 .lede { margin-bottom: 0.6vh; }
  .cap-table { margin-top: 0.3rem; }
  .cap-table th { padding: 0.4rem 0.3rem; }
  .cap-table td { padding: 0.06rem 0.5rem; line-height: 1.15; }
  .cap-table td.name { font-size: 0.78rem; white-space: nowrap; }
  .cap-table td.name span { font-size: 0.64rem; white-space: nowrap; }
  .cap-table th.firstcol { width: 31%; }
  .cap-table svg.mk { display: inline-block; vertical-align: middle; }
  .cap-legend { margin-top: 0.45rem; font-size: 0.72rem; gap: 1.1rem; align-items: center; }
  .cap-legend span { display: inline-flex; align-items: center; gap: 0.3rem; }
  .cap-note { margin-top: 0.3rem; font-size: 0.68rem; color: var(--ink-muted); font-style: italic; }
"""


def font_css():
    """Embed Montserrat (fontsource latin subset) so the deck prints identically offline."""
    import base64
    out = []
    for fn, w, st in [("montserrat-latin-400-normal", 400, "normal"), ("montserrat-latin-500-normal", 500, "normal"),
                      ("montserrat-latin-600-normal", 600, "normal"), ("montserrat-latin-700-normal", 700, "normal"),
                      ("montserrat-latin-400-italic", 400, "italic")]:
        path = os.path.join(HERE, "charts-v2-build", "fonts", fn + ".woff2")
        if not os.path.exists(path):
            continue
        b64 = base64.b64encode(open(path, "rb").read()).decode()
        out.append(f"@font-face{{font-family:'Montserrat';font-style:{st};font-weight:{w};font-display:swap;"
                   f"src:url(data:font/woff2;base64,{b64}) format('woff2');}}")
    return "\n".join(out)


def main():
    scores, evidence = load_scores()
    src = open(SRC, encoding="utf-8").read()

    # --- fonts: embed Montserrat instead of the Google Fonts link (offline-safe print)
    src = re.sub(r'<link rel="preconnect"[^>]*>\n', "", src)
    src = re.sub(r'<link href="https://fonts.googleapis.com[^>]*>', "<style>\n" + font_css() + "\n</style>", src)

    # --- global: drop the HGTFT tag (matches the circulated PDF), update header comment
    src = src.replace("Janus Digital HGTFT", "Janus Digital")
    src = src.replace("Companies: Honeywell, BrainBox AI, Siemens Simcenter, Altair, Azbil, 75F, PassiveLogic, Palantir",
                      "v2 · 19 Sep 2026 · page 2 rebuilt on the six comparison themes (docx, Sep 2026). Generated by janus-competitor-charts-v2_build.py")
    src = src.replace("<title>Competitor charts — Janus Digital</title>", "<title>Competitor charts v2 — Janus Digital</title>")
    src = src.replace("  @media print {", EXTRA_CSS + "\n  @media print {")

    # --- page 1: add Johnson Controls point (as in the circulated PDF), tidy hero label offset
    src = src.replace(
        '          <!-- Azbil -->',
        '          <!-- Demand Logic -->\n          <circle cx="676" cy="318" r="7" fill="#013A7D" opacity="0.55"/>\n'
        '          <text x="664" y="322" text-anchor="end" font-weight="600">Demand Logic</text>\n          <!-- Johnson Controls -->\n          <circle cx="838" cy="343" r="7" fill="#013A7D" opacity="0.55"/>\n'
        '          <text x="826" y="347" text-anchor="end" font-weight="600">Johnson Controls</text>\n          <!-- Azbil -->')

    # --- page 2: replace the whole table + lede + legend
    head, body = build_table(scores)
    src = re.sub(r'<p class="lede">Six capabilities.*?</p>', f'<p class="lede">{PAGE2_LEDE}</p>', src, flags=re.S)
    src = src.replace('SLIDE 2 — CAPABILITY COMPARISON MATRIX\n       ============================================================ -->\n  <section class="slide">',
                      'SLIDE 2 — SIX-THEME COMPARISON\n       ============================================================ -->\n  <section class="slide p2">')
    src = src.replace('<h2 class="title-lg">Capability comparison</h2>', '<h2 class="title-lg">Six themes, one filled row</h2>')
    src = src.replace('<div class="eyebrow">Competitor landscape · capabilities</div>', '<div class="eyebrow">Competitor landscape · six themes</div>')
    src = re.sub(r'<thead>.*?</thead>', f'<thead>\n        <tr>\n          {head}\n        </tr>\n      </thead>', src, count=1, flags=re.S)
    src = re.sub(r'<tbody>.*?</tbody>', f'<tbody>\n        {body}\n      </tbody>', src, count=1, flags=re.S)
    src = re.sub(r'<div class="cap-legend">.*?</div>', f'<div class="cap-legend">\n      {LEGEND}\n    </div>\n    <p class="cap-note">{FOOT2}</p>', src, count=1, flags=re.S)

    # --- page 3: reflect ownership changes surfaced by the review
    src = src.replace('<div class="co">Altair</div>', '<div class="co">Altair (Siemens)</div>')
    src = src.replace('<div class="co">75F</div>', '<div class="co">75F (Carrier)</div>')
    src = src.replace('<div class="co">BrainBox AI</div>', '<div class="co">BrainBox AI (Trane)</div>\n        <div class="co">Demand Logic</div>')
    src = src.replace('<div class="bk-title">HVAC AI optimisers</div>', '<div class="bk-title">HVAC optimisers &amp; analytics</div>')
    src = src.replace('Cloud machine learning layered onto existing HVAC to cut energy.', 'Machine learning or analytics layered onto the existing BMS and HVAC to cut energy.')
    src = src.replace('distinct from the automation incumbents, HVAC optimisers, engineering simulators', 'distinct from the automation incumbents, HVAC optimisers and analytics, engineering simulators')
    src = src.replace('<div class="co">Honeywell</div>', '<div class="co">Honeywell</div>\n        <div class="co">Johnson Controls</div>')
    src = src.replace("Incumbents control; optimisers tune; simulators design. Janus Digital generates the operation of the whole building.",
                      "Incumbents control; optimisers tune; simulators design. Janus Digital operates the whole building and is paid on the outcome.")

    open(OUT_HTML, "w", encoding="utf-8").write(src)
    print("wrote", OUT_HTML)

    # --- evidence sheet (internal; definitions and scores stay off the client page)
    lines = ["# Competitor charts v2 — scoring evidence (internal)", "",
             "Reviewed 19 September 2026 against the six-theme definitions (docx). Scale 0–3, NE = not established. "
             "Page marks: 3 = ●, 1–2 = ◐, 0 = ○, NE = ◌. Outcome alignment and independence = lower of the two components.", ""]
    lines.append("| Vendor | Physics | Op. BIM | Cross-system | Independence (tech/comm) | Outcome (op/comm) | Autonomous |")
    lines.append("|---|---|---|---|---|---|---|")
    lines.append("| Janus Digital | 3 | 3 | 3 | 3 | 3 | 3 |")
    for name, sub, key in ROWS[1:]:
        t = evidence[key]["themes"]
        lines.append(f"| {name} | {t['physics']['score']} | {t['bim']['score']} | {t['cross_system']['score']} | "
                     f"{t['independence']['score']} ({t['independence'].get('technical','?')}/{t['independence'].get('commercial','?')}) | "
                     f"{t['outcome']['score']} ({t['outcome'].get('operational','?')}/{t['outcome'].get('commercial','?')}) | {t['autonomous']['score']} |")
    lines.append("")
    lines.append("Janus Digital is scored on its own positioning per the 11 Sep 2026 decision (filled mark on all six); no platform figures appear on the page.")
    for name, sub, key in ROWS[1:]:
        v = evidence[key]
        lines += ["", f"## {name} — {v['product_line']}", ""]
        for k, lbl in THEMES:
            c = v["themes"][k]
            lines.append(f"- **{re.sub('<br>', ' ', lbl)}: {c['score']}** — {c['evidence']} ({c['url']})")
        lines.append(f"- _Notes:_ {v['notes']}")
    open(os.path.join(HERE, "JanusDigital_Global_CompetitorComparison_Charts_v2_19.09.26_scoring-evidence.md"), "w", encoding="utf-8").write("\n".join(lines))
    print("wrote evidence sheet")

    # --- print to PDF
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1280, "height": 720})
        pg.goto("file://" + OUT_HTML)
        pg.wait_for_timeout(1500)
        pg.emulate_media(media="print")
        pg.pdf(path=OUT_PDF, width="1280px", height="720px", print_background=True, prefer_css_page_size=True)
        b.close()
    print("wrote", OUT_PDF)


if __name__ == "__main__":
    main()
