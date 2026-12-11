---
type: brief
title: Design Brief — Keppel FY2025 Performance Dashboard
slug: keppel-dashboard-design-brief
created: 2026-09-06
updated: 2026-09-11
audience: department
sensitivity: dept
captured_by: bonaventure-wong
departments: [office-of-ceo]
topics: [keppel, dashboard, reporting, design brief]
related: [vault-maintenance-review]
---
# Design Brief — Keppel FY2025 Performance Dashboard

**Prepared by:** Janus Digital · **Date:** 6 Sep 2026 · **Version:** 1.0
**Source of truth:** Keppel Ltd. Annual Report 2025 (all figures S$, page-cited). Working prototype exists (HTML artifact "Keppel FY2025 Dashboard"); this brief is for the designed version.

---

## 1. Purpose

A single-screen, scroll-based performance dashboard that gives Keppel's relationship team and Janus's account team a shared, always-current view of Keppel's key financial and operating KPIs. It is the reference surface we open before every Keppel conversation. It must feel institutional and credible to a Keppel executive audience, and it must carry Janus Digital's identity lightly — we are the compiler, not the subject.

## 2. Audience & context

- Primary: Keppel executives and their strategy/urban-solutions leads (the "Keppel Urban Platform, powered by Janus" JV conversation).
- Secondary: Janus leadership and Singapore team (Joyce Woo, Andrew Soane) preparing meetings.
- Viewed on laptop in meetings, occasionally projected; must also read on a phone.
- Tone: analyst-grade, calm, confident. No marketing language on the data surfaces.

## 3. Core design principle

**Report-based, refreshable.** The underlying data is a point-in-time annual filing. The design must make the reporting period unmistakable (a persistent "FY2025 · as at 31 Dec 2025" stamp) and must be built so the same layout absorbs the next half-year or full-year release without redesign. Every number carries its Annual Report page reference in small type.

## 4. Information architecture (top to bottom)

1. **Masthead** — Title, period stamp, "Compiled by Janus Digital" credit. Dark ink bar with gold rule.
2. **Headline KPIs** (9 stat tiles) with a **basis toggle**: "New Keppel" (default) vs "Incl. non-core & discontinued". Toggle only affects the four dual-basis metrics; others are labelled "same both bases".
   - Net Profit S$1.1b (+39%) / S$789m (−16%)
   - Recurring Income S$941m (+21%)
   - EPS S$0.61 / S$0.44
   - ROE 18.7% / 7.4%
   - Net Debt/EBITDA 2.0x / 5.1x
   - Total Dividend S$0.47 (+38%)
   - FUM S$95b (+8%)
   - Asset Mgmt Fees S$453m (+4%)
   - Asset Mgmt Net Profit S$189m (+15%)
3. **Segment performance** — 5 cards: Infrastructure (NP S$803m), Real Estate (S$273m), Connectivity (S$175m), Corporate/Other (−S$151m), Non-Core Portfolio (−S$84m). Each shows net profit, yoy delta, revenue, EBITDA, and a relative-size bar. Non-Core is visually de-emphasised (muted) to reflect its "for divestment" status.
4. **Five-year trend** — three small-multiple line charts (Revenue, Net Profit Attributable, ROE), 2021–2025, each on its own axis. **Never a dual-axis chart.** FY2023 spike must be annotated as the one-off Keppel O&M/Seatrium gain.
5. **Capital structure & balance sheet** — compact table (Total Assets S$27.1b, Equity S$11.2b, Borrowings S$11.3b, Net Debt Group S$9.1b / New Keppel S$3.0b) beside gauges for Net Debt/EBITDA, fixed-rate share (58%), unsecured share (92%), cost of funds 3.19%, undrawn facilities S$6.0b.
6. **Vision 2030 targets** — progress bars: FUM S$95b → S$100b (end-2026) → S$200b (2030); synergy savings S$98m → S$120m; monetisation tiles (S$13.5b non-core carrying value, S$14.5b announced cumulative, S$1.6b completed FY25).
7. **Shareholder value** — 5-year dividend-per-share bar chart (33/33/270/34/47¢; current year highlighted, prior years muted) and tiles: share price S$10.35, TSR 58.5% vs STI 28.8%, implied market cap ~S$18.6b, P/E 18.5x, NTA/share S$5.58, yield 4.5%.
8. **Sustainability, safety & people** — rating badges (MSCI AAA, DJSI, TIME/Statista, SGTI #2, FT Best Employers), tiles (0 fatalities, 88% engagement, 11,800+ volunteer hours, 4,964 headcount), renewables progress 4.7 GW → 7 GW.
9. **"Why this matters for Janus" callout** — the only Janus-voiced panel: SUR FUM ~S$4.1b, INNO88 retrofit (~30% energy reduction), DSS EBITDA S$130m on S$7.1b contracts, Keppel AI platform (KAI, Athena, Agent9D), RaaS revenue S$98m. Visually distinct (gold-tinted card) so it never reads as Keppel's own disclosure.
10. **Footer** — full source note, basis definition, refresh instruction, "not for external distribution without verification".

## 5. Visual identity

Janus Digital brand, applied as chrome only — never as data colour.

- **Gold** #F9BE22 — masthead rule, eyebrows, callout border.
- **Ink** #0F0F1A — masthead, headline text.
- **Standfirst blue** #033574 — primary progress fills, current-year bar.
- **Type:** Poppins Bold for the H1; Roboto Regular for body, Roboto Medium for small-caps furniture, Roboto Black for section headings. Tabular numerals in tables.
- **Lockup:** use the approved JANUS DIGITAL™ two-panel mark from an approved PDF; never redraw it.
- **Data palette (fixed order, validated for colour-vision deficiency):** Infrastructure #2a78d6, Real Estate #eb6834, Connectivity #1baf7a, Corporate #eda100, Non-Core neutral grey. Prior-year comparisons in light grey. Status colours: good #0ca30c, adverse #d03b3b — always paired with an arrow/label, never colour alone.
- **Dark mode required**; same hues re-stepped for the dark surface, not an inverted palette.

## 6. Interaction

- Basis toggle (New Keppel / incl. non-core) updates tiles in place.
- Hover tooltips on every chart mark (value + year/segment).
- Every tile and chart shows its AR page reference on hover or in a footnote line.
- Sticky or persistent period stamp so screenshots are never ambiguous.
- Responsive: 3-column → 1-column below ~900px; tables scroll horizontally, page never does.

## 7. Content rules

- Figures verbatim from the Annual Report; no derived numbers except implied market cap, which must be labelled "implied".
- "Record profit S$703m" (Chairman's letter) is Infrastructure *recurring income*, not segment net profit (S$803m) — never mix the two.
- No 1H/2H split exists in the AR; intra-year views require Keppel's SGX half-year releases as a second data source.
- Keep Persagy and JV-structure detail off this surface entirely.

## 8. Deliverables

- Desktop and mobile layouts (light + dark).
- Component library: stat tile, segment card, small-multiple line chart, progress bar with target marker, rating badge, callout card.
- Annotated spec noting which fields refresh each reporting period.

## 9. Out of scope

Live market-data feeds, building-level Janus telemetry, and any Keppel-branded treatment (this is Janus-compiled, not a Keppel document).

## Review status
This page is awaiting stronger evidence or a human answer before it can be linked to a more specific page.
Review ticket: `review/orphans/claude-outputs-keppel-dashboard-design-brief.md`

Answer is required:
