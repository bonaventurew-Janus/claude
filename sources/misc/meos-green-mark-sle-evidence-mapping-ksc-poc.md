---
type: source
source_type: document
slug: meos-green-mark-sle-evidence-mapping-ksc-poc
title: "MEOS x BCA Green Mark 2021 SLE - Criterion-by-criterion evidence mapping, Keppel South Central PoC (checkpoint 7.2, 25 Aug 2026)"
created: 2026-09-06
captured_by: bonaventure-wong
audience: department
sensitivity: dept
original_path: MEOS_GreenMark_SLE_Evidence_Mapping_checkpoint_7_2_260825_170943.pdf
original_size: 6738347
original_pages: 47
source_sha256: c9874540faabd674f202f83a79d53edc23606f3db5f17fdb427c7fd2049f954c
derived: true
derived_from: MEOS_GreenMark_SLE_Evidence_Mapping_checkpoint_7_2_260825_170943.pdf
extracted_with: pdftotext -layout (skim summary only; full text NOT transcribed - open the PDF twin)
related: [meos, keppel, keppel-poc, keppel-bim-certification, janus-cases, janus-oue-reit-value-brief-aug-2026]
countries: [sg]
---

# MEOS x BCA Green Mark 2021 SLE - KSC PoC evidence mapping (checkpoint 7.2, 2026-08-25)

> Binary twin: `sources/misc/meos-green-mark-sle-evidence-mapping-ksc-poc.pdf` (47 pages, 6.7 MB, screenshot-heavy). This markdown is a **skim summary**, not a transcription. Filename checkpoint "7_2_260825_170943" = version 7.2 exported 25 Aug 2026 17:09.

## What it is

An internal Janus evidence pack mapping the MEOS platform (Janus's building-operations product, see [[meos]]) criterion-by-criterion against the **BCA Green Mark 2021 Super Low Energy (SLE)** scheme, using live deployment data from the **Keppel South Central (KSC)** proof of concept in Singapore ([[keppel]], [[keppel-poc]]). Stated evidence rule: "every score must be backed by live-deployment data - unevidenced claims score 0". Each criterion page carries the GM requirement, a "How MEOS meets it" column, MEOS screenshots as evidence, and a status tag (KSC-PROVEN / MEOS-CAPABLE / N/A) with an indicative point score.

## Executive summary (as stated in the pack)

- **96.8 kWh/m2.yr adjusted EUI** vs the 115 SLE cap (~16% under); cross-checked against utility bills (101.7 from Jul-Sep 2025 bills; 5.1% convergence). Both readings normalised to an 80% steady-state occupancy baseline.
- **35 of 37 platform-relevant Green Mark points deliverable** by MEOS; **23 realised today at KSC**, balance limited by existing building hardware/sensors (not the platform) and unlocks as metering is added.
- **685 assets digitised** to a documented data standard; **31,722+ audit-logged actions**.
- Annual projection ~6.1 GWh, within 2% of Keppel's own published estimate (~6.2 GWh). ~330 tCO2e/yr and ~800 MWh/yr headroom vs SLE cap.
- Chiller-plant efficiency continuously verified: heat balance >90%, TSE 0.161-0.172 kW/RT.
- Energy Efficiency prerequisite gate passed; Intelligence badge supported; evidence mapped across all five SLE sections.
- **Next:** trial extended to **March 2027** to complete Green Mark certification, then establish the occupancy-corrected energy-saving benchmark as the basis for the next phase.

## Structure / section headings

0. **Energy Efficiency - prerequisite gate** (3 checkpoints, KSC-PROVEN): M&V evidence (TSE/EUI, heat balance, kW/RT per SS 591); four-phase energy optimisation loop (Deconstruct, Benchmark, Diagnose, Analysis / MPC agent); energy breakdown 5 Feb - 15 May 2026 (968,819 kWh over 100 days: AC 48.9%, Others 28.2%, M&E 14.8%, Power 5.0%, Lighting 3.1%); monthly actual-vs-target Feb-Apr 2026 (89.5% / 99.0% / 98.7%); SLE compliance verification (11.5-15.8% headroom, without DCS). Open data ask noted on-page: 2026 electricity bills still needed for a like-for-like comparison.
1. **Intelligence (In) - 15 pts, badge 10** (KSC-PROVEN): IN1.1(i) PIM/BIM to Singapore MCR; IN1.1(iii) digital commissioning / performance / defect; IN1.2(i)-(iii) data management, interoperability, accessibility and security; IN2.1 asset information model / ontology; IN2.2 voluntary disclosure (SLEB, 0.5 pt); IN2.3 data ethics; IN3.1 energy usage optimisation; IN3.2 GHG monitoring; IN3.3 IAQ monitoring; IN3.4 space optimisation; IN3.5 user experience; plus Innovation credit (2 checkpoints).
2. **Health & Wellbeing (Hw) - 15 pts, badge 10, platform-addressable** (KSC-PROVEN): HW1.3a thermal comfort (measured outcome); HW1.3b outdoor air provision.
3. **Whole-Life Carbon (Cn) - 15 pts, badge 10, platform-addressable** (KSC-PROVEN, 3 checkpoints).
4. **Resilience (Re) - 15 pts, badge 10, platform-addressable** (MEOS-CAPABLE, 1 pt each): RE1.1b(i)(a) energy management policy (energy budget module, live annual target 3,528,210 kWh at KSC); RE2.1b(ii) energy performance contracting (tracking capability only - no EPC in place at KSC).
5. **Maintainability (Mt) - DfM framework, max 15 pts**: MT6.1 good practices; MT6.2 cybersecurity; MT6.3 innovation - smart FM (cap 3); MT6.4 advanced smart FM (cap 4); MT6.5 robotics & automation - **N/A** (requires physical robots and robot-inclusive design; MEOS can only act as equipment-integration middleware for robot telemetry).

## Gaps / caveats the pack itself flags

- The KSC project scope has no automated control module; energy-saving impact of strategies is verified via the MPC agent and Energy Performance Reports rather than closed-loop control.
- Less than a full year of historical data, so budget targets are dynamically derived from Jul-Sep 2025 bills plus weather and other variables.
- Two of 37 platform-relevant points not deliverable; robotics criterion outside platform scope.

## Relationship to other sources

The same KSC figures (96.8 EUI, 35/37, 23 realised, Mar 2027 extension) are reused verbatim in the [[janus-cases]] deck (Case 02) and the [[janus-oue-reit-value-brief-aug-2026]] client brief ("Proven on live assets"), and cited in the [[janus-email-peter-fu-investment-poc]] draft.
