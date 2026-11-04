---
type: source
source_type: meeting
title: "Townhall 25 May 2026: Singapore Launch and AI Tooling"
slug: 2026-05-25-townhall-singapore-launch-ai-tooling
created: 2026-05-25
captured_by: bonaventure-wong
attendees: [jdg-cr03-dxb-office, joyce-woo, rosa-wu, euclid-wong, theresa-wong, michael-bruck, bonaventure-wong, unidentified-myjwoo, sunshine-v, wissam-e, jdg-cr01, jonathan-z, lysander-liu, unidentified-spikez, jdg-cr03, mariam-mahmood, ann-greed, jehad-altoutou, simon-tarskih, andrew-soane, andrey-timokhov]
duration_min: 79
fireflies_id: 01KSEVE2J8Z4SXMJH648ECSM0B
audience: org
departments: [ai-office, finance, hr, it-ops, marketing, office-of-ceo, pm, training]
dept_scope: [ai-office, finance, hr, it-ops, marketing, office-of-ceo, pm, training]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:17:54Z"
parser_version: 6
summary: Company townhall run from the Dubai office with Joyce Woo dialling in from Hong Kong/travel and Rosa Wu from Beijing over VPN
topics: [singapore-market-entry, uk-expansion, recruitment, budget-planning, ai-tooling-policy, prime-radiant, data-verification, mas-regulator]
decisions: [sell-singapore-and-uk-not-dubai, gemini-default-claude-for-external-output, tool-evaluation-gate-before-adoption, asana-only-for-singapore-setup-monday-going-forward, joyce-woo-owns-singapore-setup-in-a-box-receiving, edge-infrastructure-responsibility-sits-with-operator, internal-decks-content-over-polish]
action_items_count: 5
confidence_overall: medium
original_title: Townhall
related: [2026-05-25-pj-meeting, singapore-launch]
child_meetings: [2026-05-25-pj-meeting]
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [unidentified-myjwoo, unidentified-spikez]
merged_speaker_ids: [jdg-cr03 DXB Office (jdg-cr03@janusd.com)]
people_binding_sha: 9d994f4cc872f919
meeting_qa_at: 2026-10-05T09:08:47Z
meeting_qa_blocked_count: 8
meeting_qa_score: 0.6
meeting_qa_status: awaiting-curator
meeting_qa_blocked_on: ambiguous_source
meeting_qa_version: 1
digest_body_sha: 8f90f26420219918
---

# Townhall 25 May 2026: Singapore Launch and AI Tooling

**Date:** 2026-05-25
**Attendees:** [[jdg-cr03-dxb-office]], [[joyce-woo]], [[rosa-wu]], [[euclid-wong]], [[theresa-wong]], [[michael-bruck]], [[bonaventure-wong]], Unidentified speaker (unconfirmed), [[sunshine-v]], [[wissam-e]], [[jdg-cr01]], [[jonathan-z]], [[lysander-liu]], Unidentified speaker (unconfirmed), [[jdg-cr03]], [[mariam-mahmood]], [[ann-greed]], [[jehad-altoutou]], [[simon-tarskih]], [[andrew-soane]], [[andrey-timokhov]]
**Duration:** 79 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KSEVE2J8Z4SXMJH648ECSM0B)

---

## Summary

Company townhall run from the Dubai office with Joyce Woo dialling in from Hong Kong/travel and Rosa Wu from Beijing over VPN. The CEO-side update set Singapore as the first deployment market with the UK second, with a skeleton Singapore office standing up by the beginning of June, a permanent private office to follow, and a stated ambition of ten countries this year that was acknowledged as realistically early 2027. Recruitment was reframed around selling Singapore and the UK rather than Dubai, with Matthew joining as recruiter, a potential CTO identified, a legal hire starting 1 July and a real-estate portfolio manager being sourced; the capital message was that routine task-level work should be pushed to AI agents so budget can be repurposed into senior hires with ten to fifteen years of experience. Joyce Woo was confirmed as the receiving side for the Singapore 'setup in a box' deployment and will run department-by-department reviews of the Asana plan, with Asana kept only for that legacy board and everything else moving to Monday; she also asked every department to return the budget template by 5 June. The commercial thread centred on the MAS meeting, the joint MAS/UK central bank AI-and-finance programme, the MAS carbon-credits initiative, and the observation that the real financial value of the MRI Digital Twin is verified, drift-checked, audited data that counterparties such as Keppel and ADIA confirm and that payment is settled against. Tooling was the other major block: Claude token spend was called out as material, the direction given was to do internal work in Gemini and reserve Claude for externally bound or final output, Whisper Flow was blocked pending evaluation in favour of Fireflies, and a refined branded HTML deck skill was presented as the replacement for Claude-driven PowerPoint. Unresolved items include the written tool-usage and token policy, whether ADIA's AA rating confers equivalent credibility on Janus data, whether to pursue a data-rating matrix with the Singapore government as sponsor, and how Singapore HR onboarding and local contracts will work.

## Decisions

- [[sell-singapore-and-uk-not-dubai]] — Lead with Singapore and the UK, not Dubai, in market and talent positioning
- [[gemini-default-claude-for-external-output]] — Default internal AI work to Gemini and reserve Claude for external or final output
- [[tool-evaluation-gate-before-adoption]] — New tools must pass evaluation and approval before team use
- [[asana-only-for-singapore-setup-monday-going-forward]] — Keep Asana only for the Singapore setup-in-a-box board; everything else on Monday
- [[joyce-woo-owns-singapore-setup-in-a-box-receiving]] — Joyce Woo owns the receiving side of the Singapore deployment
- [[edge-infrastructure-responsibility-sits-with-operator]] — Push edge hardware and connectivity responsibility onto the site operator by contract (confidence: medium)
- [[internal-decks-content-over-polish]] — Internal presentations are judged on content, not polish (confidence: medium)

## Action items

- [ ] @Department heads (all departments except Singapore) Populate and return the department budget template by 5 June (due: 2026-06-05; raised by @joyce-woo; owner confidence: medium)
  - Why: The consolidated company budget cannot be produced until every department returns its template; Singapore hiring and office spend sit behind it.
  - Definition of done: Completed budget template returned by every department head on or before 5 June 2026, with Joyce Woo holding the full set.
  - Depends / related: Depends on Joyce Woo as template owner and on each department head. Singapore was deliberately excluded from the distribution.
  - Owner reasoning: Joyce Woo issued the request to the whole townhall rather than to a named individual, so ownership sits with each department head collectively; no single assignee can be bound from the transcript.
  - Parent task hint: Company budget consolidation cycle
  - Dedupe search terms: budget template, 5 June, department budget, Joyce Woo
  - Evidence: Joyce Woo: But we can please populate by the 5th of June.
- [ ] @joyce-woo Run department reviews of the Singapore setup-in-a-box plan
  - Why: Singapore needs one accountable receiving counterpart; without per-department reviews, deployment gaps only surface once the office is live.
  - Definition of done: Every department has met Joyce Woo, Singapore deliverables are confirmed on the setup-in-a-box board, and gaps are logged with owners.
  - Depends / related: Depends on all department heads and on the Asana setup-in-a-box board. Tied to the beginning-of-June skeleton office milestone and to the later UK replication.
  - Owner reasoning: Direct delegation by name to Joyce Woo, repeated twice in the meeting, and Joyce acknowledged in the same session that she had been assigned work she needed to reconstruct from the transcript.
  - Parent task hint: Singapore office setup in a box
  - Dedupe search terms: setup in a box, Singapore office, Asana board, Joyce Woo, deliverables
  - Evidence: jdg-cr03 DXB Office: So please have those meetings with the team and make sure the deliverables are according to delivering into Singapore.
- [ ] @joyce-woo Strip non-Singapore items off the Asana setup-in-a-box board (owner confidence: medium)
  - Why: Asana is being kept alive only as the legacy board for the Singapore deployment; unrelated work left there splits the system of record.
  - Definition of done: Asana board contains only Singapore setup-in-a-box scope and every removed item has a Monday equivalent.
  - Depends / related: Depends on the Monday workspace and on the decision to keep Asana for Singapore only, converting to Monday at the UK rollout.
  - Owner reasoning: Said immediately after Joyce Woo was handed the Asana board, so it reads as part of the same delegation, but she was not named again in this sentence.
  - Parent task hint: Singapore office setup in a box
  - Dedupe search terms: Asana, Monday migration, setup in a box, board cleanup
  - Evidence: jdg-cr03 DXB Office: So I saw those few things that had nothing to do with Singapore.
- [ ] @rosa-wu Request Keppel workshop dates at the weekly Keppel meeting
  - Why: Keppel is waiting for data before committing; the proof of concept ends in June and senior availability in July is limited to a short window.
  - Definition of done: Keppel has proposed workshop dates, confirmed against the end-of-June to early-July availability window.
  - Depends / related: Depends on Keppel, the proof of concept data run ending in June, the recent OPC protocol fix, and senior travel availability.
  - Owner reasoning: First-person commitment by Rosa Wu, who is a verified Fireflies speaker label and owns the Keppel weekly meeting cadence.
  - Parent task hint: Keppel proof of concept
  - Dedupe search terms: Keppel, workshop, proof of concept, OPC protocol
  - Evidence: Rosa Wu: I will ask for their workshop arrangements.
- [ ] @Andrew (first name only in the transcript) Send the ADIA reference out (owner confidence: low)
  - Why: ADIA is a named institutional counterparty whose verification of Janus data was discussed as a credibility multiplier for the institutional positioning track.
  - Definition of done: ADIA reference sent and the outcome reported back to Rosa Wu.
  - Depends / related: Raised by Rosa Wu; owner named only as 'Andrew' on a shared room account, so the assignee needs curator confirmation before this is assigned.
  - Owner reasoning: Only the first name Andrew is spoken and it comes from the shared room account. The meeting also contains an 'Andre' who is a different person, so the binding is deliberately left unresolved for curator review.
  - Dedupe search terms: ADIA, reference, institutional counterparty
  - Evidence: jdg-cr03 DXB Office: Yes, Andrew's gonna do that.

## 🎯 This week

- marketing: Finish the task-level breakdown of marketing work so it is clear which tasks can be handed to AI rather than hired for.
- marketing: Prepare a five to ten minute walkthrough of the message house for an upcoming all-hands call so the organisation can align on the messaging pillars.
- Team: Prepare the job descriptions for the immediate hires so the incoming recruiter can start sourcing as soon as he is on board.
- Team: Trial Fireflies as the dictation path for a few days and report whether the transcribed output is good enough, before any Whisper Flow adoption is reconsidered.
- AI-native team: Write up how the Slack-based agent front end to the company knowledge base works so the rest of the team can see and use it.
- Team: Install the replacement edge server board at the Singapore customer site using hardware already on the island, and define the spec the operator must meet going forward.
- Team: Consolidate the department budget returns into a single company view in the week after 5 June.

## 🏔️ Long horizon

- Close Singapore by the end of June and the UK immediately after, so that two live markets carry the growth and expansion plan. (horizon: quarter)
- Stand up a skeleton Singapore office by the beginning of June and move to a permanent private office after that. (horizon: weeks)
- Target ten countries within the year, with the acknowledgement that operational reality is closer to early 2027; Singapore is the guinea pig for the replication model. (horizon: year)
- Build a market offering around rating and weighting data quality the way credit rating agencies rate credit, potentially with the Singapore government as sponsor, to create a defensible moat.
- Treat data sovereignty as a first-class constraint from the second market onward, with a legal hire starting on 1 July to carry it. (horizon: quarter)
- Repurpose budget away from routine task-level hiring and into senior people with ten to fifteen years of experience, using AI agents for the task-level work, while keeping humans supervising agents that are still on training wheels. (horizon: quarter)
- Build out the AI-native team further so it can absorb the delivery load the company is taking on, rather than spreading the work across everyone. (horizon: quarter)
- Roll the company-knowledge digital twin out department by department, with the project team next after marketing, and a conversational agent front end over Slack as the interface. (horizon: weeks)

## Findings

- The real financial value of the MRI Digital Twin is data assurance: verifying where data came from, detecting drift and auditing quality, with institutional counterparties such as Keppel and ADIA independently confirming accuracy and payment settled against the audited savings delta of roughly 30 percent.
- The meeting with MAS, the central bank of Singapore, went well and the white paper was named as a key enabler of that conversation. (confidence: medium)
- MAS runs a joint programme with the UK central bank on AI and the financial side, which gives Janus a natural bridge from the Singapore relationship into the UK market. (confidence: medium)
- MAS is driving a carbon credits initiative, which turns Janus's verified and audited data into an offering in its own right rather than a reporting by-product. (confidence: medium)
- Having no staff in-country in Singapore is the binding constraint on responding to what MAS is asking Janus to deliver.
- Claude token spend is running into the thousands, and onboarding Prime Radiant was named as a major contributor to the spike. (confidence: medium)
- A refined internal skill generates fully branded presentations as HTML that can be printed to PDF, cutting deck production to roughly a tenth of the time of the previous approach. (confidence: medium)
- The agent front end over Slack is working well as an interface to the company knowledge base, and marketing proved the hardest department to capture because its mix of source platforms is much broader than other groups. (confidence: medium)
- Using Fireflies as a dictation tool creates an archive of everything said that then has to be cleaned up, which is the practical trade-off against the convenience of having everything captured automatically. (confidence: medium)
- Remote participation from Beijing over VPN and from a travelling participant degraded the townhall badly; turning the room video off restored intelligible audio for the remote participants. (stated by @joyce-woo)

## Open questions

- Which individual voices sit behind the shared jdg-cr03 DXB Office room account, and how will Fireflies speaker labelling be corrected for Dubai room meetings?
- What is the written company policy for AI tool usage and token spend, and who owns enforcing it?
- Does a AA-rated institution such as ADIA using and confirming Janus data mean that the data itself carries equivalent credibility?
- Should Janus build a data rating and weighting matrix as a product, and pursue the Singapore government as its sponsor?
- How will HR onboarding and employment contracts work for the Singapore office, given staff have to move from the UAE arrangement to a local Singapore one?

## Blockers

- Janus has no people in-country in Singapore yet, which is named as the problem standing between the MAS relationship and actually delivering (the transcript fragments here: 'Excuse me, we don't have people in. In. In country yet which is really the problem.'). (blocks: [[singapore-market-entry]])
- Joyce Woo could not hear most of the townhall because of the connection, so she has to reconstruct the work assigned to her from the recording and transcript. (blocks: [[joyce-woo]])
- Spike does not have a VPN, which stands in the way of bringing the China-side project team onto the company knowledge platform. (blocks: [[prime-radiant]])
- One participant cannot use the dictation workflow because he has no microphone or way to connect a recorder to his computer.

## Tool mentions

- [[fireflies]] — chosen as the interim capture and dictation path over an unevaluated alternative
- [[whisper-flow]] — voice-to-text front end raised for prompting, blocked pending evaluation
- [[claude]] — token spend called out; restricted to externally bound and final output
- [[gemini]] — made the default for internal work after the 3.5 upgrade
- [[asana]] — retained only for the legacy Singapore setup-in-a-box board
- [[monday-com]] — forward system of record for everything outside the Singapore setup board
- [[slack]] — used as the front end for the knowledge-base agent instead of a separate interface

## Topics

- singapore-market-entry
- uk-expansion
- recruitment
- budget-planning
- ai-tooling-policy
- prime-radiant
- data-verification
- mas-regulator

## Related

- Project: [[singapore-market-entry]] — primary subject of the meeting: office, regulator, customer site and hiring
- Project: [[uk-market-entry]] — named as the second market to be closed after Singapore
- Project: [[prime-radiant]] — company-knowledge digital twin rollout and token spend discussed at length
- Project: [[mri-digital-twin]] — its data verification and audit layer was reframed as the financial value proposition
- Vendor: [[keppel]] — counterparty verifying data; proof of concept ending in June and a workshop to be scheduled
- Vendor: [[adia]] — AA-rated institution confirming Janus data; a reference was to be sent out
- Vendor: [[mas]] — Monetary Authority of Singapore; meeting held, joint UK programme and carbon credits initiative discussed
- Concept candidate: Setup In A Box — the packaged, department-by-department office deployment kit being shipped to Singapore and later the UK
- Concept candidate: Data Quality Rating — proposed matrix for rating and weighting data in the way credit ratings work

## Related meetings

- follow-up: [[2026-05-25-pj-meeting]] — a PJ meeting at 4pm the same day was confirmed during the townhall, with Rosa Wu joining by phone

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- jdg-cr03 DXB Office (jdg-cr03@janusd.com): Fireflies gives this name to more than one voice; currently `jdg-cr03-dxb-office`. Fireflies label matches the page; Fireflies gives this name to more than one speaker id, so statements on those voices are unattributed.
- Michael Bruck: inferred from context; currently `michael-bruck`. Email michaelb@janusd.com is on no person page; michael-bruck is the parser's choice.
- A speaker: not identified. Email myjwoo@gmail.com is on no person page.
- A speaker: not identified. Email spikez@janusd.com is on no person page.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KSEVE2J8Z4SXMJH648ECSM0B)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.6
- Rationale: Digest coverage is strong and the meeting note is well hedged, but all 7 decision pages already created from this meeting assert a named decided_by (and in 5 of 7, owner) even though the parser itself set decided_by_slug to null for every decision and every evidence quote is spoken by the unverified, multi-voice 'jdg-cr03 DXB Office' room account. That is the exact issue #87 pattern and needs curator correction. A handful of cross-links to existing pages are missing, one open question is already answered by a later vault decision, and two pairs of near-duplicate stub pages exist for entities this meeting touches.
- Transcript coverage: full
- Applied:
  - linked projects/singapore-launch.md to sources/meetings/2026-05-25-townhall-singapore-launch-ai-tooling.md
- Recommended knowledge updates:
  - link_only: projects/singapore-launch (0.9)
  - link_only: concepts/data-rating (0.7)
  - link_only: concepts/verified-data (0.55)
  - create_candidate: vendors/whisper-flow (0.5)
  - close_question: questions/should-janus-build-a-data-rating-and-weighting-matrix-as-a-product-and-p (0.75)
- Review required:
  - ambiguous_source: decisions/sell-singapore-and-uk-not-dubai.md - Page sets owner and decided_by to bonaventure-wong, but the parser digest marked both null for this decision and the only evidence quote is spoken by the unverified multi-voice 'jdg-cr03 DXB Office' room account. Bonaventure Wong's voice is never independently confirmed as the speaker.
  - ambiguous_source: decisions/gemini-default-claude-for-external-output.md - Same pattern: owner/decided_by set to bonaventure-wong despite the digest marking both null and the evidence quote coming only from the shared 'jdg-cr03 DXB Office' room account.
  - ambiguous_source: decisions/tool-evaluation-gate-before-adoption.md - Same pattern: owner/decided_by set to bonaventure-wong despite the digest marking both null and the evidence quote coming only from the shared 'jdg-cr03 DXB Office' room account.
  - ambiguous_source: decisions/edge-infrastructure-responsibility-sits-with-operator.md - Same pattern: owner/decided_by set to bonaventure-wong despite the digest marking both null and the evidence quote coming only from the shared 'jdg-cr03 DXB Office' room account.
  - ambiguous_source: decisions/internal-decks-content-over-polish.md - Same pattern: owner/decided_by set to bonaventure-wong despite the digest marking both null and the evidence quote coming only from the shared 'jdg-cr03 DXB Office' room account.
  - ambiguous_source: decisions/asana-only-for-singapore-setup-monday-going-forward.md - owner=joyce-woo matches the digest's owner_slug, but decided_by was also set to joyce-woo even though the digest marked decided_by_slug null and the evidence quote is from the 'jdg-cr03 DXB Office' room account, not Joyce Woo's own speaker label — she was delegated the work, not shown making the call.
  - ambiguous_source: decisions/joyce-woo-owns-singapore-setup-in-a-box-receiving.md - Same pattern as asana-only-for-singapore-setup-monday-going-forward: owner=joyce-woo is supported, but decided_by=joyce-woo is not — the digest marked decided_by_slug null and the evidence quote is the 'jdg-cr03 DXB Office' room account delegating to her, not her own words.
  - ambiguous_source: people/andrew-soane.md - The meeting's open ADIA-reference action item names only 'Andrew' from the shared room account, correctly left unbound by the parser. The vault has at least six people named Andrew (andrew-soane, andrew-hawkyard, andrew-hockyard, andrew-endura, andrew-mtr, andrew-pag), so this first name must not be auto-bound to Andrew Soane (CMO) or any other Andrew without curator confirmation — this is the same failure mode as the Andrew Hawkyard/Andrew Soane mix-up cited in issue #87.
