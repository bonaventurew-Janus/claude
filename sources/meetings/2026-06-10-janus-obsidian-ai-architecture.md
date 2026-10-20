---
type: source
source_type: meeting
title: Janus Obsidian AI Architecture
slug: 2026-06-10-janus-obsidian-ai-architecture
created: 2026-06-10
captured_by: bonaventure-wong
attendees: [speaker-1, speaker-2]
duration_min: 36
fireflies_id: 01KTR9KM3MHCGHEP0MG9JJR88W
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-10-05T01:46:09Z"
parser_version: 5
summary: "An unidentified host (Speaker 1, who presents as the company's super admin but is never named in the transcript) walked a visitor (Speaker 2) through Janus's Obsidian-based knowledge architecture, presented as a breakthrough because the vault has moved from individual note-taking to a shared departm"
topics: [obsidian-knowledge-architecture, enterprise-knowledge-graph, agent-as-a-service, data-rating, certification-programme, permission-layer, ai-governance, speaker-attribution]
decisions: [obsidian-enterprise-not-individual, certification-not-training]
action_items_count: 2
confidence_overall: medium
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [speaker-1, speaker-2]
people_binding_sha: b6eb819f778ab9a9
meeting_qa_score: 0.78
meeting_qa_blocked_on: "ambiguous_source, person_merge"
meeting_qa_status: awaiting-curator
meeting_qa_version: 1
meeting_qa_at: 2026-10-05T09:08:47Z
meeting_qa_blocked_count: 3
digest_body_sha: 16dc35842257a772
---

# Janus Obsidian AI Architecture

**Date:** 2026-06-10
**Attendees:** Speaker 1 (unconfirmed), Speaker 2 (unconfirmed)
**Duration:** 36 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KTR9KM3MHCGHEP0MG9JJR88W)

---

## Summary

An unidentified host (Speaker 1, who presents as the company's super admin but is never named in the transcript) walked a visitor (Speaker 2) through Janus's Obsidian-based knowledge architecture, presented as a breakthrough because the vault has moved from individual note-taking to a shared departmental knowledge base that staff in Brazil, Singapore and Japan would all draw on while receiving content shaped to their own learning path. Two durable choices were restated: the vault runs as enterprise/corporate rather than individual, and the go-to-market programme is deliberately called certification — connecting and monitoring people already doing the job — rather than training. The incoming CTO was named as owner of the permission and authentication layer, which matters because the host currently sees everything as super admin and because the visitor could not even open the global employee handbook link shared on Slack. Commercial framing centred on agent-as-a-service sold externally in roughly twelve months and on a credit-rating-style data rating (targeting AAA) as the answer to 'how are you different from any other AI vendor', with Keppel and Temasek usage cited as the credibility base and Singapore named as a plausible sponsor of the rating idea. Operationally, marketing already runs on six agents that watch government sites and draft reports for LinkedIn, 2026-06-09-finance runs a real-time budget with no board audits, and the HR screening engine was iterated after the visitor went through it as a guinea pig, with a human judgement step deliberately retained. Left open: what customers will pay for the bespoke dashboard, the legal position on recording people, how agent output accuracy is assured against ISO and policy parameters, and whether the Shangri-La head-of-engineering introduction lands. The blocking dependency named was the sister company's manuals — translated into English but not yet uploaded — which the engineering certification programme is waiting on.

## Decisions

- [[obsidian-enterprise-not-individual]] — Obsidian knowledge vault runs as enterprise, not individual
- [[certification-not-training]] — Programme is positioned as certification, not training

## Action items

- [ ] @incoming CTO Wrap enterprise Obsidian vault with permission and authentication layer (owner confidence: low)
  - Why: The Obsidian knowledge base is now shared across departments rather than individual. Today the super admin can see everything in the company, which is not appropriate or relevant for every role. An access gap already showed up in the meeting when the visitor could not open the global employee handbook link shared on Slack.
  - Definition of done: Permission and authentication layer live over the shared vault, enforcing role-based access for at least one department, with blanket super-admin visibility no longer the operating default.
  - Depends / related: Depends on the incoming CTO starting, the enterprise vault structure per department, and an identity source for staff authentication. Related to the decision to run Obsidian as enterprise rather than individual.
  - Owner reasoning: Ownership was stated by direct delegation to a role, not a person: the host says the CTO coming on board will do it. The CTO is not named anywhere in the transcript and is not on the roster, and the delegating speaker is only a generic Fireflies label, so no slug can be bound and the item is not ready for assignment in a task system.
  - Parent task hint: Prime Radiant enterprise knowledge architecture
  - Dedupe search terms: obsidian, permission layer, authentication, incoming cto, knowledge vault access
  - Evidence: Speaker 1: And then our CTO that's coming on board is going to basically wrap it with all the different permission authentications part
- [ ] @unassigned (sister-company manual owners) Upload translated sister-company manuals for certification programme ingestion (owner confidence: low)
  - Why: The engineering certification programme latches onto the sister company's manuals to build out its content. The translation is finished; the upload is the remaining step, and the host calls it the real hurdle, with an 18-month competitive lead riding on clearing it.
  - Definition of done: Translated manuals uploaded and ingested, with the engineering certification programme able to build content from them.
  - Depends / related: Depends on the sister company as the source of the manuals and on the knowledge base ingestion path. Blocks the engineering certification programme going live.
  - Owner reasoning: The transcript states the work as a required next step with no owner named — no first-person commitment and no delegation. Only the source (a sister company) and the consuming programme are identifiable, so the slug is left null and a human must assign an owner before this enters a task system.
  - Parent task hint: Engineer certification programme
  - Dedupe search terms: sister company manuals, english translation, manual upload, engineering certification corpus, certification ingestion
  - Evidence: Speaker 1: All that is now finished, translated in English, then has to be uploaded.

## 🎯 This week

- @Speaker 1 (unconfirmed) Pursue the introduction to Shangri-La's head of engineering to add a hospitality reference site the certification programme can be embedded against.
- @team Keep building the supporting matrix that evidences the data-rating claim, since the rating only works commercially if the method behind it can be shown.

## 🏔️ Long horizon

- Productise the knowledge and agent stack as agent-as-a-service and sell it externally rather than only running it internally. (horizon: year)
- Build a credit-rating-style data rating for Janus data, targeting AAA, as the differentiator institutional buyers can compare vendors on without arguing about technology.
- Give every department its own knowledge base on the shared architecture so staff in Brazil, Singapore and Japan draw on the same knowledge delivered in the form each needs.
- Ship a bespoke real-time dashboard that opens each morning with the day's priorities, client follow-ups and auto-generated reports so staff spend their time engaging rather than typing.
- Layer standards and governance over the platform so it can be deployed at institutional level and sold as an institutional offering.
- Extend certification asset-class coverage to a mall, a theme park, a hospital and an airport so the programme's last mile is grounded in real operating environments.
- Deploy the engineering certification programme on the ingested manuals, which the host claims would put Janus roughly 18 months ahead of any comparable company. (horizon: year)

## Findings

- Recording and capture on their own produce nothing; the host frames the unsolved problem as the output loop — what the capture made you create, what it changed, and whether it pushed you to act.
- Marketing is already run by six agents that monitor government sites and turn what comes back into reports published to LinkedIn. (confidence: medium)
- Finance is run on a real-time budget with no board audits and deliberately no periodic reporting cycle. (confidence: medium)
- The HR screening engine was run on the visitor as a guinea pig, did not work well, and was iterated into AI-led filtering, assessment and scoring while keeping a human judgement step at the end and favouring in-person over online. (confidence: medium)
- The visitor could not open the global employee handbook link shared on Slack without requesting access, illustrating that the shared knowledge estate already has an access-scoping gap. (confidence: medium)
- Keppel and comparable institutional users of Janus data are cited as the basis for claiming a top-tier data rating, and Singapore is named as a plausible sponsor of the rating concept. (confidence: medium)
- The host claims Janus is the first company he knows of to run Obsidian as a connected departmental knowledge base rather than individual use, noting even the tool's founder has only talked about the idea. (confidence: low)
- The visitor reports the working norm at recorded events is notification rather than signed consent: attendees are told recording is happening and may object, otherwise it proceeds. (confidence: medium)

## Open questions

- What will customers actually pay for the bespoke real-time dashboard?
- What is the legal position on recording people in the jurisdictions where Janus operates and sells?
- How is the accuracy of agent-generated output verified against the governance, policy and ISO parameters it is supposed to respect?
- Who are Speaker 1 and Speaker 2 in this recording, and can the labels be corrected at source?

## Blockers

- The sister company's manuals are translated into English but not yet uploaded, and the engineering certification programme cannot build out until they are in the system. (blocks: [[engineer-certification-programme]])

## Tool mentions

- [[obsidian]] — the core knowledge platform — open source, currently sandboxed on the desktop, moved from individual to shared departmental use
- [[claude]] — named as able to write code, making bespoke real-time dashboards cheap to produce
- [[slack]] — the primary internal channel over WhatsApp; the global employee handbook was circulated as a Slack link the visitor could not open

## Topics

- obsidian-knowledge-architecture
- enterprise-knowledge-graph
- agent-as-a-service
- data-rating
- certification-programme
- permission-layer
- ai-governance
- speaker-attribution

## Related

- Project: [[prime-radiant]] — the shared Obsidian knowledge architecture being demonstrated is the subject of the meeting
- Project: [[certification-programme]] — certification positioning and sequencing discussed as the first go-to-market anchor
- Project: [[engineer-certification-programme]] — named as the programme that will latch onto the uploaded sister-company manuals
- Vendor: [[obsidian]] — the platform the enterprise knowledge base runs on
- Vendor: [[shangri-la]] — target hospitality account; an introduction to its head of engineering is being sought
- Vendor: [[keppel]] — cited as an institutional user of Janus data supporting the AAA data-rating claim
- Vendor: [[temasek]] — named as receiving Janus data at the top of the institutional chain, lending credibility
- Person: [[michael-bruck]] — referred to only by first name as the person in charge of the AI office whose team evaluates and sandboxes every tool; matched to the roster's AI Office curator, not to a spoken surname — verify before relying on this link

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Speaker 1: not identified. No name in the speaker label.
- Speaker 2: not identified. No name in the speaker label.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KTR9KM3MHCGHEP0MG9JJR88W)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.78
- Rationale: The v5 repair of this meeting is substantively correct and already well-applied across the vault (decisions, lesson, vendor and concept pages all carry this meeting as a source; a stub was created for the unconfirmed Speaker 2 instead of a wrongful binding). All three flagged v3-to-v5 rejections hold up against the raw transcript. The one real defect is that two decision pages this meeting spawned still carry decided_by/owner: bonaventure-wong and prose text 'decided by [[bonaventure-wong]]', which contradicts the v5 repair's own withdrawal of the Speaker-1-to-bonaventure-wong binding. That staleness was not cleaned up when the digest was repaired and needs curator attention.
- Transcript coverage: full
- Recommended knowledge updates:
  - defer_review: decisions/obsidian-enterprise-not-individual (0.3)
  - defer_review: decisions/certification-not-training (0.3)
- Review required:
  - person_merge: decisions/obsidian-enterprise-not-individual.md - owner/decided_by: bonaventure-wong rests only on the withdrawn v3 Speaker-1 binding; no name is spoken in the transcript. A curator must confirm the attribution independently or mark it unattributed.
  - person_merge: decisions/certification-not-training.md - Same stale owner/decided_by: bonaventure-wong attribution as the companion decision, inherited from the withdrawn v3 Speaker-1 binding.
  - ambiguous_source: people/michael-bruck.md - Meeting refers to 'Michael' by first name only as the AI Office lead. The meeting note already flags the match to michael-bruck.md as unverified ('matched to the roster's AI Office curator, not to a spoken surname'), and michael-bruck.md correctly does not yet list this meeting as a source. Leave unlinked until a surname or other confirming detail appears.
