---
type: source
source_type: meeting
title: OUE x Janus — platform demo, POC journey and commercial terms
slug: 2026-09-03-oue-janus-platform-pitch-poc-terms
created: 2026-09-03
updated: 2026-09-06
captured_by: bonaventure-wong
attendees: []
duration_min: 70
audience: department
sensitivity: dept
sensitivity_confidence: 0.8
departments: [office-of-ceo]
countries: [sg]
task_tracker: none
fireflies_id: 01M1JVANG8308CGZPTXZEQ44R9
fireflies_url: https://app.fireflies.ai/view/01M1JVANG8308CGZPTXZEQ44R9
parser_version: hand
parsed_at: 2026-09-06
original_path: inbox/OIUE Aug meeting.md
related: [oue, keppel, keppel-poc, meos, janus-digital-singapore, joyce-woo, bonaventure-wong, poc-journey, janus-oue-reit-value-brief-aug-2026, janus-digital-poc-journey-one-pager-sept-2026]
---

# OUE x Janus — platform demo, POC journey and commercial terms

> [!note] Attribution
> Fireflies transcript with **untagged speakers** (Speaker 1/2/3 — the in-person untagged-speaker artefact, see CLAUDE.md §5.1). Unusually, the transcript contains explicit **self-introductions**, so the Janus side can be mapped with reasonable confidence: the speaker who says "I'm the global CEO for Janus Digital" and is referred to as "Bonaventure" by his colleague is [[bonaventure-wong]]; the speaker greeted "Hi, Joyce" and introduced as "the CEO for Singapore Market" is [[joyce-woo]] — both consistent with `janus-digital-csuite-introduction-sept-2026`. OUE-side names come from their own round of introductions late in the call: **Sharon** (operations, OUE commercial buildings), **Su Tang** (business and process transformation team, recently joined) and **Jordan** (business development). Surnames and titles are unconfirmed; the speaker-label-to-name mapping on the OUE side is weaker than on the Janus side, so individual OUE points are attributed to "the OUE side" below.
>
> **Date discrepancy:** the inbox file was named `OIUE Aug meeting.md`, but the transcript header records **3 September 2026, 9:19 AM**. The content date is used.

## Summary

In-person pitch meeting at OUE's Singapore office: Janus's global CEO and Singapore CEO presented the platform to an OUE group covering commercial-property operations, business transformation and business development. The introduction was brokered by a mutual contact ("Michael", met in Dubai — identity unconfirmed). Janus ran a live demo off the Keppel South Central deployment ([[keppel-poc]]), walked the nine-step POC journey (see [[poc-journey]]), and — for the first time in a vault source — stated the **full commercial terms out loud**: Janus funds the POC (~US$350k in Singapore for three months), then US$12,000 per building per month as a COGS-recovery fee after roll-out, plus a 70/30 split of verified value in the client's favour, under two separate contracts.

OUE's questions were operational and procurement-shaped rather than sceptical: implementation methodology, who does the discovery work on site, whether the platform can optimise chillers, whether sensors are at Janus's cost, when the $12k starts, and whether the platform is cloud-based. The ask Janus left on the table is a single nominated building for a no-commitment POC.

## Janus positioning as presented

- "Leading AI model for the physical world" — physics-based rather than language-, number- or pattern-based, therefore claimed not to hallucinate; 15 years of history; **born in China and now fully decoupled — financially, legally and technologically** (echoing [[keppel-full-decoupling-frank-disclosure]]).
- 10,000+ properties run autonomously; "a PhD in buildings". Infrastructure beyond commercial real estate: Universal Studios Beijing run autonomously, plus hospitals, airports, nuclear plants and power grids.
- **Outcome-based, the only such model claimed in the market:** benchmark agreed jointly across electricity, utility, labour, risk management and predictive maintenance, then 70% of verified value to the client, 30% to Janus.
- **Platform for operators, not an operator.** Explicitly no intention to enter the last mile; incumbent BMS/IoT vendors (Johnson Controls, Schneider, Honeywell and others) are framed as channel partners, not competitors.
- Data sovereignty per market: the Singapore AI model sits in Singapore, on AWS under an SG domain, with an on-prem server owned by the client connecting to the cloud service. Indonesia and other markets would be separate independent models under their own jurisdictions.
- Value chain pitched as operating data to financial data in real time, then to NOI, IC and board reporting, with ESG disclosure as a byproduct. MAS's anti-greenwashing stance was cited as the reason a third-party verifier of the data trail matters.
- A strategy is simulated **every three and a half seconds**; the human keeps the judgement call.
- Certification: Janus trains and certifies client engineers at no extra cost, and is exploring making the certification **government-recognised in Singapore** rather than Janus-recognised only ([[certification-programme]]).
- Closing thesis, stated twice: AI will not replace REITs, but **REITs with AI will replace REITs without it**, because the captured operator knowledge is client IP that accrues on the balance sheet rather than being consumed per token.

## Commercial terms stated (the most load-bearing content in this source)

| Item | As stated |
| :--- | :--- |
| POC cost to client | Nil. Janus invests ~**US$350,000** for a three-month Singapore POC |
| POC duration | Three to six months, depending on how deep and documented the client wants it |
| Retrofit during POC | Janus can fund and carry it out, subject to agreement |
| Post-roll-out fixed fee | **US$12,000 per building per month**, ongoing — AI model access, cloud service and support. Starts only after roll-out, never during the POC |
| Variable fee | **30%** of verified value; client keeps 70% |
| Contracts | Two: a POC contract (KPIs and scope of work), then a roll-out contract |
| Commitment | None on either side until the proposal step |

This corroborates and slightly refines `janus-digital-poc-journey-one-pager-sept-2026`, which gives a US$290,000–350,000 range for the three-month POC.

## OUE portfolio and posture (per the OUE side)

- Commercial portfolio named in the room: **OUE Bayfront**, **OUE Downtown** (mixed development), **Hilton Singapore Orchard** with **Mandarin Gallery** retail, **Crowne Plaza**, plus an upcoming **T2** and assets in China. Mostly mixed-use rather than standalone commercial. (Note: `welcome-to-oue-reit` records the Crowne Plaza Changi Airport divestment announced June 2026 — the Crowne Plaza reference here is unreconciled with that.)
- OUE **outsources building management to a third party** (rendered "jl" in the transcript — plausibly [[jll]], unconfirmed). Janus's response was that the third-party operator's value-add is also OUE's, and later floated bringing operations in-house as retained margin.
- All OUE buildings are going through **Green Mark certification, targeting Platinum**; works are in progress across the four Singapore properties, OUE Downtown already submitted, Hilton works ongoing and not yet submitted. OUE has recently moved onto **district cooling**.
- OUE does **not** currently use digital twins — they wanted to but judged the challenge too high. Janus offered to build the BIM for one or two buildings.
- The stated pain: retrofitting sensors into existing buildings for Green Mark compliance is the hard part, unlike a new build where sensors sit inside the BIM from the start.
- The transformation programme is at "maturity assessment" stage, scanning departments for AI opportunities. Janus offered to participate in that assessment.

## Keppel status disclosed in the demo

- Keppel South Central: POC live since **November 2025**; Janus's side is complete, and the outstanding item is **Keppel bringing occupancy up to 65%** before the benchmark can be set — a benchmark cannot be established at very low occupancy. Consistent with `2026-08-20-keppel-janus-partnership-nda-poc`, which put occupancy close to 50% in August.
- **35 of 37** Green Mark points delivered by the platform (matches [[meos]]).
- The building streams **60,000+ assets**; alarm-to-engineer response cut from three-to-five hours to under five minutes.
- Janus is building Keppel's bespoke "open solution" platform layer; data is collected on-prem per building.

## Pipeline and expansion signals

- Singapore team is **~7 people, all delivery**, growing to **12**. No back office — development sits in Dubai; the company describes itself as AI-native.
- Pipeline framed as "**four already on the way, three more on the way**", with the hope that OUE becomes the fourth. Malaysia is the next market; target of **10 countries by mid-2027, possibly 15**.
- UAE is live and is the tech hub; Singapore entered ~two months prior; UK launching.
- Best-savings ranking offered when asked: **hotels first** (dynamic room pricing against temperature, events and seasonality), then residential (predictive service, e.g. a hot-water tank failure caught before it happens), then commercial (value shows up in retention over a three-to-four-year lease cycle).
- Janus has been asked to look at **student accommodation in Europe**; the recurring anecdote is 500 dorm rooms in Finland where heating ran with the windows open.
- Advisory bench referenced: a chief-AI-officer figure formerly of Microsoft, then Citadel (rendered "Lee D" here; recorded as **Li Deng** in `2026-08-20-keppel-janus-partnership-nda-poc` — same claim, still unverified).

## Competitor colour

- **Honeywell** "Buffalo" (almost certainly Honeywell Forge — see [[honeywell-forge]]) was characterised as a digital twin that does not optimise or predict, in contrast to continuous re-simulation.
- Janus positions itself as sitting *next to* HVAC-as-a-service providers, auditing whether they deliver what they claim and extracting a further couple of percent.
- The "we pulled out another 10%" figure was offered for an already fully up-to-date asset, with the caveat that less mature markets would yield considerably more.

## Open items and next steps

- Janus to send the POC journey one-pager and supporting materials (an invite already sits on the calendar).
- OUE to consider nominating one building — or two of different types — for a no-commitment POC; Janus would return a proposal identifying leakage and ROI priorities.
- OUE explicitly asked for time to consider.
- Availability: the Singapore CEO is based locally; the global CEO is in London during September and back for a month in October, with remote team sessions available in between.
