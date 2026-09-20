#!/usr/bin/env python3
"""
Janus Digital — Competitor charts v3 (20 Sep 2026)

Three-page 16:9 deck: positioning graph · seven-theme comparison · categories.

Changes from v2 (19 Sep):
  * Seventh theme added — "Verified savings" (how a savings number is proven:
    adjusted baseline + independent verification, lower of the two components).
  * All six existing themes re-verified against vendor material on 20 Sep; the two
    NE cells (Johnson Controls BIM, Palantir BIM) are now settled, so no cell in the
    table is "not established" any more and that legend key is retired.
  * Page 1 replotted on a larger canvas with deliberate, collision-free labels.
  * Page 2 retuned for seven columns.
  * Page 3 cards rebalanced.

Unlike v2 this script writes the whole deck rather than regex-patching the June
source; only the logo symbol is lifted from it. Edit the data blocks below and re-run.

Layout:
  inbox/JanusDigital_Global_CompetitorComparison_Charts_v3_20.09.26_build.py   <- this file
  inbox/charts-v3-build/research/group1-4.json   scores + evidence, one file per research pass
  inbox/charts-v3-build/research/BRIEF.md        the scoring rubric the passes were run against
  inbox/charts-v3-build/fonts/*.woff2            Montserrat, embedded as base64 at build time
  inbox/charts-v3-build/src/                     June source deck (logo symbol only)

To change a score: edit the matching cell in the research JSON (score + evidence + url) so the
evidence sheet regenerates with it, then re-run. To add a vendor: drop a research JSON in and
add a ROWS entry plus a POINTS entry. Competitor marks change only when re-verified against
vendor material; any new Janus figure must be on the claims sheet.

  python3 JanusDigital_Global_CompetitorComparison_Charts_v3_20.09.26_build.py
"""
import base64, json, os, re, html as H

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "charts-v3-build")
SRC = os.path.join(BUILD, "src", "janus-competitor-charts.html")  # June source — logo symbol only
FONTS = os.path.join(BUILD, "fonts")
RESEARCH = os.path.join(BUILD, "research")                        # group*.json
STAMP = "v3_20.09.26"
OUT_HTML = os.path.join(HERE, f"JanusDigital_Global_CompetitorComparison_Charts_{STAMP}.html")
OUT_PDF = os.path.join(HERE, f"JanusDigital_Global_CompetitorComparison_Charts_{STAMP}.pdf")
OUT_EVID = os.path.join(HERE, f"JanusDigital_Global_CompetitorComparison_Charts_{STAMP}_scoring-evidence.md")

REVIEWED = "20 September 2026"

# ---------------------------------------------------------------- themes
# key, client-facing label (<br> = header line break), the two components where
# the theme score is the lower of two.
THEMES = [
    ("physics",      "Physics-based<br>modelling",      None),
    ("bim",          "Operational<br>BIM",              None),
    ("cross_system", "Cross-system<br>intelligence",    None),
    ("independence", "System and vendor<br>independence", ("technical", "commercial")),
    ("outcome",      "Outcome<br>alignment",            ("operational", "commercial")),
    ("autonomous",   "Autonomous<br>operation",         None),
    ("verification", "Verified<br>savings",             ("method", "independence")),
]

# Row order. (display name, subtitle, research-vendor key — None = Janus)
ROWS = [
    ("Janus Digital", "Generative Cognitive Twin · autonomous operation", None),
    ("PassiveLogic", "Physics-based autonomy (Hive / Quantum)", "PassiveLogic"),
    ("BrainBox AI", "Cloud ML HVAC optimisation + ARIA · Trane", "BrainBox AI"),
    ("Demand Logic", "BMS analytics and actions platform · read-only", "Demand Logic"),
    ("Honeywell", "Forge building suite / Advance Control BMS", "Honeywell"),
    ("Johnson Controls", "OpenBlue / Metasys BAS", "Johnson Controls"),
    ("Azbil", "savic-net G5 building automation · ESCO", "Azbil"),
    ("75F", "IoT BMS for commercial HVAC / lighting · Carrier", "75F"),
    ("Smart IoT*", "Connected-sensor / edge building category", "Smart IoT"),
    ("Siemens Simcenter", "Engineering simulation (CAE) + PhysicsAI", "Siemens Simcenter"),
    ("Altair", "Engineering simulation + PhysicsAI · now Siemens", "Altair"),
    ("Nvidia", "Compute + PhysicsNeMo / Omniverse", "Nvidia"),
    ("Palantir", "Horizontal data & AI platform (Foundry / AIP)", "Palantir"),
    ("OpenAI", "General-purpose foundation models (GPT)", "OpenAI"),
]

# Janus is scored against its own positioning per the 11 Sep 2026 decision.
# Verified savings rests on the claims-sheet commercial model — "pay only on
# independently verified savings", "~29% verified energy reduction against a
# pre-deployment baseline". See the evidence sheet: the mark is exposed unless the
# POC sign-off names the M&V protocol.
JANUS = {k: 3 for k, _, _ in THEMES}

# ---------------------------------------------------------------- page 1 plot
# viewBox 1120 x 560. Plot frame x 110-1080, y 50-500. Midlines x=595, y=275.
# side = which side of the dot the label sits on.
POINTS = [
    ("OpenAI",            215, 196, "right"),
    ("Palantir",          286, 246, "right"),
    ("Nvidia",            330, 110, "right"),
    ("Altair",            402, 176, "right"),
    ("Siemens Simcenter", 470, 136, "right"),
    ("PassiveLogic",      842, 214, "left"),
    ("BrainBox AI",       700, 314, "right"),
    ("Demand Logic",      640, 356, "left"),
    ("Johnson Controls",  882, 340, "left"),
    ("75F",               700, 390, "right"),
    ("Honeywell",         860, 406, "right"),
    ("Azbil",             762, 440, "left"),
]
SMART_IOT = ("Smart IoT*", 626, 424, "left")   # hollow — a category, not a vendor
JANUS_PT = (936, 110)

# ---------------------------------------------------------------- page 3
BUCKETS = [
    ("Building automation &amp; smart IoT",
     "BMS, controls and connected-sensor systems running today's buildings.",
     ["Honeywell", "Johnson Controls", "Azbil", "75F (Carrier)", "Smart IoT"], False,
     "Hardware, controls and service contracts"),
    ("HVAC optimisers &amp; analytics",
     "Machine learning or analytics layered onto the existing BMS and HVAC to cut energy.",
     ["BrainBox AI (Trane)", "Demand Logic"], False,
     "A software subscription"),
    ("Engineering simulation",
     "Physics-based CAE for design and component engineering, not live operation.",
     ["Siemens Simcenter", "Altair (Siemens)"], False,
     "Design-stage software licences"),
    ("Horizontal AI, data &amp; infrastructure",
     "General-purpose AI, data and compute, not building-specific.",
     ["Palantir", "OpenAI", "Nvidia"], False,
     "Platform, compute and seats"),
    ("Generative building operation",
     "Physics-grounded models that simulate and run the whole building.",
     ["Janus Digital", "PassiveLogic"], True,
     "Janus Digital: on verified savings"),
]

# ---------------------------------------------------------------- marks
SVG = '<svg class="mk" viewBox="0 0 20 20" width="15" height="15" role="img" aria-label="{t}">{body}</svg>'
MARKS = {
    "full": SVG.format(t="Meets the theme",
                       body='<circle cx="10" cy="10" r="8" fill="#013A7D"/>'),
    "part": SVG.format(t="In part",
                       body='<circle cx="10" cy="10" r="8" fill="none" stroke="#013A7D" stroke-width="1.6"/>'
                            '<path d="M10 2 A8 8 0 0 0 10 18 Z" fill="#013A7D"/>'),
    "none": SVG.format(t="Not met",
                       body='<circle cx="10" cy="10" r="8" fill="none" stroke="#C5D0D8" stroke-width="1.6"/>'),
    "ne":   SVG.format(t="Not established in published material",
                       body='<circle cx="10" cy="10" r="8" fill="none" stroke="#8FA8C4" stroke-width="1.6" stroke-dasharray="3 2.5"/>'),
}


def mark(score):
    if score == "NE":
        return MARKS["ne"]
    s = int(score)
    return MARKS["full"] if s == 3 else MARKS["none"] if s == 0 else MARKS["part"]


def load_scores():
    scores, evidence = {}, {}
    for f in sorted(os.listdir(RESEARCH)):
        if not (f.startswith("group") and f.endswith(".json")):
            continue
        for v in json.load(open(os.path.join(RESEARCH, f), encoding="utf-8")):
            key = v["vendor"].split(" (")[0].strip()
            scores[key] = {k: v["themes"][k]["score"] for k, _, _ in THEMES}
            evidence[key] = v
    return scores, evidence


def font_css():
    out = []
    for fn, w, st in [("montserrat-latin-400-normal", 400, "normal"),
                      ("montserrat-latin-500-normal", 500, "normal"),
                      ("montserrat-latin-600-normal", 600, "normal"),
                      ("montserrat-latin-700-normal", 700, "normal"),
                      ("montserrat-latin-400-italic", 400, "italic")]:
        p = os.path.join(FONTS, fn + ".woff2")
        if not os.path.exists(p):
            continue
        b64 = base64.b64encode(open(p, "rb").read()).decode()
        out.append(f"@font-face{{font-family:'Montserrat';font-style:{st};font-weight:{w};"
                   f"font-display:block;src:url(data:font/woff2;base64,{b64}) format('woff2');}}")
    return "\n".join(out)


def logo_symbol():
    src = open(SRC, encoding="utf-8").read()
    m = re.search(r'<symbol id="janus-logo".*?</symbol>', src, re.S)
    return m.group(0)


# ---------------------------------------------------------------- page 1
def page1():
    dots = []
    for name, x, y, side in POINTS:
        if side == "right":
            tx, anchor = x + 14, "start"
        else:
            tx, anchor = x - 14, "end"
        dots.append(
            f'          <circle cx="{x}" cy="{y}" r="7" fill="#013A7D" opacity="0.55"/>\n'
            f'          <text x="{tx}" y="{y + 4}" text-anchor="{anchor}" font-weight="600">{name}</text>')
    sname, sx, sy, _ = SMART_IOT
    jx, jy = JANUS_PT
    return f"""  <section class="slide active">
    <div class="header-band"></div>
    <div class="logo-block"><svg viewBox="0 0 130 45"><use href="#janus-logo"/></svg></div>

    <div class="eyebrow">Competitor landscape · positioning</div>
    <h2 class="title-lg">Where the built-world AI players sit</h2>
    <p class="lede">Two axes separate the field: how purpose-built a platform is for live building
      operation, and whether it models the building with rules and control logic or with generative
      physics simulation. Janus Digital&trade; sits in the upper-right corner, where generative physics
      meets whole-building operation.</p>

    <div class="chart-wrap">
      <svg viewBox="0 0 1120 560" role="img" aria-label="Positioning matrix of built-world AI companies">
        <rect x="110" y="50" width="485" height="225" fill="#F7F9FA"/>
        <rect x="595" y="50" width="485" height="225" fill="#DBEEFF" opacity="0.5"/>
        <rect x="110" y="275" width="485" height="225" fill="#FFFFFF"/>
        <rect x="595" y="275" width="485" height="225" fill="#F7F9FA"/>

        <rect x="110" y="50" width="970" height="450" fill="none" stroke="#DBE4EA" stroke-width="1"/>
        <line x1="595" y1="50" x2="595" y2="500" stroke="#C5D0D8" stroke-width="1" stroke-dasharray="4 4"/>
        <line x1="110" y1="275" x2="1080" y2="275" stroke="#C5D0D8" stroke-width="1" stroke-dasharray="4 4"/>

        <g font-family="Montserrat" font-size="12" font-weight="700" letter-spacing="0.08em">
          <text x="128" y="74" fill="#94A3B8">ENGINEERING SIMULATION &amp; DATA PLATFORMS</text>
          <text x="1062" y="262" text-anchor="end" fill="#013A7D">GENERATIVE AUTONOMOUS BUILDING</text>
          <text x="1062" y="490" text-anchor="end" fill="#94A3B8">BUILDING AUTOMATION INCUMBENTS</text>
          <text x="128" y="490" fill="#94A3B8">LEGACY POINT CONTROLS</text>
        </g>

        <line x1="110" y1="518" x2="1080" y2="518" stroke="#5D676F" stroke-width="1.5"/>
        <polygon points="1080,518 1071,514 1071,522" fill="#5D676F"/>
        <line x1="92" y1="500" x2="92" y2="50" stroke="#5D676F" stroke-width="1.5"/>
        <polygon points="92,50 88,59 96,59" fill="#5D676F"/>
        <text x="110" y="537" font-family="Montserrat" font-size="12.5" fill="#5D676F">Generic / horizontal AI</text>
        <text x="1080" y="537" text-anchor="end" font-family="Montserrat" font-size="12.5" font-weight="600" fill="#013A7D">Purpose-built for building operation</text>
        <text x="-500" y="40" transform="rotate(-90)" font-family="Montserrat" font-size="12.5" fill="#5D676F">Rule- &amp; control-based</text>
        <text x="-50" y="40" transform="rotate(-90)" text-anchor="end" font-family="Montserrat" font-size="12.5" font-weight="600" fill="#013A7D">Generative physics simulation</text>

        <g font-family="Montserrat" font-size="13.5" fill="#013A7D">
{chr(10).join(dots)}
        </g>

        <circle cx="{sx}" cy="{sy}" r="7" fill="#FFFFFF" stroke="#013A7D" stroke-width="2"/>
        <text x="{sx - 14}" y="{sy + 4}" text-anchor="end" font-family="Montserrat" font-size="13.5" font-weight="600" fill="#013A7D">{sname}</text>

        <circle cx="{jx}" cy="{jy}" r="23" fill="#DBEEFF"/>
        <circle cx="{jx}" cy="{jy}" r="11" fill="#013A7D"/>
        <circle cx="{jx}" cy="{jy}" r="11" fill="none" stroke="#FCB745" stroke-width="3"/>
        <text x="{jx - 34}" y="{jy - 4}" text-anchor="end" font-family="Montserrat" font-size="15.5" font-weight="700" fill="#013A7D">Janus Digital</text>
        <text x="{jx - 34}" y="{jy + 15}" text-anchor="end" font-family="Montserrat" font-size="11.5" fill="#21456F">Generative · cold-start · heterogeneous</text>
      </svg>
    </div>

    <p class="footer-note">Janus Digital is differentiated from nearest-neighbour PassiveLogic by
      cold-start, heterogeneous, whole-building modelling. &nbsp;*Smart IoT is a category, not a single vendor.</p>
    <p class="copyright">&copy; Copyright Janus Digital Singapore Pte. Ltd, 2026</p>
  </section>"""


# ---------------------------------------------------------------- page 2
def page2(scores):
    head = '<th class="firstcol">Platform</th>' + "".join(f"<th>{lbl}</th>" for _, lbl, _ in THEMES)
    body = []
    for name, sub, key in ROWS:
        sc = JANUS if key is None else scores[key]
        cls = ' class="janus"' if key is None else ""
        cells = "".join(f"<td>{mark(sc[k])}</td>" for k, _, _ in THEMES)
        body.append(f'<tr{cls}>\n          <td class="name">{H.escape(name)} '
                    f'<span>{H.escape(sub)}</span></td>\n          {cells}\n        </tr>')
    legend = "\n      ".join([
        f'<span>{MARKS["full"]} &nbsp;Meets the theme</span>',
        f'<span>{MARKS["part"]} &nbsp;In part</span>',
        f'<span>{MARKS["none"]} &nbsp;Not met</span>',
        '<span style="font-style:italic;">* Smart IoT is a category, not a single vendor</span>'])
    lede = ("Seven themes, each a single claim, marked against the vendor's own published material. "
            "Janus Digital&trade; is the only platform that meets all seven &mdash; physics, live BIM, "
            "every system read together, no equipment vendor behind it, paid on verified outcomes, "
            "operating the building itself, and savings verified independently rather than asserted.")
    foot = ("Independence, Outcome alignment and Verified savings each show the lower of two components. "
            f"Competitor material reviewed {REVIEWED}.")
    return f"""  <section class="slide p2">
    <div class="header-band"></div>
    <div class="logo-block"><svg viewBox="0 0 130 45"><use href="#janus-logo"/></svg></div>

    <div class="eyebrow">Competitor landscape · seven themes</div>
    <h2 class="title-lg">Seven themes, one filled row</h2>
    <p class="lede">{lede}</p>

    <table class="cap-table">
      <thead>
        <tr>
          {head}
        </tr>
      </thead>
      <tbody>
        {chr(10).join("        " + b if i else b for i, b in enumerate(body))}
      </tbody>
    </table>

    <div class="cap-legend">
      {legend}
    </div>
    <p class="cap-note">{foot}</p>
    <p class="copyright">&copy; Copyright Janus Digital Singapore Pte. Ltd, 2026</p>
  </section>"""


# ---------------------------------------------------------------- page 3
def page3():
    cards = []
    for title, sub, cos, is_janus, paid in BUCKETS:
        co = "\n        ".join(
            f'<div class="co{" hero" if is_janus and i == 0 else ""}">{c}</div>'
            for i, c in enumerate(cos))
        n = len(cos)
        cards.append(f"""      <div class="bucket{' janus' if is_janus else ''}">
        <div class="bk-title">{title}</div>
        <div class="bk-count">{n} player{'s' if n != 1 else ''}</div>
        <div class="bk-sub">{sub}</div>
        {co}
        <div class="bk-paid"><span>How they are paid</span>{paid}</div>
      </div>""")
    return f"""  <section class="slide p3">
    <div class="header-band"></div>
    <div class="logo-block"><svg viewBox="0 0 130 45"><use href="#janus-logo"/></svg></div>

    <div class="eyebrow">Competitor landscape · categories</div>
    <h2 class="title-lg">The field by category</h2>
    <p class="lede">The same players group into five categories by what they were built to do.
      Janus Digital&trade; defines the generative-operation category alongside PassiveLogic, distinct
      from the automation incumbents, HVAC optimisers and analytics, engineering simulators, and
      horizontal data platforms.</p>

    <div class="map-grid">
{chr(10).join(cards)}
    </div>

    <p class="footer-note">Incumbents control; optimisers tune; simulators design.
      Janus Digital operates the whole building and is paid on the outcome.</p>
    <p class="copyright">&copy; Copyright Janus Digital Singapore Pte. Ltd, 2026</p>
  </section>"""


# ---------------------------------------------------------------- shell
CSS = """
  :root {
    --brand-orange:#FCB745; --brand-navy:#013A7D; --brand-blue:#028CDC;
    --brand-ink:#000000; --brand-bg:#FFFFFF; --ink-soft:#5D676F; --hair:#DBE4EA;
    --bg:var(--brand-bg); --bg-subtle:#F7F9FA; --bg-navy-soft:#DBEEFF;
    --ink:var(--brand-ink); --ink-muted:var(--ink-soft); --ink-faint:#94A3B8;
    --ink-on-dark:#FFFFFF; --border:var(--hair); --border-strong:#C5D0D8;
    --font:'Montserrat', Arial, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, sans-serif;
  }
  * { box-sizing:border-box; margin:0; padding:0; }
  html, body { background:var(--bg); color:var(--ink); font-family:var(--font);
    font-size:16px; line-height:1.55; -webkit-font-smoothing:antialiased; overflow-x:hidden; }

  .deck { width:100vw; }
  .slide { width:100vw; min-height:100vh; display:none; flex-direction:column;
    justify-content:flex-start; padding:7.2vh 5vw 8vh; position:relative; }
  .slide.active { display:flex; }

  .header-band { position:absolute; top:0; left:0; right:0; height:6px;
    background:var(--brand-orange); z-index:2; }
  .logo-block { position:absolute; top:3vh; right:6vw; width:116px; height:40px; z-index:3; }
  .logo-block svg { width:100%; height:100%; display:block; --fill-0:var(--brand-ink); }

  .eyebrow { font-weight:700; font-size:0.7rem; letter-spacing:0.18em; text-transform:uppercase;
    color:var(--brand-navy); margin-bottom:0.55rem; }
  .title-lg { font-weight:600; font-size:clamp(1.55rem,2.9vw,2.2rem); line-height:1.15;
    letter-spacing:-0.015em; margin-bottom:0.5rem; }
  .lede { font-weight:400; font-size:clamp(0.9rem,1.06vw,1rem); color:var(--ink-muted);
    line-height:1.5; max-width:104ch; margin-bottom:1.2vh; }

  /* ---- page 1 ---- */
  .chart-wrap { width:100%; display:flex; justify-content:center; margin-top:0.4vh; }
  .chart-wrap svg { width:auto; height:60.5vh; max-width:100%; display:block; }

  /* ---- page 2 ---- */
  .slide.p2 { padding-top:6.4vh; }
  .cap-table { width:100%; border-collapse:collapse; margin-top:0.35rem;
    font-size:0.8rem; table-layout:fixed; }
  .cap-table th { background:var(--brand-navy); color:var(--ink-on-dark);
    padding:0.42rem 0.2rem; font-weight:700; font-size:0.525rem; letter-spacing:0.035em;
    text-transform:uppercase; text-align:center; line-height:1.28; vertical-align:bottom; }
  .cap-table th.firstcol { text-align:left; width:29.4%; padding-left:1rem; }
  .cap-table th:not(.firstcol) { width:10.08%; }
  .cap-table th:first-child { border-radius:4px 0 0 0; }
  .cap-table th:last-child { border-radius:0 4px 0 0; }
  .cap-table td { padding:0.065rem 0.4rem; border-bottom:1px solid var(--border);
    text-align:center; vertical-align:middle; line-height:1.14; }
  .cap-table td.name { text-align:left; padding-left:1rem; font-weight:600; color:var(--ink);
    font-size:0.775rem; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
  .cap-table td.name span { display:block; font-weight:400; font-size:0.632rem;
    color:var(--ink-muted); white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
  .cap-table tr.janus td { background:var(--bg-navy-soft); }
  .cap-table tr.janus td.name { color:var(--brand-navy); }
  .cap-table tr.janus td:first-child { border-left:3px solid var(--brand-navy); }
  .cap-table svg.mk { display:inline-block; vertical-align:middle; }
  .cap-legend { display:flex; gap:1.15rem; margin-top:0.5rem; font-size:0.715rem;
    color:var(--ink-muted); flex-wrap:wrap; align-items:center; }
  .cap-legend span { display:inline-flex; align-items:center; gap:0.3rem; }
  .cap-note { margin-top:0.3rem; font-size:0.67rem; color:var(--ink-muted);
    font-style:italic; padding-right:8vw; }
  .slide.p2 { padding-bottom:4.2vh; }
  .slide.p2 .copyright { bottom:0.55rem; }

  /* ---- page 3 ---- */
  .slide.p3 { padding-top:7vh; }
  .map-grid { display:grid; grid-template-columns:repeat(5,1fr); gap:0.95rem;
    align-items:stretch; width:100%; margin-top:1.6vh; }
  .bucket { border:1px solid var(--border); border-top:3px solid var(--ink-soft);
    border-radius:4px; padding:1.1rem 1rem 0.9rem; display:flex; flex-direction:column; }
  .bucket .bk-paid { margin-top:auto; padding-top:0.7rem; border-top:1px solid var(--border);
    font-size:0.75rem; color:var(--ink); font-weight:600; line-height:1.35; }
  .bucket .bk-paid span { display:block; font-size:0.6rem; letter-spacing:0.1em;
    text-transform:uppercase; font-weight:700; color:var(--ink-faint); margin-bottom:0.2rem; }
  .bucket.janus .bk-paid { border-top:1px solid #A9C8E8; color:var(--brand-navy); }
  .bucket.janus .bk-paid span { color:#5E86B8; }
  .bucket .bk-title { font-weight:700; font-size:0.87rem; color:var(--ink); line-height:1.25;
    margin-bottom:0.15rem; min-height:2.5em; }
  .bucket .bk-count { font-size:0.66rem; letter-spacing:0.1em; text-transform:uppercase;
    font-weight:700; color:var(--ink-faint); margin-bottom:0.5rem; }
  .bucket .bk-sub { font-size:0.725rem; color:var(--ink-muted); margin-bottom:0.85rem;
    line-height:1.42; min-height:4.3em; }
  .bucket .co { font-size:0.83rem; color:var(--ink); padding:0.46rem 0.6rem;
    background:var(--bg-subtle); border-radius:3px; margin-bottom:0.42rem; font-weight:500; }
  .bucket.janus { background:var(--bg-navy-soft); border:1px solid var(--brand-navy);
    border-top:3px solid var(--brand-navy); }
  .bucket.janus .bk-title, .bucket.janus .bk-sub { color:var(--brand-navy); }
  .bucket.janus .bk-count { color:#5E86B8; }
  .bucket.janus .co { background:#FFFFFF; }
  .bucket.janus .co.hero { background:var(--brand-navy); color:#FFFFFF; font-weight:700; }

  /* ---- shared furniture ---- */
  .footer-note { position:absolute; bottom:6.4vh; left:5vw; right:5vw; font-size:0.82rem;
    color:var(--ink-muted); font-style:italic; text-align:center; line-height:1.45; }
  .copyright { position:absolute; bottom:1.5rem; left:6vw; font-size:0.72rem;
    color:#8A9BAE; font-style:italic; }

  .nav { position:fixed; bottom:1.5rem; right:1.5rem; display:flex; align-items:center;
    gap:0.6rem; background:rgba(255,255,255,0.9); backdrop-filter:blur(8px);
    border:1px solid var(--border); padding:0.4rem 0.8rem; border-radius:100px;
    font-size:0.85rem; color:var(--ink-muted); z-index:100; }
  .nav button { background:none; border:none; color:var(--ink); font-size:1.1rem;
    cursor:pointer; padding:0.2rem 0.5rem; border-radius:4px; font-family:var(--font); }
  .nav button:disabled { color:var(--ink-faint); cursor:not-allowed; }
  .nav-counter { font-variant-numeric:tabular-nums; font-weight:600; }

  @media print {
    @page { size:1280px 720px; margin:0; }
    body { background:white; }
    .nav { display:none; }
    .slide { display:flex !important; page-break-after:always;
      width:1280px; min-height:720px; max-height:720px; }
  }
"""

NAV_JS = """
(function(){
  const slides=document.querySelectorAll('.slide'), total=slides.length;
  const cur=document.getElementById('cur'), tot=document.getElementById('total');
  const prev=document.getElementById('prev'), next=document.getElementById('next');
  let idx=0; tot.textContent=total;
  function show(n){ n=Math.max(0,Math.min(total-1,n));
    slides.forEach((s,i)=>s.classList.toggle('active',i===n));
    idx=n; cur.textContent=idx+1; prev.disabled=idx===0; next.disabled=idx===total-1;
    window.scrollTo(0,0); history.replaceState(null,'','#'+(idx+1)); }
  prev.addEventListener('click',()=>show(idx-1));
  next.addEventListener('click',()=>show(idx+1));
  document.addEventListener('keydown',e=>{
    if(e.key==='ArrowRight'||e.key==='PageDown'||e.key===' '){e.preventDefault();show(idx+1);}
    else if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();show(idx-1);}
    else if(e.key==='Home'){show(0);} else if(e.key==='End'){show(total-1);} });
  const h=parseInt(location.hash.replace('#',''),10);
  show(h&&h>=1&&h<=total?h-1:0);
})();
"""


def build_html(scores):
    return f"""<!DOCTYPE html>
<!--
  Janus HTML deck — Competitor charts v3 · {REVIEWED}
  Entity: Janus Digital Singapore Pte. Ltd
  Page 2 carries the six comparison themes from the Sep 2026 definitions docx plus a
  seventh, Verified savings. Generated by build_v3.py — do not hand-edit.
-->
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1280, initial-scale=1">
<title>Competitor charts v3 — Janus Digital</title>
<style>
{font_css()}
</style>
<style>{CSS}</style>
</head>
<body>

<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <defs>
    {logo_symbol()}
  </defs>
</svg>

<div class="deck">

{page1()}

{page2(scores)}

{page3()}

</div>

<div class="nav">
  <button id="prev" aria-label="Previous slide">&larr;</button>
  <span class="nav-counter"><span id="cur">1</span> / <span id="total">3</span></span>
  <button id="next" aria-label="Next slide">&rarr;</button>
</div>

<script>{NAV_JS}</script>
</body>
</html>
"""


# ---------------------------------------------------------------- evidence sheet
def evidence_sheet(evidence):
    L = [f"# Competitor charts v3 — scoring evidence (internal)", "",
         f"Reviewed {REVIEWED} against the six-theme definitions (docx, Sep 2026) plus a seventh "
         "theme, **Verified savings**, added for v3. Scale 0–3, NE = not established. "
         "Page marks: 3 = ●, 1–2 = ◐, 0 = ○, NE = ◌. System and vendor independence, Outcome "
         "alignment and Verified savings each show the lower of their two components.", "",
         "## Verified savings — definition used", "",
         "Two components, theme score = the lower of the two.", "",
         "- **Method** — are claimed savings measured against a *modelled, adjusted* baseline "
         "(normalised for weather, occupancy and operating hours) rather than a raw before/after "
         "comparison or an unqualified percentage? **3** requires a named protocol in published "
         "material — IPMVP (especially Option C, whole facility), ASHRAE Guideline 14 calibration "
         "thresholds (NMBE, CV(RMSE)), ISO 50015 or an equivalent national standard. **2** = an "
         "adjusted baseline described but no named protocol. **1** = a stated but unadjusted "
         "baseline. **0** = no baseline method published, or no savings claim at all.",
         "- **Independence** — is verification carried out or certified by a party other than the "
         "vendor? **3** = independent verification named in published material. **2** = "
         "client-verifiable data but vendor-run verification. **1** = vendor-reported savings with "
         "the method disclosed. **0** = vendor-reported headline percentages only.", "",
         "The theme is about how a savings number is *proven*, not how large it is.", "",
         "> **Curator action — the Janus mark on this theme is the one to watch.** Janus is marked "
         "filled on Verified savings on the strength of the claims-sheet commercial model (\"pay only "
         "on independently verified savings\"; \"~29% verified energy reduction against a "
         "pre-deployment baseline\"). That carries the *independence* component. The *method* "
         "component is not yet carried by anything published: no Janus material names IPMVP Option C, "
         "ASHRAE Guideline 14 or any equivalent protocol. Until the POC sign-off names the protocol, "
         "a technically literate prospect can ask what the baseline is adjusted for and there is no "
         "published answer. Either name the protocol in the POC sign-off, or drop the Janus mark on "
         "this theme to a half.", "",
         "## Scores", "",
         "| Vendor | Physics | Op. BIM | Cross-system | Independence (tech/comm) | Outcome (op/comm) | Autonomous | Verified savings (method/indep.) |",
         "|---|---|---|---|---|---|---|---|",
         "| Janus Digital | 3 | 3 | 3 | 3 | 3 | 3 | 3 |"]
    for name, sub, key in ROWS[1:]:
        t = evidence[key]["themes"]
        L.append(f"| {name} | {t['physics']['score']} | {t['bim']['score']} | {t['cross_system']['score']} | "
                 f"{t['independence']['score']} ({t['independence'].get('technical','?')}/{t['independence'].get('commercial','?')}) | "
                 f"{t['outcome']['score']} ({t['outcome'].get('operational','?')}/{t['outcome'].get('commercial','?')}) | "
                 f"{t['autonomous']['score']} | "
                 f"{t['verification']['score']} ({t['verification'].get('method','?')}/{t['verification'].get('independence','?')}) |")
    L += ["", "Janus Digital is scored on its own positioning per the 11 Sep 2026 decision "
              "(filled mark on every theme); no platform figures appear on the page.", ""]

    moved = [(n, c) for n, s, k in ROWS[1:] for c in evidence[k].get("changes", [])]
    L += ["## Changes since v2 (19 Sep 2026)", ""]
    if moved:
        for n, c in moved:
            L.append(f"- **{n}** — {c}")
    else:
        L.append("- None.")
    L += ["", "No cell in the table is \"not established\" any more, so that legend key is retired "
              "from the client-facing page. The mark is still defined here and in the build script "
              "for future passes.", ""]

    for name, sub, key in ROWS[1:]:
        v = evidence[key]
        L += ["", f"## {name} — {v['product_line']}", ""]
        for k, lbl, _ in THEMES:
            c = v["themes"][k]
            L.append(f"- **{re.sub('<br>', ' ', lbl)}: {c['score']}** — {c['evidence']} ({c['url']})")
        L.append(f"- _Notes:_ {v['notes']}")
    return "\n".join(L)


def main():
    scores, evidence = load_scores()
    for _, _, key in ROWS[1:]:
        if key not in scores:
            raise SystemExit(f"missing research for {key}")
    # integrity: composite themes must equal the lower of their components
    for key, v in evidence.items():
        for k, _, comps in THEMES:
            if not comps:
                continue
            c = v["themes"][k]
            parts = [c.get(comps[0]), c.get(comps[1])]
            want = "NE" if "NE" in parts else min(parts)
            if c["score"] != want:
                raise SystemExit(f"{key}/{k}: score {c['score']} != lower of {parts}")

    open(OUT_HTML, "w", encoding="utf-8").write(build_html(scores))
    print("wrote", OUT_HTML)
    open(OUT_EVID, "w", encoding="utf-8").write(evidence_sheet(evidence))
    print("wrote", OUT_EVID)

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1280, "height": 720})
        pg.goto("file://" + OUT_HTML)
        pg.emulate_media(media="print")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_function("document.fonts.status === 'loaded'")
        pg.wait_for_timeout(1200)
        pg.pdf(path=OUT_PDF, width="1280px", height="720px",
               print_background=True, prefer_css_page_size=True)
        b.close()
    print("wrote", OUT_PDF)


if __name__ == "__main__":
    main()
