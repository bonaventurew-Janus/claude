---
type: source
source_type: article
kind: article
title: Janus Digital — Job Description Project Handoff
source_url: 
authors: []
captured_at: "2026-06-17T09:02:51Z"
sensitivity: dept
sensitivity_confidence: 0.6
topics: []
related: []
swept_from: Janus_Digital_JD_Project_Handoff.md
swept_at: "2026-06-17T09:02:51Z"
slug: janus-digital-job-description-project-handoff
created: 2026-06-17
captured_by: bonaventure-wong
audience: department
---

# Janus Digital — Job Description Project Handoff

> **Purpose of this document:** A complete knowledge transfer so a fresh Claude session (or new account) can pick up the Janus Digital JD library project with zero loss of context. Hand this to the new account as the first message, attach the project files, and the work continues seamlessly.

---

## 1. Who & Context

- **You (the user):** Bonaventure Wong, Global CEO of **Janus Digital**.
- **Company:** Janus Digital — a Dubai-headquartered AI technology company building intelligent building management systems ("Autonomous Intelligence for Real Assets").
- **Co-Founder:** Hamad Saeed Al Badi.
- **Business model:** B2B2B partnership model with an **Operating Profit Sharing** commercial structure ("Delta Profit" framework). The company emphasises **profit contribution over revenue volume**.
- **Brand identity:** "Autonomous Intelligence for Real Assets" / "Agentic AI Native" — the platform autonomously senses, reasons, decides, and acts.
- **Stage:** Active Series A fundraising; scaling across ~10 countries in 2026 (UAE, Singapore, Turkey, Spain, UK, and expansion markets).

### The project
You are building a **standardised library of professional Job Descriptions (JDs)** for senior and executive roles across the organisation. Every JD follows one canonical template and shares reusable boilerplate.

---

## 2. Current State of the JD Library

### Completed JDs (already in the project as `.docx`)
| Role | Filename |
|------|----------|
| Account Manager (Finance/Accounting) | `Janus_Digital_Accountant_Manager_JD.docx` |
| Chief Commercial Officer (CCO) | `Janus_Digital_Chief_Commercial_Officer_JD.docx` |
| Chief Financial Officer (CFO) | `Janus_Digital_Chief_Financial_Officer_JD.docx` |
| Chief Legal Officer (CLO) | `Janus_Digital_Chief_Legal_Officer_JD.docx` |
| Chief Marketing Officer (CMO) | `Janus_Digital_Chief_Marketing_Officer_JD.docx` |
| Financial Controller | `Janus_Digital_Financial_Controller_JD.docx` |
| Head of AI Native | `Janus_Digital_Head_of_AI_Native_JD.docx` |
| Country CEO — Singapore | `Janus_Digital_Singapore_Country_CEO_Job_Description.docx` |
| Country CEO — UAE | `Janus_Digital_UAE_Country_CEO_Job_Description.docx` |

### Other completed/in-progress roles referenced across the work
- Country Head of Commercial (combining BD, Sales, and Revenue Operations)
- Executive Assistant to the CEO (global and country-level variants)
- Chief of Staff (reports to Global CEO; individual contributor with cross-functional influence)
- Global Facility Director

### Key stakeholders / org map referenced in JDs
CFO, Chief Legal Officer, Chief Marketing Officer, Chief Commercial Officer, COO, Head of AI Native, CHRO, Country CEOs, and the Co-Founder (Hamad Saeed Al Badi).

### Logo asset
- **File:** `Janus_Logo.jpg` (in the project; also referenced at `/tmp/Janus_Logo.jpg` during builds).
- The logo is the JANUS wordmark with the orange "open door/book" icon plus blue accent bars.

---

## 3. THE CANONICAL JD TEMPLATE (most important section)

> **The CCO JD PDF is the canonical reference.** Format consistency across the entire suite takes priority over everything else. When in doubt, match the CCO JD.

### 3.1 Header block (top of every JD, in order)
1. **CONFIDENTIAL** marker — top-right.
2. **Centred Janus logo** — `width: 200, height: 74` (px equivalent; logo file `/tmp/Janus_Logo.jpg`).
3. **Teal italic tagline:** *Autonomous Intelligence for Real Assets*
4. **Subtitle:** Dubai, UAE | Global Operations
5. **Role title** as the main H1 (e.g., **CHIEF COMMERCIAL OFFICER**).

### 3.2 Visual styling
- **H2 headings:** teal.
- **H1 headings:** dark navy.
- **Bullets:** bold lead-in phrases (e.g., **Predictive Intelligence:** Anticipates...).
- **Footer:** role-specific, with page numbers.
- Default body font in builds: Arial (per docx skill default).

### 3.3 Standard boilerplate sections (reused verbatim across ALL roles)
These appear in the same order near the top of every JD:

1. **About Janus Digital**
2. **Company Overview** — *(see rule below: founder names must NOT appear here)*
3. **Mission** — buildings = ~40% of global energy/carbon; "AI for Good is also good business."
4. **The Technology: An MRI for Buildings** — digital twins; Predictive Intelligence / Unified Dashboard / Autonomous AI Optimisation; HGTFT (Heterogeneous Graph Temporal Fusion Transformer); 91% improvement in physical realism; "Janus calculates—it doesn't guess."
5. **Technology Heritage & Global Platform** — development began 2009; four generations; 15-year journey; Dubai common-law IP vehicle; AI-native from day one; scaling to 10 countries in 2026.
6. **The Results: Tangible Impact** — ~29% Energy Cost Savings; ~29% Reduced Staffing Needs; ~28% Less Equipment Downtime.
7. **Proven at Scale** — 11 Fortune Global 500 companies; sovereign wealth funds & financial institutions; premium hospitality brands; Universal Studios, hospitals, malls, airports, nuclear plants, power grids, manufacturing; 10,000+ building datasets, 253 cities, 3M+ connected devices.

### 3.4 Role-specific sections (vary per role, but follow this pattern)
- **Strategic Context** (role-specific framing)
- **Position Overview** (includes reporting line)
- **Key Responsibilities** (grouped under bold sub-headings)
- **Success Metrics** (bold lead-in bullets)
- **Required Qualifications** (Experience / Technical Expertise / Leadership Competencies)
- **Preferred Qualifications**
- **The Opportunity**
- **Location** (with travel %)
- **Application Process**
- Closing diversity statement (italic).

---

## 4. ESTABLISHED EDITORIAL RULES (confirmed preferences — apply to every JD)

These were locked in through prior iterations. **Follow them automatically:**

1. **Founder names must NOT appear in the Company Overview section.** (Several existing files still contain "Founded by Hamad Saeed Al Badi and Bonaventure Wong" in Company Overview — this is the OLD pattern. The confirmed preference is to remove founder names from Company Overview. Apply going forward and when editing.)
2. **The "PREREQUISITE — Existing Team" bullet must NOT appear** in Required Qualifications sections. (Many existing executive JDs still contain this as the first Experience bullet — it is being removed. Strip it when editing those files.)
3. **Frame senior hires as strategic force multipliers**, not traditional functional heads:
   - Chief of Staff = "strategic force multiplier"
   - Executive Assistant = strategic, not administrative
4. **Commercial framing emphasises profit contribution over revenue volume** — consistent with the Delta Profit / Operating Profit Sharing model. (CCO is positioned as a "Commercial CFO"; revenue tied to Operating Profit Share.)
5. **Reporting lines matter.** Country-level roles carry **dual reporting**: solid line to Country/Global CEO; functional line to the relevant global function head. State this explicitly.
6. **Concepts to draw on when describing hybrid human-AI workflows:** the **"Hourglass Model"** and **"tool-coworker duality"** (from a reference document).

---

## 5. WORKFLOW & TECHNICAL BUILD PROCESS

### 5.1 Standard workflow for each JD
1. Draw on any uploaded source/reference documents for role-specific content.
2. Apply the canonical Janus Digital template structure faithfully.
3. Validate formatting visually (render to PDF, rasterise to image, inspect) **before** finalising.
4. Deliver as a formatted `.docx` file.

You work in a **direct, iterative style** — brief, precise instructions, expecting clean execution without re-specification.

### 5.2 Creating a NET-NEW document
- Use the **Node.js `docx` npm library** (`npm install -g docx`).
- Set page size explicitly (docx-js defaults to A4 — use US Letter 12240 × 15840 DXA, or match existing files).
- Header with centred logo via `ImageRun` (type: "jpg"), CONFIDENTIAL top-right, teal italic tagline, navy/teal headings.
- Use `LevelFormat.BULLET` numbering config — **never** unicode bullet characters.
- Validate: `python scripts/office/validate.py doc.docx`.

### 5.3 Editing an EXISTING `.docx`
The proven, reliable workflow (do NOT rebuild from scratch when editing):

```bash
# Step 1 — Unpack
python scripts/office/unpack.py document.docx unpacked/

# Step 2 — Edit word/document.xml with str_replace (NOT Python scripts)
#   (unpack pretty-prints, merges runs, converts smart quotes to XML entities)

# Step 3 — Repack against the original
python scripts/office/pack.py unpacked/ output.docx --original document.docx
```

Then validate visually:
```bash
python scripts/office/soffice.py --headless --convert-to pdf output.docx
pdftoppm -jpeg -r 90 output.pdf page
# then view the page-N.jpg images
```

### 5.4 XML formatting rules (critical for clean edits)
- **Bullets:** `<w:pStyle w:val="ListParagraph"/>` with `<w:numPr>` referencing `<w:numId w:val="2"/>`.
- **Element order inside `<w:pPr>`:** `<w:pStyle>`, `<w:numPr>`, `<w:spacing>`, `<w:ind>`, `<w:jc>`, then `<w:rPr>` last.
- **Special characters must use XML entity encoding:**
  | Entity | Character |
  |--------|-----------|
  | `&#x2014;` | — (em-dash) |
  | `&#x2019;` | ’ (curly apostrophe) |
  | `&#x2018;` | ‘ (left single) |
  | `&#x201C;` | “ (left double) |
  | `&#x201D;` | ” (right double) |
  | `&amp;` | & (ampersand) |
- Add `xml:space="preserve"` to `<w:t>` with leading/trailing spaces.
- RSIDs must be 8-digit hex.

### 5.5 Content extraction from uploaded references
- Use **`pandoc`** to extract content from uploaded reference `.docx` files (or `extract-text document.docx`).

### 5.6 Custom skill available
There is a user skill: **`janus-one-pager-generator`** — "Generates a strictly formatted, Word-ready Regional Investment One-Pager for Janus Digital based on raw country data. Use when the user asks to create a Janus pitch, one-pager, or regional summary." (Separate from JDs, but part of the Janus toolkit.)

---

## 6. ROLE-SPECIFIC NOTES (quick reference for each completed JD)

- **CCO** — Canonical template reference. Positioned as "Commercial CFO" with full P&L/EBITDA ownership. Owns the **Delta Profit** three-tier framework (Tier 1 Hurdle 100% of baseline; Tier 2 Delta Zone 15–20% share; Tier 3 Accelerator 25–30% above 120%). "Hunters vs Farmers" dual commercial engine. Country Commercial Directors dual-report (solid → Country CEO, functional → CCO). Travel 35–45%.
- **CFO** — Series A ($150M+ target). Operating Profit Sharing financial architecture; baseline/M&V (IPMVP); ASC 606/IFRS 15 variable consideration. Builds 2026-06-09-finance org (Financial Controller, FP&A Lead, Treasury & Tax Director, Partner Financial Operations Manager). IPO readiness in 36 months. Travel 25–35%.
- **CLO** — 51/49 JVs with family-office partners; tiered white-label licensing; multi-jurisdictional IP (HGTFT); $500M+ exit prep; 4-year IPO trajectory.
- **CMO** — CMO-CCO partnership is the central axis. Marketing as "Strategic Partnership Enablement Hub." Hunter Marketing vs Farmer Marketing. Measured by **profit contributed, not leads generated**. Travel 30–40%.
- **Financial Controller** — Reports to CFO. Multi-jurisdictional control; 10+ legal entities; transfer pricing; IFRS 15 hybrid revenue; SOX-readiness. Close in 5 days → 3 days with AI. Travel 10–20%.
- **Account Manager** — Reports to CFO. Owns GL/AP/AR/bank rec/reporting/tax across jurisdictions on **Xero**. AI-native 2026-06-09-finance ops. Travel 5–10%.
- **Head of AI Native** — Reports to **COO**. Internal AI transformation across all functions; AI governance/ethics; benchmark vs Anthropic/OpenAI/DeepMind. Travel 15–25%.
- **Country CEO — Singapore** — First international market; APAC hub. Green Plan 2030, BCA Green Mark, 80-80-80; REIT ecosystem (GIC, Temasek). Reports to Global CEO. Travel 15–25%.
- **Country CEO — UAE** — Home market / reference implementation. Net Zero 2050, Estidama, Al Sa'fat. Reports to Global CEO. Travel 10–20%.

---

## 7. ON THE HORIZON / OPEN ITEMS

- The JD suite will keep expanding as Janus scales global hiring.
- Likely next work: additional **country-level adaptations** of existing JDs, and **refinement of role-specific qualifications** as the commercial model evolves.
- **Cleanup pass worth doing:** apply the two confirmed editorial rules retroactively across all existing files — (a) remove founder names from Company Overview, (b) remove the "PREREQUISITE — Existing Team" bullet from Required Qualifications. Several existing files still contain the old patterns.
- A "Country Head of Commercial" JD had **financial-sector background** added to its preferred qualifications, targeting candidates from financial data, markets, or fintech organisations selling analytical products to institutional buyers — apply similar thinking to comparable commercial roles.

---

## 8. HOW TO RESTART ON THE NEW ACCOUNT

Paste this as your opening message to the new Claude, and attach the project files + logo:

> *"I'm continuing a Job Description library project for Janus Digital (Dubai-HQ AI building-management company; I'm Bonaventure Wong, Global CEO). Attached is a full handoff document and my existing JD files plus the Janus logo. Please read the handoff doc first — it contains the canonical template, editorial rules, and the exact DOCX build/edit workflow. Then [state your next task]."*

Re-upload to the new project:
- This handoff `.md`
- All nine completed JD `.docx` files
- `Janus_Logo.jpg`
- Any reference documents (the "Hourglass Model" / "tool-coworker duality" source; the one-pager skill inputs) you used previously.

---

*Handoff document prepared so the project can continue without re-explaining the template, rules, or build process.*
