#!/usr/bin/env python3
"""Janus Digital — AI platforms comparison, v2 (15 Sep 2026).
Positioning graph leads; six criteria as claims; marks not numbers.
Scores mapped from the 14 Sep 2026 research workbook (0–3, NE)."""
import html, pathlib

OUT = pathlib.Path("/tmp/claude-0/-home-claude/0de13709-5801-5137-8ef8-12c29d77a1bf/scratchpad")
LOGO = open("/mnt/user-data/uploads/prime-radiant/inbox/.logo_tmp.txt").read().strip()

NAVY, GOLD, INK, BAND, GREY = "#033574", "#F9BE22", "#0F0F1A", "#cbd9e7", "#4a5568"

# Six criteria (11 Sep decision), stated as claims. 14 Sep workbook column in brackets.
CRITERIA = [
    ("Physics-based", "1"),
    ("Live BIM", "2"),
    ("Cross-system", "3"),
    ("Vendor-agnostic", "4"),
    ("Paid on outcomes", "6"),
    ("Autonomous", "7"),
]

# 14 Sep 2026 scores, verbatim: cols 1..7. None = NE. Col 5 (operational alignment) is not one of the six.
VENDORS = [
    # name, assessed scope, scores dict, url
    ("Janus Digital", "Company-confirmed position", {"1":3,"2":3,"3":3,"4":3,"5":3,"6":3,"7":3}, None),
    ("BrainBox AI", "HVAC / AWS standard offer", {"1":2,"2":None,"3":2,"4":2,"5":2,"6":0,"7":2}, "https://brainboxai.com"),
    ("Demand Logic", "Analytics / operator-led actions", {"1":None,"2":None,"3":1,"4":2,"5":1,"6":None,"7":1}, "https://www.demandlogic.co.uk"),
    ("KODE OS", "Cloud BMS / OSS / BIM widget", {"1":None,"2":1,"3":2,"4":2,"5":2,"6":None,"7":2}, "https://kodelabs.com"),
    ("Nantum AI", "Automation / steam / peak", {"1":None,"2":None,"3":2,"4":2,"5":2,"6":None,"7":2}, "https://www.nantum.ai"),
    ("Nuuka", "Optimizer / Diagnostics / Analytics", {"1":None,"2":None,"3":2,"4":2,"5":2,"6":None,"7":2}, "https://www.nuuka.com"),
    ("PassiveLogic", "Hive + Live / Blueprint", {"1":2,"2":None,"3":1,"4":1,"5":2,"6":None,"7":2}, "https://www.passivelogic.com"),
]

def mark(score, janus=False):
    if score is None: cls = "ne"
    elif score == 3: cls = "full"
    elif score >= 1: cls = "half"
    else: cls = "none"
    return f'<span class="dot {cls}{" j" if janus else ""}"></span>'

# ---------- positioning graph (SVG) ----------
W, H = 560, 520
PL, PR, PT, PB = 46, 14, 14, 44   # padding
gx0, gx1, gy0, gy1 = PL, W-PR, PT, H-PB
def X(f): return gx0 + f*(gx1-gx0)
def Y(f): return gy1 - f*(gy1-gy0)

# x = autonomy (col 7), y = paid on outcomes (col 6). NE on y → baseline, hollow.
XPOS = {3:0.90, 2:0.67, 1:0.24, 0:0.08}
YPOS = {3:0.90, 2:0.60, 1:0.32, 0:0.09}
# manual spread for the four vendors sharing (2, NE)
spread = {"KODE OS":-0.115, "Nantum AI":-0.0575, "BrainBox AI":0.0, "Nuuka":0.0575, "PassiveLogic":0.115, "Demand Logic":0.0, "Janus Digital":0.0}
# label placement side
above = {"Demand Logic", "KODE OS", "BrainBox AI", "PassiveLogic"}

pts = []
for name, scope, s, url in VENDORS:
    xs, ys = s["7"], s["6"]
    x = X(XPOS[xs] + spread[name])
    y = Y(YPOS[ys] if ys is not None else 0.09) - (0 if ys is not None else 0)
    hollow = ys is None
    pts.append((name, x, y, hollow, name == "Janus Digital"))

svg = [f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" font-family="Roboto, Arial, sans-serif">']
# quadrant fills
mx, my = X(0.5), Y(0.5)
svg.append(f'<rect x="{gx0}" y="{gy0}" width="{gx1-gx0}" height="{gy1-gy0}" fill="#f4f7f9"/>')
svg.append(f'<rect x="{mx}" y="{gy0}" width="{gx1-mx}" height="{my-gy0}" fill="#e6eef6"/>')
svg.append(f'<rect x="{gx0}" y="{gy0}" width="{gx1-gx0}" height="{gy1-gy0}" fill="none" stroke="{NAVY}" stroke-width="1.2"/>')
svg.append(f'<line x1="{mx}" y1="{gy0}" x2="{mx}" y2="{gy1}" stroke="{NAVY}" stroke-width="0.8" stroke-dasharray="3 3"/>')
svg.append(f'<line x1="{gx0}" y1="{my}" x2="{gx1}" y2="{my}" stroke="{NAVY}" stroke-width="0.8" stroke-dasharray="3 3"/>')
# quadrant labels
def qlab(x, y, t1, t2, anchor, fill=NAVY, w="700"):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="8.2" font-weight="{w}" fill="{fill}" letter-spacing="1.3">{html.escape(t1)}</text>')
    if t2: svg.append(f'<text x="{x}" y="{y+13}" text-anchor="{anchor}" font-size="8.5" fill="{GREY}">{html.escape(t2)}</text>')
qlab(gx0+10, gy0+18, "PAID ON OUTCOMES, NOT AUTONOMOUS", "No vendor found", "start", GREY, "500")
qlab(gx1-10, gy0+18, "AUTONOMOUS, PAID ON VERIFIED VALUE", "Janus Digital alone", "end")
qlab(gx0+10, my+16, "MEASURE AND REPORT", "Client pays regardless", "start")
qlab(gx1-10, my+16, "AUTOMATE · CLIENT PAYS", "Fee, licence or subscription", "end")
# axes titles
svg.append(f'<text x="{(gx0+gx1)/2}" y="{H-20}" text-anchor="middle" font-size="9" font-weight="700" fill="{NAVY}" letter-spacing="1.8">HOW MUCH THE PLATFORM DOES ON ITS OWN</text>')
svg.append(f'<text x="{gx0}" y="{H-7}" text-anchor="start" font-size="7.5" fill="{GREY}">Reports and recommends</text>')
svg.append(f'<text x="{gx1}" y="{H-7}" text-anchor="end" font-size="7.5" fill="{GREY}">Plans, acts and adapts, within limits and oversight</text>')
svg.append(f'<text transform="translate(13 {(gy0+gy1)/2}) rotate(-90)" text-anchor="middle" font-size="9" font-weight="700" fill="{NAVY}" letter-spacing="1.8">WHO CARRIES THE PERFORMANCE RISK</text>')
svg.append(f'<text transform="translate(27 {gy1}) rotate(-90)" text-anchor="start" font-size="7.5" fill="{GREY}">Client pays regardless</text>')
svg.append(f'<text transform="translate(27 {gy0}) rotate(-90)" text-anchor="end" font-size="7.5" fill="{GREY}">Paid on verified outcomes</text>')
# points
for name, x, y, hollow, janus in pts:
    r = 9 if janus else 6
    if janus:
        svg.append(f'<circle cx="{x}" cy="{y}" r="{r+5}" fill="{GOLD}" opacity="0.25"/>')
        svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GOLD}" stroke="{NAVY}" stroke-width="1.6"/>')
        svg.append(f'<text x="{x}" y="{y+r+16}" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11" font-weight="700" fill="{NAVY}">{name}</text>')
        svg.append(f'<text x="{x}" y="{y+r+28}" text-anchor="middle" font-size="7.5" fill="{GREY}">Company-confirmed</text>')
    else:
        fill = "#fff" if hollow else NAVY
        dash = ' stroke-dasharray="2.2 1.8"' if hollow else ""
        svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{NAVY}" stroke-width="1.4"{dash}/>')
        ly = y - r - 5 if name in above else y + r + 11
        svg.append(f'<text x="{x}" y="{ly}" text-anchor="middle" font-size="8.5" font-weight="700" fill="{INK}">{html.escape(name)}</text>')
svg.append('</svg>')
SVG = "\n".join(svg)

# ---------- criteria table ----------
rows = []
for i, (name, scope, s, url) in enumerate(VENDORS):
    janus = i == 0
    cells = "".join(f'<td class="dc{" jan" if janus else ""}">{mark(s[col], janus)}</td>' for _, col in CRITERIA)
    nm = f'<a href="{url}">{html.escape(name)}</a>' if url else html.escape(name)
    rows.append(f'<tr class="r{" jr" if janus else ""}"><td class="lab{" jan" if janus else ""}"><span class="vn">{nm}</span><span class="vs">{html.escape(scope)}</span></td>{cells}</tr>')
head = "".join(f'<th class="ch">{html.escape(t)}</th>' for t, _ in CRITERIA)
TABLE = f'''<table><colgroup><col style="width:31%">{"".join('<col style="width:11.5%">' for _ in CRITERIA)}</colgroup>
<tr class="band"><th class="lab"></th><th colspan="4">OPERATIONAL</th><th colspan="2">COMMERCIAL</th></tr>
<tr class="hdr"><th class="lab">COMPANY / SCOPE</th>{head}</tr>
{"".join(rows)}</table>'''

PAGE = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Janus Digital | Autonomous building operation — competitor comparison</title><style>
@page {{ size: A4 landscape; margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin:0; font-family: Roboto, Arial, sans-serif; color:{INK}; }}
.page {{ width:1123px; height:794px; padding:30px 44px 26px 44px; position:relative; overflow:hidden; }}
.head {{ display:flex; align-items:center; justify-content:space-between; height:30px; }}
.head img {{ height:24px; }}
.eyebrow {{ font-size:8.5px; letter-spacing:2.6px; font-weight:700; color:{NAVY}; margin-left:24px; }}
.rev {{ font-size:8.5px; letter-spacing:1.6px; color:{GREY}; }}
h1 {{ font-family: Poppins, sans-serif; font-weight:700; font-size:21px; color:{NAVY}; margin:16px 0 2px; letter-spacing:-0.2px; }}
.sub {{ font-size:10px; color:{INK}; margin:0 0 12px; }}
.cols {{ display:flex; gap:30px; align-items:flex-start; }}
.left {{ width:560px; flex:none; }}
.right {{ flex:1; }}
.kicker {{ font-size:7.5px; letter-spacing:2.4px; font-weight:700; color:{NAVY}; margin:0 0 8px; }}
table {{ width:100%; border-collapse:collapse; table-layout:fixed; }}
td, th {{ padding:0; vertical-align:middle; }}
.band th {{ background:{BAND}; color:{NAVY}; font-size:7.5px; letter-spacing:2.4px; font-weight:700; text-align:center; height:17px; }}
.band th.lab {{ background:#fff; }}
.hdr th {{ background:#fff; padding:9px 4px 8px; text-align:center; vertical-align:bottom; }}
.hdr th.lab {{ text-align:left; padding-left:8px; font-size:7px; letter-spacing:1.7px; color:{GREY}; font-weight:500; }}
.hdr th.ch {{ font-family:Poppins,sans-serif; font-weight:700; font-size:9px; color:{INK}; line-height:1.15; }}
tr.r td {{ height:54px; border-top:1px solid #e3e7ee; }}
tr.r:nth-of-type(odd) td {{ background:#f4f7f9; }}
tr.jr td {{ background:{NAVY} !important; border-top:none; }}
.lab {{ padding:6px 8px; }}
.vn {{ display:block; font-weight:700; font-size:9.5px; color:{INK}; line-height:1.2; }}
.vn a {{ color:{INK}; text-decoration:none; }}
.vs {{ display:block; font-size:6.8px; color:{GREY}; margin-top:2px; line-height:1.25; }}
.jan .vn {{ color:#fff; font-family:Poppins,sans-serif; font-size:10.5px; }}
.jan .vs {{ color:{GOLD}; }}
.dc {{ text-align:center; border-left:1px solid #e3e7ee; }}
.dc.jan {{ border-left:1px solid rgba(255,255,255,0.15); }}
.dot {{ display:inline-block; width:13px; height:13px; border-radius:50%; border:1.5px solid {NAVY}; vertical-align:middle; }}
.dot.full {{ background:{NAVY}; }}
.dot.half {{ background:linear-gradient(180deg,{NAVY} 50%,#fff 50%); }}
.dot.none {{ background:#fff; }}
.dot.ne {{ background:#fff; border-style:dashed; border-width:1.3px; }}
.dot.j {{ border-color:{GOLD}; width:15px; height:15px; }}
.dot.j.full {{ background:{GOLD}; }}
.legend {{ margin-top:9px; font-size:7.8px; display:flex; gap:16px; align-items:center; flex-wrap:wrap; color:{INK}; }}
.legend .dot {{ margin-right:4px; width:11px; height:11px; }}
.foot {{ font-size:7.4px; line-height:1.45; color:{INK}; margin-top:14px; border-top:1px solid #e3e7ee; padding-top:8px; }}
.foot p {{ margin:0 0 4px; }}
.foot a {{ color:#0a5cc4; text-decoration:none; }}
.copy {{ position:absolute; left:44px; right:44px; bottom:22px; display:flex; justify-content:space-between; font-size:7.4px; color:{INK}; }}
.copy b {{ color:{NAVY}; letter-spacing:1.6px; }}
</style></head><body>
<div class="page">
<div class="head"><div style="display:flex;align-items:center"><img src="{LOGO}" alt="Janus Digital"><span class="eyebrow">COMPETITOR COMPARISON</span></div><span class="rev">REVIEWED 14 SEPTEMBER 2026</span></div>
<h1>Who runs the building, and who carries the risk</h1>
<p class="sub">Seven AI-based building optimisation platforms, six criteria. Position on the graph is set by the two criteria a buyer can verify in a contract: what the platform does on its own, and whether the vendor is paid on verified outcomes.</p>
<div class="cols">
<div class="left"><p class="kicker">POSITIONING</p>{SVG}</div>
<div class="right"><p class="kicker">SIX CRITERIA</p>{TABLE}
<div class="legend"><span><span class="dot full"></span>Meets the criterion</span><span><span class="dot half"></span>In part</span><span><span class="dot none"></span>Not met in evidenced scope</span><span><span class="dot ne"></span>Not established by published evidence</span><span><span class="dot j full"></span>Janus Digital, company-confirmed</span></div>
<div class="foot">
<p>Janus Digital marks reflect its company-confirmed capabilities and commercial position: a fixed monthly operating-cost recovery fee, with its performance share dependent on verified value. Competitor marks reflect each vendor's published evidence for the scope named under its name, reviewed 14 September 2026, not independently tested performance. Where published evidence did not establish a criterion the mark is dashed: it does not mean the capability is absent. On the graph, a dashed point sits on the baseline because no outcome-linked payment was found in published material. BrainBox AI is assessed on its published AWS offer; private contracts may differ.</p>
<p>Points sharing a band share the same mark and are spread only for legibility. A selected comparison, not a survey of the market. Vendor names link to each vendor's own website. The criterion thresholds, short rationale, remaining evidence gap and linked sources for every mark are held in the 14 September 2026 research workbook.</p>
</div></div>
</div>
<div class="copy"><span>&copy; Janus Digital Global FZE, 2026</span><span><b>AI PLATFORMS</b> &nbsp;/&nbsp; 1 OF 1</span></div>
</div></body></html>'''

name = "JanusDigital_AI_Platforms_Comparison_v2_15.09.26"
(OUT / f"{name}.html").write_text(PAGE, encoding="utf-8")
print("wrote", name)
