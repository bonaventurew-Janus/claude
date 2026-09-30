---
type: source
source_type: meeting
title: Asia REIT Pipeline and Keppel Key Account Review
slug: 2026-06-16-asia-reit-pipeline-keppel-key-account-review
created: 2026-06-16
captured_by: bonaventure-wong
attendees: [euclidw@janusd.com, euclid-wong]
duration_min: 240
fireflies_id: 01KV7DAWATFTCVM402WQHDN87Z
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-27T08:17:54Z"
parser_version: 5
summary: "A long room-recorded session that opens with a ~42-minute commercial pipeline briefing led by the meeting chair (the CEO voice, captured only as 'Speaker 1' because Fireflies did not resolve speaker names), followed by several hours of fragmentary room audio containing a shorter but substantive IT and AI-tooling working session."
topics: [reit-go-to-market, keppel-key-account, entity-structure-decoupling, poc-benchmarking, singapore-expansion, ai-data-centres, it-support-tooling, prime-radiant-knowledge-base]
decisions: [keppel-entity-structure-full-transparency, asset-value-narrative-over-savings-optimisation, global-key-account-ownership-model, singapore-gtm-focus-on-reits]
action_items_count: 6
confidence_overall: medium
original_title: "Jun 16, 09:09 AM"
meeting_qa_blocked_count: 1
meeting_qa_at: 2026-09-30T04:26:46Z
meeting_qa_score: 0.82
meeting_qa_blocked_on: missing_transcript
meeting_qa_version: 1
meeting_qa_status: awaiting-curator
---

# Asia REIT Pipeline and Keppel Key Account Review

**Date:** 2026-06-16
**Attendees:** [[euclidw@janusd.com]], [[euclid-wong]]
**Duration:** 240 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KV7DAWATFTCVM402WQHDN87Z)

---

## Summary

A long room-recorded session that opens with a ~42-minute commercial pipeline briefing led by the meeting chair (the CEO voice, captured only as 'Speaker 1' because Fireflies did not resolve speaker names), followed by several hours of fragmentary room audio containing a shorter but substantive IT and AI-tooling working session. The pipeline review walked the live Asia opportunities one by one: the Wanda/PE portfolio pitch to be re-presented after the counterparty's management reshuffle and rolled out across 500 assets; Big Deer, an AI data centre operator in Malaysia (with a Norwegian site) where Joyce has an introduction to a newly joined head of engineering; Star Hill Global REIT, where the chair has written to Jonathan, the REIT's corporate planner, with Joyce taking the lead and the goal of connecting engineering teams; and OUE, owned by LI Capital, which opens Indonesia but is being slowed by political instability. Two structural themes dominated. First, positioning: the chair pushed the team to stop selling energy-savings optimisation and instead sell asset value and capital growth - Jonathan's stated pain is property tax eating REIT margin, not compliance, so the pitch becomes 'certify your engineers, manage your assets better, raise more capital to acquire more malls', with a market playbook of telling the next REIT that its competitor already has real-time data. Second, corporate structure: Keppel wants Janus treated as a global key account with a uniform engagement and quotation template across markets, but their due diligence found Janus to be a one-person private company and they are trying to understand the Janus/partner-company relationship. The chair closed that option firmly - present the two entities as financially, legally and technologically decoupled, take whatever re-evaluation Keppel's compliance requires, and do not bundle the entities to shortcut a listed company's process. Also agreed: cross-border key accounts are owned centrally by the CEO/CCO while each market runs delivery. Unresolved: whether certification should precede POC as the default market-entry sequence, how long a per-business-unit POC actually takes, how to express non-real-time value (scalability, capital upside) in the POC benchmark, and who to hire in each market. The later working session covered Zendesk ticket classification as a knowledge-base seed, the Obsidian/Prime Radiant wiki as the onboarding and training system of record, a Claude Code scheduled-task failure traced to a Windows account-name mismatch on a new laptop, the unbuilt interlink between Prime Radiant and the brand/deck skill, and local-inference hardware trade-offs (MLX conversion overhead vs RTX).

## Decisions

- [[keppel-entity-structure-full-transparency]] — Present Janus and the partner company to Keppel as fully decoupled entities
- [[asset-value-narrative-over-savings-optimisation]] — Reposition the commercial pitch from savings optimisation to asset value and capital growth
- [[global-key-account-ownership-model]] — Cross-border key accounts owned centrally, delivery owned per market
- [[singapore-gtm-focus-on-reits]] — Focus Singapore go-to-market on REITs and their industry association

## Action items

- [ ] @Speaker 8 (China/commercial team member who built the current benchmark) Draft expanded POC outcome benchmark covering the full value chain (owner confidence: low)
  - Why: The existing benchmark only covers engineering outcomes, which understates Janus value in POC presentations. The chair confirmed the gap: replacing a chiller is only the beginning, the value is continuous improvement and asset value uplift.
  - Definition of done: Draft benchmark shared with the chair and commercial team, covering real-time engineering outcomes plus non-real-time value (scale-up capability, capital upside), with an agreed presentation format.
  - Depends / related: Depends on chair input on presenting non-real-time value, POC result data from Star Hill and Keppel, and the existing engineering-only benchmark.
  - Owner reasoning: A clear first-person commitment ('I will show you the draft version') made by the speaker who said they had already started building the benchmark last week. Ownership is unambiguous in the dialogue, but Fireflies never resolved this person's name, so the roster slug cannot be assigned without guessing.
  - Parent task hint: POC value proposition and benchmarking
  - Related existing tasks: POC outcome benchmark
  - Dedupe search terms: POC benchmark, outcome value chain, engineering outcomes, value proposition
  - Evidence: Speaker 8: So I will show you the draft version and maybe we can add things on it later.
- [ ] @China / Singapore commercial team (Speakers 5 and 8) Research Keppel Urban Solutions mandate, activities and goals (owner confidence: low)
  - Why: The Keppel contact leads urban solutions and is expected to be promoted. The chair wants the pitch angled at his real mandate - operations and AUM growth, not sustainability - before the introduction call and July meeting.
  - Definition of done: Written brief on Keppel Urban Solutions covering remit, China and international activity, commercial objectives and the contact's position, delivered to the chair before the introduction call.
  - Depends / related: Depends on Keppel public disclosures, existing relationship contacts, and the timing of the chair's introduction call.
  - Owner reasoning: Direct delegation from the chair to 'you guys', addressed to the two speakers handling the Keppel relationship in the conversation. The specific individuals are identifiable only as Speaker 5 and Speaker 8, so no roster slug can be assigned without inventing attribution.
  - Parent task hint: Keppel key account engagement
  - Related existing tasks: Keppel key account
  - Dedupe search terms: Keppel, urban solutions, account research, China operations
  - Evidence: Speaker 1: I like you guys to have a little bit more in depth research about what urban solution is for Apple in detail
- [ ] @Speaker 1 (meeting chair / CEO voice) Hold introduction video call with Keppel urban solutions lead and set July in-person meeting (owner confidence: low)
  - Why: Keppel's blocker is compliance and process, not commercials. The chair ruled out guessing what Keppel wants and decided the principal should speak directly to the decision maker and be guided on the requirements.
  - Definition of done: Video conference held, July in-person meeting scheduled, and Keppel's compliance and onboarding requirements for a newly decoupled entity captured in writing.
  - Depends / related: Depends on the Keppel Urban Solutions research brief, the corporate and equity structure pack, and the meeting on the 22nd.
  - Owner reasoning: An explicit first-person commitment by the meeting chair, reinforced by 'he needs to hear the guy in charge who's going to deliver that'. The speaker is almost certainly the CEO given the surrounding content, but Fireflies labelled them only as Speaker 1, so no slug is asserted.
  - Parent task hint: Keppel key account engagement
  - Related existing tasks: Keppel key account
  - Dedupe search terms: Keppel, introduction call, urban solutions lead, July meeting
  - Evidence: Speaker 1: I think the key thing is let's do the conference call myself with him and I'll meet him in person.
- [ ] @joyce-woo Lead Star Hill Global REIT engagement and connect the engineering teams (owner confidence: medium)
  - Why: Star Hill is owned by YTL Corporation, opening access to a large Malaysian portfolio. Their head of engineering joined under a month ago and is open to AI, so the technical relationship should be built before the commercial meeting.
  - Definition of done: Engineering-level discussion held between Janus engineers and Star Hill's head of engineering, with the scope of a deployment in their building documented ahead of the commercial meeting.
  - Depends / related: Depends on Jonathan (Star Hill corporate planner), Star Hill's head of engineering, the Janus Singapore engineering team, and the 5 July commercial meeting.
  - Owner reasoning: Joyce is named explicitly and by name in the transcript as the person taking the lead, and is already the one Jonathan is engaging with - so the roster match is safe even though the speaker labels are generic. Confidence is medium rather than high because Joyce was not present to confirm.
  - Parent task hint: Singapore REIT pipeline
  - Related existing tasks: Star Hill Global REIT
  - Dedupe search terms: Star Hill, YTL, REIT engineering, Jonathan
  - Evidence: Speaker 1: Joyce can take a lead but the aim is getting the engineers you guys and him.
- [ ] @andrew-soane Get Janus into the Singapore REIT association round table (owner confidence: medium)
  - Why: Singapore has over 100 REITs and the association round table is the efficient way to reach the whole segment. This segment underpins the Singapore go-to-market and creates the reference story for the rest of the market.
  - Definition of done: Participation secured in the Singapore REIT association or one of its round tables, with a named forum and date and a positioning angle agreed with the chair.
  - Depends / related: Depends on association access, the reframed asset-value positioning, and the Star Hill and Keppel reference stories.
  - Owner reasoning: Direct delegation reported in the third person - the chair states he has already told Andrew to focus on REITs. Andrew maps unambiguously to Andrew Soane on the roster, but the transcript records the instruction second-hand rather than Andrew accepting it in the room.
  - Parent task hint: Singapore REIT go-to-market
  - Related existing tasks: Singapore REIT pipeline, Marketing - Singapore market entry
  - Dedupe search terms: REIT association, Singapore round table, Andrew Soane, REIT go-to-market
  - Evidence: Speaker 1: And I told Andrew we focus on weeds.
- [ ] @IT (Speaker 6, IT support in the room) Fix Claude Code scheduled-task failure caused by Windows account-name mismatch (owner confidence: low)
  - Why: A weekly scheduled automation has been failing since a laptop change. The user debugged it to a Windows account-name mismatch; both manual and Claude-created tasks fail identically, so it is not user error.
  - Definition of done: The weekly scheduled task can be created and updated on the new laptop, or the defect is confirmed and reported to Anthropic with a reproduction case.
  - Depends / related: Depends on retrieving the old laptop for comparison, the Windows account naming on the new machine, and Anthropic support if it is a product defect.
  - Owner reasoning: IT ownership is clear from the dialogue - the IT speaker takes over the diagnosis, asks for the old laptop and proposes reporting the issue to Anthropic - but the individuals are labelled only as Speaker 2 and Speaker 6, so no roster slug is assigned. The affected user's prior Windows account name is stated as 'Rosa', which hints at Rosa Wu but is not confirmed.
  - Parent task hint: IT support - laptop migration issues
  - Related existing tasks: IT laptop provisioning
  - Dedupe search terms: Claude scheduled task, Windows account name, weekly schedule, laptop migration
  - Evidence: Speaker 2: And I try to debug with cloud and finally I found that it is the account name.

## 🎯 This week

- @Speaker 1 (meeting chair) Meet the counterparty the same evening to lock in the Hong Kong session and the joint presentation of the updated portfolio proposition.
- @Singapore engineering / delivery team Connect with the newly joined head of engineering at Big Deer to scope what the collaboration and POC would look like on their AI data centre, on the basis that site access is already offered.
- @Commercial team Assemble the corporate structure explanation and the contract-economics talking points for the Keppel meeting on the 22nd, building on the CEO/C-suite introduction and equity structure pack Andrew has already prepared.
- @Finance / chair Complete the final leg of the fund transfers so all funds are in by the end of the month, which is the gate for the Singapore focus and the subsequent UK push.
- @team Get everything ready for Emma's onboarding while the chair is still on site, and bring Matthew into the delivery arrangement.
- @Speaker 1 (meeting chair) Hold the follow-up Star Hill meeting, targeted for next week or after the 5 July commercial meeting, once the engineering discussion has happened.

## 🏔️ Long horizon

- Get into at least 10 funded countries by the end of the year, sequencing Singapore first, then the UK, with Malaysia already on the radar to open. (horizon: year)
- Rebalance the market-entry motion from POC-then-certification to certification-then-POC, and build a partner integrator network that runs POCs independently of Janus so delivery scales without consuming the core team. (horizon: quarter)
- Delay Indonesian market entry while the political situation is unstable, using OUE (owned by LI Capital) as a client route instead, with an introduction promised to the cousin who runs that side of the business. (horizon: quarter)
- Move the Dubai delivery team to Singapore if the PLC proceeds, so the team gets in-country practical experience and training rather than remote preparation, with local service arrangements set up for them. (horizon: quarter)
- Build verifiability, auditability and provenance into the agent logs and product features as a Singapore-market differentiator - continuously checking data rather than just collecting it, and protecting data and capital in real time.
- Stand up an internal wiki / knowledge base (Obsidian-linked, alongside Prime Radiant) as the system of record for how decisions are made and how installations are done, so onboarding and the Singapore physical-AI installation training stop depending on meetings and individuals.

## Findings

- The REIT buyer's stated pain is property tax eating their margin and a plateauing share price, not compliance - Jonathan, the REIT's corporate planner, framed the future as AI and the problem as margin and acquisition capacity.
- Keppel's due diligence search found Janus to be a private company owned by one person, and their team is trying to work out whether Janus and the partner company are a sister company, conglomerate or holding structure before they will present internally.
- Each business unit within a target group requires its own POC and its own technical due diligence, because each has separate processes - so POC is no longer the lowest-hanging fruit and its duration per unit is unknown.
- Star Hill already runs an outcome-based shared-savings chiller programme and is Green Mark certified because of it, so Janus must benchmark their existing optimised baseline and demonstrate incremental savings on top rather than claiming the first-pass efficiency gain.
- Keppel wants a uniform engagement and a single quotation template across all its markets including China and Singapore - the same line items throughout, with price allowed to vary by market - so it can tell every market it deals with one company under one compliance arrangement.
- Ownership structures behind the pipeline concentrate access: Star Hill is owned by YTL Corporation, one of the largest Malaysian corporations, and OUE is owned by LI Capital, which opens Indonesia. Singapore alone has over 100 REITs.
- Relying on a single commercial channel creates a bottleneck; running multiple channels in parallel means a negative outcome on one does not stall progress. (confidence: medium)
- Claude Code fails to create or update Windows scheduled tasks when the machine's account name differs from the one present when Claude was first set up - reproduced on a new laptop both manually and via Claude, while the old laptop with the original account name worked. (confidence: medium)
- Locking a Mac reportedly stops a Claude session that is running an agent in the foreground, so a user deliberately left a machine unlocked while a long build ran - directly conflicting with IT's requirement to lock laptops. (confidence: medium)
- Zendesk ticket classification plus closure comments can be harvested into a knowledge base, mirroring how Linear issue data is fed back internally - and Zendesk should be treated as the canonical system of record for ticket status and how decisions were made. (confidence: medium)
- Models trained for Nvidia PyTorch need post-processing to run on Apple MLX, including converting weights from four-bit to two-bit, so RTX remains the safest local-inference bet and the ~USD 4,000 Ryzen AI box is not yet worth buying. (confidence: medium)

## Open questions

- Who actually said what in this meeting - can the Fireflies speaker labels be renamed so decisions and ownership can be attributed?
- Should certification precede POC as the default market-entry sequence, and what is the right balance between the two?
- How should non-real-time value - future scale-up capability and capital upside - be represented inside the POC outcome benchmark?
- Can Janus satisfy Keppel's vendor compliance as a newly decoupled entity, or must it go through a full re-evaluation - and what are the actual gates?
- How should Prime Radiant interlink with the brand and deck-building skills so house style and company knowledge stay in sync?

## Blockers

- Keppel's compliance and legal functions will not accept Janus and the partner company being presented as one entity, so the key account cannot progress until the decoupled structure is disclosed and Keppel names its onboarding requirements. (blocks: [[keppel]])
- Indonesian market entry is held back by political instability, so OUE is being used as a client route rather than a market opening.
- A weekly scheduled automation cannot be created on a replacement laptop because Claude Code fails on the mismatched Windows account name, blocking the affected user's recurring workflow.
- Deck generation keeps producing an incorrect logo treatment and losing the agreed house style because the brand skill is not interlinked with Prime Radiant. (blocks: [[prime-radiant]])

## Tool mentions

- [[zendesk]] — proposed as the canonical system of record for IT tickets, with classification and closure comments feeding a knowledge base
- [[obsidian]] — linked to the internal wiki as the knowledge and onboarding layer
- [[linear]] — cited as the internal equivalent for tracking issues, with its data fed back into the knowledge system
- [[claude-code]] — scheduled-task creation failing on account-name mismatch, and long-running agent sessions requiring the machine to stay unlocked
- [[nvidia-rtx]] — assessed as the safest local-inference hardware because models are trained on the Nvidia PyTorch stack

## Topics

- reit-go-to-market
- keppel-key-account
- entity-structure-decoupling
- poc-benchmarking
- singapore-expansion
- ai-data-centres
- it-support-tooling
- prime-radiant-knowledge-base

## Related

- Vendor: [[keppel]] — key account discussed for roughly 20 minutes covering structure, uniform template and next-step meetings
- Vendor: [[star-hill-global-reit]] — active Singapore REIT opportunity with engineering engagement being arranged
- Vendor: [[ytl-corporation]] — named as Star Hill's owner, opening access to its Malaysian portfolio
- Vendor: [[oue]] — owned by LI Capital, discussed as the Indonesia route and a PLC target
- Vendor: [[big-deer]] — AI data centre operator in Malaysia and Norway offering site access for a POC
- Person: [[joyce-woo]] — named as lead on Star Hill and as the contact for the Big Deer head of engineering
- Person: [[andrew-soane]] — named as owner of the Singapore REIT association focus and as having prepared the equity structure and C-suite introduction pack
- Person: [[emma-mccall]] — onboarding imminent; the chair is staying on site until she is ready
- Person: [[matthew]] — named as playing two roles in the Dubai delivery team to build engineering relationships; not on the roster
- Person: [[jonathan-starhill]] — corporate planner for the Star Hill REIT, engaging with Joyce; says the future is AI and his problem is property tax on margin
- Person: [[michael-ray-gray]] — described as the grandson who will introduce his cousin running the OUE-related business
- Project: [[prime-radiant]] — discussed as the knowledge system whose interlink with the brand/deck skill has not been built
- Concept candidate: Certification Before Poc — the proposed inversion of the market-entry sequence so certified partners carry POC load
- Concept candidate: Poc Outcome Benchmark — the artefact being built to evidence the full value chain rather than only engineering outcomes

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KV7DAWATFTCVM402WQHDN87Z)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.82
- Rationale: Given a four-hour room recording with only generic 'Speaker N' labels, the parser was right to withhold person attribution throughout (null decided_by_slug/stated_by_slug, low owner_confidence) rather than guess. Spot-checked quotes (500-asset rollout, Big Deer Malaysia/Norway, 10GW data-centre figure, master/slave-style Keppel dynamic) are verbatim in the transcript, not invented. One real gap: the digest treats 'OUE...owned by LI Capital' as a new fact without flagging that this is almost certainly the same systematic proper-noun garbling the digest itself documents elsewhere (Keppel->Apple, Janus->Genesis, REITs->weeds) — the vault already has an established vendor page and a dedicated prior meeting identifying Lippo Group as OUE's owner, and 'LI Capital' was never reconciled against it.
- Transcript coverage: full
- Recommended knowledge updates:
  - link_only: vendors/lippo-group (0.75)
- Rejected noise:
  - action: Routine credential handling with no durable value; correctly excluded by the parser already.
  - other: Room chatter with no operational content; correctly excluded by the parser already.
- Review required:
  - missing_transcript: OUE ownership — 'LI Capital' (this meeting) vs 'Lippo Group' (vendors/lippo-group.md, 2026-06-10-bonaventure-andrew-lippo-group-discussion) - The recording's systematic proper-noun garbling (confirmed elsewhere in this same transcript for Keppel, Janus and REITs) makes it likely 'LI Capital' is a mis-transcription of Lippo Group/Lippo Capital rather than a new fact, but this cannot be confirmed without a cleaner audio pass or asking the meeting owner directly.
