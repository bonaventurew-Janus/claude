---
type: source
source_type: article
kind: article
title: Janus Digital — Project Knowledge Handover
source_url: 
authors: []
captured_at: "2026-06-08T20:41:34Z"
sensitivity: dept
sensitivity_confidence: 0.6
topics: []
related: []
swept_from: Janus_Digital_Project_Handover.md
swept_at: "2026-06-08T20:41:34Z"
---

# Janus Digital — Project Knowledge Handover

> **Purpose:** Complete continuity document for transferring this project to another Claude account. Hand this file to the new Claude at the start of the first session. It captures everything: company context, house style, completed work, conventions, technical workflow, and open items.

---

## 1. Company & Project Context

**Company:** Janus Digital Global FZE — a Dubai-headquartered, AI-native PropTech company.
- **Location:** DWTC Free Zone (License No. L-3846)
- **Core technology:** Proprietary **HGTFT** (Heterogeneous Graph Temporal Fusion Transformer) + a digital twin platform delivering autonomous intelligence for real estate and building operations
- **Commercial model:** Operating Profit Sharing / B2B2B
- **Expansion target:** 60+ countries by year four; scaling headcount toward a **96-visa quota** target

**Principal contact:** Bonaventure (Global CEO, employee ID JDG-CEO-001)
**Co-Founder:** Hamad Saeed Al Badi
**HR contacts:** TheresaW@JanusD.com and MariamM@JanusD.com

**Primary workspace goal:** Build a comprehensive suite of branded HR and corporate documents — predominantly **job descriptions** for senior/specialist roles across all functions, plus formal corporate letters and HR documents.

---

## 2. Non-Negotiable House Conventions

1. **Founder exclusion rule (critical):** NEVER include founder names (Bonaventure Wong, Hamad Saeed Al Badi) in the "About Janus Digital" section or anywhere in any JD. Established, non-negotiable.
2. **Logo:** Use the Janus logo **only**. Page 1 only, embedded at **200×68px** (source `Janus_Logo.jpg` is 980×364px).
3. **Performance metrics lead-in:** Verified metrics are always introduced with **"Verified across 10,000+ building datasets"**:
   - 29% Energy Savings
   - 29% Productivity Uplift
   - 29% Asset Lifespan Extension
   - 50% Risk/Incident/Loss Reduction
   - 40% Tenant Satisfaction Uplift
   - *(Note: the one-pager skill template lists 20% asset lifespan / "staff reduction" phrasing — JD suite uses the 29% set above. Confirm with Bonaventure if a discrepancy arises.)*
4. **Style of instruction:** Bonaventure's instructions are brief and directive. Infer scope, depth, and formatting from established conventions without asking for detailed specification.
5. **Voice transcripts:** Sometimes provided for correction passes — extract and apply all specified changes.

---

## 3. Janus Digital House Style Reference

| Element | Specification |
|---|---|
| Logo | Page 1 only; 200×68px |
| Page 1 header | Centered logo, italic tagline, location line, large centered navy role title |
| Subsequent pages | "CONFIDENTIAL" top-right only (no logo repeat) |
| Footer | Centered single line with page number; no tagline |
| Navy | `#1F4D78` — About Janus Digital headings, title blocks |
| Gold | `#C8940A` — all major section headings |
| Dark gray | `#333333` — sub-section headings |
| Body text | Near-black `#262626`, 22pt Calibri (some sessions used Arial), left-aligned |
| Tagline | "Autonomous Intelligence for Real Assets" |

**Key commercial terms to use fluently:** HGTFT, Operating Profit Sharing, Delta Profit, Digital Twin, B2B2B, AI Native Office, AgentOps, HITL/HOTL governance.

---

## 4. Completed Work (20+ documents)

**C-Suite JDs:** CFO, CMO, CTO, Non-Executive Chairman
**Senior Leadership JDs:** Head of Product Marketing, Head of ISO Compliance, Head of Infrastructure, Global Creative Director
**Specialist JDs:** Solutions Architect, Senior Project Manager, Portfolio Manager, Associate Investment Banker, EA to CEO, Slack/AI Platform Engineer, BIM Modeler, Digitalization Delivery Engineer, Cloud Operations Senior Manager
**Corporate letters:** Visa quota request to DWTCA; employment confirmation letter for Bonaventure Wong
**Market variant:** Singapore-market variant of the Senior Project Manager JD (establishes the precedent/template for market-specific adaptation)

**Storage convention:** All completed JDs in `/mnt/user-data/outputs/` named `Janus_Digital_[RoleName]_JD.docx`.

---

## 5. Singapore Variant Rules (market adaptation template)

When producing a Singapore variant of any JD:
- Remove all UAE/Dubai regulatory references
- Recentre on: BCA Green Mark 2021, Super Low Energy 2030, PDPA, ASEAN data protection, ISO 19650
- Elevate GMAP certification
- Add Mandarin / Malay / Tamil to language requirements

---

## 6. Open / On-the-Horizon Items

- **CEO Singapore JD** — structured as Country Head reporting to Global CEO and Global Operations. *Initiated but NOT completed.*
- Ongoing expansion of the JD suite as headcount scales toward the 96-visa quota
- Potential additional market-specific variants (Singapore model is the established template)

---

## 7. Technical Workflow

**Document generation pipeline:**
1. Write a Node.js generation script using the `docx` library
2. Run with `node`
3. Validate: `/mnt/skills/public/docx/scripts/office/validate.py`
4. Convert: `/mnt/skills/public/docx/scripts/office/soffice.py --headless --convert-to pdf`
5. Preview: `pdftoppm -jpeg -r 100` (or `-r 150`)
6. Copy final to `/mnt/user-data/outputs/`

**Environment gotchas (learned the hard way):**
- **docx npm package:** Install locally via `npm install docx` in `/home/claude/`. Symlinking to `/usr/local/lib/node_modules/docx` can produce errors — prefer local install as the reliable default. (Some sessions used the symlink successfully, but local install is safer.)
- **Logo:** Copy `Janus_Logo.jpg` from `/mnt/project/Janus_Logo.jpg` to `/home/claude/` BEFORE running scripts, especially in fresh sessions. Embed via `ImageRun`.
- **Footer page numbers:** Use `TabStopType.RIGHT` with `position: 9720` and a `\t` TextRun. Do NOT use `PositionalTab` import — it causes validation failures.
- **Sample project files:** Files in `/mnt/project/` with `.pdf` extensions are actually DOCX/ZIP archives. Open with python-docx after renaming to `.docx`, or unzip to read numbered `.txt` files inside.
- **Image-based / scanned PDFs:** Require `pdftoppm` conversion to images for visual inspection. `pdftotext` and `pymupdf` fail on scanned PDFs in this environment.

---

## 8. Tools & Resources

- **Document generation:** Node.js + `docx` library (local install at `/home/claude/`)
- **Validation:** `/mnt/skills/public/docx/scripts/office/validate.py`
- **Conversion:** `/mnt/skills/public/docx/scripts/office/soffice.py`
- **Preview:** `pdftoppm`
- **Custom skill:** `janus-one-pager-generator` at `/mnt/skills/user/janus-one-pager-generator/SKILL.md` — generates a strictly formatted Regional Investment One-Pager from raw country data. Trigger when asked to create a Janus pitch, one-pager, or regional summary. (Read this SKILL.md at session start.)
- **Assets:** `Janus_Logo.jpg` at `/mnt/project/Janus_Logo.jpg`
- **Project journal:** `/mnt/transcripts/journal.txt`

---

## 9. One-Pager Skill — Key Template Notes

The `janus-one-pager-generator` skill produces a Word-ready Regional Investment One-Pager. Critical rules from the skill:
- Always use the exact markdown table formats in the template
- Use empty top rows (`| | | |`) — NOT standard header rows — for clean Word paste
- No conversational filler — output ONLY the document
- Preserve core Janus metrics unless the user overrides with explicit data
- Bold headers; `•` bullets; no nested bullets

Template sections: Market Opportunity, Target Segments, The Technology, Proven Results, Traction/Market Validation, Case Study (Commercial Mall 500+), Case Study (5-Star Resort UAE), How Janus Solves the [Country] Crisis, Competitive Landscape. The HGTFT pitch line: "91% improvement in physical realism vs standard models. Janus calculates — it doesn't guess."

---

## 10. First-Session Checklist for the New Claude

- [ ] Read this handover document fully
- [ ] Read `/mnt/skills/user/janus-one-pager-generator/SKILL.md`
- [ ] Confirm `Janus_Logo.jpg` is available; copy to `/home/claude/` before any generation
- [ ] Review completed JDs in `/mnt/user-data/outputs/` (or `/mnt/project/` samples) to match established formatting
- [ ] Apply founder exclusion rule on every JD
- [ ] Use only the Janus logo, 200×68px, page 1 only
- [ ] Pick up the incomplete CEO Singapore JD (Country Head structure) when directed
