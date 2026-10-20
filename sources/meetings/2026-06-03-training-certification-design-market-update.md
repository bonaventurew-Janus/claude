---
type: source
source_type: meeting
title: Training Certification Design and Market Update
slug: 2026-06-03-training-certification-design-market-update
created: 2026-06-03
captured_by: bonaventure-wong
attendees: [bonaventure-wong, speaker-1, speaker-2, speaker-3, speaker-4, speaker-5, speaker-6, speaker-7, speaker-8]
duration_min: 240
fireflies_id: 01KT695RCP3056MDQJY0WKTW56
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-30T04:13:41Z"
parser_version: 5
summary: A near-four-hour always-on capture containing three substantive work segments separated by long stretches of personal ambient audio
topics: [engineer-certification, training-programme-design, wiki-knowledge-architecture, html-presentations, ai-vendor-posture, 2026-05-05-singapore-market, data-quality-rating, ai-engineer-hiring]
decisions: [no-ai-tool-resale-without-founder-roadmap-diligence, html-decks-replace-powerpoint-as-company-standard, asset-foresight-brand-pillars]
action_items_count: 2
confidence_overall: medium
original_title: "Jun 03, 12:21 PM"
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [speaker-1, speaker-2, speaker-3, speaker-4, speaker-5, speaker-6, speaker-7, speaker-8]
people_binding_sha: 4242cc4a856f2daf
meeting_qa_score: 0.85
meeting_qa_at: 2026-10-05T09:08:47Z
meeting_qa_version: 1
meeting_qa_status: awaiting-curator
meeting_qa_blocked_on: "ambiguous_source, privacy"
meeting_qa_blocked_count: 2
digest_body_sha: 1cb53c6891d848e8
---

# Training Certification Design and Market Update

**Date:** 2026-06-03
**Attendees:** [[bonaventure-wong]], Speaker 1 (unconfirmed), Speaker 2 (unconfirmed), Speaker 3 (unconfirmed), Speaker 4 (unconfirmed), Speaker 5 (unconfirmed), Speaker 6 (unconfirmed), Speaker 7 (unconfirmed), Speaker 8 (unconfirmed)
**Duration:** 240 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KT695RCP3056MDQJY0WKTW56)

---

## Summary

A near-four-hour always-on capture containing three substantive work segments separated by long stretches of personal ambient audio. The opening segment covers AI tooling posture: the team treats Fireflies' own summaries as unusable and instead feeds raw transcripts into Claude to pull actions, owners and timelines, and notes that Fireflies' support has degraded as it scales, with price tripling from 10 to 30 seats while value does not. From that came a stated vendor rule that Janus will not resell an AI tool to customers unless someone has engaged the vendor's founders and understood the roadmap. The long middle segment (roughly 2h32m to 3h06m) is a working session with the incoming Head of Training and the China delivery lead on the engineer certification programme: PowerPoint has been retired in favour of AI-generated HTML presentations built as a Claude skill and replicated in Gemini; the delivery manuals and templates are being loaded into the wiki before the trainer starts on the 29th; the existing AWS sandbox with a simulated edge server and a year of synthetic data was proposed as the hands-on lab; and the group agreed the certification must teach engineers how to label and connect asset data to Janus rather than re-teach trades they already know. A key architectural distinction was drawn: the operational document store is the source of truth while the wiki holds the derivative how and why, and must be told when the source changes. The closing company update covers the Singapore funding, Singapore as lighthouse market with the UK next, MAS interest in audited verified data as an answer to greenwashing and carbon-credit verification, the intent to make a data-quality rating the moat instead of customer logos, the three brand pillars (Asset Foresight, a better world, never leave a worker behind), and an unresolved senior AI engineer hire. Every speaker in this recording carries a generic Fireflies label, so no statement in it is attributed to a named person.

## Decisions

- [[no-ai-tool-resale-without-founder-roadmap-diligence]] — No AI tool is resold to customers without founder-level roadmap diligence
- [[html-decks-replace-powerpoint-as-company-standard]] — AI-generated HTML decks replace PowerPoint as the presentation standard
- [[asset-foresight-brand-pillars]] — Brand is built on Asset Foresight, not asset intelligence

## Action items

- [ ] @China delivery documentation team (no individual named in transcript) Load delivery role manuals and templates into the wiki before the training lead starts (due: 2026-06-29; owner confidence: low)
  - Why: The incoming Head of Training asked whether the delivery documentation was in the wiki and was told not yet. She starts on the 29th and cannot design the certification without the source manuals.
  - Definition of done: All delivery role and task manuals and templates are loaded into the wiki, in English, and navigable before the training lead's start date.
  - Depends / related: Depends on the China delivery documentation owners, the completed English translation, the Google Drive documentation store and the ongoing wiki build-out. Parent: engineer training and certification programme.
  - Owner reasoning: Speaker 1 committed on behalf of an unnamed group ('They're now building that up'), and every speaker id in this recording is generic, so no individual can be bound. This is team or system ownership and needs a curator to assign a real owner before it reaches a tracker.
  - Parent task hint: Engineer training and certification programme
  - Related existing tasks: Engineer training and certification programme, Wiki build-out
  - Dedupe search terms: wiki, delivery manuals, certification programme, role task templates, project pickup manual
  - Evidence: Speaker 8: And all this is in the wiki, is it? / Speaker 1: Not yet.
- [ ] @Incoming Head of Training (introduced by first name only as 'Emma'; no surname spoken) Produce engineer certification syllabus structure after reviewing delivery documentation (owner confidence: low)
  - Why: The China delivery team asked when the training design approach would be shared so they can align their AI acceleration and training environment work to it. The training lead needs to read the delivery documentation before she can answer.
  - Definition of done: A written module and syllabus outline for the engineer certification is shared with the China delivery team, naming entry assessment, taught content and certification criteria.
  - Depends / related: Depends on the delivery manuals reaching the wiki, the China role and task breakdown, and the training lead's start date on the 29th. Parent: engineer training and certification programme.
  - Owner reasoning: Direct request from Speaker 7 ('when you will going to share your idea about how to build the training system with us?') accepted by Speaker 8 conditionally on reading the documentation first. Semantically the owner is unambiguous - the incoming training lead - but only her first name is spoken, so no slug is bound.
  - Parent task hint: Engineer training and certification programme
  - Related existing tasks: Engineer training and certification programme
  - Dedupe search terms: syllabus, module structure, engineer certification, training programme design, assessment checkpoints
  - Evidence: Speaker 7: when you will going to share your idea about how to build the training system with us?

## 🎯 This week

- @Speaker 1 Travel to Singapore on Saturday to welcome a new joiner and support the Singapore CEO in building out the entity.
- @team Hold market focus on Singapore rather than chasing the inbound request volume, while the UK is prepared as the next market.

## 🏔️ Long horizon

- Singapore is treated as the lighthouse market that pulls the rest of the region up, with the UK as the next market and a target of ten markets by the end of the year and roughly twenty more the following year. (horizon: year)
- The Singapore investor is expected to open Malaysia, Thailand and Japan as follow-on markets. (horizon: year)
- Shift the commercial proof story away from reciting customer logos and toward a data-quality rating - an AAA-style score on the data itself - built as a matrix with MAS and positioned as the company moat. (horizon: quarter)
- Decide in September whether to build a local technical team in Singapore instead of relying on the sister company to carry the heavy lifting while Janus focuses on market-facing presence. (horizon: quarter)
- Fold the AI-native working standards - HTML decks over PowerPoint, and the three brand pillars as a writing standard - into onboarding, because informal person-to-person correction will not scale past a few hundred people across thirty countries. (horizon: quarter)
- Identify and build small AI tools and widgets for troubleshooting as the certification programme is developed, since the failure modes cannot be enumerated in a static manual. (horizon: quarter)
- Use the certification knowledge base to generate a personalised knowledge base per learner, so each engineer learns in their own way while the certified end result stays identical.
- Hire a senior AI engineer with a builder-and-curiosity profile rather than a trainer profile, with Singapore favoured as the base because its AI engineering conference draws talent in from China and elsewhere. (horizon: quarter)

## Findings

- The team treats Fireflies' own meeting summaries as unusable and works exclusively from raw transcripts, pasting them into Claude to extract agreed actions, personal ownership and timelines, then re-running them per project.
- The operational document store is the source of truth; the wiki holds the derivative how-and-why layer and its organisation, and must be notified when the underlying source changes or it drifts out of date.
- SaaS vendors that triple their price from 10 to 30 seats typically do not triple delivered value or support capacity; the same headcount continues to carry the account while the bill scales with seats.
- Field engineers already hold the domain expertise - electrical, high-voltage, plumbing, HVAC, lifts - so the certification gap is not the trade but how to label an asset, verify what it connects to, and use the tablet tooling to submit that information.
- A sandbox instance of the Janus platform already runs on AWS with a simulated edge server and a full year of synthetic data, disconnected from customers, and was proposed as the hands-on lab environment for certification.
- The China team is encoding AI-derived knowledge into Python and JavaScript scripts so regional teams can execute the work without needing AI at runtime, and runs a DingTalk agent that answers questions against the product and developer documentation. (confidence: medium)
- The Chinese delivery documentation has already been translated into English and organised in the company Drive, but the linkages between documents exist only in the Drive structure and have not yet been carried into the wiki. (confidence: medium)
- The Monetary Authority of Singapore engaged because Janus showed institutional-grade audited and verified data addressing greenwashing and carbon-credit verification, an area MAS wanted to fix but had no mechanism for; the engagement connects onward to the Bank of England side. (confidence: medium)
- The commercial sweet spot is asset managers, REITs and real-estate capital deployers, where the value is moving operating data into financial data fast enough for a board to act - the reference case being an energy crisis that hit within a quarter while the board only learned of it after the fact. (confidence: medium)
- The notion of a wiki serving as memory for AI is very recent - described as having entered even AI researchers' consciousness only a couple of months earlier, and traced to an OpenAI co-founder who also coined 'vibe coding'. (confidence: medium)
- On-demand retrieval and structured courses are complementary, not substitutes: a reminder before a task is best served on demand, but acquiring a genuine skill still requires an in-depth structured course.
- The training challenge with engineers is as much behavioural as technical - breaking existing habits and handling a spread of reactions from fear of AI to excitement - which is why the design starts from what learners already know and builds outward.

## Open questions

- Where should the senior AI engineer hire be based - Singapore, the UK or Hong Kong?
- Should Janus build its own technical team in Singapore, or continue relying on the sister company to carry the delivery load?
- How should the certification cover troubleshooting when the range of ways a step can fail cannot be enumerated in a manual?
- How much of the engineer certification is genuinely new learning versus reaffirming existing trade expertise, and should candidates be assessed on prior knowledge at entry?

## Tool mentions

- [[fireflies]] — support quality and pricing criticised as the vendor scales; its summaries rejected in favour of raw transcripts
- [[claude]] — raw meeting transcripts pasted in to extract actions and timelines, and host of the HTML presentation skill
- [[gemini]] — the HTML presentation mechanism was replicated on Gemini alongside Claude
- [[chatgpt]] — cited as a working example of vision-model on-demand learning from a photo of an unlabelled appliance
- [[aws]] — hosts the disconnected sandbox simulation proposed as the certification lab environment
- [[obsidian]] — named as the shape of the per-learner personalised knowledge base
- [[google-drive]] — holds the translated delivery documentation and its linkages; connector and shared-drive setup discussed
- [[dingtalk]] — runs the China team's agent that answers engineer questions against developer documentation
- [[powerpoint]] — explicitly being retired as the presentation format in favour of AI-generated HTML
- [[sprinklr]] — cited as the precedent for implementing a platform internally before reselling it to customers

## Topics

- engineer-certification
- training-programme-design
- wiki-knowledge-architecture
- html-presentations
- ai-vendor-posture
- 2026-05-05-singapore-market
- data-quality-rating
- ai-engineer-hiring

## Related

- Vendor: [[fireflies]] — vendor posture and service degradation discussed at length in the opening segment
- Vendor: [[claude]] — primary tool for transcript extraction and host of the HTML presentation skill
- Vendor: [[gemini]] — HTML presentation mechanism replicated there
- Vendor: [[aws]] — hosts the sandbox simulation proposed as the certification lab
- Vendor: [[obsidian]] — named as the shape of per-learner personalised knowledge bases
- Vendor: [[google-drive]] — holds the translated delivery documentation corpus
- Vendor: [[universal-studios]] — named as a likely Singapore project providing theme-park assets for training scenarios
- Vendor: [[keppel]] — cited as an existing reference customer the team wants to stop leaning on as proof
- Vendor: [[accor]] — cited as an existing reference customer the team wants to stop leaning on as proof
- Vendor: [[adgm]] — named as the licensing jurisdiction of the payments app being trialled
- Concept: [[janus-brain-knowledge-architecture]] — the source-of-truth versus derivative-wiki distinction was drawn explicitly

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Speaker 1: not identified. No name in the speaker label.
- Speaker 2: not identified. No name in the speaker label.
- Speaker 3: not identified. No name in the speaker label.
- Speaker 4: not identified. No name in the speaker label.
- Speaker 5: not identified. No name in the speaker label.
- Speaker 6: not identified. No name in the speaker label.
- Speaker 7: not identified. No name in the speaker label.
- Speaker 8: not identified. No name in the speaker label.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KT695RCP3056MDQJY0WKTW56)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.85
- Rationale: The v5 digest is thorough (all 2,232 transcript lines read, three business segments correctly isolated from ~145 minutes of personal ambient audio) and the rendered meeting note is transcript-faithful: its three decisions, findings, action items and lessons all check out against transcript evidence, and none of the personal/family content leaked into the rendered page. All three named decisions and both promoted lessons already exist as vault pages sourced from this meeting, so no digest repair is needed. What remains is vault hygiene (three tool-mention wikilinks resolve to nothing) and two items that need a human: the always-on personal-capture privacy question, and a possible duplicate with a later decision page on the same PowerPoint-to-HTML change.
- Transcript coverage: full
- Recommended knowledge updates:
  - create_candidate: vendors/dingtalk (0.6)
  - create_candidate: vendors/powerpoint (0.55)
  - create_candidate: vendors/sprinklr (0.5)
- Review required:
  - privacy: sources/meetings/2026-06-03-training-certification-design-market-update.md - PRIORITY CHECK per instructions: (a) the rendered vault page contains no personal or family material -- confirmed by reading the full note and confirming digest_quality.noise_rejected discarded the taxi/restaurant/dentist/parcel/family-conversation content, and by spot-checking those exact timestamps in the raw transcript (dentist 25:19, drinks 34:30, 'your son' 48:34, 'no kids'/'daughters' 186:13-186:24, taxi/personal card 193:07-194:03) and finding none of it in the rendered text. (b) The business substance is cleanly separable and already was separated: the digest gives explicit minute-range boundaries for each of the three substantive segments (AI-tooling posture, training/certification working session, company/market update) versus the personal stretches, and the rendered note contains only the substantive segments. The remaining open question is procedural, not textual: the frontmatter still carries duration_min: 240 and a direct link to the full 240-minute Fireflies recording (which does contain the personal audio), and audience is set to ceo-only. A curator should confirm whether ceo-only should stay attached to the note (because it points at a recording containing private material) even though the rendered company content itself is already clean and would otherwise be department-appropriate.
  - ambiguous_source: sources/meetings/2026-06-03-training-certification-design-market-update.md (Speakers 1-8) - All eight voices remain generic Fireflies labels with no bound names; the note already leaves every decision, finding and action unattributed, which is correct given the evidence. No re-attribution is recommended here -- flagging only so this stays queued for the speaker-reconcile pass rather than being silently accepted as final.
