---
type: source
source_type: meeting
title: AI Native CEO Onboarding and Keppel Scoping
slug: 2026-06-08-ai-native-ceo-m93gj0
created: 2026-06-08
captured_by: bonaventure-wong
attendees: [bonaventure-wong, jehad-altoutou, michael-bruck]
duration_min: 56
fireflies_id: 01KT080DKD04SW4S0PGRM93GJ0
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:17:57Z"
parser_version: 6
summary: "Bonaventure Wong reviewed the state of his Prime Radiant vault with the AI Office (Jehad Altoutou and Michael Bruck, sharing one device and therefore one Fireflies speaker label)"
topics: [prime-radiant-onboarding, knowledge-graph-ingest, claude-cowork, calendar-automation, keppel-certification, bim-digital-twin, sensor-provenance, leave-bot-handover]
decisions: [selective-ingest-for-large-external-corpora, internal-tool-handover-is-a-one-page-install-guide]
action_items_count: 3
confidence_overall: medium
original_title: AI Native - CEO
related: [2026-06-01-ai-native-ceo, ai-native, keppel, prime-radiant, fireflies]
child_meetings: [2026-06-01-ai-native-ceo]
people_review: pending
speaker_resolution: inferred
merged_speaker_ids: [Jehad Altoutou]
people_binding_sha: 409b86bfd0a9cff7
meeting_qa_blocked_count: 3
meeting_qa_score: 0.5
meeting_qa_status: awaiting-curator
meeting_qa_blocked_on: "ambiguous_source, person_merge, topic_merge"
meeting_qa_at: 2026-10-05T09:08:47Z
meeting_qa_version: 1
digest_body_sha: 6b708e6771262a22
---

# AI Native CEO Onboarding and Keppel Scoping

**Date:** 2026-06-08
**Attendees:** [[bonaventure-wong]], [[jehad-altoutou]], [[michael-bruck]]
**Duration:** 56 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KT080DKD04SW4S0PGRM93GJ0)

---

## Summary

Bonaventure Wong reviewed the state of his Prime Radiant vault with the AI Office (Jehad Altoutou and Michael Bruck, sharing one device and therefore one Fireflies speaker label). The vault is live: ingest runs in batches twice a day (noon and 5pm local machine time), spreads a large backlog over roughly a week to avoid exhausting LLM tokens, runs a lint for orphans and broken links every 10 files, and files unanswered items into questions/. Fireflies ingestion is scoped to Bonaventure's own meetings only; markdown and Plaud raw transcripts can be dropped into the vault inbox. Stage two - connecting the vault to Monday.com plus skills - was deferred until Bonaventure is back from the Singapore office. Bonaventure's attempt to have Claude Cowork reshuffle his Singapore-week calendar exposed a real limit: the Google Calendar MCP cannot move events he does not organise, so the Town Hall stayed put and created overlaps; the workaround is to post a note on the event, which notifies the organiser, and Cowork drafted that email. The second half moved to delivery strategy: how the PM/training corpus should be ingested selectively rather than replicated wholesale, how the Keppel engagement should start with the BIM/digital-twin intake and a certification that trains the client's team to submit sensor and blueprint data correctly, and Jehad's proposal that ARM secure enclaves could give cryptographic tamper-evidence for sensor provenance - to be raised with Alexander at ARM the next morning. The meeting closed on an active blocker: Andre has taken the leave bot down over a handover misunderstanding with Euclid, so nobody can apply for leave.

## Decisions

- [[selective-ingest-for-large-external-corpora]] — Ingest the PM/training corpus selectively, not wholesale (confidence: medium)
- [[internal-tool-handover-is-a-one-page-install-guide]] — Internal tool handover is a one-page install and config guide

## Action items

- [ ] @bonaventure-wong Ask Rosa and Euclid to prioritise the next-day Prime Radiant session (due: 2026-06-08)
  - Why: The AI Office session covers ingesting the team's meetings/transcripts, connecting Monday.com and scoping selective ingestion of their large file corpus - it needs the PM-side people to clear time.
  - Definition of done: Rosa and Euclid told directly and confirmed the session is a priority.
  - Depends / related: Depends on Rosa Wu, Euclid Wong and the AI Office pair running the session. Part of the Prime Radiant rollout to the PM team.
  - Owner reasoning: First-person commitment by Bonaventure on his own clean speaker label ('I'll tell Rosa and Euclid').
  - Parent task hint: Prime Radiant rollout - PM team enrolment
  - Dedupe search terms: Rosa, Euclid, Prime Radiant onboarding, prioritise session
  - Evidence: Bonaventure Wong: I'll tell Rosa and Euclid to prioritise it for tomorrow.
- [ ] @bonaventure-wong Raise sensor-provenance secure-enclave idea with Alexander at ARM and record it (due: 2026-06-09)
  - Why: Provenance is manually entered today. Hardware-rooted signing in ARM microcontrollers would let Janus guarantee the data chain to the sensor, and gives ARM a volume reason to ship it.
  - Definition of done: Idea put to Alexander, his feasibility and market read captured, recording in the vault.
  - Depends / related: Depends on Alexander at ARM. No NDA with ARM, so limit what is disclosed. Related to the BIM/sensor certification work for Keppel.
  - Owner reasoning: Direct delegation accepted: the AI Office voice raised the idea and asked Bonaventure to put it to Alexander, and Bonaventure confirmed he is seeing Alexander the next morning and called it a good idea. The assigner is uncertain only because two people share one Fireflies label.
  - Parent task hint: Sensor data provenance exploration
  - Dedupe search terms: ARM, secure enclave, sensor provenance, Alexander
  - Evidence: Jehad Altoutou: Every ARM chip has a secure enclave.
- [ ] @bonaventure-wong Resolve the leave-bot handover dispute with Euclid and Andre
  - Why: The bot is down so nobody can apply for leave. The real dispute is what an AI Office to IT/Ops handover must contain, and it is stalling everything the AI Office ships internally.
  - Definition of done: Euclid and Andre accept the one-page install/config handover and the leave bot is back online.
  - Depends / related: Depends on Euclid Wong, Andre (IT/Operations) and the AI Office writing the one-pager. Related to the handover policy decision taken in this meeting.
  - Owner reasoning: First-person commitment by Bonaventure ('I'll talk to them', 'And I'll tell them. Why is it taking so long?') on his own clean speaker label; he is also the only person senior to both parties in the dispute.
  - Parent task hint: Internal bot / leave bot rollout
  - Dedupe search terms: leave bot, handover, Euclid, Andre, install guide
  - Evidence: Bonaventure Wong: I think it's Euclid being over sensitive about it.

## 🎯 This week

- Jehad Altoutou / Michael Bruck (AI Office - shared speaker label): Once the backlog has finished ingesting, move Bonaventure's vault to stage two - connecting it to Monday.com task management and adding skills - probably after he is back from the Singapore office.
- Jehad Altoutou / Michael Bruck (AI Office - shared speaker label): Run the next day's session with the PM/training side covering three things: ingest their existing meetings and transcripts, connect Monday.com so projects can be driven through the AI and build project templates there, and work out how to extract the pertinent information from their large file directory without replicating it.
- Jehad Altoutou / Michael Bruck (AI Office - shared speaker label): Raise the internal branding and naming of the bot with Andrew on the 4pm call, since the current internal name collides with a Chinese carmaker's in-dash assistant. (raised by @bonaventure-wong)
- Jehad Altoutou / Michael Bruck (AI Office - shared speaker label): Test the Fireflies mobile app on a company Android handset to confirm whether the slow start-to-record behaviour is Android-specific, since the iOS app starts immediately. (raised by @bonaventure-wong)
- @bonaventure-wong Talk to Rosa about where Keppel's internal discussion stands on getting Janus across to contract, and whether the certification and training materials must be in place first.

## 🏔️ Long horizon

- Shape the certification product around certifying the client's own team to submit sensor and building data correctly - demonstrated by getting it right repeatedly against a worked example - rather than a one-off audit, so Janus becomes the auditor of the audit with continuing provenance. (owner: @bonaventure-wong; horizon: quarter)
- Replace the manual spreadsheet-based sensor register with phone or tablet capture - barcode scanning, GPS location, logged user - so data entry error is minimised and the provenance log is generated as a by-product. (owner: @bonaventure-wong; horizon: quarter)
- Move Janus upstream into the design and construction phase so IoT devices ship 'Janus enabled' and self-configure on delivery, instead of Janus retrofitting and hacking into existing building systems. (owner: @bonaventure-wong; horizon: year)
- Pursue a chip-level provenance play with ARM and the IoT silicon vendors - a signed, tamper-evident sensor identity shipped as a standard value-add - with Singapore potentially acting as the regulatory lever that forces manufacturers to adopt it. (horizon: year)
- Continue the Prime Radiant rollout beyond the CEO: the PM/training side and Andrew are next, and each cohort needs a different ingestion approach rather than a repeat of the CEO enrolment. (horizon: quarter)

## Findings

- Bonaventure's Prime Radiant vault ingests in scheduled batches twice a day - noon and 5pm on the machine's local clock, which follows him between time zones - and deliberately spreads a large backlog over roughly a week so the LLM does not run out of tokens. A lint pass checking for orphans and broken links runs every 10 files ingested, and anything the system cannot resolve is written into the questions/ folder.
- Fireflies ingestion into the vault is scoped to meetings Bonaventure himself attends and that already have Fireflies notes - including company-wide sessions such as the Town Hall - not to everyone's meetings. Markdown from other chat tools and raw Plaud transcripts can be added by dropping them into the vault inbox for the next scheduled ingest, after which the original copy can safely be deleted.
- An AI assistant with the Google Calendar connector can only move events the user organises. Bonaventure's request to reshuffle his 8-14 June calendar into Singapore hours partly failed: the Town Hall, organised by Andre, could not be moved, so the shifted meetings overlapped it. The assistant did report the refusal and drafted an email to the organiser, and the supported mechanism is to respond to the event - which notifies the organiser - rather than to update it. (stated by @bonaventure-wong)
- Claude Cowork is sandboxed and holds project knowledge as directories on disk rather than uploads inside the app, so the vault is attached by adding its folder to the path. Driving applications through the browser extension is unreliable - it works from screenshots and guesses where to click - so MCP connectors should be used instead. Claude Code has full machine access and was used for the vault enrolment because it can run shell commands and install dependencies; Cowork does not run on mobile.
- In the Keppel engagement Janus converts the client's building plans into the 3D/BIM model itself; the client side only connects existing EMS sensors, since no new sensors are being installed - they sit on a Japanese building-management system transcribed as 'Abzil'/'Asvil' (most likely Azbil). The system is already up and running in that building, so what Keppel is buying next is the certification, the training and the manual around it. (confidence: medium)
- Sensor provenance today is entirely manual: a person enters what the device is and which room it sits in, and the certification exists to make that human entry trustworthy. In the earlier Schneider-system work, data was pulled from the building system and retyped by hand into a spreadsheet, which is the failure mode the certification and any future tamper-evidence layer are meant to close.
- Connecting Obsidian on mobile to the desktop vault requires a paid Obsidian Sync subscription plus a separate vault key, and the Android build has no web clipper and no graph rendering. Bonaventure dropped the idea after hearing the setup cost.
- The Fireflies Android app takes a long time to start recording - it sits loading as if waiting for a server connection - while the iOS app opens and offers live notes immediately. No newer Android version was available to explain it. (stated by @bonaventure-wong; confidence: medium)
- The internal name used for the Janus bot clashes with 'Nomi', the in-dash assistant shipped by a Chinese car manufacturer, and internal branding for the Janus Digital brain needs rework. (confidence: medium)

## Open questions

- Which of the two voices sharing the 'Jehad Altoutou' Fireflies label said what - Jehad Altoutou or Michael Bruck?
- Is anyone in the market already offering tamper-evident, cryptographically signed sensor identity for IoT devices? (raised by @bonaventure-wong)
- Do low-end ARM microcontrollers include a secure enclave, and is that IP licensed to the vendors who actually make IoT chips such as Broadcom or MediaTek?
- Does Keppel require the certification, training materials and delivery method to be in place before it moves to a turnkey contract? (raised by @bonaventure-wong)
- How should Janus price and assign responsibility when a client cannot supply the required building and sensor data - internally or through an external party? (raised by @bonaventure-wong)

## Blockers

- Nobody in the company can apply for leave because Andre has taken the leave bot down, pending a handover disagreement between Andre and Euclid over who owns installing and supporting it. (owner: @bonaventure-wong)

## Tool mentions

- [[fireflies]] — meeting capture feeding the vault; Android app slow to start recording
- [[claude-cowork]] — sandboxed workspace where the vault is attached as a directory
- [[claude-code]] — used to run the vault enrolment because it can execute shell commands
- [[obsidian]] — vault front end; mobile sync needs a paid subscription and vault key
- [[monday-com]] — stage two of the rollout - task management plus project templates
- [[google-calendar]] — MCP connector used to reshuffle the Singapore travel week
- [[plaud]] — raw transcripts dropped into the vault inbox for ingest
- [[gmail]] — connector that would send the drafted note to the Town Hall organiser
- [[arm]] — secure enclave in low-end chips proposed as the root of sensor provenance
- [[azbil]] — Japanese building-management vendor whose existing sensors Keppel uses (transcribed 'Abyssal'/'Abzil'/'Asvil')
- [[schneider-electric]] — prior building system where data was retyped by hand into a spreadsheet

## Topics

- prime-radiant-onboarding
- knowledge-graph-ingest
- claude-cowork
- calendar-automation
- keppel-certification
- bim-digital-twin
- sensor-provenance
- leave-bot-handover

## Related

- Project: [[prime-radiant]] — state of the CEO vault and its rollout was the first half of the meeting
- Vendor: [[keppel]] — prospective certification client; delivery split and contract sequencing discussed at length
- Vendor: [[arm]] — proposed partner for hardware-rooted sensor provenance
- Concept: [[data-provenance]] — central theme - manual entry today, certification as the current control, signed device identity as the target
- Person: [[rosa-wu]] — named as holding the Keppel priorities and the internal contract discussion
- Person: [[lysander-liu]] — named alongside Rosa as knowing the delivery priorities
- Person: [[euclid-wong]] — named in the leave-bot handover disagreement and in the prioritisation ask

## Related meetings

- follow-up: [[2026-06-01-ai-native-ceo]] — the leave-bot blocker was described as raised 'last week' in this series and that meeting was preempted; slug derived from the weekly cadence, not stated verbatim

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Jehad Altoutou: Fireflies gives this name to more than one voice; currently `jehad-altoutou`. Email matches the person page; Fireflies gives this name to more than one speaker id, so statements on those voices are unattributed.
- Michael Bruck: inferred from context; currently `michael-bruck`. Email michaelb@janusd.com is on no person page; michael-bruck is the parser's choice.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KT080DKD04SW4S0PGRM93GJ0)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.5
- Rationale: The digest content itself is accurate: every decision, action item, finding, question and quote I spot-checked matches the raw transcript (00:04-54:57 read in full). The defect is duplicate suppression, not fidelity: this is the second of two independent Fireflies recordings of the same 2026-06-08 AI Native-CEO session (this file: 01KT080DKD04SW4S0PGRM93GJ0, 56min; canonical sibling sources/meetings/2026-06-08-ai-native-ceo.md: 01KTK6B7EM4SCPZ5874R8DN7X8, 45min), and the applier has already materialized a parallel decision page, a parallel lesson page, and five parallel question pages that each duplicate an existing page created from the sibling recording. None of that duplication was caught before landing in the vault.
- Transcript coverage: full
- Applied:
  - linked decisions/internal-tool-handover-one-pager-standard.md to sources/meetings/2026-06-08-ai-native-ceo-m93gj0.md
  - linked lessons/agent-actions-bounded-by-platform-permissions.md to sources/meetings/2026-06-08-ai-native-ceo-m93gj0.md
  - linked questions/do-the-low-end-arm-microcontrollers-used-in-sensors-actually-include-a-s.md to sources/meetings/2026-06-08-ai-native-ceo-m93gj0.md
  - linked questions/is-anyone-in-the-market-already-building-tamper-proof-provenance-signing.md to sources/meetings/2026-06-08-ai-native-ceo-m93gj0.md
  - linked questions/who-actually-spoke-the-dubai-side-contributions-in-this-recording-jehad.md to sources/meetings/2026-06-08-ai-native-ceo-m93gj0.md
  - linked questions/does-keppel-want-certification-and-provenance-in-place-before-moving-to.md to sources/meetings/2026-06-08-ai-native-ceo-m93gj0.md
  - linked questions/who-should-deliver-the-blueprint-and-sensor-data-to-janus-an-internal-te.md to sources/meetings/2026-06-08-ai-native-ceo-m93gj0.md
- Recommended knowledge updates:
  - link_only: decisions/internal-tool-handover-one-pager-standard (0.95)
  - archive_noise: decisions/internal-tool-handover-is-a-one-page-install-guide (0.95)
  - enrich_existing: projects/lucena-onboarding (0.75)
  - link_only: lessons/agent-actions-bounded-by-platform-permissions (0.95)
  - archive_noise: lessons/calendar-agents-cannot-move-meetings-you-do-not-own (0.9)
  - link_only: questions/do-the-low-end-arm-microcontrollers-used-in-sensors-actually-include-a-s (0.9)
  - archive_noise: questions/do-low-end-arm-microcontrollers-include-a-secure-enclave-and-is-that-ip (0.9)
  - link_only: questions/is-anyone-in-the-market-already-building-tamper-proof-provenance-signing (0.9)
  - archive_noise: questions/is-anyone-in-the-market-already-offering-tamper-evident-cryptographicall (0.9)
  - link_only: questions/who-actually-spoke-the-dubai-side-contributions-in-this-recording-jehad (0.9)
  - archive_noise: questions/which-of-the-two-voices-sharing-the-jehad-altoutou-fireflies-label-said (0.9)
  - link_only: questions/does-keppel-want-certification-and-provenance-in-place-before-moving-to (0.9)
- Review required:
  - person_merge: people/andrew-soane.md - The sibling meeting page sources/meetings/2026-06-08-ai-native-ceo.md links '[[andrew-soane]]' (CMO, brand/marketing owner) as 'town hall organiser blocking the calendar reschedule, installed the leave bot and took it down; referred to as Andre.' Nothing in either transcript ties Andrew Soane's known role (marketing/brand) to Town Hall organising, leave-bot installs or IT/Ops handovers, and andrew-soane.md's own confidence is 'low'. This looks like the same guest-vs-CMO misfile pattern flagged in issue #87. This meeting's own digest correctly leaves 'Andre'/'Andrew' unbound throughout (blocker owner, Town Hall organiser, 4pm branding call) and must not be merged into andrew-soane.md; a curator should re-examine and likely unlink the sibling page's binding too.
  - topic_merge: decisions/leave-bot-one-pager-handover.md - Pre-existing third decision page for the same 'one-page install/config handover' ruling, sourced from the sibling recording, not created by this digest. Combined with decisions/internal-tool-handover-one-pager-standard.md and this meeting's decisions/internal-tool-handover-is-a-one-page-install-guide.md (see page_actions), there are now three pages for one decision; a curator should consolidate all three, not just the pair this manifest can address.
  - ambiguous_source: sources/meetings/2026-06-08-ai-native-ceo-m93gj0.md - This file and sources/meetings/2026-06-08-ai-native-ceo.md are two independent Fireflies recordings (01KT080DKD04SW4S0PGRM93GJ0 vs 01KTK6B7EM4SCPZ5874R8DN7X8) of the same real-world 2026-06-08 session, each parsed and applied as if a distinct meeting. This has now produced duplicate decision, lesson and question pages on both sides (see duplicate_checks/page_actions here, and the sibling meeting's own prior QA manifest 2026-06-08-ai-native-ceo.json which found the same pattern from its side). Recommend a pipeline-level fix - recording-level dedup keyed on date+attendees before parsing - rather than relying on per-meeting QA passes to catch every pair after the fact.
