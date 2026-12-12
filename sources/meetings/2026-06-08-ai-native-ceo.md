---
type: source
source_type: meeting
title: CEO AI-Native Onboarding and Keppel Provenance
slug: 2026-06-08-ai-native-ceo
created: 2026-06-08
captured_by: bonaventure-wong
attendees: [bonaventure-wong, michael-bruck, jehad-altoutou]
duration_min: 45
fireflies_id: 01KTK6B7EM4SCPZ5874R8DN7X8
alternate_fireflies_ids: [01KT080DKD04SW4S0PGRM93GJ0]
merged_recordings_section: [01KT080DKD04SW4S0PGRM93GJ0]
audience: department
departments: [ai-office, office-of-ceo]
dept_scope: [ai-office, office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-27T13:17:26Z"
parser_version: 6
summary: "Bonaventure Wong ran a follow-up onboarding session with the AI Office (Jehad Altoutou, with Michael Bruck present on the Dubai side) covering how his Prime Radiant vault now works day to day: markdown dropped into inbox is picked up by the twice-daily ingest, every ten files triggers a lint for orp"
topics: [prime-radiant-onboarding, vault-ingest-and-lint, cowork-vs-code, calendar-mcp-permissions, keppel-certification, sensor-provenance, arm-secure-enclave, lucena-onboarding, leave-bot-handover]
decisions: [janus-builds-client-bim-model-in-house, internal-tool-handover-one-pager-standard]
action_items_count: 5
confidence_overall: high
original_title: AI Native - CEO
meeting_qa_blocked_count: 5
meeting_qa_score: 0.72
meeting_qa_status: awaiting-curator
meeting_qa_blocked_on: "ambiguous_source, other, topic_merge"
meeting_qa_at: 2026-11-07T08:32:10Z
meeting_qa_version: 1
people_review: pending
related: [ai-native, keppel, prime-radiant]
---

# CEO AI-Native Onboarding and Keppel Provenance

**Date:** 2026-06-08
**Attendees:** [[bonaventure-wong]], [[michael-bruck]], [[jehad-altoutou]]
**Duration:** 45 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KTK6B7EM4SCPZ5874R8DN7X8)

---

## Summary

Bonaventure Wong ran a follow-up onboarding session with the AI Office (Jehad Altoutou, with Michael Bruck present on the Dubai side) covering how his Prime Radiant vault now works day to day: markdown dropped into inbox is picked up by the twice-daily ingest, every ten files triggers a lint for orphans and broken links, and items the system cannot resolve accumulate in the questions folder, so the original Claude or Gemini chat threads can safely be deleted once ingested. Jehad drew the Chat / Cowork / Code distinction - Cowork keeps project knowledge in a filesystem directory and is sandboxed, Code has full terminal access and was what the enrollment was run through - and warned that driving apps through the Chrome browser extension is unreliable (screenshots and guessed clicks) compared with going through an MCP connector. The concrete failure Bonaventure hit while shifting his Singapore-trip week to Singapore hours was not a model failure: Google Calendar only lets the organizer update an event, so the town hall organized by Andrew stayed put and the rescheduled blocks overlapped it; the supported workaround is to have Claude respond to the event, which notifies the organizer, and Bonaventure had a note to Andrew drafted but had not settled whether to move the town hall or rearrange around it. The second half was Keppel strategy: Keppel has already passed BIM, so the engagement is really certification on the platform over their existing Azbil EMS sensors, with Janus building the 3D/BIM model from client-supplied 2D/3D/4D material while the client side only connects sensors - which makes the near-term deliverable certifying the client's external team to submit sensor data correctly ('If they do it correctly three times, you're now certified'). Both agreed provenance today is manually keyed spreadsheets, the Rixos and Schneider precedent of retyping values by hand, and that the target is tablet/barcode/GPS capture producing an auditable log, with Jehad proposing a longer-horizon ARM secure-enclave signing layer so a sensor can be cryptographically proven untampered; Bonaventure will probe that with Alexander at ARM the next morning and record the call, with the caveat that no NDA is in place. Operationally Bonaventure committed to pushing Rosa and Euclid to prioritize Lysander's Lucena work, Jehad owns tomorrow's Lucena onboarding across three workstreams (ingesting their meetings, Monday.com project templates, and a selective approach to their very large file directory), the leave bot is currently down after Andrew took it offline pending a handover dispute with Euclid that Bonaventure will settle with a one-page install/config sheet, and Jehad flagged that the internal bot name 'Nomi' now collides with a Chinese carmaker's in-dash assistant. Provenance: re-parsed at parser_version 5 from the fuller Fireflies recording 01KTK6B7EM4SCPZ5874R8DN7X8; the earlier parser_version 3 digest of this same session was produced from a different recording, 01KT080DKD04SW4S0PGRM93GJ0.

## Decisions

- [[janus-builds-client-bim-model-in-house]] — Janus builds the client BIM/3D model; the client only connects sensors
- [[internal-tool-handover-one-pager-standard]] — Internal tool handovers are a one-page install and configuration sheet

## Action items

- [ ] @bonaventure-wong Tell Rosa and Euclid to prioritise Lysander's Lucena ingest work (due: 2026-06-09)
  - Why: Jehad plans to run the Lucena onboarding tomorrow and needs Lysander's stream resourced; Bonaventure agreed to apply the priority nudge himself.
  - Definition of done: Rosa and Euclid have been told directly and Lysander's Lucena work is on the schedule for 9 June 2026.
  - Depends / related: Depends on Rosa Wu, Euclid Wong and Lysander Liu; related to the Lucena onboarding workstream.
  - Owner reasoning: First-person commitment by Bonaventure in the same sentence that names Rosa and Euclid as the people he will push.
  - Parent task hint: Lucena onboarding
  - Related existing tasks: Lucena onboarding
  - Dedupe search terms: Lucena, Lysander, Rosa, ingest, prioritise
  - Evidence: So I, I just want to make sure Lizenders, you know, I'll tell Rosa and Euclid to prioritise it
- [ ] @bonaventure-wong Settle the leave-bot handover dispute with Andrew and Euclid (raised by @jehad-altoutou)
  - Why: The leave bot is down so nobody can apply for leave; the cause is a handover misunderstanding between Euclid and Andrew rather than a defect.
  - Definition of done: Leave bot restored and Euclid has accepted the one-page install/config sheet as the handover.
  - Depends / related: Depends on Andrew Soane and Euclid Wong; related to the AI Office internal-tools handover standard.
  - Owner reasoning: Jehad raised it as a blocker he wanted escalated; Bonaventure committed in the first person and later repeated that he would ask why it is taking so long.
  - Parent task hint: Leave bot handover
  - Related existing tasks: Leave bot handover
  - Dedupe search terms: leave bot, handover, Euclid, Andrew, leave application
  - Evidence: And I'll tell them. Why is it taking so long?
- [ ] @jehad-altoutou Write the one-page leave-bot install and configuration handover sheet (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Bonaventure set a one-page install/config sheet as the accepted handover bar for internally built tools; this is the artefact that closes the leave-bot dispute.
  - Definition of done: One-page install and configuration document written and delivered to Euclid / IT-Ops.
  - Depends / related: Depends on Euclid Wong accepting it; related to the leave-bot outage blocker and the internal-tool handover standard.
  - Owner reasoning: Bonaventure addressed the instruction to the AI Office side of the call ('give them ... one pager', 'that's your handover'); Jehad is the AI Office lead on the call and said 'we'll figure it out', but no individual was named explicitly.
  - Parent task hint: Leave bot handover
  - Related existing tasks: Leave bot handover
  - Dedupe search terms: leave bot, one pager, install, configuration, handover
  - Evidence: Just give them whatever it is, one pager of how to install it on it and how to configure it
- [ ] @bonaventure-wong Probe ARM secure-enclave sensor signing with Alexander and record the call (due: 2026-06-09; raised by @jehad-altoutou)
  - Why: Provenance is manually entered today; a chip-level signature would let Janus guarantee the data source back to the sensor, and ARM would sell more chips by making it a standard value-add.
  - Definition of done: Recorded conversation with Alexander covering whether low-end ARM MCUs carry a secure enclave and whether anyone already ships tamper-proof sensor signing.
  - Depends / related: Depends on Alexander at ARM; note there is no NDA in place, so parts may be off limits. Related to the sensor data provenance long-horizon theme and the Keppel certification work.
  - Owner reasoning: Direct delegation: Jehad spent the segment building the idea and closed with 'have a chat with him. Don't forget to record it', and Bonaventure is the one already scheduled to see Alexander tomorrow morning.
  - Parent task hint: Sensor data provenance
  - Dedupe search terms: ARM, secure enclave, Alexander, sensor provenance, tamper
  - Evidence: Don't forget to record it.
- [ ] @jehad-altoutou Define a selective ingest approach for Lucena's file directory (due: 2026-06-09)
  - Why: Lucena's corpus is a massive directory indexed by a spreadsheet; replicating it into the knowledge base is wasteful, and the same material feeds the training workstream.
  - Definition of done: Documented rule for what gets ingested versus referenced, fitted to Lucena's own process.
  - Depends / related: Depends on access to Lucena's directory and index spreadsheet; related to the Monday.com template build and the meeting/transcript ingest for Lucena.
  - Owner reasoning: First-person commitment; Jehad is running the Lucena onboarding and stated he wants to accomplish this tomorrow.
  - Parent task hint: Lucena onboarding
  - Related existing tasks: Lucena onboarding
  - Dedupe search terms: Lucena, selective ingest, index spreadsheet, knowledge base, directory
  - Evidence: we need to first understand what is that structure because there's a lot of files in there

## 🎯 This week

- @jehad-altoutou Run the Lucena onboarding tomorrow across three workstreams: ingest their existing meeting recordings and transcripts, connect Monday.com so projects can be driven through the AI, and work out selective ingest of their large knowledge base.
- @jehad-altoutou Meet Simon tomorrow to go through the material he sent and get his latest update.
- @Jehad Altoutou and Michael Bruck Hold the 4pm call with Andrew the same day. (raised by @jehad-altoutou)
- @team Hold the deliverables discussion that was preempted last week, covering everything Janus will hand over to the client. (raised by @jehad-altoutou)
- @bonaventure-wong Decide whether to ask Andrew to move the town hall earlier or to rearrange the Singapore-week meetings around it, then send the drafted note - the concern is a flood of reschedule notifications to existing invitees.
- @bonaventure-wong Have a conversation with Rosa about where Keppel's internal discussion stands on moving to a turnkey contract, and whether certification and provenance need to be in place before that proposal.
- @team Scope the certification work to the BIM/digital-twin phase first rather than attempting the whole product, with Rosa and Lysander setting the priority order. (raised by @bonaventure-wong)

## 🏔️ Long horizon

- Replace manual spreadsheet entry of sensor data with tablet-based capture using barcodes and phone GPS/user metadata, so that placement is validated by technology and every entry produces an auditable provenance log. (owner: @bonaventure-wong; horizon: quarter)
- Pursue a hardware/software signing layer on ARM secure enclaves so each sensor is cryptographically the canonical device and any tampering, movement or reconfiguration is detectable - ARM and the MCU manufacturers supply the silicon, Janus supplies the application. (owner: @jehad-altoutou; horizon: year)
- Get Janus baked into building design and construction so IoT devices ship 'Janus enabled / Janus compatible' and self-configure, instead of Janus retrofitting and hacking connections in after the fact. (owner: @bonaventure-wong; horizon: year)
- Use Singapore as a public-private proof point where provenance is mandated, then use that demand to push IoT manufacturers - via ARM - to build provenance in as a standard value-add. (owner: @bonaventure-wong; horizon: year)
- Evolve the certification product from a one-time hardware audit into continuous provenance-based auditing, positioning Janus as the auditor of the audit. (owner: @bonaventure-wong)
- Certify the client's external data-entry team by demonstrated competence - they are shown an example and are certified once they submit the sensor spreadsheet correctly three times. (owner: @bonaventure-wong; horizon: weeks)

## Findings

- The vault ingest runs twice a day and pulls in any markdown dropped into inbox, analysing it, filing it and building the links automatically; once ingested, the original Claude or Gemini chat thread that produced the summary can safely be deleted. (stated by @jehad-altoutou)
- Every ten ingested files trigger a lint that checks for orphans and broken links, and anything the system cannot resolve is written into the questions folder; minor questions can be ignored and important ones are escalated as they age, with no interactive prompt - you either look in the folder or ask the assistant whether any major questions are pending. (stated by @jehad-altoutou)
- Google Calendar's permission model, not the assistant, is what limited the Singapore-trip reschedule: Claude can only update events the user organises, but it can respond to an event the user was invited to and that response notifies the organiser. Because Andrew organises the town hall, it stayed put and the rescheduled blocks overlapped it - the assistant reported this and the message went unread. (stated by @jehad-altoutou)
- Driving applications through the Claude Chrome extension works by screenshotting and guessing where to click and is still clumsy; MCP connectors that go through the vendor API are the reliable path for actions. (stated by @jehad-altoutou)
- Cowork stores project knowledge in a filesystem directory rather than uploaded into the app, is sandboxed, and can be extended with MCPs and a browser extension; Code has full access to the machine's terminal (which is why enrollment was run through it) but still asks before acting, and it is more generous with parallel agents. Cowork does not run on mobile. (stated by @jehad-altoutou)
- Keppel has already passed the BIM stage, so the engagement is certification on the platform rather than model delivery, and it runs on their existing EMS sensors (Azbil) rather than newly installed Janus hardware - unlike the Rixos work where a team physically installed sensors in cabinets. (stated by @bonaventure-wong; confidence: medium)
- Sensor provenance today is entirely manual: a large spreadsheet with a row per sensor carrying name, location and address. At Rixos it was built by hand, and with the Schneider system someone pulled values out of the vendor system and retyped them into a spreadsheet in a back room. (stated by @jehad-altoutou)
- ARM sells IP rather than finished chips at the low end, so whether a sensor's microcontroller carries a secure enclave depends on what Broadcom, MediaTek or Qualcomm actually implement; RISC-V is rising in China specifically to avoid ARM royalties, which limits the reach of any ARM-based provenance standard. (stated by @jehad-altoutou; confidence: medium)
- Alexander at ARM is not senior management; his specialty is how AI can provision devices more automatically, and there is no NDA in place with him, so some of what Janus would want to ask may be off limits. (stated by @jehad-altoutou)
- Connecting Obsidian on mobile to the desktop vault requires a paid Obsidian Sync subscription, an Obsidian account and a separately created vault key (not the password), and the existing vault must be reused rather than a new one created; the Android app also lacks the web clipper and the desktop-only image features, so it is effectively read-only. (stated by @jehad-altoutou)
- The internal bot name 'Nomi' now collides with a Chinese car manufacturer's in-dash assistant of the same name, and Bonaventure does not want the association; no replacement name was agreed, with 'Jane' and 'Janus digital brain' floated in passing. (stated by @jehad-altoutou; confidence: medium)

## Open questions

- How should Lucena's large file directory be ingested selectively so the knowledge base captures the pertinent information without replicating every file? (raised by @jehad-altoutou)
- Does Keppel want certification and provenance in place before moving to a turnkey contract, or as part of that proposal? (raised by @bonaventure-wong)
- Is anyone in the market already building tamper-proof provenance signing into IoT sensors? (raised by @bonaventure-wong)
- Who should deliver the blueprint and sensor data to Janus - an internal team or an external party - and how is that work priced? (raised by @bonaventure-wong)
- Do the low-end ARM microcontrollers used in sensors actually include a secure enclave, and is that IP present in the parts Broadcom, MediaTek or Qualcomm ship? (raised by @jehad-altoutou)
- What should the internal assistant and bot family be renamed to, given that 'Nomi' collides with a Chinese carmaker's in-dash assistant? (raised by @jehad-altoutou)
- Who actually spoke the Dubai-side contributions in this recording - Jehad Altoutou or Michael Bruck? (raised by @bonaventure-wong)

## Blockers

- Andrew has taken the leave bot offline, so nobody in the company can apply for leave, pending resolution of the handover misunderstanding involving Euclid. (blocks: leave-bot-handover; owner: @bonaventure-wong)

## Tool mentions

- [[claude-cowork]] — sandboxed working surface over vault directories; recommended for day-to-day analysis
- [[claude-code]] — full machine access; used to run the vault enrollment
- [[obsidian]] — vault editor; mobile sync needs a paid subscription and a vault key
- [[monday-com]] — Lucena wants project templates built in Monday and connected so projects can be driven through the AI
- [[arm]] — proposed secure-enclave signing partner for sensor provenance; licenses IP rather than selling low-end chips
- [[azbil]] — existing EMS at the Keppel building whose sensors are reused rather than replaced
- [[broadcom]] — named as the supplier of the actual microcontrollers inside IoT devices
- [[risc-v]] — rising Chinese alternative to ARM that would sit outside an ARM-based provenance standard
- [[schneider-electric]] — prior building system where sensor values were manually retyped into a spreadsheet

## Topics

- prime-radiant-onboarding
- vault-ingest-and-lint
- cowork-vs-code
- calendar-mcp-permissions
- keppel-certification
- sensor-provenance
- arm-secure-enclave
- lucena-onboarding
- leave-bot-handover

## Also in the second recording

_Added by janus-brain from the parser's copy "AI Native - CEO" of this meeting, merged into this page on 12 Dec 2026._

- **Decisions:** [[selective-ingest-for-large-external-corpora|Ingest the PM/training corpus selectively, not wholesale]], [[internal-tool-handover-is-a-one-page-install-guide|Internal tool handover is a one-page install and config guide]]
- **Finding:** The Fireflies Android app takes a long time to start recording - it sits loading as if waiting for a server connection - while the iOS app opens and offers live notes immediately. No newer Android version was available to explain it. (stated by @bonaventure-wong; confidence: medium)

## Related

- Project: [[prime-radiant]] — the vault being onboarded; ingest, lint, questions folder and Cowork/Code usage occupied the first half of the meeting
- Project: [[keppel-bim-certification]] — primary strategy subject; certification scope, BIM ownership and sensor provenance
- Project: [[lucena-onboarding]] — next client enrollment; three workstreams planned for the following day
- Concept candidate: Sensor Data Provenance — recurring theme from manual spreadsheets to barcode/GPS capture to chip-level signing
- Vendor: [[keppel]] — client already live on the platform and asking what certification it receives
- Vendor: [[lucena]] — client whose large file directory and Monday templates are being onboarded
- Vendor: [[arm]] — potential secure-enclave provenance partner via Alexander
- Vendor: [[azbil]] — existing EMS vendor at the Keppel building
- Person: [[andrew-soane]] — town hall organiser blocking the calendar reschedule, installed the leave bot and took it down; referred to as Andre
- Person: [[euclid-wong]] — other party in the leave-bot handover misunderstanding; also to be pushed on Lucena priority
- Person: [[rosa-wu]] — owns the Keppel relationship and the internal turnkey-contract discussion
- Person: [[lysander-liu]] — owns the Lucena/Keppel priority work Bonaventure agreed to escalate
- Person: [[alexander-arm]] — ARM contact meeting Bonaventure the next morning; specialises in AI-driven device provisioning, no NDA in place
- Person: [[simon-tarskih]] — referred to only as Simon; Jehad is meeting him the next day to review material he sent - identity inferred, not confirmed in the transcript

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KTK6B7EM4SCPZ5874R8DN7X8)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.72
- Rationale: The v5 digest itself (re-parsed from the fuller recording 01KTK6B7EM4SCPZ5874R8DN7X8) is excellent and every spot-checked quote and timestamp matches the raw transcript exactly, including the BIM-ownership decision, the leave-bot one-pager ruling, the 'certified after three correct submissions' mechanism, and the Nomi naming collision. The deliberate drops (Monday.com deferral, noon/5pm times, Fireflies Android thread) are correctly not carried forward per the recording that actually supports them. The defect is not in the digest content but in how it landed in the vault: it was materialized as a NEW sibling file (sources/meetings/2026-06-08-ai-native-ceo-4r8dn7x8.md) instead of replacing the canonical sources/meetings/2026-06-08-ai-native-ceo.md, even though the digest's own coverage_notes state the intent was to hold canonical_slug at 'ai-native-ceo' precisely to avoid breaking backlinks. The canonical meeting file on disk is still the stale parser_version 3 content. This produced two live decision-page duplicate pairs and confirms a second instance (beyond the Wayne Ang meeting) of the hashed-slug lesson-duplication bug.
- Transcript coverage: full
- Applied:
  - linked questions/who-actually-spoke-the-dubai-side-contributions-in-this-recording-jehad.md to sources/meetings/2026-06-08-ai-native-ceo.md
- Recommended knowledge updates:
  - link_only: questions/who-actually-spoke-the-dubai-side-contributions-in-this-recording-jehad (0.9)
- Review required:
  - ambiguous_source: sources/meetings/2026-06-08-ai-native-ceo.md vs sources/meetings/2026-06-08-ai-native-ceo-4r8dn7x8.md - HIGH SEVERITY: two source meeting files now exist for the same real-world meeting (same date, same three attendees, same session), split by which of two Fireflies recordings (01KT080DKD04SW4S0PGRM93GJ0 old vs 01KTK6B7EM4SCPZ5874R8DN7X8 new/fuller) fed the parse. The canonical file (2026-06-08-ai-native-ceo.md) still carries stale parser_version 3 frontmatter and content; the fuller, better v5 parse was written to a sibling file with a fireflies-id-derived slug suffix instead of replacing the canonical page, contradicting the v5 digest's own stated intent ('canonical_slug is deliberately held at the existing ai-native-ceo so the canonical page and its backlinks are not broken by a rename'). Needs a human or maintenance pass to pick one canonical slug (recommend keeping the un-suffixed '2026-06-08-ai-native-ceo' and moving the v5 content into it, since that is the slug the digest itself declares canonical), then repoint every page currently sourced to '2026-06-08-ai-native-ceo-4r8dn7x8' (decisions, the lesson, questions, projects, vendor/person stubs) to the canonical slug, and retire the duplicate file (the old v3 content is already safely preserved at _archive/superseded-meeting-parses/2026-06-08-ai-native-ceo-parser-v3-20260927.md).
  - other: decisions/defer-monday-integration.md - This v3-only decision has no counterpart in the v5 digest of the fuller recording - the v5 digest's own missing_or_uncertain notes state 'the v3 decision to defer the Monday.com integration until after Bonaventure's return does not appear anywhere in this recording.' Per the task's own guidance this drop is likely correct (not evidenced in the better recording), but the decision page is still live in decisions/ with status: resolved, sourced only to the now-superseded meeting slug. Needs a human to confirm whether it happened in some other, undocumented moment (e.g. off-recording) or should be marked superseded/retracted rather than left as an unqualified resolved decision.
  - topic_merge: decisions/keppel-builds-3d-model-internally.md + decisions/janus-builds-client-bim-model-in-house.md - Duplicate decision pair caused by the sibling-meeting-file problem above; see duplicate_checks. Needs merging into a single canonical decision page once the meeting-file duplication is resolved.
  - topic_merge: decisions/leave-bot-one-pager-handover.md + decisions/internal-tool-handover-one-pager-standard.md - Duplicate decision pair caused by the sibling-meeting-file problem above; see duplicate_checks. Needs merging into a single canonical decision page once the meeting-file duplication is resolved.
  - topic_merge: lessons/agent-actions-bounded-by-platform-permissions.md + lessons/agent-actions-bounded-by-platform-permissions-299377.md - Byte-identical lesson pages differing only by a hashed slug suffix, both sourced from the same meeting. Same pipeline defect pattern flagged in the companion Wayne Ang manifest (lessons/domain-translator-between-engineering-and-capital + -f571a6); worth fixing as one systemic bug rather than two one-off merges. A broader vault sweep for other '<slug>-<6-hex>' duplicate pairs is also worth a maintenance pass - one more instance (questions/what-procedure-will-keppel-s-legal-group-require-to-transfer-the-existin.md + -f96989) was noticed in passing while checking Keppel question pages, unrelated to either of these two meetings.

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- Michael Bruck: not confirmed by the transcript (inferred surname 'bruck' is never said in the transcript); candidates: `michael-bickford`, `michael-bidford`, `michael-bigfoot`, `michael-bruck`, `michael-dxb-office`, `michael-long`, `michael-ray-gray`, `michael-redrey`, `michael-riadi`, `michael-riady`, `michael-riyadi`, `michael-yadi`.
