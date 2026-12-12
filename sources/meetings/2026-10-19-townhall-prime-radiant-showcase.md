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
fact_checked_at: 2026-11-28
fact_checked_claims: 60
digest_body_sha: 61a04e82024a135f
---

# Townhall: Prime Radiant Company Showcase — 19 Oct 2026

**Source:** Fireflies recording, 66 minutes, with [[jono-austin|Jon Austin]], [[jdg-cr03-dxb-office|jdg-cr03 DXB Office]], [[michael-bruck|Michael Bruck]], [[bonaventure-wong|Bonaventure Wong]], [[jehad-altoutou|Jehad Altoutou]], [[emma-mccall|Emma McCall]], [[joyce-woo|Joyce Woo]], [[euclid-wong|Euclid Wong]], [[theresa-wong|Theresa Wong]], [[rosa-wu|Rosa Wu]], [[sunshine-v|Sunshine Vundisa]], [[wissam-e|Wissam Essadki]], [[andrey-timokhov|Andrey Timokhov]], [[lysander-liu|Lysander Liu]], [[spike-zhao|Spike Zhao]], [[mariam-mahmood|Mariam Mahmood]], [[ann-greed|Ann Greed]], [[andrew-soane|Andrew Soane]], [[dhyey-m|Dhyey Mehta]], [[matthew-lai|matthewl@janusd.com]], [[matthew-s|matthews@janusd.com]], [[henry-m|henrym@janusd.com]], [[michael-long|Michael Long]] and [[jdg-cr03|jdg-cr03@janusd.com]]. Some speakers were identified from the transcript, not from Fireflies labels. Written by janus-brain from the transcript.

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

- Prime Radiant does not run on Linux, so Jon Austin cannot use it until he changes machine or the cloud version ships. Blocks [[jono-austin]]. Owner: not confirmed.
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

Claims from the meeting, checked against primary sources and the vault on 28 Nov 2026.

| Claim | Finding |
|---|---|
| The introductory video shown at the townhall was made by asking Prime Radiant to explain itself (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page other than the meeting itself records how the introductory video was made. Searched for the Prime Radiant introductory video. |
| RAG works by chopping documents into chunks and fetching the chunks that sound most similar to the question (jdg-cr03 DXB Office [voice 2 of 2, shared name, unverified], unconfirmed) | Confirmed. This is the standard RAG design: source data is prepared (split into chunks), converted to vectors, and the user's question is matched against them to pull back the most relevant pieces. AWS's explainer describes the embedding and matching steps and names document chunking as part of preparing data. ([What is RAG (Retrieval-Augmented Generation)?](https://aws.amazon.com/what-is/retrieval-augmented-generation/)) |
| Meetings, chats, documents and project updates flow into Prime Radiant automatically every day (jdg-cr03 DXB Office [voice 2 of 2, shared name, unverified], unconfirmed) | Consistent with [[AGENTS]]. The Prime Radiant schema describes a twice-daily auto-sync (12:00 and 17:00 local) that catches up on Fireflies, Obsidian and laptop content, plus continuous Obsidian Git sync. That fits meetings and documents arriving on their own every day; the page does not list chats specifically. |
| Prime Radiant's knowledge bank checks itself for contradictions and gaps, with a person approving what matters (jdg-cr03 DXB Office [voice 2 of 2, shared name, unverified], unconfirmed) | Consistent with [[AGENTS]]. The schema's lint pass checks for contradictions between pages, stale claims and missing pages, and proposes new pages as questions for the curator to decide. So the vault checks itself and a person approves what matters. |
| A call at 7am on Tuesday was refined and linked in Prime Radiant before the noon stand-up (jdg-cr03 DXB Office [voice 2 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. The line appears to be part of the video's narration about how the knowledge bank is maintained. No page records a 7am Tuesday call being refined and linked before a noon stand-up. |
| All the knowledge needed to create the video was already in the Prime Radiant knowledge base (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page records what knowledge went into the video or whether all of it was already in the knowledge base. Searched for the video's sources. |
| The company had frustrating periods in the first quarter of this year trying to fix its AI-made presentations (Jon Austin, unconfirmed) | Unverified. Not in the vault. No page records frustrating periods fixing AI-made presentations in Q1 2026. The nearest pages are a 2026-04-06 town-hall showcase project and a deck decision, neither of which says this. Searched for Q1 presentation problems. |
| Adding call transcripts to the knowledge base has created a huge engagement with the company's clients (Jon Austin, unconfirmed) | Unverified. Not in the vault. No vault page records client engagement rising after call transcripts were added to the knowledge base. The speaker himself said the cause was still being worked out. Searched for client engagement and email results tied to Prime Radiant. |
| The work on Prime Radiant and related AI-native transformation covers the last nine months (Jon Austin, unconfirmed) (the speaker was unsure) | Unverified. Not in the vault. No page states a nine-month span for the work. The Prime Radiant project page was created 2026-05-12, which is under six months before the meeting, but earlier AI-native work may be what the speaker meant, so this is not settled. |
| Roughly 80% of Prime Radiant's content covers the work of the speaker and Jehad (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) (the speaker was unsure) | Unverified. Not in the vault. The speaker gave a rough personal estimate that about 80% of the content comes from his and Jehad's work. No page measures the share of Prime Radiant content by contributor. |
| People type at maybe 30 to 40 words per minute (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) (the speaker was unsure) | Partly right. Typing speeds vary. A large Aalto University study found an average of 52 words per minute, with most users between 30 and 60. So 30 to 40 is the low end of the typical range, not the average. ([The traits of fast typists discovered by analysing 136 million keystrokes](https://aalto.fi/en/news/the-traits-of-fast-typists-discovered-by-analysing-136-million-keystrokes)) |
| People speak at about 200 words per minute (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) (the speaker was unsure) | Unverified. I could not open a source that states a rate. Commonly quoted figures for English conversation are lower (roughly 110 to 160 words per minute), and one academic study of phone conversations reportedly found higher averages, so about 200 is at the high end and depends on the speaker and setting. |
| Bloom's taxonomy was developed for testing purposes in universities, for standardized testing (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Partly right. Bloom developed the taxonomy while working for the University of Chicago's Board of Examinations, and its original aim was to simplify writing examinations and test questions. The source describes university exam development, not standardized testing specifically. ([Bloom's Taxonomy](https://ebsco.com/research-starters/education/blooms-taxonomy)) |
| An AI language model has internal knowledge from being trained on the entire Internet (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Search results suggest models are trained on filtered subsets of web crawls, not literally the entire Internet, but I could not open a source that confirms this, so I am not rating it. |
| Prime Radiant keeps the company's knowledge separate from the AI model, in its own intelligence layer (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Consistent with [[2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout]], [[AGENTS]]. A 2026-06-17 townhall page records that Prime Radiant is deliberately model-agnostic and has been tested across several frontier models, with the differentiator being the company's own curated knowledge. That matches keeping knowledge separate from the model. |
| Fine-tuning an AI model is very expensive and very time consuming (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Partly right. Full fine-tuning of large models can be costly, but it is not always. A published benchmark put parameter-efficient (LoRA) fine-tuning at about 15 hours and roughly $15 on four rented GPUs. Cost and time depend heavily on model size, method and data volume. ([Resource Usage and Cost Analysis (FinLoRA)](https://finlora-docs.readthedocs.io/en/latest/benchmark_results/resources.html)) |
| At the end of the day, an AI language model is only predicting the next word (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Partly right. Models are trained to predict the next token, which is a word, part of a word, punctuation or whitespace, not strictly a word. 'Next word' is a fair simplification of the training objective. ([Next-token prediction (FAQ)](https://sebastianraschka.com/faq/docs/next-token-prediction.html)) |
| The best AI models today have a context window of about a million tokens (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) (the speaker was unsure) | Confirmed. The current flagship models from the major vendors list context windows of about 1 million tokens. Anthropic's documentation gives up to 1M for its latest models, and Google's gives 1M or more (1,048,576 for Gemini 4). A few models advertise more, but 1M is the typical top-end figure. ([Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows), [Long context](https://aistudio.google.com/docs/long-context)) |
| A floppy disk holds about a megabyte of information, which is about the size of a model's context window (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) (the speaker was unsure) | Partly right. A standard 3.5-inch high-density floppy is sold as 1.44 MB (1440 KiB), so the floppy half is right. I found no opened source that settles the comparison with a million-token context window, so treat that half as a loose analogy. ([Floppy disk](https://en.wikipedia.org/wiki/Floppy_disk)) |
| Prime Radiant filters out content that is not relevant, such as chatter at the start of a meeting (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page describes Prime Radiant dropping irrelevant content such as meeting small talk. The schema's ingest rules cover routing and escalation, and mention a noise filter only for industry news in the pulse section. |
| Jon has not yet allowed Prime Radiant to send anything without him proofing it first (Jon Austin, unconfirmed) | Unverified. Not in the vault. No page records whether Jon Austin allows Prime Radiant to send anything without his review. This is a personal statement about his own practice. |
| Prime Radiant has a very large constitution file that the LLM reads first, acting as its rulebook (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Consistent with [[AGENTS]]. AGENTS.md calls itself the load-bearing rulebook for the Office of CEO Prime Radiant, written to tell the agent how to operate. It was promoted from a roughly 510-line department rulebook, which fits a very large file the LLM goes to first. |
| Prime Radiant is currently run as separate instances by department (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Consistent with [[AGENTS]], [[how-do-the-separate-departmental-prime-radiant-instances-share-and-synch]]. The schema is built to be portable across departments, with each department enrolling its own instance, and the vault notes Prime Radiant instances run per department. A June 2026 open question asks how the separate departmental instances should be federated. |
| Prime Radiant was developed first for the speakers' own use, as an internal productivity tool (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Consistent with [[prime-radiant]], [[keep-prime-radiant-internal-until-commercialised]]. The Prime Radiant project page describes the build as an internal institutional-memory system, started 2026-05-12 and run on Janus's own department instances. A 2026-10-16 decision keeps it internal until commercialised, with the company as its own guinea pig. |
| Prime Radiant began because the team did not like updating the SaaS platform (apparently Monday.com) they used before (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) (the speaker was unsure) | Unverified. Not in the vault. No page records why Prime Radiant was started or that it replaced a SaaS tool. The vault only records Monday.com being rolled out in July 2026 wired into Prime Radiant, as an interim tracker. |
| Decisions the company makes are tracked in Prime Radiant as precedents (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Consistent with [[department-federation]]. The department federation project page records the 17 June 2026 townhall confirming Prime Radiant as the company knowledge system, holding decisions and rationale while Monday.com holds tasks. That matches decisions being tracked there; the vault does not mention a case-law framing or outcome tracking. |
| Prime Radiant searches through the library it has created, and can also search the Internet when asked (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page describes Prime Radiant's search behaviour, whether it searches its own library or can search the Internet on request. |
| Cami does not have Prime Radiant but recently got Obsidian because the platform is being upgraded (Jon Austin, unconfirmed) (the speaker was unsure) | Unverified. Not in the vault. No page records Cami's access to Prime Radiant or Obsidian, or a platform upgrade tied to it. |
| Most people who build AI-maintained Obsidian-style wikis do so as an individual productivity tool (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. No survey or reliable data on who builds AI-maintained personal wikis was found; only individual write-ups and plugins turned up, which can't show what 'most' people do. |
| The Prime Radiant knowledge graph contains over 10,000 documents (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) (the speaker was unsure) | Unverified. Not in the vault. No page gives a current document count for the knowledge graph. The only count found is from 2026-05-12: 128 wiki pages synthesized from 79 source files, which does not settle a figure of over 10,000 in October. |
| Obsidian has no size limit other than the capacity of the disk (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Partly right. Obsidian's documentation says a vault is just a folder on your file system and states no size limit. The developers say only that they stress-tested about 20,000 Markdown files, and practical performance depends on hardware and features. ([Create a vault](https://obsidian.md/help/Getting+started/Create+a+vault), [Maximum Number of Notes in Vault](https://forum.obsidian.md/t/maximum-number-of-notes-in-vault/1509)) |
| Euclid, Lysander and Rosa are building something similar to Prime Radiant using Obsidian and the same concept, but it is not Prime Radiant (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page says Euclid, Lysander and Rosa are building a similar Obsidian-based system. The 11 August 2026 meeting page only records Rosa Wu holding an Obsidian vault for training documentation. |
| Every transcript, call, email and Slack message is now being documented into the Prime Radiant knowledge graph (Jon Austin, unconfirmed) | Consistent with [[AGENTS]]. The vault's operating rules list Fireflies transcripts, Slack threads, system-of-record exports (including Monday) and emails as the raw inputs the instance ingests. The speaker's "every single" is a sweep, but the stated design is to throw the net wide. |
| For the time being the Prime Radiant system runs only on people's laptops (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Consistent with [[prime-radiant]], [[sources/misc/meeting-brief-2026-11-16]]. The Prime Radiant project page describes the system as laptop/git-based, being evolved toward a cloud-hosted service, and the 2026-11-16 brief still lists the cloud rollout as at risk. Nothing before 2026-10-19 shows a hosted deployment. The speaker said this was the position "for the time being". |
| The PM Group is using Prime Radiant (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page independent of this meeting records the PM group's use of Prime Radiant. Searched the project, person and meeting pages for PM group usage; they only mention PM learning-track content being uploaded to it. |
| Marketing was using Prime Radiant (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page confirms Marketing used Prime Radiant. The department federation page says Training was chosen as the next rollout ahead of Marketing, and the 5 October 2026 roundtable records the marketing lead's departure. |
| Emma has two Prime Radiant vaults, one for continuous knowledge and one for creating training, with different constitutions (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. Only the meeting's own write-up records Emma having two vaults, so the vault has no independent confirmation. |
| Prime Radiant will not run on Linux (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) (the speaker was unsure) | Unverified. Not in the vault. The speaker hedged ("I don't think"). No page independent of this meeting records Linux support or lack of it for Prime Radiant; the only mentions repeat what was said at the townhall. |
| Prime Radiant is known to work on Mac and Windows (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. The only pages saying Prime Radiant works on Mac and Windows but not Linux repeat this meeting, so they cannot confirm it. No design or vendor page states supported platforms. |
| Prime Radiant created people entries for the JDG CR01, CR02 and CR03 meeting-room devices, treating them as people (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Consistent with [[jdg-cr01]]. The people/jdg-cr01 page (created 2026-02-06) is a person page for a Dubai conference-room device account, noted as not a confirmed human. A review-queue note of 2026-09-27 also lists jdg-cr01, cr02 and cr03 as room devices that leaked into people/ as pseudo-person pages. |
| Recordings made through the CR room devices tag every person as CR01, so speakers cannot be separated (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page independent of this meeting records how room-device recordings tag speakers. The vault's lesson on this repeats the townhall only. |
| Even if speakers state their names, the room recording system still identifies them as the JDG CR room device (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page independent of this meeting says whether speakers stating their names changes how a room recording identifies them. The related lesson and decision draw only on this townhall. |
| When Prime Radiant guesses who a speaker is, it records the guess with low confidence; high confidence requires a human tag (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page independent of this meeting records that guessed speaker identities get low confidence and high confidence needs a human tag. The only matches are the townhall's own write-ups. |
| Meta released something called Muse, an agent that goes shopping for you at home (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Confirmed. Meta announced Muse, a personal AI agent, in September 2026 (reported 8 Sept). It can shop online, compare prices and order items for the user, asking approval before completing a purchase. ([Meta reveals its AI agent that can shop, send emails and plan trips on your behalf](https://engadget.com/2253133/meta-reveals-its-ai-agent-that-can-shop-send-emails-and-plan-trips-on-your-behalf/)) |
| The speaker uses OpenAI's Codex to hold an entire customer-support conversation with their bank and resolve it without touching it (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page records the speaker using Codex to handle bank customer support. It is a personal anecdote. |
| Prime Radiant is already updating Monday.com tasks in many cases (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. The vault says Monday.com holds tasks and Prime Radiant holds decisions, and that Monday integration was deferred on 2026-06-08. No independent page records Prime Radiant already updating Monday tasks; the 2026-11-16 brief notes the Prime Radiant rollout item on Monday had not been updated since 7 October. |
| Google Deep Research produces a snapshot of what it learns at that time, and cannot be kept adding to or improved (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Partly right. A Deep Research report is generated in one run, but Google's help page says you can open it in a Google Doc, ask follow-up questions and have Gemini refine specific sections. So it can be improved afterwards, though the page does not describe continuous updating or adding sources to a finished report. ([Use Deep Research in Gemini in Workspace apps](https://support.google.com/docs/answer/17127708?hl=en-HK)) |
| Bonaventure uses Prime Radiant to draft his emails, as does the speaker (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page records Bonaventure or the speaker using Prime Radiant to draft emails. |
| There are travel sites that allow AI agents to connect to them without logging into a UI (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Confirmed. Yes. Booking.com documents a hosted MCP server that lets AI applications run travel search tools directly, though access is limited to approved partners with an affiliate ID and API key. Other travel firms have also launched MCP servers. ([Booking.com MCP server: About](https://developers.booking.com/mcp-server/docs/about)) |
| The team went to the AWS summit (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No vault page other than the meeting's own write-up records the team attending an AWS summit. Searches for the AWS summit and for team attendance at an Amazon event found no decision, project or vendor page that settles it. |
| Amazon's shopping site is banning AI agents, as are many companies that make money on advertising (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Confirmed. Amazon was blocking AI agents by the meeting date: its robots.txt listed about 99 named crawlers and agents as of 22 Sept 2026, and shoppers sending a Meta agent got a page saying unauthorized AI agent access violates its Conditions of Use. This is an analysis piece, and robots.txt blocking is advisory. ([Amazon blocked Meta's Muse and robots.txt had nothing to say](https://www.searchenginejournal.com/amazon-blocked-metas-muse-and-robots-txt-had-nothing-to-say/590494/)) |
| The speaker and Anna are looking at a different kind of accounting system (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page records the speaker and Anna evaluating a different accounting system. The vault's accounting pages cover the Xero and Airwallex setup only. |
| Anthropic has created its own internal alternative to GitHub for its monorepo (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Partly right. Anthropic's own engineering post (13 Oct 2026) says it built Scion, an in-house version control system, and moved its monorepo off git, plus an in-house code review tool (Antique). It is a replacement for git and code review, not a full GitHub clone, and the post says it is not suitable as a general git replacement. ([Redesigning source control](https://www.anthropic.com/engineering/redesigning-source-control)) |
| The Singapore Institute of Technology has no MBA, finance or architecture degree, so it is not an investor or real estate channel (Jon Austin, unconfirmed) | Unverified. The institution's programme list page could not be read by the fetch tool (it returned no text), so no opened source confirms or rules out an MBA, finance or architecture degree. |
| SIT's Punggol campus is part of a Punggol Digital District Live Lab network that gives industrial partners access to live building and energy data (Jon Austin, unconfirmed) | Partly right. The district's Open Digital Platform is described by its developer as a 'living lab', and building data is made available to innovators, companies in the district and SIT students. The pages do not call it a 'Live Lab network', do not say the data is live, and do not mention energy data specifically. They describe data as desensitised and access as restricted. They date from 2020 and 2022. ([Open Digital Platform: the digital backbone of Punggol Digital District](https://www.jtc.gov.sg/punggoldigitaldistrict/story-articles/open-digital-platform-the-digital-backbone-of-pdd), [Modelling the smart district for the future](https://www.jtc.gov.sg/about-jtc/news-and-stories/feature-stories/modelling-the-smart-district-for-the-future)) |
| Janus deploys on a zero-capex, outcome-based model (Jon Austin, unconfirmed) | Consistent with [[2026-09-30-oue-property-group-ai-platform-pitch]], [[outcome-based-delta-pricing]]. The speaker was reading out a Prime Radiant-generated plan that used the phrase. The 30 Sep 2026 OUE pitch page records a 70/30 zero-capex structure as the core commercial proposition, and the pricing decision (updated 2026-11-10) has an outcome-based share of 20-30% of the savings delta. The pricing decision also includes a per-building cost-recovery fee, and a 2026-11-03 decision parks outcome-based revenue talk until a POC proves value. |
| SIT students go on an 8-month IWSP (Integrated Work Study Programme) placement (Jon Austin, unconfirmed) (the speaker was unsure) | Unverified. The institution's own IWSP pages could not be read by the fetch tool. Search results suggest the IWSP lasts 8 to 12 months depending on the degree programme, so a flat 8 months may not apply to every student, but this was not confirmed from an opened page. |
| Doing the SIT research and brief manually would take at least three days (Jon Austin, unconfirmed) (the speaker was unsure) | Unverified. Not in the vault. This is a personal time estimate for doing the SIT research and brief by hand. No page records how long it would take. Searched for the SIT brief and manual-effort estimates. |
| The SIT brief, proposal and one-pager were produced in five minutes (Jon Austin, unconfirmed) | Unverified. Not in the vault. No page other than the meeting itself records how long the SIT brief, proposal and one-pager took to produce. Searched for the SIT brief and its generation time. |
| Prime Radiant is currently reactive: it only acts when asked (jdg-cr03 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page outside the meeting itself says whether Prime Radiant only acts when asked or runs on its own. Searched for proactive, always-on and reactive behaviour. The "within a year or less" proactive agent remark is a prediction. |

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
