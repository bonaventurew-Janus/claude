---
type: source
source_type: meeting
title: Praxis Pitch - Janus UK CRE AI Platform
slug: 2026-09-14-praxis-janus-uk-cre-ai-platform-pitch
created: 2026-09-14
captured_by: bonaventure-wong
attendees: [bonaventure-wong]
duration_min: 70
fireflies_id: 01M2G1MC5P7H2XPT12EH1MX11R
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-15T08:27:53Z"
parser_version: 5
summary: "Janus pitched its physics-based real-estate AI platform to a UK commercial real-estate investor-manager (the transcript garbles the name as 'practise' / 'Praxi', almost certainly Praxis), whose principal described a vertically integrated business with just over GBP 1bn AUM, close to 700 group staff,"
topics: [uk-market-entry, commercial-real-estate, digital-twin, physics-based-ai, building-management-systems, predictive-maintenance, energy-optimisation, capital-raising]
decisions: [praxis-first-step-single-building-hvac-audit]
action_items_count: 3
confidence_overall: medium
original_title: "Sep 14, 02:27 PM"
---

# Praxis Pitch - Janus UK CRE AI Platform

**Date:** 2026-09-14
**Attendees:** [[bonaventure-wong]]
**Duration:** 70 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01M2G1MC5P7H2XPT12EH1MX11R)

---

## Summary

Janus pitched its physics-based real-estate AI platform to a UK commercial real-estate investor-manager (the transcript garbles the name as 'practise' / 'Praxi', almost certainly Praxis), whose principal described a vertically integrated business with just over GBP 1bn AUM, close to 700 group staff, a Manchester office, in-house property management, procurement and facilities management, and roughly 24 shopping centres. The Janus side walked through the offering: an initial data/asset audit, an AI-generated living digital twin built on Revit that replaces a six-month, ~$300k BIM exercise with a sub-week, sub-$5k build, a BMS-agnostic read/write control layer that micro-adjusts plant in real time, predictive maintenance from vibration and anomaly data, and a financial layer surfacing NOI, valuation and exit-readiness, evidenced by a live Keppel building in Singapore and a 214-property portfolio view. Headline claims were ~30% savings on utilities, 30-40% on maintenance and ~30% longer hardware life, with UK entry currently at proof-of-concept stage (Skyline Park Tower, discussions with Pinnacle, CBRE and JLL) and a first UK round of GBP 5m aimed at investors who also own UK assets. The counterparty engaged mainly as an operator rather than an investor, saying the valuation dashboard was 'only an interest' and that the real test is whether the overlay lets them run buildings with fewer engineers, and pushed hard on three unanswered points: how a fair energy baseline is set when a scheme is simultaneously undergoing major capex and tenant churn, what the cost-saving-share commercial model actually is, and how much of a UK portfolio is even addressable when M&E is demised and tenants are directly metered. Both sides converged on a narrow first step: a remote technical due-diligence session between the Janus team and the counterparty's technical FM staff, scoped to HVAC on a single pre-selected building where the asset register and metering data are already decent, leading to an audit-based proposal. No commercial terms were agreed and no investment position was taken. Fireflies captured no speaker names at all, so every attribution in this digest is by role only.

## Decisions

- [[praxis-first-step-single-building-hvac-audit]] — Start the Praxis engagement as a single-building HVAC audit, not a portfolio rollout

## Action items

- [ ] @Counterparty principal (Speaker 2, UK CRE investor-manager; name not captured) Nominate one data-rich building for the Janus HVAC pilot audit (owner confidence: low)
  - Why: The counterparty's asset registers are uneven across the estate; starting on a data-rich building is what makes the first audit credible rather than a data-cleanup exercise.
  - Definition of done: A named building confirmed to Janus in writing, with asset register and metering data identified as available.
  - Depends / related: Depends on the counterparty's technical FM team and asset register readiness; feeds the Janus technical due-diligence questionnaire and the UK market entry pipeline.
  - Owner reasoning: First-person commitment by the counterparty principal ('We can pick a building'), so ownership sits on their side; confidence is low only because Fireflies captured no speaker names, leaving the individual unidentified.
  - Parent task hint: janus-uk-market-entry
  - Related existing tasks: janus-uk-market-entry, UK proof-of-concept pipeline
  - Dedupe search terms: praxis, pilot building, asset register, HVAC audit, uk poc
  - Evidence: Speaker 2: Pick a build where we know we've already got decent amount of information.
- [ ] @Janus platform principal (Speaker 3; name not captured) Convene remote technical due-diligence session with counterparty technical FM team (owner confidence: low)
  - Why: The counterparty will not buy from a dashboard demo; they asked to see real outputs against one of their own buildings. The technical session is the gate to that proof.
  - Definition of done: Remote session held with both technical teams and the Janus technical questionnaire completed against the nominated building.
  - Depends / related: Depends on the nominated pilot building and counterparty technical FM availability. Parent: UK market entry.
  - Owner reasoning: The counterparty proposed 'having a conversation with our technical FM guys' and the Janus principal made the first-person commitment to convene his team; confidence is low only because no speaker names were captured.
  - Parent task hint: janus-uk-market-entry
  - Related existing tasks: janus-uk-market-entry
  - Dedupe search terms: technical due diligence, facilities management, praxis, questionnaire, remote session
  - Evidence: Speaker 3: It's really the technical due diligence really at that point.
- [ ] @Janus platform principal (Speaker 3; name not captured) Produce audit-based proposal with phased retrofit and hold-period options for the pilot asset (owner confidence: low)
  - Why: The counterparty is running a live energy strategy on a recently acquired shopping centre with large forecast capex; only a phased, priced recommendation plugs into that decision.
  - Definition of done: Written proposal delivered naming identified leakage, retrofit phases with ROI, and hold/exit implications for the nominated asset.
  - Depends / related: Blocked until the counterparty releases data; follows the technical due-diligence session. Parent: UK market entry.
  - Owner reasoning: First-person commitment by the Janus principal on behalf of his team; confidence low because no speaker names were captured and the commitment is conditional on receiving data.
  - Parent task hint: janus-uk-market-entry
  - Related existing tasks: janus-uk-market-entry
  - Dedupe search terms: audit proposal, retrofit phasing, praxis, leakage, roi
  - Evidence: Speaker 3: And then we make a proposal and say, look, this is what you should be looking at.

## 🏔️ Long horizon

- Janus intends to IPO in about five years, rolling country operations up into a Cayman holding company rather than running separate country-by-country proptech businesses, and reporting on global consolidated revenue. (horizon: year)
- The UK is positioned as the lighthouse market, with an ambition to be operating in ten countries within a year off the back of it. (horizon: year)
- Janus is pursuing CBRE and JLL as global last-mile distribution partners, with the platform white-labelled underneath their facilities-management offering, because Janus cannot reach independent owners directly at scale. (horizon: quarter)
- Keppel is adopting the platform as the operating system inside Keppel Inc. globally, making it the reference account for enterprise-wide adoption. (horizon: quarter)
- Janus is productising the separate layers - the BIM/digital-twin build, the certification and training of client engineers, and the running of the building - as standalone revenue lines rather than one bundled service.

## Findings

- The counterparty is a vertically integrated UK-only commercial real-estate investor-manager: just over GBP 1bn AUM, close to 700 staff across group companies, a Manchester office, in-house property management, credit control, procurement and facilities management, and roughly 24 shopping centres, trading assets well over GBP 100m frequently. (confidence: medium)
- Janus builds the living digital twin in under a week for well under $5,000, against a conventional BIM-based route of roughly six months and about $300,000. (confidence: medium)
- Janus's stated headline savings are roughly 30% on utility bills, 30-40% on maintenance, and about 30% longer hardware life through predictive maintenance, which also shrinks the annual contingency budget. (confidence: medium)
- The counterparty said they have never acquired a building whose utilities were correctly reconciled - including their most recent acquisition from Blackstone, which they described as being in the Stone Ages.
- Only one asset in the counterparty's roughly 24-strong retail portfolio gives them custodianship of all tenant utility usage; everywhere else tenants are directly metered and tap into their own systems, which limits the controllable surface Janus can optimise.
- Middle East institutional capital now treats an AI strategy as an entry requirement for real-estate fund managers: above roughly a billion in AUM a manager becomes visible to ADIA and Mubadala, and is expected to explain how AI will manage property and deploy capital better. (confidence: medium)
- The savings the platform produces accrue to the asset owner while implicitly declaring the incumbent facilities manager inefficient, so incumbents resist out of ego and self-interest; the Janus counter is to sell top-down to owners and position the AI as accretive to the incumbent's own branded offering rather than a replacement. (confidence: medium)
- The counterparty evaluates the platform as an operator first: they said a dashboard showing asset values is 'only an interest', and the real test is whether the overlay lets them employ one fewer engineer while improving the asset they own.
- The platform is positioned as physics-based rather than language-based: it tokenises thermodynamics, temperature, flow and water, claims roughly 94% realism and no hallucination, is deployed locally in-country for data sovereignty, and sits agnostically on top of any BMS, IoT or sensor estate with write-back to the BMS.
- Proof-point inventory offered in the pitch: a live Keppel building in Singapore streaming roughly 80,000 correlating data points, a 214-property portfolio view, around 500 shopping malls across roughly 250 cities, and an asserted dataset of ten years across 10,000 buildings. (confidence: low)
- UK delivery is still at proof-of-concept stage: Skyline Park Tower is in progress alongside a refurbishment, Pinnacle is in discussion as an operator, CBRE and JLL conversations are live, and a simple office building is said to need only three people to deploy because delivery is AI-driven, with client engineers certified by Janus to connect.
- The Abu Dhabi case study: a hotel on a centralised district-cooling contract had been underutilising around half its contracted capacity for three years and was unaware of penalty clauses for returning water above the contracted temperature range, while also using expensive gas to heat water where a heat exchanger would have been free. (confidence: medium)

## Open questions

- How does the platform set a fair, transparent energy baseline and attribute savings when the asset is simultaneously undergoing major capital works and tenant churn?
- What is the actual commercial model and pricing structure for a UK engagement - what share of saving, measured how, over what term, and with what upfront audit and twin-build fees?
- In UK leases where the M&E is demised to tenants and utilities are directly metered, how much of an owner's portfolio is actually addressable, and what contractual mechanism gives Janus control?
- Who actually attended this meeting, and which statements belong to which person?

## Tool mentions

- [[keppel]] — live Singapore reference building and enterprise-wide adoption of the platform
- [[cbre]] — target global distribution partner; its facilities arm reportedly reacted positively a month earlier
- [[jll]] — target distribution partner, described as still early in its own AI capability
- [[pinnacle-group]] — UK operator in discussion, cited for the power-of-attorney approach to tenant-level control
- [[revit]] — underlying library and format for the digital-twin and asset-register build
- [[aws]] — platform was re-hosted onto AWS and Azure from the Dubai tech centre for overseas markets
- [[azure]] — second cloud target alongside AWS for the internationalised platform
- [[blackstone]] — cited by the counterparty as a blue-chip seller whose building was still unreconciled on utilities

## Topics

- uk-market-entry
- commercial-real-estate
- digital-twin
- physics-based-ai
- building-management-systems
- predictive-maintenance
- energy-optimisation
- capital-raising

## Related

- Project: [[janus-uk-market-entry]] — the meeting is a UK market-entry pitch covering both the client and investor route
- Project: [[capital-raising]] — GBP 5m first UK round pitched to the counterparty, targeting investors who own their own assets
- Project: [[park-tower-knightsbridge-poc]] — named as the live UK proof-of-concept alongside a refurbishment
- Project: [[keppel-key-account]] — Keppel Singapore building used as the live demo and cited as adopting the platform globally
- Project: [[jll-technology-partnership]] — JLL named as a target global last-mile distribution partner
- Vendor: [[cbre]] — discussed at length as distribution partner and as an FM incumbent that reacted positively
- Vendor: [[jll]] — discussed as distribution target and as behind on autonomous control
- Vendor: [[keppel]] — live reference client and global platform adopter
- Vendor: [[pinnacle-group]] — UK operator in active discussion, cited for tenant-level control mechanism
- Vendor: [[blackstone]] — prior owner of the counterparty's most recent acquisition, cited as unreconciled on utilities
- Vendor: [[adia]] — named as Middle East capital that now expects an AI strategy from fund managers above a billion AUM
- Vendor: [[mubadala]] — named alongside ADIA as capital screening managers on AI strategy
- Person: [[bonaventure-wong]] — Fireflies host and organiser of the session
- Concept: [[uk-expansion]] — UK framed as the lighthouse market funded by a local round
- Concept: [[multiphysics-time-series-forecasting]] — the physics-based, thermodynamics-tokenising model described as the core differentiator

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01M2G1MC5P7H2XPT12EH1MX11R)
