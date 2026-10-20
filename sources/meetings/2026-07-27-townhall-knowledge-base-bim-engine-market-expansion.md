---
type: source
source_type: meeting
title: "Townhall: Knowledge Base, BIM Engine, Market Expansion"
slug: 2026-07-27-townhall-knowledge-base-bim-engine-market-expansion
created: 2026-07-27
captured_by: bonaventure-wong
attendees: [michael-bruck, jehad-altoutou, andrew-soane, bonaventure-wong, joyce-woo, theresa-wong, mariam-mahmood, euclid-wong, andrey-timokhov, ann-greed, lysander-liu, rosa-wu, emma-mccall, jon-austin, matthew-l, matthew-s, sunshine-v, wissam-e, spike-z, dhyey-m, henry-m]
duration_min: 75
fireflies_id: 01KXYD9AYXMZ05JF3FB3EFGR0D
audience: department
departments: [ai-office, 2026-06-09-finance, hr, it-ops, marketing, office-of-ceo, pm, training]
dept_scope: [ai-office, 2026-06-09-finance, hr, it-ops, marketing, office-of-ceo, pm, training]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-16T14:21:34Z"
parser_version: 5
summary: "Company-wide townhall led by the CEO, covering the shift to an AI-native operating model and the current expansion agenda"
topics: [knowledge base, bim digital twin, monday rollout, virtual coo, market expansion, iso certification, recruitment, ai operating model]
decisions: [bim-engine-in-house-to-disrupt-bim-modelling, virtual-coo-instead-of-hiring-a-human-coo, task-status-changes-spoken-in-meetings, monday-boards-private-by-default]
action_items_count: 3
confidence_overall: medium
original_title: Townhall
people_review: pending
---

# Townhall: Knowledge Base, BIM Engine, Market Expansion

**Date:** 2026-07-27
**Attendees:** [[michael-bruck]], [[jehad-altoutou]], [[andrew-soane]], [[bonaventure-wong]], [[joyce-woo]], [[theresa-wong]], [[mariam-mahmood]], [[euclid-wong]], [[andrey-timokhov]], [[ann-greed]], [[lysander-liu]], [[rosa-wu]], [[emma-mccall]], [[jon-austin]], [[matthew-lai]], [[matthew-s]], [[sunshine-v]], [[wissam-e]], [[spike-z]], [[dhyey-m]], [[henry-m]]
**Duration:** 75 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KXYD9AYXMZ05JF3FB3EFGR0D)

---

## Summary

Company-wide townhall led by the CEO, covering the shift to an AI-native operating model and the current expansion agenda. The CEO reported that the internal knowledge base (Obsidian / Prime Radiant) and the Monday.com project-management rollout are now in live testing, that Claude produces his daily meeting brief, and that owning both the model and the knowledge — rather than either alone — is the company's real moat; he floated packaging the knowledge-vault build as a separate consultancy line starting in Singapore. He announced that Steve Gray joins around September and has built a BIM model server that collapses digital-twin production from weeks to hours, taking a $20,000-$500,000 market cost down to roughly $3,000 per model, making BIM a market-entry wedge and reinforcing the rule that every onboarded building must be 'Janus ready'. He also said he will run a 'virtual COO' instead of continuing to search for a human COO, supported by a small rotating committee. On expansion: UK travel next week, a 3 August London meeting with Morgan Stanley private equity and its head of investment banking, the Singapore roundtable pushed to end of September, Malaysia opening tasked out, and an intention to book the UAE Wonder project into the UAE entity and sell some shares in roughly 18 months to mark valuation. Operationally, Fireflies ingestion had stopped because the scheduler/CLI on the CEO's device was not running, Monday boards are inconsistent because meeting-derived tasks were never closed out, all boards were made private after Andre's security work, and the CEO asked that task status changes be spoken in meetings so the AI captures the rationale. Unresolved: how to separate sensitive from non-sensitive knowledge across satellite companies, how to filter contaminated knowledge, and how teams without Claude access keep the board current between weekly meetings.

## Decisions

- [[bim-engine-in-house-to-disrupt-bim-modelling]] — Build BIM models in-house and use the cost gap as a market wedge
- [[virtual-coo-instead-of-hiring-a-human-coo]] — Run a virtual COO rather than continue the human COO search
- [[task-status-changes-spoken-in-meetings]] — Task status changes are stated in meetings, not edited by hand
- [[monday-boards-private-by-default]] — All Monday boards made private

## Action items

- [ ] @michael-bruck Fix the Fireflies ingestion scheduler on the CEO's device (owner confidence: medium)
  - Why: The CEO reported repeated failures where the vault stopped ingesting Fireflies transcripts; the cause was identified as the scheduler and CLI not running on his device.
  - Definition of done: Scheduler and CLI run reliably on the CEO's device and recent Fireflies meetings land in the vault without manual runs.
  - Depends / related: Depends on the CEO's local device, the Fireflies API and vault git sync. Related to the Prime Radiant knowledge pipeline.
  - Owner reasoning: The CEO addressed the question directly to Michael ('Michael, what's happened to my Obsidian? What happened to git?'), and the diagnosis of the scheduler/CLI failure came back in the same exchange; speaker labels are collapsed into the room account, so the reply cannot be attributed with certainty.
  - Parent task hint: Prime Radiant knowledge pipeline reliability
  - Related existing tasks: Prime Radiant / Obsidian ingestion pipeline
  - Dedupe search terms: fireflies, scheduler, ingestion, obsidian, cli
  - Evidence: The issue was with the scheduler on your device was growing, so the CLI itself was not out.
- [ ] @andrew-soane Screen the 117 applicants and fill the open role (owner confidence: medium)
  - Why: 117 candidates applied for the open role; the CEO noted the point is to funnel that number down, and the pipeline was described as deep enough to fill the role.
  - Definition of done: Shortlist produced from the 117 applicants and an offer accepted for the open role.
  - Depends / related: Depends on screening capacity and interview availability. Related to the open recruitment pipeline.
  - Owner reasoning: The CEO asked 'So how's the recruitment going from your side, Andrew?' and the reply — including the 117 figure and the commitment to fill the role — came immediately after, so Andrew is the owner by direct question and first-person response; the room-account label prevents certain attribution.
  - Parent task hint: Recruitment pipeline
  - Related existing tasks: Open role recruitment pipeline
  - Dedupe search terms: 117 candidates, recruitment, shortlist, andrew soane, pipeline
  - Evidence: And we've got 117 candidates who applied for me.
- [ ] @Jon Austin Draft the development-transition roadmap for in-house development (due: 2026-07-28)
  - Why: The CEO wants Janus to break away and run its own development, with hiring for the other team model starting after the UK trip; overlap with the platform guide must become collaboration, not duplication.
  - Definition of done: Roadmap drafted, reviewed with the CEO in the 1:1, then socialised with the wider group; platform-guide overlaps identified.
  - Depends / related: Depends on the CEO 1:1 on 2026-07-28 and the platform guide owners. Related to 2026 development hiring.
  - Owner reasoning: First-person commitment by Jon Austin immediately after the CEO said John would have a roadmap for the transition; Jon is internal (jona@janusd.com) but is not on the departments roster, so no roster slug is assigned.
  - Parent task hint: In-house development transition
  - Related existing tasks: In-house development transition
  - Dedupe search terms: development transition, roadmap, jon austin, platform guide, in-house development
  - Evidence: You and I will cover that one to one tomorrow and then socialize a little bit wider through the rest of the week.

## 🎯 This week

- @Jon Austin Jon Austin and the CEO will discuss the ISO 9001 and 27001 auditor requirement, drawing on Jon's prior ISO experience.
- @team Hand over the Tencent Cloud BIM server details — the BIM family libraries and the unique code linking them to the data dictionary — so the environment can be brought across to the Janus side.
- @team Hold a working session on the Monday skill: how tasks get filtered across departments and how departmental edits are picked back up by the AI.
- @CEO The CEO travels to the UK next week to open the market, ahead of the 3 August London meetings.
- @marketing team The CEO will sit down with marketing to review website progress and the white papers.

## 🏔️ Long horizon

- Package the internal knowledge-vault build as a separate consultancy line — an AI-readable 'bank' for company knowledge — with Singapore as the first phase before rolling it to other markets. (horizon: quarter)
- Build a partnership with Morgan Stanley private equity and its investment-banking head, starting from a single project, to bring Janus technology into their portfolio companies and open doors to family offices across Asia, Europe and the Middle East. (horizon: quarter)
- Book the UAE Wonder project into the UAE entity to build recorded revenue, then sell some shares in roughly 18 months to mark the company valuation. (horizon: year)
- Sequence the market expansion: UK now, Singapore roundtable at the end of September with Steve on the ground, Malaysia opening tasked out, then Spain and Switzerland once the UK is locked down. (horizon: quarter)
- Stand up a per-department budget and actuals dashboard as the next build after project management, with the AI pushing back when spending or hiring drifts from company direction. (horizon: weeks)
- Take the company through ISO 9001 and 27001 with an auditor who can convert the process manuals into a digital twin managed by AI agents, and engage the ISO committee on real-time auditing rather than legacy paperwork. (horizon: quarter)
- Build a client self-serve portal covering the full journey — sign-up, upload, onboarding and offboarding — so onboarding processes and CRM stay connected end to end. (horizon: quarter)
- Use Prime Radiant to generate the learning and certification content once the underlying structure exists, replacing the legacy training approach. (owner: @emma-mccall; horizon: quarter)
- Move toward a federation of models covering functions such as 2026-06-09-finance, with Janus positioned as the operating system for real assets rather than a general-purpose AI vendor. (horizon: year)

## Findings

- The BIM model server built by Steve Gray reduces building digital-twin production from weeks to hours at an estimated internal cost of about $3,000, against a market cost of $20,000 to $500,000 per model; accuracy and QA still require human review. (confidence: medium)
- The Monday boards read as inconsistent because the first ingest cycle created tasks from everything discussed and assigned in meetings, but no later conversation ever recorded them as done or changed, so completed work stays open on the board. (confidence: medium)
- Fireflies transcripts stopped ingesting into the vault because the scheduler on the CEO's device stalled and the CLI was not running; the CEO reported seeing the same failure several times.
- The AI flagged that no NDA had been signed with Keppel while the CEO was drafting a message, demonstrating that putting legal documents into the knowledge base surfaces liability gaps before they matter. (confidence: medium)
- 117 candidates applied for the open role, described as a very large applicant pool for this market and deep enough to fill the position from the existing pipeline. (stated by @andrew-soane; confidence: medium)
- Prospects in the same industry and geography do not introduce each other — Singaporean investors in London would not connect Janus to London counterparts, and a UK contact did not know of the opportunities Janus was pursuing in his own market. (confidence: medium)
- The Morgan Stanley discussion on 3 August covers building a new technology-enabled private equity approach and how they engage portfolio companies; the CEO's request for 30% of the business was declined, so the relationship will start with a single project. (confidence: medium)

## Open questions

- How should the knowledge base separate sensitive from non-sensitive information, and where should the satellite companies' knowledge sit relative to the core company?
- How do we detect and filter contaminated knowledge once the system keeps learning and adding on its own?
- Should the knowledge-vault build be productised as a standalone consultancy or 'knowledge bank' business, and if so under which entity and market?
- How do departments keep the Monday board current between weekly meetings when most of them do not yet have Claude access?

## Blockers

- Most departments do not have Claude yet, so they cannot interact with the Monday skill or their own knowledge system between meetings. (blocks: [[monday-com]])
- Fireflies transcripts were not ingesting into the vault because the scheduler stalled and the CLI was not running on the CEO's device. (blocks: [[prime-radiant]]; owner: @michael-bruck)
- Speaker labels on this townhall recording are collapsed into the 'jdg-cr03 DXB Office' room account, so most statements — including the decisions and assignments above — cannot be attributed to a named individual. (owner: @andrey-timokhov)

## Tool mentions

- [[obsidian]] — the CEO's knowledge base, in daily use for about a month and now connecting entities
- [[claude]] — produces the CEO's daily meeting brief and is the interface teams need to update the boards
- [[fireflies]] — meeting capture source that stopped ingesting into the vault
- [[monday-com]] — company project-management rollout; boards distributed, made private, and inconsistent on the first cycle
- [[tencent-cloud]] — hosts the BIM family libraries and data-dictionary code links that need to be brought across
- [[chatgpt]] — cited as upscaling low-resolution marketing images perfectly, and as the opposite end of the AI spectrum from Janus
- [[dribbble]] — recommended as the reference-gathering starting point for the website redesign
- [[wordpress]] — legacy website platform; an export command can extract everything including asset files for migration

## Topics

- knowledge base
- bim digital twin
- monday rollout
- virtual coo
- market expansion
- iso certification
- recruitment
- ai operating model

## Related

- Project: [[prime-radiant]] — the knowledge base under company-wide rollout and the intended source of learning and certification content
- Project: [[bim-model-server]] — new engine that collapses digital-twin production from weeks to hours
- Project: [[company-website]] — redesign in progress, reviewed with marketing in this meeting
- Person: [[steve-gray]] — joining around September; built the BIM model server and is mandated to control what flows in and out
- Vendor: [[keppel]] — target partner for a joint building project; AI flagged the missing NDA
- Vendor: [[morgan-stanley]] — private equity and investment banking meeting set for 3 August in London
- Vendor: [[monday-com]] — project-management platform being rolled out company-wide
- Vendor: [[tencent-cloud]] — hosts the BIM family libraries to be migrated
- Concept candidate: Janus Ready — the standard every BIM model and connected asset must meet so Janus is the operating layer for real assets
- Concept candidate: Virtual Coo — AI project-management layer replacing the human COO search, backed by a rotating committee

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KXYD9AYXMZ05JF3FB3EFGR0D)

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- Michael Bruck: not confirmed by the transcript (inferred surname 'bruck' is never said in the transcript); candidates: `michael-bickford`, `michael-bidford`, `michael-bigfoot`, `michael-bruck`, `michael-dxb-office`, `michael-long`, `michael-ray-gray`, `michael-redrey`, `michael-riadi`, `michael-riady`, `michael-riyadi`, `michael-yadi`.
- Emma McCall: not confirmed by the transcript (inferred surname 'mccall' is never said in the transcript); candidates: `emma`, `emma-m`, `emma-mccall`.
- Matthew L: not confirmed by the transcript (inferred surname 'l' is never said in the transcript); candidates: `matthew`, `matthew-castro`, `matthew-dsouza`, `matthew-lai`, `matthew-pierce`, `matthew-s`.
- Spike Z: not confirmed by the transcript (inferred surname 'z' is never said in the transcript); candidates: `spike`, `spike-z`, `spike-zhao`.
