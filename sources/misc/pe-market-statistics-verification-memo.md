---
type: source
source_type: document
slug: pe-market-statistics-verification-memo
title: "Verification memo — private equity market statistics for The General Partner's AI Imperative"
created: 2026-09-06
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.85
original_path: "Verification Memo_ Private Equity Market Statistics for Janus Di (1).md"
original_size: 17533
derived: true
derived_from: "Verification Memo_ Private Equity Market Statistics for Janus Di (1).md"
source_sha256: 22188bf533112bf5d501b0a3167ab267b0d089b687643bb776f0983f2dc7a717
extracted_with: text-copy
document_date: 2026-08-16
related: [janus-gp-ai-imperative-whitepaper-aug-2026, janus-gp-ai-imperative-whitepaper-v2-redline]
---

> **Ingest note (2026-09-06).** Fact-check of 15 market statistics submitted for [[janus-gp-ai-imperative-whitepaper-aug-2026]] (file dated 16 Aug 2026; author unattributed — reads as an AI-assisted research memo). Verdict: 10 safe to cite, 3 need re-scoping/attribution, 2 unsupported and dropped. Several checked items (NAV loans, secondaries, continuation funds, management fees) do not appear in the v1 PDF, so the memo also covers material cut before or after v1. The v2 redline ([[janus-gp-ai-imperative-whitepaper-v2-redline]]) implements its Stage 1/2 recommendations on holding periods, inventory counts, dry powder and the 2015 borrowing rate.

---

# Verification Memo: Private Equity Market Statistics for "The General Partner's AI Imperative" (Janus Digital)

## TL;DR
- Of the 15 figures submitted, **10 are safe to cite with footnotes** as-is or with minor rewording, **2 should be dropped** because no primary source supports them (the co-investment "33 cents / 25% haircut" ratio and the "Preqin ~28% continuation-fund median IRR"), and **3 require attribution or denominator caveats** to avoid conflating differently-scoped datasets.
- The headline Bain figures — buyout fundraising −16% to $395bn; 32,000 unsold companies worth $3.8tn; distributions below 15% of NAV for four consecutive years; and the "12 is the new 5" cost/leverage/growth framing — are all confirmed against Bain & Company's *Global Private Equity Report 2026*.
- The single largest error risk is **source-mixing**: Bain, McKinsey, Jefferies, Evercore, Lazard and Preqin each publish different but individually-correct numbers for the same phenomena (fundraising, secondary volume, holding periods, distributions, dry powder), so every figure must name its specific source, denominator and vintage.

## Key Findings
The whitepaper's statistics are, on the whole, well-grounded, but they draw on several research houses whose methodologies differ. Two figures are effectively unsupported and pose reputational risk in an externally published document; three others are correct only if properly scoped and attributed. The remainder are footnote-ready. Below, each claim is verified, corrected or flagged, with the exact source, publication and date.

## Details — Verification Table

**1. Buyout fundraising −16% in 2025 to ~$395bn, fourth consecutive decline.**
- **Verified.** Bain & Company, *Global Private Equity Report 2026* (published 23 February 2026): buyout fundraising "dropped 16%" to $395 billion, "marking a fourth straight annual decline." **Confidence: High.**
- Note: McKinsey's *Global Private Markets Report 2026* (10 February 2026) reports a different but non-contradictory figure — "Closed-end PE fundraising at a global level declined 17 percent year over year, to approximately $616 billion" (with North America +8%, Europe −41%, APAC −49% to $49bn) — because McKinsey's scope is all closed-end private equity, not buyout alone. Cite Bain for the $395bn buyout number; do not blend the two.

**2. Average buyout management fee fell to ~1.6% in 2025 (from the traditional 2.0%).**
- **Verified figure; correct the attribution and the drivers.** The source is Preqin (data through June 2025, published in a December 2025 report), reported via CNBC (6 January 2026): 2025-vintage buyout funds charged a mean management fee of 1.61%, "the lowest average management fee rates ever recorded." **Confidence: High on the number.** This is a Preqin figure, not a Bain figure.
- Correction on drivers: Preqin attributes the compression primarily to growing fund sizes, not to "scale commitments and early-bird discounts." Preqin's Brigid Connor, quoted via CNBC: "We believe the biggest driver of this trend is growing fund sizes." CNBC (per PitchBook) adds that "nearly 46% of the capital raised in 2025 was done so by the 10 largest funds, up from 34.5% in 2024." Recommend rewording the causal clause accordingly.

**3. Median co-investment ratio ~33 cents of fee-free co-investment per dollar of fee-bearing capital, implying ~25% haircut to GP gross fee revenue.**
- **Not verified — drop, or flag explicitly as an internal Janus Digital estimate.** No primary or authoritative source (CEPRES, Preqin, PitchBook, Bain, Callan or a named academic study) publishes a "~0.33x fee-free co-invest per dollar of fee-bearing capital" ratio or a corresponding "~25% GP fee-revenue haircut." The closest published framings measure something different — LP-side fee-load reductions (e.g., an LP running 30–40% of commitments as co-invest moving toward an effective ~1.4/14 weighted-average cost, a roughly 30% reduction in *LP* fee load) — which is LP cost, not GP revenue, and is expressed on commitment, not fee-bearing capital. **Confidence: High that these are author derivations.** Do not present as sourced industry statistics in an externally published whitepaper.

**4. NAV loan market ~$100bn today, projected to reach $600bn by 2030 (Fund Finance Association).**
- **Verified.** ILPA, *NAV-Based Facilities Guidance for Limited Partners and General Partners* (July 2024) cites the Fund Finance Association estimate that NAV facilities are a ~$100 billion market projected to reach $600 billion by 2030; repeated by Morgan Lewis, Mayer Brown and Institutional Investor. **Confidence: High.**
- Caveat: current-size estimates vary. The FFA/ILPA figure is ~$100bn; S&P Global (via With Intelligence) cites "around $150bn in outstanding NAV loans"; Citco cited under $100bn as of 2022 and found the market "grew roughly 30% annually between 2019 and 2023." Cite the FFA/ILPA $100bn→$600bn framing specifically.

**5. ~80% of NAV facilities used defensively, ~20% fund distributions ("synthetic DPI"); NAV loan rates 8–10%.**
- **80/20 split verified.** ILPA (July 2024), citing the Fund Finance Association: "80 percent of NAV-based facilities have been utilised to support portfolio companies, while 20 percent have been used to make distributions." **Confidence: High.**
- **8–10% interest rate: weakly sourced — rephrase.** I could not confirm an 8–10% NAV-facility interest range from a primary source. The 8–9% figure in Bain's report is the cost of buyout *acquisition* debt, not NAV facilities. Present 8–10% as a general market range rather than a cited statistic, and do not conflate it with Bain's 8–9% acquisition-debt cost.

**6. ILPA 2024 guidance on NAV facilities (LPAC consent, disclosure distinguishing debt-funded distributions from realisations, explicit LPA leverage limits).**
- **Verified.** ILPA, *NAV-Based Facilities Guidance* (July 2024): urges LPAC consent (particularly where proceeds generate DPI), disclosure distinguishing debt-funded/"synthetic" distributions from genuine realisations, and updated LPA documentation setting clear boundaries and leverage limits. **Confidence: High.**

**7. Total secondary volume ~$240bn in 2025; ~$125bn LP-led, ~$115bn GP-led (GP-led +53% YoY).**
- **Verified — attribute to Jefferies.** Jefferies, *2025 Global Secondary Market Review* (10 February 2026): $240 billion total (48% YoY increase, a record); LP-led $125 billion (52% of market); GP-led $115 billion (+53%, 48% of market). **Confidence: High.**
- Caveat: Evercore reports a lower total ($226bn; LP $120bn; GP $106bn, +51%) and Lazard a middle figure (~$233bn; LP $117bn; GP $116bn). The $240/$125/$115 set is specifically Jefferies. Do not mix advisers within one sentence.

**8. Continuation funds: 13 (2018) → 123 (2025); $9.0bn → $75.0bn; ~12.4% of all direct PE fundraising in 2025.**
- **Count and capital verified.** Preqin data (reported via Funds Society): continuation funds went "from 13 vehicles, with $9 billion in assets in 2018, to 123 closed vehicles globally last year, totalling $75 billion." **Confidence: High** on the 13→123 vehicle count and $9bn→$75bn capital.
- **12.4% of direct PE fundraising: not verified.** No primary source located for the 12.4% share. Drop or label as an internal estimate.

**9. Single-asset CVs raised $40.2bn in 2025 vs $34.8bn multi-asset, exceeding 50% of CV volume for the first time; pensions/foundations/endowments ~56% of the CV investor base.**
- **"Exceeded 50% for the first time" verified.** Jefferies (10 February 2026): "Single-asset CVs targeting 'trophy' assets… exceeding 50% of total CV volume for the first time in 2025." Corroborating detail: average CV size rose to ~$900 million in 2025, with 29 GP-led transactions above $1 billion (up from 21 in 2024). **Confidence: High on the directional claim.**
- **Specific dollar split ($40.2bn vs $34.8bn) not verified and conflicts with other sources.** William Blair reports single-asset CV activity growing from $34bn (2024) to $60bn (2025), representing 55% of category volume. Recommend replacing the $40.2/$34.8 split with the Jefferies "exceeded 50% for the first time" framing unless the author can cite the precise source of the dollar figures.
- **56% pensions/foundations/endowments investor base: not verified.** Drop or source.

**10. Preqin median IRR for continuation funds benchmarked in 2023 ~28%, outpacing US buyouts and top-quartile primary PE.**
- **Not verified — contradicted by Preqin's own data. Drop the 28% figure.** Preqin's continuation-fund vintage medians are materially lower (2020: 20.5%; 2021: 9.7%; 2022: 22.1%). The NBER working paper "Selling to Yourself: Continuation Funds in Private Equity" (w34471) reports a CF IRR of 21% with a **median of 17%** (ranging from 1.4% to over 50% at the 10th/90th percentiles) — not 28%. **Confidence: High that 28% is a misattribution.**
- The *qualitative* claim that continuation funds have outperformed buyout benchmarks on a relative basis IS supportable and can be used with correct attribution: Morgan Stanley Private Capital Advisory, "The Case for Continuation Funds: An Initial Performance Review" (August 2024), found CVs "outperform buyout funds in each quartile — but with less than half the risk (9% loss ratio for continuation funds versus 19% for buyouts)"; and an Evercore/HEC Paris study reported an average net IRR of 18% across 396 continuation funds formed between 2018 and 2024. Cite one of these instead of the "28% from Preqin."

**11. Distributions below 15% of NAV for a fourth consecutive year (also expressed as halving from a ~26% decade average to ~14%).**
- **Verified.** Bain, *Global Private Equity Report 2026*: distributions as a percentage of NAV remained at 14% in 2025, below 15% for the fourth consecutive year (an industry record). Context: Bain notes 2014–2017 distributions averaged 29% of NAV; the 15-year DPI averaged ~26% (MSCI Private Capital Universe). BeBeez separately cites 13.4% in 2025 vs a 25% average for 2010–2021. [BeBeez International](https://bebeez.eu/2026/07/03/global-private-equity-deals-slow-down-but-assets-are-more-expensive-bainco-midyear-report-2026/) **Confidence: High.**
- Caveat on the "halving" framing: McKinsey expresses this on a different denominator — distributions as a percentage of *AUM* fell to ~6% in the six months ending June 2025 vs a ~14% ten-year average. Do not equate the NAV-based and AUM-based figures.

**12. Holding periods: 6.6 years (McKinsey) vs ~7 years (Bain) — which is correct for 2025, and what does each measure?**
- **Both are correct 2025 figures measuring different populations.** McKinsey, *Global Private Markets Report 2026*: "average holding periods of 6.6 years" — the average age of companies **still held in portfolios** as of 2025 (an inventory measure). Bain, *Global Private Equity Report 2026*: holding period "around seven years" [Bain & Company](https://www.bain.com/globalassets/noindex/2026/bain-report_global-private-equity-report-2026.pdf) [Bain](https://www.bain.cn/pdfs/202603050532513699.pdf) — the average holding period **at exit** for assets actually sold in 2025 (an exit-based measure). **Confidence: High.** Present both with their definitions rather than choosing one; the ~7-year Bain figure is exit-based, the 6.6-year McKinsey figure is inventory-based.

**13. "12 is the new 5": debt costs 8–9% (2025–26) vs ~6% (2015); leverage ~30–40% of EV vs ~50% (2015); required EBITDA growth 10–12% p.a. for a 2.5x MOIC over five years vs ~5% (2015).**
- **Verified.** Bain, *Global Private Equity Report 2026* (23 February 2026): borrowing costs "in the 8% to 9% range," leverage ratios of "30% to 40%," and typical deals now requiring "around a 10% to 12% average annual growth in EBITDA to generate the same benchmark 2.5X return over five years" (delivering ~20% IRR), versus ~5% during the 2010s "golden decade." Bain's illustrative footnote uses 6% (2015) vs 8% (2025) for interest and ~50% (2015) vs ~36% (2025) for leverage/EV. **Confidence: High.** Minor note: the 2015 rate is best cited as ~6% (Bain's illustrative figure) rather than 6–7%.

**14. Global buyout dry powder ~$1.2 trillion.**
- **Verified but dated — update to $1.3tn for the current cycle.** The $1.2tn figure derives from Bain's 2025 reporting (*Global Private Equity Report 2025* and Midyear 2025), reflecting 2024/mid-2025 data, with 24% aged four years or longer. Bain's *Global Private Equity Report 2026* refers to a "$1.3 trillion mountain of dry powder" for 2025. Recommend citing $1.3tn (Bain 2026) as current, or explicitly dating the $1.2tn figure to 2024/mid-2025. **Confidence: High.**

**15. ~32,000 unsold portfolio companies representing ~$3.8tn unrealised value — credible? Reconcile with McKinsey/EY ~16,000 held >4 years and a $1.3tn+ exit backlog.**
- **32,000 / $3.8tn verified (Bain).** Bain, *Global Private Equity Report 2026*: roughly 32,000 unsold companies worth $3.8 trillion (up from ~29,000 and $3.6tn a year earlier; Bain's June 2026 midyear update put the count at ~33,000). This is the **entire global inventory** of unrealised buyout-backed companies. **Confidence: High.**
- **McKinsey 16,000 measures a subset — the two coexist.** McKinsey, *Global Private Markets Report 2026*: ~16,000 companies held for four years or longer (up from ~13,000), representing 52% of buyout-backed inventory in 2025 — i.e., the **aged portion** of the backlog, not the whole. Bain counts all unsold companies; McKinsey counts only those held beyond four years; the two are reconcilable, not contradictory. Present both with their definitions. **Confidence: High.**

## Recommendations

**Stage 1 — Safe to cite with footnotes (attribute to the named source and date):**
1. Buyout fundraising −16% to $395bn, fourth consecutive decline — Bain, *Global PE Report 2026* (23 Feb 2026).
2. Buyout management fee 1.61% (2025 vintage) — Preqin (Dec 2025), via CNBC (6 Jan 2026) — but reword the drivers to "growing fund sizes and capital concentration in the largest funds."
3. NAV market ~$100bn→$600bn by 2030 — Fund Finance Association, via ILPA (July 2024).
4. 80/20 defensive/distribution split of NAV facilities — ILPA (July 2024).
5. ILPA 2024 governance recommendations (LPAC consent, disclosure, LPA leverage limits) — ILPA (July 2024).
6. Secondary volume $240bn / $125bn LP-led / $115bn GP-led (+53%) — Jefferies (10 Feb 2026).
7. Continuation funds 13→123 vehicles and $9bn→$75bn — Preqin (via Funds Society).
8. Distributions ≤15% of NAV for four years; 14% in 2025 — Bain, *Global PE Report 2026*.
9. Holding periods 6.6 years (McKinsey, inventory) and ~7 years at exit (Bain) — cite both with definitions.
10. "12 is the new 5" cost (8–9%), leverage (30–40% EV) and EBITDA-growth (10–12%) figures — Bain, *Global PE Report 2026*.
11. 32,000 companies / $3.8tn (Bain) reconciled with ~16,000 held >4 years / 52% of inventory (McKinsey).

**Stage 2 — Use only with rewording or updated attribution:**
- Dry powder: cite $1.3tn (Bain 2026) as current, or date the $1.2tn figure to 2024/mid-2025.
- Single-asset CVs: use "exceeded 50% of CV volume for the first time in 2025" (Jefferies) rather than the unverified $40.2bn/$34.8bn split.
- NAV loan interest: present 8–10% as a general market range, not a cited statistic; keep it separate from Bain's 8–9% acquisition-debt cost.
- Continuation-fund outperformance: cite Morgan Stanley (Aug 2024, "outperform buyout funds in each quartile… 9% loss ratio versus 19%") or the Evercore/HEC Paris 18% average net IRR across 396 CVs (2018–2024) — not the "28% from Preqin."

**Stage 3 — Drop or reclassify as internal estimates (do not footnote to a third party):**
- The co-investment "33 cents per dollar / 25% GP fee-revenue haircut" ratio (no primary source).
- The "Preqin ~28% continuation-fund median IRR" (contradicted by Preqin's vintage medians of 9.7–22.1% and NBER's 17% median).
- The "12.4% of direct PE fundraising into CVs" and "56% pensions/foundations/endowments investor base" sub-figures (unverified).

**Threshold that would change these recommendations:** If the whitepaper author can produce the exact page-level primary table (Preqin/CEPRES/Bain) for the co-investment ratio, the 28% CV IRR, or the 12.4%/56% figures, those can be upgraded to Stage 1. Absent that documentation, they should not appear in an externally published document.

## Caveats
- All 2026-dated reports reflect full-year 2025 data. Several midyear-2026 updates (Bain, Evercore) show a subsequent slowdown and should not be blended with full-year 2025 figures.
- Secondary-market totals differ materially by adviser (Jefferies $240bn; Lazard ~$233bn; Evercore $226bn) because each captures a slightly different transaction universe — always name the adviser.
- Distribution figures are denominator-sensitive (% of NAV vs % of AUM vs % of paid-in): Bain uses % of NAV, McKinsey uses % of AUM; these are not interchangeable.
- Holding-period and backlog figures differ by whether they measure the whole inventory or the aged subset, by geography (global vs US) and by cut-off date (full-year vs partial-year); state the basis in each footnote.
- Fee, IRR and multiple figures are net-of-fee, money-weighted measures whose values shift as more data is reported; treat vintage-level continuation-fund IRRs in particular as preliminary given the small, young sample.