---
type: source
source_type: meeting
title: AI Native - CEO
slug: 2026-06-08-ai-native-ceo
created: 2026-06-08
captured_by: bonaventure-wong
attendees: [bonaventure-wong, michael-bruck, jehad-altoutou]
duration_min: 56
fireflies_id: 01KT080DKD04SW4S0PGRM93GJ0
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-06-08T21:13:54Z"
parser_version: 3
summary: "Working session between Bonaventure Wong and the Janus AI team (Jehad Altoutou, with Michael on the Dubai side) on Bonaventure's onboarding to the Prime Radiant knowledge-graph system ahead of his Singapore trip"
topics: [prime-radiant-onboarding, knowledge-graph-ingest, keppel-bim-certification, sensor-provenance, arm-secure-enclave, lucena, leave-bot-handover, monday-com]
decisions: [2026-06-08-defer-monday-integration, 2026-06-08-keppel-builds-3d-model-internally, 2026-06-08-leave-bot-one-pager-handover]
action_items_count: 4
confidence_overall: high
---

# AI Native - CEO

**Date:** 2026-06-08
**Attendees:** [[bonaventure-wong]], [[michael-bruck]], [[jehad-altoutou]]
**Duration:** 56 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KT080DKD04SW4S0PGRM93GJ0)

---

## Summary

Working session between Bonaventure Wong and the Janus AI team (Jehad Altoutou, with Michael on the Dubai side) on Bonaventure's onboarding to the Prime Radiant knowledge-graph system ahead of his Singapore trip. The team explained how the vault ingests files twice daily (noon and 5pm), how Fireflies meetings and Plaud/markdown dropped into inbox get pulled in, the Questions/lint mechanism, and the differences between Chat, Cowork (sandboxed) and Code (full access) for working against the vault; stage two will plug Bonaventure into Monday.com task management and skills after he returns. Much of the meeting was a strategy discussion on the Keppel BIM/digital-twin certification: Janus builds the 3D model from client-supplied 2D/3D/4D plans, the client connects existing sensors (Azbil EMS), and the near-term goal is certifying the client's external team to enter sensor provenance data correctly. A recurring theme was data provenance — moving from manual sensor entry toward barcode/GPS-logged capture and, longer term, a hardware-software signing scheme on ARM secure enclaves so sensors can be guaranteed untampered. Bonaventure agreed to push Rosa, Euclid and Lysander to prioritize the Lucena ingest and to resolve a leave-bot handover dispute with Andre and Euclid. The ARM idea will be probed with Alexander in a meeting the next morning.

## Decisions

- [[2026-06-08-defer-monday-integration]] — Defer Monday.com integration to after Bonaventure returns
- [[2026-06-08-keppel-builds-3d-model-internally]] — Janus builds the Keppel 3D/BIM model; client only connects existing sensors
- [[2026-06-08-leave-bot-one-pager-handover]] — Resolve leave-bot dispute with a one-page install/config handover

## Action items

- [ ] @bonaventure-wong Tell Rosa and Euclid to prioritize the Lysander/Lucena ingest work for tomorrow. (due: 2026-06-09)
- [ ] @bonaventure-wong Talk to Euclid and Andre to unblock the leave-bot handover and ask why it is taking so long. (raised by @jehad-altoutou)
- [ ] @bonaventure-wong In tomorrow's meeting with Alexander, probe the idea of an ARM secure-enclave signing scheme to guarantee sensor provenance, and record the conversation. (due: 2026-06-09; raised by @jehad-altoutou)
- [ ] @jehad-altoutou Check whether the Fireflies Android slowness reproduces on Andre's Android phone. (raised by @bonaventure-wong)

## 🎯 This week

- @jehad-altoutou Work through the Lucena onboarding tomorrow: ingest their meetings/transcripts, connect them to Monday.com, and figure out how to selectively ingest their large file directory without replicating everything.
- @jehad-altoutou Meet Simon tomorrow to review the material he sent and get his latest update.
- @team Hold the deferred Keppel/Lucena handover-deliverables discussion that got preempted last week. (raised by @jehad-altoutou)
- @bonaventure-wong Suggest having a discussion with Rosa on the internal status of moving Keppel toward a turnkey contract.

## 🏔️ Long horizon

- Build sensor data provenance: move from manual entry toward barcode/GPS-logged capture on tablets to minimize human error and create an auditable provenance log. (owner: @bonaventure-wong; horizon: quarter)
- Pursue an ARM secure-enclave hardware/software signing layer so sensors can be cryptographically guaranteed untampered, with Janus providing the application and ARM/manufacturers the chips. (horizon: year)
- Aim for Janus to be baked into building IoT at design/construction time ('Janus enabled/compatible') so sensors self-configure rather than being hacked in via retrofit. (owner: @bonaventure-wong; horizon: year)
- Position Singapore as a proof point / PPP for mandated sensor provenance, then push manufacturers (via ARM) to build it in as a standard value-add. (owner: @bonaventure-wong; horizon: year)
- Evolve Keppel certification from a one-time hardware audit into ongoing provenance-based auditing ('auditor of the audit'). (owner: @bonaventure-wong)

## Findings

- The vault knowledge-graph ingest runs as a batch twice a day (noon and 5pm local time), spreading file ingestion in chunks over about a week to avoid the LLM running out of tokens. (stated by @jehad-altoutou)
- Only Bonaventure's own Fireflies meetings (including ones he attends, like town halls) are ingested into his vault, not everyone's meetings. (stated by @jehad-altoutou)
- Every ~10 files ingested triggers a lint that checks for orphans and broken links and logs open items into a Questions folder; high-impact unanswered questions are surfaced over time. (stated by @jehad-altoutou)
- Cowork stores project knowledge in a drive directory (not in-app), can use tools/MCPs but is sandboxed; Code has full computer access (but still asks before acting). Cowork does not run on mobile. (stated by @jehad-altoutou)
- The Google Calendar MCP can only respond to / annotate events the user is invited to (notifying the organizer) and can only update events the user organizes; town-hall reschedule failed because Andre, not Bonaventure, is the organizer. (stated by @bonaventure-wong)
- Keppel has already passed the BIM stage, so the engagement is really platform certification, and its sensors run on an existing Azbil EMS rather than new Janus-installed hardware. (stated by @bonaventure-wong; confidence: medium)
- ARM sells IP rather than chips for the low end; the physical microcontrollers in most IoT devices come from vendors like Broadcom/MediaTek, and RISC-V is rising in China to avoid ARM royalties. (stated by @jehad-altoutou)
- Connecting mobile Obsidian to the desktop vault requires a paid Obsidian Sync subscription plus a separate vault key, and the Android app lacks the web clipper and the desktop-only image features. (stated by @jehad-altoutou)

## Open questions

- Is the Fireflies app slowness specific to Bonaventure's Android phone, or do other Android users hit it too? (raised by @jehad-altoutou)
- What is the best way to selectively ingest Lucena's large file directory into the knowledge base without replicating every file? (raised by @jehad-altoutou)
- Does Keppel want the certification/provenance pieces in place before moving to a turnkey proposal, or as part of it? (raised by @bonaventure-wong)
- Is anyone in the marketplace already building tamper-proof / provenance signing into IoT sensors? (raised by @bonaventure-wong)
- Who should bring the sensor/blueprint data to Janus and how is that priced — an internal or external party? (raised by @bonaventure-wong)

## Blockers

- Andre has taken the leave bot down, so nobody can currently apply for leave, pending resolution of the handover misunderstanding between Euclid and Bonaventure. (blocks: [[leave-bot-handover]]; owner: @bonaventure-wong)

## Tool mentions

- [[fireflies]] — meeting capture being ingested into the vault; Android app running slow
- [[monday-com]] — planned stage-two task management integration and project templates
- [[obsidian]] — vault editor; mobile sync requires paid subscription and vault key
- [[claude-cowork]] — sandboxed assistant for working against the vault directory, no mobile support
- [[claude-code]] — used for the vault enrollment; full computer/terminal access
- [[google-calendar]] — MCP connector used to reschedule meetings across time zones
- [[gmail]] — connector that could send the drafted note to Andre directly
- [[plaud]] — raw transcripts dropped into inbox for vault ingestion
- [[azbil]] — existing EMS provider whose sensors Keppel connects to Janus
- [[arm]] — potential partner for secure-enclave sensor provenance via low-end MCU IP

## Topics

- prime-radiant-onboarding
- knowledge-graph-ingest
- keppel-bim-certification
- sensor-provenance
- arm-secure-enclave
- lucena
- leave-bot-handover
- monday-com

## Related

- Project: [[prime-radiant]] — the knowledge-graph vault being onboarded in the first half of the meeting
- Project: [[keppel-bim-certification]] — primary strategy subject; BIM/digital-twin certification engagement
- Person: [[andrew-soane]] — town-hall organizer; installed the leave bot; Android-phone test contact (referred to as Andre)
- Person: [[rosa]] — leads sensor/certification work; to discuss Keppel turnkey contract status
- Person: [[euclid]] — named in the leave-bot handover misunderstanding
- Person: [[lysander]] — named alongside Rosa on Keppel/Lucena priorities
- Person: [[alexander]] — ARM contact to probe on sensor secure-enclave provenance in tomorrow's meeting
- Person: [[simon]] — sent material to review in a meeting tomorrow
- Vendor: [[lucena]] — next client to onboard; large file directory and Monday templates
- Vendor: [[keppel]] — client whose building already runs the system on existing sensors
- Vendor: [[arm]] — potential provenance/secure-enclave hardware partner
- Vendor: [[azbil]] — existing EMS vendor at the Keppel building
- Concept: [[data-provenance]] — recurring theme: provenance from sensor source through to the data
- Concept: [[digital-twin]] — the BIM/3D physical-digital model Janus builds

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KT080DKD04SW4S0PGRM93GJ0)
