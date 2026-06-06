---
type: source
source_type: laptop
title: Janus_Project_Knowledge_Transfer
slug: janus-project-knowledge-transfer
created: 2026-06-06
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.90
original_path: 'C:\Users\bonav\Downloads\Old Claude Chat\Janus_Project_Knowledge_Transfer.md'
original_size: 13563
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-06T08:06:36Z'
language: en
sensitivity_reason: "Company knowledge transfer covering ADGM corporate structure, Singapore SAFE fundraise, investor materials template, and technical stack — standard department-visible work content."
---
> **Related:** [[adgm]], [[keppel]], [[delta-profit-model]], [[singapore-entity-setup]], [[capital-raising]], [[ipmvp]]

# Janus_Project_Knowledge_Transfer

_Extracted from `Downloads/Old Claude Chat/Janus_Project_Knowledge_Transfer.md` on 2026-06-06._

# Janus Digital — Project Knowledge Transfer

> **Purpose:** Complete handoff of this project's knowledge for migration to a new Claude account. Paste this document into the new project as a knowledge file. **Note:** Binary assets (DOCX, PDF, logo JPG, screenshot) cannot transfer via text — download them from this project's files and re-upload to the new account separately. They are listed at the end.

---

## 1. Company & Person

- **Owner:** Bonaventure — Global CEO of Janus Digital. Signs communications as "Bonaventure."
- **Company:** Janus Digital — a fourth-generation, physics-informed AI platform for autonomous building energy optimisation.
- **Core offering:** Millimetre-accurate digital twins that optimise HVAC and chilled-water systems.
- **Model:** "Savings-as-a-Service" — connection fee + percentage of measured savings (30% per master template).
- **Positioning:** Competes against legacy BMS vendors (Siemens, Honeywell, JCI, Azbil). Differentiates on regulatory tailwinds, ESG mandates, and measurable ROI (29% energy reduction, 8.9× ROI; proven across deployments including a Keppel Corporation win on Premier Grade-A buildings).

---

## 2. Corporate Structure

- **Parent:** Janus Digital Global Holdings Limited (ADGM, Abu Dhabi).
- **Active subsidiaries / expansions:** Singapore, UK.
- **Paused:** UAE entity (strategic pause; entity retained).
- **Key collaborators:**
  - Joyce Woo — incoming Singapore CEO
  - Hamad — Singapore BD travel
  - Michael Bruck — internal document operations
  - Dr. Fu and Guang — anchor investors for the Singapore SAFE round

**Critical precision note:** ADGM is in **Abu Dhabi**, NOT Dubai. Bonaventure caught this conflation in an early term sheet draft — accuracy on entity domicile and regulatory jurisdiction is non-negotiable.

---

## 3. Strategic Focus

Three-market expansion executed in sequence:
1. **Singapore** — activate near-term (fundraise in progress).
2. **UK** — establish in parallel, contingent on Singapore becoming self-funding so it doesn't draw on Global office resources.
3. **UAE** — strategic pause; retain the entity.

**Anchor-first fundraising logic:** Securing one or two large anchor investors quickly creates momentum that draws in smaller investors — a deliberate sequencing choice.

---

## 4. Singapore SAFE Fundraise (Current State)

- **Instrument:** SAFE note round.
- **Aggregate:** USD $5M.
- **Valuation cap:** USD $50M post-money.
- **Discount:** 20%.
- **Target investor ownership:** 10% on a fully diluted basis.
- **Anchors:** Dr. Fu and Guang, with a pricing trigger based on a single large commitment.
- **Entity:** Janus Digital Singapore Pte. Ltd. — UEN 202601111E, incorporated 9 February 2026.
- **Deliverables produced:** SAFE note term sheet (DOCX + PDF).

**Cap table post-conversion:**
| Holder | % |
|---|---|
| Global Holdings ADGM | 77.50% |
| 71 Capital Management CI | 7.50% |
| ESOP | 5.00% |
| New SAFE investors | 10.00% |

**Open items on the horizon:**
- Which director signs at closing (Joyce not yet in seat as of drafting).
- Equity floor ambiguity: does the 10% floor apply collectively or per individual cheque? (To resolve with Joyce.)
- Potential instrument switch from SAFE to **VIMA 2.0 CARE** for Singapore tax and stamp-duty advantages (flagged for review).
- In-person investor meetings in Singapore (early April timeframe referenced in BD outreach to Guang).

---

## 5. Investor Materials Suite

Market-specific investment one-pagers exist for: **Singapore, UK, Netherlands, Sweden, Spain, Thailand, Indonesia** — all built to a consistent master template with localised regulatory and financial data.

**Hard constraints:**
- Single-page fit is a hard requirement, not a preference.
- Strict master template: layout, colour palette, section order preserved; only localised regulatory drivers, financial figures, and market data substituted.
- Both DOCX and PDF outputs for all formal documents.
- Janus logo in the header; teal/orange brand colours throughout.

**Brand colour palette:**
- Teal headers: `#2A9D8F`
- Orange sub-headings: `#E8832A`
- Dark teal footer: `#3D4F4F`
- Light grey content boxes: `#F5F5F5`

---

## 6. Working Style & Preferences

- Provides a reference doc (completed version from another market / prior draft) as a template, then requests an adapted or improved version — preserving structure and tone while substituting localised content.
- Performs detailed clause-level legal/commercial review; multiple revision rounds are normal and expected.
- Uses voice transcripts and briefing docs as source material for structured outputs (board briefings, Slack messages, investor materials).
- Iterates Slack/email drafts; sometimes requests a simplified rewrite of just a core sentence rather than the full message.
- Signs as "Bonaventure."

---

## 7. Tools & Technical Stack

- **Document generation:** Node.js with `docx-js`; PDF conversion via LibreOffice wrapper (`soffice.py`). Earlier work also used Python/ReportLab.
- **Document extraction:** `python-docx` for reading `.docx`; `extract-text` via bash for transcript processing.
- **Brand asset:** `Janus_Logo.jpg` as letterhead header across all documents.
- **Google Drive:** locating/retrieving market research and template docs.
- **Slack:** primary internal team comms (Joyce, Michael Bruck).
- **Legal/regulatory references:** SIAC Rules 2025 (7th Edition), Singapore Companies Act, Securities and Futures Act 2001 (ss. 274/275), ACRA filings; Singapore Green Building Masterplan; MEI Regime; EEG grants.

---

## 8. Master Investment One-Pager Template (V2)

> Paste this into Claude whenever a new region needs to be generated. Bracketed `[...]` fields are placeholders for localised content.

**HEADER:** [LOGO PLACEHOLDER] | [COUNTRY] | Autonomous Intelligence for Real Assets | INVESTMENT OPPORTUNITY | [QUARTER/YEAR]

**HERO STATS:** [AMOUNT] RAISING · [ASSET VALUE] TOTAL RE ASSET VALUE · [YEAR] [REGULATORY DEADLINE NAME] · [XX–XXx] TARGET RETURN

### MARKET OPPORTUNITY
[COUNTRY]'s [SPECIFIC MASTERPLAN/POLICY] enforces [SPECIFIC TARGETS] — creating non-discretionary demand for autonomous building intelligence:
- **Regulatory Hammer:** [Specific laws/fines/mandates].
- **Carbon Tax & Utility Economics:** [Carbon tax escalation] + [TAM in utilities/FM spend].
- **Labour Cost Crisis & Green Premium:** [Wage escalation mandates] + [Rental premium % vs. "brown discount" risks].
- *Note:* Legacy BMS = rule-based, reactive, labour-dependent. Not discretionary IT — it's a License to Operate.

### TARGET SEGMENTS
| Segment | Details |
|---|---|
| [SEGMENT 1] (e.g. CBD Grade A Office) | [Vacancy rates; Premium potential] |
| [SEGMENT 2] (e.g. Luxury Hospitality) | [Room count / New keys; Cooling demand] |
| [SEGMENT 3] (e.g. Integrated Developments) | [Complexity; Key asset examples] |
| [SEGMENT 4] (e.g. Industrial & Data Centres) | [Cooling-intensive operations; Targeted assets] |

### THE TECHNOLOGY
Janus creates millimetre-accurate digital twins — continuously monitoring energy, water, and air flow. Physics-informed AI autonomously optimises chilled-water distribution and HVAC, achieving [SPECIFIC CERTIFICATION] without hardware overhauls.

| Feature | Description |
|---|---|
| Predictive Intelligence | Anticipates failures days in advance. |
| [CERTIFICATION] Enabler | Verifiable real-time energy reduction for certification. |
| Autonomous Optimisation | Physics-grounded AI: 1000s of micro-adjustments 24/7. |
| Hardware Agnostic | Any legacy BMS — no rip-and-replace. |

Powered by HGTFT — Transformer + Graph Attention layers grounded in physics. 91% improvement in physical realism vs standard models. Janus calculates — it doesn't guess.

### PROVEN RESULTS
[XX]% Energy savings · [XX]% Staff reduction · [XX]% Asset lifespan extension · [XX]% Risk/incident/loss reduction · [XX]% Tenant satisfaction

### TRACTION — MARKET VALIDATION
- ✓ **WON vs [Competitor]** — Head-to-head [Client] POC. [Client Name] selected Janus over the incumbent [Competitor Name] in a direct competitive evaluation. [Scale of deployment].
- **[Country] Home Market** — Premier Grade-A office via [Specific REIT/Partner].
- **Global proof:** Nuclear Plant POC, Power Grid POC, Universal Studios Theme Park, 500+ Commercial Mall Portfolio.

### CASE STUDY — COMMERCIAL MALL, 500+ PORTFOLIO
[Automation %] of total IFM workload automated. [X,XXX] equipment models created. [XX,XXX] IoT points integrated. [XX] core systems connected. Digital twin built in 2 months. Autonomous HVAC, lighting & ventilation. FMEA AI monitors [XXX] unique risk events. Full asset visibility via immersive 3D interface.
- $[XX]K avg savings per mall. $[X.X]M asset value increase ([X]% cap rate).
- $[XX]M portfolio NOI increase. $[XXX]M increase in portfolio asset value (500 malls).

### CASE STUDY — 5-STAR RESORT, UAE
586-room flagship. [XX]% reduction in total energy in 90 days. 5-star comfort maintained.
- Cooling: [XX]% inefficiency gap closed. Air Handling: [XX]% energy reduction (VFDs). Hot Water: [XX]% cost reduction.
- $[XXX]K annual NOI increase. $[X.X]M asset value increase ([X]% cap rate). 1.5yr payback. 8.9× ROI.

### HOW JANUS SOLVES THE [COUNTRY] CRISIS
- **[MANDATE NAME] → Compliance Without Capex:** [How Janus achieves required reductions and accesses local grants/subsidies].
- **Carbon Tax → Direct Savings Engine:** [How autonomous reductions offset specific local carbon liabilities].
- **Labour Cost Crisis → Full Autonomy:** [How it replaces manual tuning amidst local wage mandates] — closed-loop, 24/7, zero headcount.
- **Brown Discount → Green Premiumisation:** [Percentage] of office stock at risk. Janus overlays legacy BMS to transform ageing assets into certified buildings, capturing [X–X]% rental uplift.

### COMPETITIVE LANDSCAPE
Legacy BMS (Siemens, Honeywell, JCI) = rule-based, reactive schedules. Next-gen competitors emerging. Janus differentiates:
- Full closed-loop autonomy vs competitors' open-loop recommendations
- Hardware agnostic — overlays any existing BMS; no rip-and-replace
- Physics-grounded AI — not rule-based; 10,000+ building datasets

### BUSINESS MODEL
Outcome-based: Connection Fee + 30% of measured savings. If Janus delivers no value, Janus does not get paid. Zero upfront risk for asset owners.
- 70%+ Gross Margin (Yr 2+) · 5–10 yrs Contract Length · <2% Churn Rate

**[COUNTRY] Financial Engineering**
- [Grant/Co-funding Name]: [Details of how it cuts payback period].
- Carbon tax pass-through: [Details on local tax offset].
- Green Premium: [Percentage] rental uplift on [Local Certification]; faster leasing.
- Avoid "brown discount": protect capital value ahead of [Year] mandates.

### B2B2B GO-TO-MARKET
Janus sells through asset operators. One contract unlocks entire portfolios:
| Segment | Target Portfolios |
|---|---|
| Hotel Mgmt | [Key Local Names] — [Number] properties |
| Property Mgmt | [Key Local Names] — CBD portfolios |
| FM Operators | [Key Local Names] — thousands of prime assets |
| REITs | [Key Local Names] — Green Premium |

### GO-TO-MARKET TIMELINE
- **Mo 1–6 — Pilot:** [Phase 1 goals].
- **Mo 7–12 — Scale:** [Phase 2 goals].
- **Mo 13–18 — Expansion:** [Phase 3 goals].

### EXIT STRATEGY — IPO ROLL-UP
[Country] investors receive equity in Janus Digital Global Holdings ADGM, providing exposure to the full global platform. IPO path via global scale.

### IDEAL PARTNER PROFILE
- [Nationality] family office with commercial RE assets.
- Relationships with [Key Local Conglomerates/Property Managers].
- PropTech, smart building, or sustainable finance domain expertise.

### ABOUT JANUS DIGITAL
A fourth-generation platform built on 15+ years of dedicated R&D and $100M+ invested capital. Battle-hardened across 10,000+ deployments, 253 cities, and 11 Fortune Global 500 companies. Established in Abu Dhabi (ADGM) as a purpose-built vehicle for global expansion — AI-native from day one, scaling to 10 countries in 2026.

*Mission:* Buildings account for 40% of global energy consumption and nearly one-third of all CO₂ emissions — yet most are managed by outdated, fragmented systems that react instead of prevent. Janus exists to change this: proving that AI for Good is also good business by turning every building into a self-optimising, net-zero-ready asset.

**Footer:** Janus Digital [Country] | Parent: Janus Digital Global Holdings ADGM | 10,000+ buildings datasets • 253 cities • 6M Connected IoT

---

## 9. Binary Files to Re-Upload Manually

These exist in the current project and **must be downloaded and re-uploaded** to the new account (they cannot move through this text document):

**One-pagers (DOCX):**
- Janus_Singapore_OnePager_FEB1826.docx
- Janus_UK_OnePager_FEB_1826.docx
- Janus_Netherlands_OnePager_FEB1826.docx
- Janus_Sweden_OnePager_FEB_18.docx
- Janus_Thailand_OnePager_FEB_1826.docx

**One-pagers (PDF):**
- Janus_Singapore_OnePager_FEB1826.pdf
- Janus_Singapore_OnePager.pdf
- Janus_Netherlands_OnePager_FEB1826.pdf
- Janus_Thailand_OnePager_FEB_1826.pdf
- Janus_United_Kingdom_investment.pdf

**Supporting / commercial documents:**
- Janus_Singapore_Commercial.pdf
- Asset_Value_Creation_Through_Compliance.pdf
- Engineering_Real_Estate_Alpha_21.pdf

**Brand & reference assets:**
- Janus_Logo.jpg (letterhead header — required for all documents)
- Screenshot_20260218_095415.png
- Master_Investment_One-Pager_Template.txt (full text reproduced in Section 8 above)
