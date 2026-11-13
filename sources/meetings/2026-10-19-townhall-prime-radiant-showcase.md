---
type: source
source_type: meeting
title: "Townhall: Prime Radiant Company Showcase — 19 Oct 2026"
slug: 2026-10-19-townhall-prime-radiant-showcase
created: 2026-10-19
recorded_at: "2026-10-19T06:00:00Z"
captured_by: bonaventure-wong
attendees: [jon-austin, jdg-cr03-dxb-office, michael-bruck, bonaventure-wong, jehad-altoutou, emma-mccall, joyce-woo, euclid-wong, theresa-wong, rosa-wu, sunshine-v, wissam-e, andrey-timokhov, lysander-liu, spike-zhao, mariam-mahmood, ann-greed, andrew-soane, dhyey-m, matthew-lai, matthew-s, henry-m, michael-long, jdg-cr03]
duration_min: 66
fireflies_id: 01M59C1RQ95RY9X9PEYJEAGF6Y
fireflies_url: "https://app.fireflies.ai/view/01M59C1RQ95RY9X9PEYJEAGF6Y"
audience: org
departments: [ai-office, office-of-ceo]
dept_scope: [ai-office, office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-09T08:21:13Z"
parser_version: 6
page_layout: 5
summary: "Prime Radiant was shown to the whole company for the first time, and the next step is to lift it off people's laptops onto AWS once a new engineer joins in about twelve days"
topics: [prime-radiant, ai-native-transition, knowledge-graph, aws-migration, recording-hygiene, agentic-automation, blooms-taxonomy, sit-partnership]
decisions: [stop-recording-meetings-on-the-room-account, move-prime-radiant-off-laptops-to-aws, sequence-prime-radiant-rollout-behind-the-cloud-version]
action_items_count: 1
confidence_overall: medium
original_title: Townhall
related: [2026-10-19-townhall, prime-radiant]
parent_meeting: 2026-10-19-townhall
people_review: pending
speaker_resolution: inferred
merged_speaker_ids: [Jona, jdg-cr03 DXB Office (jdg-cr03@janusd.com)]
people_binding_sha: 0ab9764bd5d099f0
reparse_requested: people-labels
meeting_qa_blocked_on: "ambiguous_source, person_merge, privacy, topic_merge"
meeting_qa_version: 1
meeting_qa_score: 0.8
meeting_qa_blocked_count: 6
meeting_qa_at: 2026-11-13T07:33:12Z
meeting_qa_status: awaiting-curator
digest_body_sha: 61a04e82024a135f
---

# Townhall: Prime Radiant Company Showcase — 19 Oct 2026

**Source:** Fireflies recording, 66 minutes, with [[jon-austin|Jon Austin]], [[jdg-cr03-dxb-office|jdg-cr03 DXB Office]], [[michael-bruck|Michael Bruck]], [[bonaventure-wong|Bonaventure Wong]], [[jehad-altoutou|Jehad Altoutou]], [[emma-mccall|Emma McCall]], [[joyce-woo|Joyce Woo]], [[euclid-wong|Euclid Wong]], [[theresa-wong|Theresa Wong]], [[rosa-wu|Rosa Wu]], [[sunshine-v|Sunshine Vundisa]], [[wissam-e|Wissam Essadki]], [[andrey-timokhov|Andrey Timokhov]], [[lysander-liu|Lysander Liu]], [[spike-zhao|Spike Zhao]], [[mariam-mahmood|Mariam Mahmood]], [[ann-greed|Ann Greed]], [[andrew-soane|Andrew Soane]], [[dhyey-m|Dhyey Mehta]], [[matthew-lai|matthewl@janusd.com]], [[matthew-s|matthews@janusd.com]], [[henry-m|henrym@janusd.com]], [[michael-long|Michael Long]] and [[jdg-cr03|jdg-cr03@janusd.com]]. Some speakers were identified from the transcript, not from Fireflies labels. Written by janus-brain from the transcript.

## Summary

Prime Radiant was shown to the whole company for the first time, and the next step is to lift it off people's laptops onto AWS once a new engineer joins in about twelve days. The presenter walked through how it works - capture, refine, connect, maintain, use - and why the knowledge is kept separate from the AI model rather than fine-tuned into it: the model is rented, the context is ours. Roughly 80 per cent of what the AI office's vault knows came from recorded conversations rather than documents, because speech carries about 200 words a minute against 30 to 40 typed, and the vault now holds over 10,000 documents and around a thousand meeting sources. Today it is deployed to the Office of the CEO, the AI office, the PM group, a paused marketing instance and a separate training vault with its own constitution; Finance, platform engineering, Singapore and the UK come once the cloud version exists.

Two working rules came out of it. Stop recording meetings on the JDG-CR03 room account - Prime Radiant created person pages for JDG-CR01, 02 and 03 thinking they were people, and a room tag cannot be split back into individuals - and tag every speaker in Fireflies afterwards instead. A live demonstration closed the session: a brief and a branded one-pager for engaging the Singapore Institute of Technology, produced in about five minutes from a one-line prompt, against work estimated at three days by hand. Left open are the legal and jurisdictional governance layer for agent decision-making, how the system settles which of a thread of decisions is the authoritative one, and whether Prime Radiant eventually displaces bought systems such as the accounting platform and a Jira-style SDLC tool. The meeting handed over to Emma McCall for training and certification, which continues in the separate recording of the same townhall.

## Decisions and directions

- **Stop recording meetings on the JDG-CR03 room account and tag speakers in Fireflies.** Meetings should be recorded from personal devices rather than the Dubai room account, and every speaker tagged in Fireflies afterwards, because a room account stamps all participants with one identity that cannot be separated later. Not fully settled: stated as strong guidance to the whole company rather than a ratified policy, and the speaker is an unresolved shared room-account voice, so ownership and enforcement are unassigned. See [[stop-recording-meetings-on-the-room-account]].
- **Move Prime Radiant off laptops onto AWS.** Prime Radiant will be moved from individual laptops to a cloud deployment on AWS once the new engineer joins, removing the offline, reliability, security and scalability limits of running on people's machines. Not fully settled: announced as settled direction and consistent with existing AWS migration work, but gated on a new joiner arriving in about twelve days and stated by an unresolved shared room-account voice. See [[move-prime-radiant-off-laptops-to-aws]].
- **Finance, platform engineering, Singapore and the UK get Prime Radiant only after the cloud version.** The remaining departments and geographies - Finance, platform engineering, Singapore and eventually the UK - are held back until the cloud deployment exists, rather than being given laptop instances now. Not fully settled: no dates were attached to any department beyond 'when we have the cloud version', and the speaker is an unresolved shared room-account voice. See [[sequence-prime-radiant-rollout-behind-the-cloud-version]].

## Action items

### This week

- [ ] **Move Jon Austin onto a Mac or Windows machine to run Prime Radiant.** Owner: not confirmed.
  - Why: Prime Radiant is not supported on Linux, so Jon Austin cannot run it on his current machine. Either he changes machine or he waits for the AWS cloud deployment.
  - Definition of done: Jon Austin has Prime Radiant running on a Mac or Windows machine, or a recorded decision to wait for the cloud version.
  - Depends / related: Depends on IT-Ops hardware provisioning; the alternative path is the Prime Radiant AWS cloud migration. Sub-item of the Prime Radiant departmental rollout.
  - Owner reasoning: Raised as a direct address by name to the person running Linux and answered in the first person from the Jon Austin label with 'Yeah, I'm sorting that out now'. The label is shared across several Singapore-room voices, so the binding rests on the direct naming rather than the label alone.
  - Parent task: Prime Radiant departmental rollout
  - Related existing tasks: Prime Radiant departmental rollout, AWS migration
  - Search terms: Linux, Prime Radiant install, Jon Austin, laptop provisioning
  - Evidence: "You're in Linux. I don't think this thing will run on Linux. You need to either get you on a Mac Windows or you have to wait for the cloud."
- **Year-to-date deliverables synopsis for the investor newsletter.** Each department head writes up what their team has delivered this year and sends it in, for a newsletter being compiled now. Owner: department heads.
- **Tag speakers after every recording.** Spend the couple of minutes in Fireflies replacing Speaker 1, 2 and 3 with real names, especially on important meetings. Owner: everyone who records meetings.

### Longer horizon

- **Always-on proactive agents.** Within a year or less, agents read the calendar and prepare the brief or draft presentation before being asked. Horizon: year.
- **Agents that act, not just write.** Prime Radiant evolving to make and learn from decisions, with humans grading them.
- **Build the SDLC flow in-house rather than buying Jira.** Specs, ticketing, design decisions, implementation and QA on Prime Radiant.
- **Prime Radiant displacing bought systems.** The accounting-system review reopened as whether the platform can do the job instead.
- **Research kept permanently current.** Competitor and customer research maintained inside Prime Radiant instead of one-off deep-research snapshots. Horizon: quarter.

## Blockers

- Prime Radiant does not run on Linux, so Jon Austin cannot use it until he changes machine or the cloud version ships. Blocks [[jon-austin]]. Owner: not confirmed.
- The laptop-only deployment stops whenever a laptop is closed, holding back Finance, platform engineering, Singapore and the UK from the rollout. Blocks [[prime-radiant]].

## Findings

- **Room-account recordings corrupt people identity.** Prime Radiant created person pages for JDG-CR01, 02 and 03, treating the Dubai meeting rooms as colleagues.
- **Most of the knowledge came from speech, not documents.** Around 80 per cent of what the AI office's vault knows was learned from recorded conversations. (not certain)
- **Prime Radiant runs only on laptops today.** Closing the laptop stops the system, as happens whenever the CEO travels.
- **Dedicated mini-instances beat one vault.** The training vault runs its own constitution because its inputs and outcomes differ. (not certain)
- **The vault holds over 10,000 documents.** Roughly a thousand of them meeting sources, accumulated since the system started.
- **A five-minute brief replaced three days of work.** A full SIT engagement brief and branded one-pager came from a one-line prompt. (not certain)
- **Marketing's instance is paused pending restaffing.** It was in use and resumes when the team is rebuilt.
- **Nothing is sent without human proofing.** The CEO has not yet let the system send anything unreviewed. (not certain)

## Open questions

- What legal and governance layer should sit over Prime Radiant once agents are making decisions across countries and about personnel?
- How does Prime Radiant determine which decision in a thread of changing decisions is the authoritative one?
- Does Janus Digital still need a separate accounting system, or can Prime Radiant absorb it?

## Context

- **Prime Radiant explainer.** The company saw an AI-generated video and a full walk-through of capture, refine, connect, maintain and use, with no objection raised in the open question slot.
- **Cloud migration.** The system moves off laptops to AWS once the new engineer joins in about twelve days, with Finance, platform engineering, Singapore and the UK onboarding after that.
- **Recording hygiene.** The final position is to stop recording on the JDG-CR03 room account and tag every speaker in Fireflies, which replaced the earlier suggestion of telling the system to disregard the room tag or having people announce themselves.
- **Monitoring concern.** Answered rather than left open - the system learns institutional knowledge and discards irrelevant chatter, and the opening small talk of this meeting was named as an example it would ignore.
- **Live demonstration.** A Singapore Institute of Technology brief and branded one-pager were produced in about five minutes from a one-line prompt, against an estimate of three days of manual work.
- **Hand-over.** The session closed by passing to Emma McCall for training and certification, which continues in the separate recording of the same townhall.
- **Can speaker identity be fixed by instructing the system, or does it require tagging speakers in Fireflies and avoiding the room account?**
  - Jon Austin (speaker unconfirmed): Argued the problem could be handled by instruction rather than process: tell the system to disregard the CR room accounts, or have people announce who they are at the start of the recording, and let it pick identities up from there. (41:33, 41:49, 42:11)
  - jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified] (speaker unconfirmed): Argued that announcing names does not help, because a room recording stamps every utterance with the room account identity regardless of what is said; the system can only guess, and a guess is marked low confidence. High confidence requires a human to tag the speakers. (41:42, 42:17, 43:03)
  - Agreed: Tagging won. A single room account stamps every person in the room with the same identity and cannot be split afterwards, so the agreed practice is to record on a personal device and tag each speaker in Fireflies after the meeting.

## Fact-check

Not checked: the check was tried three times without a result.

## Topics

- prime-radiant
- ai-native-transition
- knowledge-graph
- aws-migration
- recording-hygiene
- agentic-automation
- blooms-taxonomy
- sit-partnership

## Related

- Project: [[prime-radiant]] — the entire session is a company-wide showcase of the platform
- Project: [[aws-migration]] — the announced next step is moving Prime Radiant off laptops to AWS
- Project: [[certification-programme]] — the separate training vault and its own constitution were described, and the session handed over to the certification segment
- Project: [[ai-native-transition]] — framed as what being an AI-native company required the team to build
- Vendor: [[singapore-institute-of-technology]] — subject of the live brief and one-pager demonstration, including the Punggol Digital District live lab
- Vendor: [[aws]] — target cloud platform, with the AWS summit cited on agent-assisted configuration
- Vendor: [[monday-com]] — already updated by agents rather than by hand
- Vendor: [[obsidian]] — the graph viewer shown live and separately adopted by IT and PM
- Concept candidate: Blooms Taxonomy — the learning ladder the vault's folder structure is modelled on, extended with act and decide layers
- Concept candidate: Institutional Knowledge — named as what the system extracts, in contrast to monitoring
- Person: [[emma-mccall]] — runs two separate vaults including the training-specific one, and took the hand-over at the end
- Person: [[bonaventure-wong]] — named as the Office of the CEO deployment, the source of the relevance question, and the challenge on whether Prime Radiant can replace bought systems
- Person: [[rosa-wu]] — named in the generated SIT brief as the Janus side of the live-lab and data-access ask
- Person: [[joyce-woo]] — meeting organiser, in the Singapore room, repeatedly dropped from the call
- Person: [[euclid-wong]] — named as building something similar with Obsidian outside Prime Radiant
- Person: [[lysander-liu]] — named as building something similar with Obsidian outside Prime Radiant

## Related meetings

- parent: [[2026-10-19-townhall]] — Same townhall event on 2026-10-19 with the same attendee list, captured as a separate Fireflies recording (01M59FSFTHXCPCJ63QA5H0FQVV, 50 min, titled 'Townhall'). That page already names 2026-10-19-townhall-prime-radiant-showcase as a child meeting. This 66-minute recording covers the Prime Radiant segment and ends on the hand-over - 'But Emma, go ahead' - exactly where the training and certification segment on the parent page begins.

## Tool mentions

- [[prime-radiant]] — the subject of the showcase, explained and demonstrated live
- [[obsidian]] — the viewer over the knowledge graph, with IT and PM building something similar separately
- [[aws]] — the target platform for moving Prime Radiant off laptops
- [[monday-com]] — already being updated by agents instead of by hand
- [[claude]] — the interface used in the live SIT brief demonstration, connected to Prime Radiant
- [[openai-codex]] — used to handle a bank customer-support conversation end to end
- jira — named as the thing not to buy for the SDLC flow
- [[fireflies]] — the recording and speaker-tagging step the company was told to use properly
- [[gemini]] — cited as the familiar example of giving a model extra context by uploading documents
- [[anthropic]] — cited as ahead on internal SDLC tooling, having built its own GitHub alternative

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed on this page.

- Jona: Fireflies gives this name to more than one voice; currently `jon-austin`. Fireflies label matches the page; Fireflies gives this name to more than one speaker id, so statements on those voices are unattributed.
- jdg-cr03 DXB Office (jdg-cr03@janusd.com): Fireflies gives this name to more than one voice; currently `jdg-cr03-dxb-office`. Fireflies label matches the page; Fireflies gives this name to more than one speaker id, so statements on those voices are unattributed.
- Michael Bruck: inferred from context; currently `michael-bruck`. Email michaelb@janusd.com is on no person page; michael-bruck is the parser's choice.
- Emma McCall: inferred from context; currently `emma-mccall`. Email emmam@janusd.com is on no person page; emma-mccall is the parser's choice.
- Spike Zhao: inferred from context; currently `spike-zhao`. Email spikez@janusd.com is on no person page; spike-zhao is the parser's choice.
- Unattributed until confirmed: 1 in action items, 1 in blockers

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M59C1RQ95RY9X9PEYJEAGF6Y).
