---
type: source
source_type: laptop
title: GM_SLE_Scorecard_Rosa
slug: gm-sle-scorecard-rosa
created: 2026-06-23
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.88
original_path: 'C:\Users\bonav\Downloads\GM_SLE_Scorecard_Rosa.xlsx'
original_size: 23246
original_ext: .xlsx
category: sheets
extracted_with: sheets
extracted_at: '2026-06-24T08:03:05Z'
language: en
sensitivity_reason: "Vendor-neutral BCA Green Mark 2021 SLE evaluation scorecard (Rosa is a version codename); Janus methodology IP with no cap-table, personal HR, or ownership data."
---
> **Related:** [[iso-standard]], [[real-asset-intelligence]], [[keppel-poc]]

# GM_SLE_Scorecard_Rosa

_Extracted from `Downloads/GM_SLE_Scorecard_Rosa.xlsx` on 2026-06-24._

### Sheet: Read Me

| Unnamed: 0 | Unnamed: 1 |
| --- | --- |
| nan | Intelligent-Building Evaluation Method — GM:2021 SLE anchored |
| nan | Vendor-neutral scorecard · Rosa version · companion to GM_SLE_Evaluation_Method_Rosa.html |
| nan | nan |
| nan | What this is |
| nan | A fair, vendor-neutral scoring tool. Any platform scores itself against the same rubric, on evidence rather than claims. Every scored criterion is anchored to a BCA Green Mark 2021 SLE clause; a separate Beyond-GM tab captures the platform capabilities the certification does not test. |
| nan | nan |
| nan | Two scoring scales |
| nan | Scale A — GM coverage rows (the 'Scorecard' tab). Evidence-based 0–2: |
| nan |    0 = None / claim only      1 = Partial / advisory (manual, siloed, or demo-only)      2 = Full, evidenced from a LIVE deployment |
| nan |    GM points earned = (score ÷ 2) × the criterion's GM-point max.  So 2 = 100%, 1 = 50%, 0 = 0% of that criterion's points. |
| nan | nan |
| nan | Scale B — Beyond-GM layer (the 'Beyond-GM' tab). L1–L5 maturity ladder: |
| nan |    L1 Absent/claim · L2 Basic (manual/unproven) · L3 Functional (one building, evidenced) · L4 Advanced (autonomous/cross-domain, live) · L5 Group-grade (compounding across assets, owner IP) |
| nan | nan |
| nan | The evidence rule (applies to every row) |
| nan | A score must be backed by evidence — ideally data from a live deployment, not a demo or a slide. An unevidenced claim scores 0 / L1; demo-only or manual evidence caps a row at 1 / L2; full marks require demonstrated, measurable behaviour from a live building. Marketing adjectives score nothing. |
| nan | nan |
| nan | The Evidence column |
| nan | Shows KSC proof-of-concept figures as a REFERENCE BENCHMARK of what full-mark evidence looks like — a target any vendor must match with its own live data. It is NOT a pre-filled score for anyone. Score columns (Vendor A / B / C) are intentionally blank. |
| nan | nan |
| nan | How to use |
| nan | 1. Enter 0 / 1 / 2 for each vendor in the Scorecard tab (L1–L5 in the Beyond-GM tab). 2. Section subtotals & the grand total compute automatically. 3. Require each score to be evidenced (no evidence → 0 / L1). 4. EE is the rating gate (pass/fail), not in the 75-pt total. 5. The Beyond-GM tab is reported alongside, not rolled into the GM total. |
| nan | nan |
| nan | Caveats |
| nan | GM point allocations are INDICATIVE — confirm exact criterion points against the live 2nd-edition Technical Guide before any submission. Platform-addressable maxima are below the full 75 because design / construction / programme criteria are out of platform scope (named on each section). This is an assessment aid, not a BCA assessment. |

### Sheet: Scorecard

| GM:2021 SLE coverage scorecard — vendor-neutral · enter 0 / 1 / 2 in the yellow Vendor columns (no evidence → 0) | Unnamed: 1 | Unnamed: 2 | Unnamed: 3 | Unnamed: 4 | Unnamed: 5 | Unnamed: 6 | Unnamed: 7 | Unnamed: 8 | Unnamed: 9 | Unnamed: 10 | Unnamed: 11 | Unnamed: 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Code | Criterion | How to measure | Scoring rule — what earns each score (0 / 1 / 2) | Evidence reference (KSC-proven benchmark) | GM pts max | Vendor A | A — GM pts | Vendor B | B — GM pts | Vendor C | C — GM pts | Notes |
| 0 · ENERGY EFFICIENCY PREREQUISITE — gate; sets the SLE rating (≥60% / TSE); NOT in the 75-pt total | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| EE1 | Energy / TSE optimisation (ongoing) | TSE (kW/RT) & EUI vs benchmark, tracked continuously | 2 = continuous optimisation w/ measured kW/RT & EUI improvement on live plant · 1 = monitoring/advisory only · 0 = none/claim | EUI 96.8 vs 101.7 vs 115 cap; MPC ~5,400 kWh/mo @ ~30% occ. | Gate | Lysander | nan | nan | nan | nan | nan | → Method doc · Appendix A.2 (energy A/B) |
| EE2 | Permanent M&V instrumentation (±0.05 °C) | ±0.05 °C end-to-end; kW/RT ±5% (SS 591) | 2 = permanent metering meeting SS 591, verified · 1 = partial/temporary · 0 = none | M&E hardware scope; platform consumes output | Gate | Delete | nan | nan | nan | nan | nan | nan |
| EE3 | M&V evidence — TSE/EUI, heat-balance | Platform energy reconciled to utility bill; heat-balance >80% | 2 = platform vs bill within ~5% on live asset · 1 = modelled only · 0 = none | Platform vs bill within ~5% (96.8 vs 101.7) | Gate | Lysander | nan | nan | nan | nan | nan | nan |
| EE4 | Renewables / REC monitoring | On-site RE generation; REC % | 2 = live RE/REC monitoring & reporting · 1 = manual · 0 = none | Platform ingests RE/REC feeds | Gate | Lysander | nan | nan | nan | nan | nan | nan |
| nan | ▸ EE prerequisite — gate; sets the SLE rating (pass/fail), not in the 75-pt total | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| 1 · INTELLIGENCE (In) — section max 15 · badge ≥10 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| IN1.1 | Digital delivery / recommissioning | PIM to SG CDE; spatial-model coordination; digital commissioning & recommissioning; # field problems/data errors caught during commissioning (ISO 19650) | 2 = continuous FDD-driven recommissioning on live asset + log of field problems caught · 1 = one-off/manual or demo · 0 = none | 3 field/data errors caught in 30 days (motor 50/150 Hz; AHU airflow ~3.6× design; cubicle label) | 2 | Spike | nan | nan | nan | nan | nan | nan |
| IN1.2 | Data management / dashboards / integration | # heterogeneous systems unified over open protocols (OPC UA, BACnet Secure, MODBUS, REST/MQTT); dashboards; secure role-based access; IN1.2 is the Intelligence badge prerequisite | 2 = multiple systems unified over open protocols w/ secure access, live · 1 = single/proprietary · 0 = siloed/claim | 4 systems live (BMS, energy, maintenance, spatial); 8 on roadmap | 2 | Matthew
Spike (Protocal) | nan | nan | nan | nan | nan | nan |
| IN1.3 | Energy-performance disclosure (SLEB) | Share energy-performance data to SLEB Smart Hub per Common Energy Dashboard (CED) requirements (Y/N) | 2 = automated disclosure feed, live · 1 = manual upload · 0 = none | Configuration item — GM IN1.3 | 1 | Lysander | nan | nan | nan | nan | nan | nan |
| IN2.1 | Asset Information Model / ontology | Entity-relationship ontology vs point lists; Brick/Haystack; cross-source validation (ISO 19650-3) | 2 = semantic ontology + cross-source validation catching real errors, live · 1 = partial/tagged lists · 0 = point lists only | L1 ontology 9 concepts × 23 connections; 5 sources unified | 2.5 | Matthew | nan | nan | nan | nan | nan | nan |
| IN2.2 | Digital Twins | Live Asset/System/Process digital twin of the asset & its systems, updated from operational data | 2 = live operational Asset/System/Process twin maintained from live data · 1 = static/visual twin only · 0 = none | Live digital twin of plant & systems (explainable-FDD layer scored under IN-i) | 2 | Matthew | nan | nan | nan | nan | nan | → Method doc · Appendix A.1 (FDD protocol) |
| IN3.1 (i) | Adaptive ACMV control / optimisation | Adaptive ACMV (water+air); adaptive lighting; tenant energy monitoring; energy saving % | 2 = closed-loop/MPC optimisation actuating w/ verified savings, live · 1 = monitoring + advisory setpoints · 0 = none | MPC verified ~5,400 kWh/mo @ ~30% occ.; off-hours runtime eliminated | 1.5 | Matthew | nan | nan | nan | nan | nan | → Method doc · Appendix A.2 (energy A/B) |
| IN3.1 (ii) | Air-quality monitoring + zonal control | Real-time health & comfort: permanent IAQ sensors (CO2/PM2.5/TVOC) + zonal control | 2 = permanent IAQ sensing + zonal control, live · 1 = monitoring only · 0 = none | Sensor/control-led; platform ingests IAQ data | 1 | Spike? | nan | nan | nan | nan | nan | nan |
| IN3.1 (iii) | Space utilisation & optimisation | Continuous space-utilisation monitoring & reporting (occupancy sensing) | 2 = continuous occupancy/utilisation analytics, live · 1 = periodic/manual · 0 = none | Occupancy-sensor-led; platform integrates & reports | 1 | Lysander? | nan | nan | nan | nan | nan | nan |
| IN3.2 | User experience / occupant app | Digital user-feedback + community-services platform | 2 = live occupant app w/ feedback loop · 1 = static/one-way · 0 = none | Occupant-experience layer | 0.5 | Rosa | nan | nan | nan | nan | nan | nan |
| IN2.3 | Data ethics & governance | Data-ethics plan: governance & transparency; bias & privacy; audit-grade lineage to source w/ timestamp (golden thread) | 2 = documented data-ethics governance + end-to-end lineage to source, live · 1 = policy only · 0 = none | Golden-thread data foundation; 1:1 source verification → 0 data error | 0.5 | Rosa | nan | nan | nan | nan | nan | nan |
| IN-i | Innovation — explainable digital twin / FDD | Explainable, grounded FDD over a causal knowledge graph (method-agnostic); causal-hop depth; cross-device propagation (alarm consolidation); accuracy %; hallucination rate; GM innovation credit | 2 = novel evidenced innovation — explainable causal-graph FDD on live asset, multi-hop root cause + cross-device alarm consolidation · 1 = claimed/single-hop · 0 = none | Bayesian fault tree (our implementation); root cause <60s; 88–100% accuracy, ~0% hallucination; power fault→pump stop→overflow = 1 root cause | 1 | Matthew | nan | nan | nan | nan | nan | → Method doc · Appendix A.1 (FDD protocol) |
| nan | ▸ Section subtotal — GM pts earned | nan | nan | nan | 15 | nan | nan | nan | 0 | nan | 0 | nan |
| 2 · HEALTH & WELLBEING (Hw) — section max 15 · platform-addressable shown | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| HW1.3a | Thermal comfort (outcome) | Measured comfort, not just provision of controls: PMV ±0.5 / PPD ≤10%, or operative temp & RH within the comfort band, across occupied spaces (zones ≤100 m²) | 2 = measured PMV ±0.5 (PPD ≤10%) or temp & RH within target across ≥90% occupied spaces, live · 1 = ≥50% of spaces, or modelled/spot-checked · 0 = none/claim | Result-based: platform proves comfort from measured PMV/PPD or temp+RH trends vs target | 1.5 | Rosa | nan | nan | nan | nan | nan | nan |
| HW1.3b/c | Indoor air quality (outcome) | Measured IAQ within limits: CO2/PM2.5/TVOC continuously within SS 553 / WELL limits, trending & exceedance alerts | 2 = measured IAQ within limits across occupied spaces, live with trending · 1 = periodic/spot audit · 0 = none | Result-based; cross-ref IN3.1 (ii) (IAQ sensing + zonal control) | 1.5 | Spike | nan | nan | nan | nan | nan | nan |
| ▸ Out of platform scope (GM Hw, design/programme): active mobility & interior (HW1.1), low-VOC materials (HW1.2), biophilia (HW2.1), circadian lighting & acoustics (HW2.2–2.3), universal design (HW3.1), restorative/community spaces & wellness programmes (HW3). Named for completeness, not platform-scored. | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| nan | ▸ Section subtotal — GM pts earned | nan | nan | nan | 3 | nan | nan | nan | 0 | nan | 0 | nan |
| 3 · WHOLE-LIFE CARBON (Cn) — section max 15 · platform-addressable shown | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| CN1.2 | 2030 transition-plan tracking | Measured EUI trajectory vs published net-zero plan; ≥50% Scope-2 offset (existing) | 2 = continuous measured verification of plan from live data · 1 = plan published, manual tracking · 0 = none | Measured EUI trajectory; ~330 tCO2e/yr; reconciled to bills | 3 | Lysander | nan | nan | nan | nan | nan | nan |
| ▸ Out of platform scope (GM Cn): embodied carbon & WLC assessment (CN1.1), sustainable construction (CN2), green lease/fit-out (CN3). Operational carbon / GHG is tracked under EE (operational carbon) & the 2030 plan (CN1.2); refrigerant flagging is an optional extension GM does not score here. | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| nan | ▸ Section subtotal — GM pts earned | nan | nan | nan | 3 | nan | nan | nan | 0 | nan | 0 | nan |
| 4 · RESILIENCE (Re) — section max 15 · platform-addressable shown · ecological/climate | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| RE1.1b / RE2.1b | Energy-management plan / EPC support | Energy Management Policy + Improvement Plan; EnPC (≥3 yrs) w/ savings tracked | 2 = analytics-backed plan w/ EnPC savings tracked & verified, live · 1 = plan documented, not tracked · 0 = none | Analytics underpin the plan; feeds MEI ≥10% improvement | 4 | Rosa
Lysander | nan | nan | nan | nan | nan | nan |
| ▸ Out of platform scope (GM Re, ecological/climate/ESG): habitat & ecology EIA (RE1.1a), outdoor thermal & UHI (RE1.2), contextual response (RE1.3), team accreditation (RE2.1a), circularity (RE2.2), TCFD strategy (RE2.3), buildings-in-nature & NbS (RE3). Note: GM Resilience is environmental — IT business-continuity/DR is intentionally excluded. | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| nan | ▸ Section subtotal — GM pts earned | nan | nan | nan | 4 | nan | nan | nan | 0 | nan | 0 | nan |
| 5 · MAINTAINABILITY (Mt) — DfM ÷5 → max 15 · Mt1 = DfM (platform monitors risk register); Mt2–6 = Smart FM | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| Mt1 | Design for maintainability (access, modularity) | Physical access & modularity are design-led; platform contribution = complete maintainability risk register + preventive measures entered in-platform, computer scopes & continuously monitors those risks (part of the knowledge graph) | 2 = full risk register + preventive measures in-platform, system scopes & continuously monitors risks, live · 1 = partial register / manual tracking · 0 = none/design-only | FMEA risk knowledge graph — 2,600+ risk events / 14,000+ factors / 20,000+ measures; continuous automated risk scoping & monitoring | 2 | Lysander | nan | nan | nan | nan | nan | nan |
| Mt2 | Smart-FM good practices (naming, export) | BMS naming convention; automated data export; open protocol + handover docs (prereq) | 2 = standard naming + automated export across systems, live · 1 = manual/partial · 0 = none | Vendor-neutral naming & export layer | 2 | Lysander | nan | nan | nan | nan | nan | nan |
| Mt3 | Cybersecurity (ISO 27001 / IEC 62443) | Risk-based ISMS; certification held; OT segmentation; pen-test | 2 = certification held + OT segmentation evidenced · 1 = risk assessment only · 0 = none | Certification evidence (ISO 27001 / SOC 2 / IEC 62443) | 1 | Rosa | nan | nan | nan | nan | nan | nan |
| Mt4 | Workflow automation + diagnostic/predictive AI | Workflow automation (auto work orders; labour saved); diagnostic FDD via valid-alarm ratio (valid / total) & monthly alarm trend; predictive/early-warning before failure — Lead time = t_failure - t_warning (median); Predictive precision = true pre-failure warnings / total flags; Fault-prevention rate = faults caught pre-failure / all faults (benchmarks set by evaluation team) | 2 = closed-loop auto work-orders + diagnostic FDD (sustained alarm drop, near-100% valid) + predictive early-warning w/ evidenced lead time, live · 1 = manual/diagnostic-only · 0 = none | Alarms 3,839->179/mo (-95.3%), 100% valid; ~70% labour-day reduction; pre-failure flag e.g. bearing worn 82% | 3 | Matthew | nan | nan | nan | nan | nan | → Method doc · Appendix A.1 (FDD protocol) |
| Mt5 | Advanced — cross-system / portfolio aggregation | Cross-system correlation; portfolio aggregation; correlations grow n(n-1)/2 | 2 = cross-system correlation + multi-asset portfolio view, live · 1 = single-system · 0 = none | 4 systems = 6 correlations; 8 systems = 28 | 2 | Matthew | nan | nan | nan | nan | nan | nan |
| Mt6 | Robotics & automation | Robotics/automation designed into O&M; RMF middleware | 2 = robotics integrated via middleware, live · 1 = planned/single · 0 = none | Platform can interface via robotics middleware | 1 | Delete | nan | nan | nan | nan | nan | nan |
| ▸ Scope note (GM Mt): physical access/modularity & architectural/mechanical/electrical/landscape DfM detail are design/build-led; platform scores the risk-register monitoring (Mt1) and the Smart-FM block (Mt2-6). | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| nan | ▸ Section subtotal — GM pts earned | nan | nan | nan | 11 | nan | nan | nan | 0 | nan | 0 | nan |
| nan | ▸ GRAND TOTAL — GM pts earned (of 75; platform-addressable max shown in 'GM pts max') | nan | nan | nan | 36 | nan | nan | nan | 0 | nan | 0 | nan |

### Sheet: Beyond-GM

| Beyond-GM value layer — scored L1–L5 · what the certification does not test · reported alongside, NOT in the GM total | Unnamed: 1 | Unnamed: 2 | Unnamed: 3 | Unnamed: 4 | Unnamed: 5 | Unnamed: 6 | Unnamed: 7 | Unnamed: 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ref | Dimension | How to measure | Maturity rule — L1 → L5 | Evidence reference (KSC / portfolio) | Vendor A (1-5) | Vendor B (1-5) | Vendor C (1-5) | Notes |
| ▸ Removed as hard to score objectively: self-improvement loop, IT/OT semantic validation power, deployment/resilience/adoption. Grounded-reasoning depth merged into GM IN-i (explainable, grounded FDD). | nan | nan | nan | nan | nan | nan | nan | nan |