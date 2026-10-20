---
type: source
source_type: meeting
title: "AI Native CEO: Alexandria Shared Knowledge Vault"
slug: 2026-07-06-ai-native-ceo-alexandria-knowledge-vault
created: 2026-07-06
captured_by: bonaventure-wong
attendees: [bonaventure-wong, jehad-altoutou, michael-bruck]
duration_min: 57
fireflies_id: 01KW8WE7J41T667WDZ2HBPAX56
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-10-07T01:23:40Z"
parser_version: 5
summary: "The AI office reported that the tech-stack knowledge system has been proven out: the entire code base and supporting documents were ingested, and the system correctly answered Steve's test question about sensor data storage (Redis collection, Kafka transport, cloud processing) without the source cod"
topics: [shared knowledge vault, role-based access control, token efficiency, "bloom's taxonomy", xero airwallex entities, singapore cloud poc, hiring and headcount, data sovereignty]
decisions: [centralised-shared-knowledge-vault-for-tech-stack, blooms-taxonomy-as-learning-framework, stay-on-xero-for-airwallex-compatibility, single-funding-account-not-per-country-floats, hire-external-xero-specialist-for-entity-setup, github-canonical-with-cloud-and-local-vaults, defer-uae-market-entry-keep-emaar-at-poc]
action_items_count: 6
confidence_overall: medium
original_title: AI Native - CEO
people_review: pending
speaker_resolution: inferred
people_binding_sha: c4c015ff4c48a39a
reparse_requested: people-labels
digest_body_sha: 68d72ce6ac49581a
---

# AI Native CEO: Alexandria Shared Knowledge Vault

**Date:** 2026-07-06
**Attendees:** [[bonaventure-wong]], [[jehad-altoutou]], [[michael-bruck]]
**Duration:** 57 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KW8WE7J41T667WDZ2HBPAX56)

---

## Summary

The AI office reported that the tech-stack knowledge system has been proven out: the entire code base and supporting documents were ingested, and the system correctly answered Steve's test question about sensor data storage (Redis collection, Kafka transport, cloud processing) without the source code ever being exposed. On the back of that, the team decided the tech-stack knowledge will live in a separate centralised cloud vault -- proposed name 'Alexandria' -- that departments subscribe to in addition to their local vault, with role-based access control, a cloud portal that provisions per-department services, GitHub as the canonical master record, and a publish/subscribe channel between vaults to replace today's manual cross-department sharing; the exact access mechanism is still unresolved. Emma McCall contributed Bloom's Taxonomy as the learning framework so the certification system reaches apply/create levels rather than memorisation, but her syllabus is still blocked on more subject-matter-expert time, and Rosa Wu, Lysander Liu and Spike must validate the expert system for accuracy before it is relied on. Jehad reported a containerised Slack interface (Nano Claude, built on the Claude Agent SDK and modelled on OpenClaw) working read-only, and that the system is unusually token-efficient because it does CPU tree search rather than RAG vector search, which should let Janus hold a fixed cost per seat. On 2026-06-09-finance, Bonaventure confirmed Janus stays on Xero purely because Airwallex syncs into it cleanly, even though Xero's MCP is read-only while Airwallex supports one-shot agent card provisioning; all expenses are currently booked to the US entity instead of Singapore/Japan/UK, Ann Greed cannot do intercompany journal entries, and she is to hire an outside Xero specialist rather than be tutored. Commercially, John is onboard read-only on AWS for the Singapore 60-day POC (UK next, then a full multi-cloud rollout architecture) and should query the knowledge base instead of reading documents manually; an Emaar MEP executive surfaced as a possible hire, but UAE market entry is deferred because capital is committed to Singapore and the UK.

## Decisions

- [[centralised-shared-knowledge-vault-for-tech-stack]] — Tech-stack knowledge goes in a centralised shared vault, not copied per person
- [[blooms-taxonomy-as-learning-framework]] — Adopt Bloom's Taxonomy as the learning framework for the knowledge system
- [[stay-on-xero-for-airwallex-compatibility]] — Stay on Xero because Airwallex syncs into it cleanly
- [[single-funding-account-not-per-country-floats]] — Fund one account, not a float in each of 30 countries
- [[hire-external-xero-specialist-for-entity-setup]] — Buy in Xero expertise rather than tutor 2026-06-09-finance internally
- [[github-canonical-with-cloud-and-local-vaults]] — GitHub becomes the canonical vault record, with cloud plus on-device sync
- [[defer-uae-market-entry-keep-emaar-at-poc]] — Defer UAE market entry; keep Emaar at discussion and POC level

## Action items

- [ ] @jehad-altoutou Load the AWS/tech documents John is reading into the shared knowledge vault (raised by @bonaventure-wong; owner confidence: medium)
  - Why: John is read-only on AWS and manually reading documentation that should already be inside the knowledge base. Ingesting it lets him query instead of read, and demonstrates the vault to a senior technical hire.
  - Definition of done: Documents from Rosa and Euclid are in the shared knowledge vault and John can query them with correct answers returned.
  - Depends / related: Depends on Rosa Wu and Euclid Wong handing over the document set, on John getting vault access, and on the centralised shared vault being reachable. Related to the institutional memory wiki work.
  - Owner reasoning: Direct delegation from Bonaventure to the AI office pair present on the call ('you guys'); Jehad is named as the one holding the knowledge system, but Michael Bruck may share the work and Fireflies conflated their speaker labels.
  - Parent task hint: institutional-memory-wiki
  - Related existing tasks: institutional-memory-wiki, prime-radiant knowledge base ingestion
  - Dedupe search terms: AWS documentation, knowledge base ingestion, Euclid Wong, Rosa Wu, John Singapore
  - Evidence: Bonaventure Wong: I suggest talk to Rosa and Euclid to just update what you, what they've given to him
- [ ] @Rosa Wu, Lysander Liu, Spike Validate expert system tech-stack answers for accuracy and hallucination (raised by @michael-bruck; owner confidence: medium)
  - Why: The tech-stack knowledge base is about to be shared across departments and used for certification content. Unvalidated hallucinations would propagate into training material and to new hires.
  - Definition of done: Rosa Wu, Lysander Liu and Spike have each reviewed the expert system's answers in their area and confirmed accuracy in writing; hallucinations are logged and fixed.
  - Depends / related: Depends on access to the expert system and on Rosa's availability while in Shanghai. Related to the institutional memory wiki and the certification programme.
  - Owner reasoning: Three people are named together as the validators with no single owner singled out, so ownership is shared rather than assigned; the speaker relaying the requirement refers to Jehad in the third person, which indicates Michael Bruck is speaking under a mislabelled Fireflies track.
  - Parent task hint: institutional-memory-wiki
  - Related existing tasks: institutional-memory-wiki, certification-programme
  - Dedupe search terms: expert system validation, hallucination check, tech stack accuracy, Lysander Liu, Spike
  - Evidence: Jehad Altoutou: we need to make sure that Rosa Lysander and Spike go through the expert system and that it's correct
- [ ] @jehad-altoutou Test whether the Slack Nano Claude interface can generate a PDF presentation
  - Why: Bonaventure wants a single interface for the whole system. The Slack route already handles email, questions and documents; deck generation is the open capability that decides whether Slack can replace Claude Code as the front end.
  - Definition of done: A PDF presentation is generated from Slack Nano Claude, or the failure is documented with the specific Agent SDK limitation identified.
  - Depends / related: Depends on the containerised Nano Claude build and the Claude Agent SDK feature set. Related to the Slack interface rollout for the knowledge vault.
  - Owner reasoning: First-person commitment -- Jehad states he has not tried it and will try it; he is also the one running the containerised Nano Claude build.
  - Parent task hint: Slack / Nano Claude interface for the knowledge vault
  - Related existing tasks: Slack interface for the knowledge vault, janus-html-deck generation
  - Dedupe search terms: Nano Claude, Slack interface, PDF presentation, Claude Agent SDK, deck generation
  - Evidence: Jehad Altoutou: I haven't tried to see if we can actually generate a PDF presentation. I'll have to try that.
- [ ] @jehad-altoutou Publish the open job postings to the temporary job site (owner confidence: medium)
  - Why: Janus needs fintech engineering capability able to build accounting logic in code. A live posting reaches the Vacuum Labs engineers Jehad has already connected with on LinkedIn.
  - Definition of done: Postings are live on the temporary job site and have been surfaced to the Vacuum Labs engineering network.
  - Depends / related: Depends on the temporary job site being up, the LinkedIn network, and settled role definitions. Related to the Janus Digital hiring plan.
  - Owner reasoning: Stated as work in progress by the speaker on the AI office track, who is also the one connected on LinkedIn to the Vacuum Labs engineers he expects to respond to the posting; speaker labels on this track may conflate Jehad and Michael.
  - Parent task hint: janus-digital-hiring-plan
  - Related existing tasks: janus-digital-hiring-plan
  - Dedupe search terms: job postings, temporary job site, Vacuum Labs, fintech engineer, LinkedIn sourcing
  - Evidence: Jehad Altoutou: We're also going to get the job postings up on a temporary job site.
- [ ] @bonaventure-wong Meet the Emaar MEP executive in Dubai on the week of 14 July (raised by @jehad-altoutou)
  - Why: Twelve-year Emaar veteran who ran MEP for Dubai Hills and the Opera district. He is both a channel into Emaar and a candidate for the Dubai gap left when Alpen disappeared.
  - Definition of done: Meeting held and a recorded view on whether to pursue him as a hire, an Emaar channel, or neither.
  - Depends / related: Depends on Bonaventure being back in Dubai the week of 14 July, on Dubai team capacity, and on the deferred UAE capital decision. Related to the Janus Digital hiring plan.
  - Owner reasoning: Direct request from Jehad to Bonaventure, which Bonaventure accepted and tied to his own travel -- he said he should be back the week of the 14th.
  - Parent task hint: Dubai / UAE relationship and hiring pipeline
  - Related existing tasks: janus-digital-hiring-plan
  - Dedupe search terms: Emaar, MEP executive, Dubai Hills, Dubai hire, Alpen replacement
  - Evidence: Jehad Altoutou: Why don't you meet with him when you're back in town?
- [ ] @ann-greed Engage a paid Xero specialist to build the multi-entity chart of accounts (raised by @bonaventure-wong)
  - Why: All expenses currently land in the US entity despite Singapore, Japan and UK entities existing, and intercompany reclassification is not being done. The CEO has no time to tutor 2026-06-09-finance, so the setup is being bought in.
  - Definition of done: A Xero specialist is engaged and the multi-entity chart of accounts and intercompany journal process is configured and documented for Ann to operate unaided.
  - Depends / related: Depends on CEO budget approval, the Xero platform, the Airwallex sync into Xero, and the Singapore/Japan/UK entity structure. Related to the Airwallex 2026-06-09-finance integration.
  - Owner reasoning: Explicit delegation by the CEO to Ann, reported in the meeting as an instruction he has already given her directly ('I told her'); she owns the Xero ledger.
  - Parent task hint: Xero multi-entity accounting setup
  - Related existing tasks: Xero multi-entity accounting setup, Airwallex 2026-06-09-finance integration
  - Dedupe search terms: Xero specialist, multi-entity chart of accounts, intercompany journal, Ann Greed, entity expense allocation
  - Evidence: Bonaventure Wong: just go and get Zero someone who is an expert, pay him, get it set up and you can run it

## 🎯 This week

- @AI office team Treat validation of the expert system by Rosa Wu, Lysander Liu and Spike as the immediate priority over other knowledge-system work. (raised by @bonaventure-wong)
- @bonaventure-wong Reach out to John on Slack and show him what the knowledge base can already do, without derailing his focus on understanding the existing Singapore setup. (raised by @jehad-altoutou)
- @bonaventure-wong Hold a one-to-one with Michael Bruck to work out whether the proposed engineering headcount overlaps with the AI office platform and infrastructure work.
- @jehad-altoutou Send Steve the expert system's answer to his question about how sensor data is stored, now that the answer has been verified as good.
- @AI office team Keep documenting how the knowledge system is being built while building it, rather than leaving the method undocumented in a sandbox. (raised by @bonaventure-wong)
- @AI office team Show Ann Greed how to use Claude as an Excel plugin instead of uploading entire spreadsheets into the prompt, when she is back in the office. (raised by @jehad-altoutou)
- @AI office team and project management team Continue adapting the knowledge system for Emma McCall's training instance together with the project management team. (raised by @jehad-altoutou)

## 🏔️ Long horizon

- Build 'Alexandria' -- a centralised library of company knowledge that departments subscribe to alongside their local vaults, starting with the tech stack. (owner: @jehad-altoutou; horizon: quarter)
- Replace manual cross-department sharing with a publish/subscribe messaging layer between vaults, so a meeting touching 2026-06-09-finance or HR automatically offers the relevant slice to that department's vault. (owner: @jehad-altoutou; horizon: quarter)
- Stand up a single cloud portal where everyone gets an account and services are provisioned per role, so HR logging in lands on the HR platform and each user sees only their permitted vaults. (owner: @jehad-altoutou; horizon: quarter)
- Run Singapore as a roughly 60-day cloud project with a live POC, then move to the UK, then produce a complete architecture for the multi-cloud rollout including backup, security and data sovereignty. (owner: @bonaventure-wong; horizon: quarter)
- Solve data egress for the Wonder project, expected to land in four to five months in a market with strong data-sovereignty rules, possibly by landing data in Hong Kong first and moving it onward. (horizon: quarter)
- Build middleware between Airwallex and Xero that tags the correct entity on the bank/bill feed before it lands in Xero -- parked for now but to be kept in mind.
- Consider hiring a Vacuum Labs fintech engineer to build accounting logic in code rather than depending on Xero's constrained API surface. (owner: @jehad-altoutou)
- Explore a merchant-banking arm with departing investment-banking leadership, using private equity as the route into Asian owners of hard assets, as Janus is already doing with Wonder. (owner: @bonaventure-wong; horizon: year)
- Hold AI tooling at a fixed cost per seat as usage spreads to Slack and other interfaces, rather than a metered token bill. (owner: @jehad-altoutou)
- Keep headcount structurally low because the knowledge system carries the onboarding and support load that would otherwise need people. (owner: @bonaventure-wong)

## Findings

- The knowledge system answered a real engineering question about the tech stack correctly without the source code being touched -- the concept of a derived knowledge layer over a code base is proven. (stated by @jehad-altoutou)
- The system is unusually token-efficient because it walks the knowledge tree with ordinary CPU search rather than launching a vector search per query; the LLM is only invoked once, at the end, to compose the answer from what was found. (stated by @jehad-altoutou)
- Regenerating a whole artefact for every small change is what burns AI usage limits: Simon rebuilds the entire English PowerPoint deck each time he edits the Russian one, and hits the limit every ten to thirty minutes. (stated by @bonaventure-wong; confidence: medium)
- Xero's integration surface is effectively read-only because of its old code base, while Airwallex exposes agent-grade write operations -- a payment card can be provisioned for a named vendor, department and limit from a single prompt. (stated by @jehad-altoutou)
- Once a transaction has landed in Xero the entity assignment is hard to change, so entity tagging has to happen upstream in the Airwallex-to-Xero path. (stated by @jehad-altoutou)
- All company expenses are currently booked to the US entity even though Singapore, Japan and UK entities exist, and no intercompany reclassification is happening. (stated by @bonaventure-wong)
- The tech stack as described by the knowledge system: sensor data is collected into a Redis database, moves through Kafka to the cloud server, and is processed and analysed there. (stated by @jehad-altoutou; confidence: medium)
- Department vaults are diverging in structure according to what each department produces -- the CEO's vault is evolving differently from marketing's and the AI office's, with the shared base flow held in CLAUDE.md instructions plus per-department tailoring. (stated by @jehad-altoutou; confidence: medium)
- Euclid Wong was shown the knowledge base being queried, was visibly enthusiastic, and supplied the AWS architecture diagram to be fed in -- the first unprompted pull from IT operations. (stated by @jehad-altoutou; confidence: medium)
- A containerised Slack interface (Nano Claude, modelled on OpenClaw but smaller and more secure, running on the Claude Agent SDK with its own copy of the knowledge base) works well in read-only testing on a laptop. (stated by @jehad-altoutou; confidence: medium)
- Janus's role on the incoming project is the financial layer while the operational layer belongs to the sister company, which is what makes billing and data segregation on that project non-trivial. (stated by @bonaventure-wong; confidence: medium)
- The regional property market is weak: hotels are running deep discounts to fill rooms, and rental renewals among Bonaventure's contacts came in about 30% below the prior level across most properties. (stated by @bonaventure-wong; confidence: medium)
- Building the HR platform in-house gives direct deployment access, so features and technology changes ship immediately instead of queuing behind an IT approval and upload cycle. (stated by @jehad-altoutou; confidence: medium)

## Open questions

- What mechanism will grant departments access to the shared centralised knowledge vault alongside their own local vault? (raised by @jehad-altoutou)
- How will data be extracted from the Wonder project's market given its strong data-sovereignty rules, and where should it land first? (raised by @bonaventure-wong)
- Is Xero building a full accounting system under its 'T0' initiative, and does that change Janus's build-versus-buy position on 2026-06-09-finance automation? (raised by @jehad-altoutou)
- Can Janus build middleware that assigns the correct entity to Airwallex bills and invoices before they post into Xero? (raised by @bonaventure-wong)
- Does the proposed engineering headcount overlap with the platform and infrastructure work the AI office is already doing? (raised by @bonaventure-wong)
- How will the incoming project be billed and its data segregated, given Janus holds the financial layer and the sister company holds the operational layer? (raised by @bonaventure-wong)

## Blockers

- Multi-entity accounting is stuck because Ann Greed cannot yet post intercompany journal entries and Bonaventure has no time to walk her through it. (blocks: [[xero-multi-entity-accounting]]; owner: @ann-greed)
- The HR platform is complete to roughly 98-99% and cannot go live until HR, specifically Theresa Wong and Mariam Mahmood, approve the remaining small items. (blocks: [[hr-management-platform]]; owner: @theresa-wong)
- Emma McCall cannot start the certification syllabus until she has spent more time with the subject-matter experts and worked out how to structure it, even though the expert system is ready for her. (blocks: [[certification-programme]]; owner: @emma-mccall)
- Cross-vault publishing stays manual until every vault runs in the cloud, so the publish/subscribe layer between departments cannot be built yet. (blocks: [[department-federation]]; owner: @jehad-altoutou)
- UAE expansion and any Emaar engagement are blocked by capital already committed to Singapore and the UK, and by Janus not being permitted to work onshore there. (owner: @bonaventure-wong)
- Fireflies attributed the whole meeting to two speakers when three attended, folding Michael Bruck's contributions into Jehad Altoutou's track, so ownership of decisions and tasks from this meeting cannot be verified from the transcript alone.

## Tool mentions

- [[redis]] — database collecting sensor data in the platform data flow
- [[kafka]] — transport from sensor collection to the cloud server
- [[aws]] — Singapore cloud infrastructure and the architecture diagram fed into the knowledge base
- [[claude]] — front end and agent framework for the vaults
- [[claude-agent-sdk]] — what the Slack interface runs on, and the reason deck generation is uncertain
- [[nano-claude]] — containerised Slack agent holding a copy of the knowledge base
- [[openclaw]] — the model Nano Claude was built from, but smaller and more secure
- [[slack]] — proposed single interface to the knowledge system instead of Claude directly
- [[github]] — canonical master record for all vaults once they run in the cloud
- [[gemini]] — where Bonaventure does most of his generation work, and a possible future agent host
- [[xero]] — accounting system of record, with a read-only integration surface
- [[airwallex]] — agent-grade 2026-06-09-finance operations including one-shot card provisioning
- [[microsoft-excel]] — recommended as a Claude plugin target instead of uploading whole spreadsheets
- [[powerpoint]] — cited as the inefficient workflow burning usage limits on deck regeneration
- [[linkedin]] — sourcing channel built out against Vacuum Labs engineers ahead of job postings
- [[vacuum-labs]] — candidate pool for a fintech engineer who could build accounting logic in code

## Topics

- shared knowledge vault
- role-based access control
- token efficiency
- bloom's taxonomy
- xero airwallex entities
- singapore cloud poc
- hiring and headcount
- data sovereignty

## Related

- Project: [[prime-radiant]] — the vault and knowledge system that is the primary subject of the meeting
- Project: [[institutional-memory-wiki]] — the tech-stack knowledge base proven out and slated for the shared vault
- Project: [[department-federation]] — cross-vault publish/subscribe and the shared vault subscription model
- Project: [[certification-programme]] — Emma McCall's syllabus and the Bloom's Taxonomy learning levels
- Project: [[janus-digital-singapore]] — the 60-day Singapore cloud project with a live POC that John is running
- Project: [[uk-market-entry]] — named as the market after Singapore and where capital goes next
- Project: [[wonder-shopping-malls]] — expected win in four to five months, driving the data-sovereignty question
- Project: [[janus-digital-hiring-plan]] — job postings, engineering headcount doubts, and the Emaar candidate
- Vendor: [[airwallex]] — agent-grade 2026-06-09-finance operations and the reason Janus stays on Xero
- Vendor: [[xero]] — accounting system of record with a read-only integration surface
- Vendor: [[aws]] — Singapore cloud infrastructure John is assessing, architecture diagram ingested
- Vendor: [[vacuum-labs]] — target pool for a fintech engineering hire
- Vendor: [[emaar]] — possible client and source of a senior MEP hire, deferred with UAE market entry
- Concept candidate: Alexandria — proposed name for the centralised shared library of company knowledge
- Concept candidate: Blooms Taxonomy — learning-level framework incorporated into the knowledge system
- Concept: [[morgan-stanley]] — Bonaventure is meeting 'Morgan, the head of investment banking' with the chairman and CEO about market access -- likely Morgan Stanley, unconfirmed
- Person: [[emma-mccall]] — contributed Bloom's Taxonomy; her training instance is being adapted, syllabus pending
- Person: [[rosa-wu]] — named validator of the expert system and holder of documents to ingest; currently in Shanghai
- Person: [[lysander-liu]] — named validator of the expert system
- Person: [[spike]] — named validator of the expert system
- Person: [[euclid-wong]] — supplied the AWS architecture diagram and was shown the knowledge base being queried
- Person: [[ann-greed]] — being eased into the system; owns the Xero multi-entity fix and the external specialist hire
- Person: [[theresa-wong]] — requested HR platform changes and holds the sign-off gate
- Person: [[mariam-mahmood]] — requested HR platform changes alongside Theresa
- Person: [[andrew-soane]] — his vault is evolving differently from the CEO's; also in Shanghai
- Person: [[john]] — new Singapore AWS hire, read-only on AWS, should query the knowledge base instead of reading documents -- surname not stated
- Person: [[steve]] — candidate whose sensor-data question was used to test the expert system; scope alignment underway -- surname not stated
- Person: [[alpen]] — prior Dubai/MEP contact who disappeared, motivating interest in the Emaar executive as a hire

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Michael Bruck: inferred from context; currently `michael-bruck`. Email michaelb@janusd.com is on no person page; michael-bruck is the parser's choice.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KW8WE7J41T667WDZ2HBPAX56)
