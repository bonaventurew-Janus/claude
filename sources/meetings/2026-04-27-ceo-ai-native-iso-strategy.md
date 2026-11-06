---
type: source
source_type: meeting
title: CEO AI-Native Operating Model and ISO Strategy
slug: 2026-04-27-ceo-ai-native-iso-strategy
created: 2026-04-27
captured_by: bonaventure-wong
attendees: [michael-bruck, bonaventure-wong, dxb-wework-cr02-ideahub]
duration_min: 52
fireflies_id: 01KPM38BM7KG01CN02JWTEKJTZ
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-28T08:19:25Z"
parser_version: 6
summary: "Bonaventure and Michael worked through how Janus turns its undocumented business processes into machine-readable specs as the foundation of an AI-native operating model, with ISO implementation (9004 plus layered security/privacy standards) named as the current top priority and Simon as the external"
topics: [iso-implementation, process-digitization, ai-native-operating-model, saas-productization, rfq-procurement, process-tooling-selection, n8n-infrastructure, ai-spend-control]
decisions: [processes-as-text-specs, rfq-minimum-three-comparable-quotes, department-heads-own-their-own-rfqs, iso-implementation-is-top-priority, n8n-hosted-on-hostinger-for-development, stay-model-agnostic-and-benchmark-continuously]
action_items_count: 5
confidence_overall: high
original_title: AI Native - CEO
related: [2026-04-27-crm-platform-selection, ai-native, iso-implementation]
meeting_qa_status: awaiting-curator
meeting_qa_at: 2026-11-06T08:28:44Z
meeting_qa_blocked_count: 3
meeting_qa_score: 0.78
meeting_qa_version: 1
meeting_qa_blocked_on: "other, person_merge, privacy"
non_person_attendees: [dxb-wework-ideahub-room]
people_review: pending
---

# CEO AI-Native Operating Model and ISO Strategy

**Date:** 2026-04-27
**Attendees:** [[michael-bruck]], [[bonaventure-wong]], [[dxb-wework-cr02-ideahub]]
**Duration:** 52 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KPM38BM7KG01CN02JWTEKJTZ)

---

## Summary

Bonaventure and Michael worked through how Janus turns its undocumented business processes into machine-readable specs as the foundation of an AI-native operating model, with ISO implementation (9004 plus layered security/privacy standards) named as the current top priority and Simon as the external facilitator. On tooling they converged on capturing each process as a precise text/markdown spec that can be rendered to a flowchart or PDF on demand, rejecting Figma as the source of truth because it has no textual representation and is token-expensive over MCP; Notion is the leading candidate repository (multi-page, linkable, Claude reads and writes it well) but cannot render graphics, so the final toolkit stays open until Bonaventure meets Simon on 28 April. Bonaventure set a hard operating rule that each department head owns their own ISO documentation and their own RFQs: Michael must not hand Andrew the CRM RFQ he already generated with Claude in ten minutes, only the technical requirements, because the point is to make every department head self-sufficient. The RFQ policy itself was fixed at minimum three comparable quotes against a single written brief, presented to Finance for sign-off, per ISO 9004 — Andrew's two-name shortlist for marketing agencies is not acceptable, and the CRM evaluation (HubSpot, Pipedrive, Salesforce, Monday.com) must run the same way with a functional pass before a commercial pass. Operationally, n8n now runs on a fixed-cost Hostinger server in Malaysia for development with production later moving to client-owned clouds, and Bonaventure flagged unexplained Anthropic API charges hitting Airwallex card 6076 since 23 April (roughly $50 one day, $88 on a Saturday, recurring $11 top-ups) which are not on Michael's card 4095 and point to the infrastructure team and Lysander. Strategically, Bonaventure framed the whole effort as building the engine on Janus as a guinea pig and then selling it — a processes-plus-AI-agents SaaS, an HR/recruiting matching engine, and a separate infrastructure company treating Janus as its first customer — pivoting the group away from pure PropTech.

## Decisions

- [[processes-as-text-specs]] — Process specs are authored as text, rendered to visuals on demand
- [[rfq-minimum-three-comparable-quotes]] — All procurement requires three comparable quotes against one written brief
- [[department-heads-own-their-own-rfqs]] — Department heads write their own RFQs; AI Office supplies tools not deliverables
- [[iso-implementation-is-top-priority]] — ISO implementation is the current top priority, department by department
- [[n8n-hosted-on-hostinger-for-development]] — n8n runs self-hosted on Hostinger at fixed cost for development
- [[stay-model-agnostic-and-benchmark-continuously]] — Stay model-agnostic and benchmark coding models against each other

## Action items

- [ ] @bonaventure-wong Agree ISO standard set and layering with Simon and review his process-tracking tool (due: 2026-04-28)
  - Why: The agreed ISO standard set is the premise for the process specs and therefore for the toolkit choice. Simon has already built process-tracking software that may remove the need to procure a separate tool.
  - Definition of done: Written list of the ISO standards Janus will implement and how they layer, plus a documented verdict on whether Simon's existing tool becomes the process repository.
  - Depends / related: Depends on Simon (external ISO consultant). Feeds the toolkit decision that Michael and Simon will test, and the department-by-department ISO documentation push.
  - Owner reasoning: First-person commitment: Bonaventure opened the meeting saying he sees Simon tomorrow and that he personally needs to agree the standard set with him; he also said he would find out about the tracking software tomorrow.
  - Parent task hint: ISO implementation programme
  - Related existing tasks: ISO implementation programme
  - Dedupe search terms: ISO 9004, Simon, process repository, standards layering
  - Evidence: Bonaventure Wong: Because I need to agree with him what ISO we're going to implement
- [ ] @bonaventure-wong Trace unexplained Anthropic API charges on Airwallex card 6076 with the infrastructure team
  - Why: Recurring Anthropic API charges are hitting card 6076 with no identified owner, while Michael controls the only key he knowingly issued and reports minimal API use. Untracked AI spend breaks the cost model for the AI-native build.
  - Definition of done: Owner of the card 6076 charges identified, spend stopped or moved onto the controlled key/sandbox account, and all charges from 23 April onwards accounted for.
  - Depends / related: Depends on Lysander Liu and the infrastructure team, Airwallex transaction records, and the Anthropic console billing view. Related to the ISO expense-process documentation work.
  - Owner reasoning: First-person commitment. Bonaventure spotted the charges live in Airwallex during the call, established they were not on Michael's card 4095, and said he would go to the infrastructure team himself.
  - Parent task hint: AI tooling spend tracking
  - Related existing tasks: AI tooling spend tracking
  - Dedupe search terms: Anthropic API, card 6076, Lysander, Airwallex charges, API key
  - Evidence: Bonaventure Wong: And it was starting from 23rd April onwards.
- [ ] @michael-bruck Benchmark OpenAI Codex GPT-5.5 against Claude Code on building n8n workflows (raised by @bonaventure-wong)
  - Why: If a coding model can reliably generate n8n workflows, the reusable automation applets can be manufactured quickly rather than hand-built. It also gives the model-agnostic posture a concrete, repeatable test case.
  - Definition of done: At least one real n8n workflow attempted with Codex/GPT-5.5 and with Claude Code, with a written verdict on quality, speed and cost shared with Bonaventure.
  - Depends / related: Depends on the n8n instance on the Hostinger server and on Codex API spend, which will show up as new API charges. Related to the model-agnostic benchmarking decision.
  - Owner reasoning: Bonaventure asked whether Codex could create the n8n workflows and Michael committed in the first person to trying it; Michael is the one already running the Codex evaluation and paying for it.
  - Parent task hint: Coding model evaluation
  - Related existing tasks: Coding model evaluation, n8n automation build
  - Dedupe search terms: Codex, GPT-5.5, n8n workflow, Claude Code, model benchmark
  - Evidence: Michael Bruck: We could use codecs for N8N, right.
- [ ] @andrew-soane Run the CRM and marketing-agency RFQs with three comparable quotes for Finance approval (raised by @bonaventure-wong)
  - Why: The current agency shortlist is two names, which fails the ISO 9004 requirement for three comparable quotes, and the brand identity engagement has a price but no defined scope of deliverables. The exercise should also test whether a paid CRM is needed at all versus a simple contact list.
  - Definition of done: One written brief issued to three or more agencies and three or more CRM vendors, a like-for-like comparison of scope, deliverables, timeline and price, and a recorded Finance sign-off.
  - Depends / related: Depends on technical requirements from Michael Bruck and on Finance approval. Candidates named: HubSpot, Pipedrive, Salesforce, Monday.com. Functional pass comes before the commercial pass.
  - Owner reasoning: Direct delegation. Bonaventure stated repeatedly that Andrew has to do the RFQ himself and present three options to Finance, and explicitly blocked Michael from handing him a pre-generated version. Andrew was not in the meeting, so he needs to be told.
  - Parent task hint: CRM platform selection
  - Related existing tasks: CRM platform selection, Marketing agency selection
  - Dedupe search terms: RFQ, CRM selection, marketing agency, three quotes, Andrew Soane, brand identity brief
  - Evidence: Bonaventure Wong: Three comparable quotes, not a short list of two, which he gave us.
- [ ] @michael-bruck Send Andrew only the CRM technical requirements, not the generated RFQ (raised by @bonaventure-wong)
  - Why: Handing over a finished RFQ would undercut the rule that department heads become self-sufficient at procurement, but Andrew genuinely lacks the technical content, so technical requirements are the legitimate AI Office contribution.
  - Definition of done: Andrew has the CRM technical requirements in writing and has not received Michael's pre-generated RFQ document.
  - Depends / related: Depends on Andrew Soane asking for the requirements. Bound to the decision that department heads own their own RFQs.
  - Owner reasoning: Direct delegation. Michael had already drafted the RFQ but deliberately held it to check with Bonaventure first; Bonaventure instructed him not to send it and to pass only the technical requirements.
  - Parent task hint: CRM platform selection
  - Related existing tasks: CRM platform selection
  - Dedupe search terms: technical requirements, CRM RFQ, Andrew Soane, AI Office handover
  - Evidence: Bonaventure Wong: Okay, don't give it to me. You need him to do it.

## 🎯 This week

- @bonaventure-wong Hold the scheduled call with Andrew to set the RFQ expectations for the CRM and marketing-agency selections.
- @all department heads Every department head pulls their existing process documentation together for ISO, ahead of the toolkit being fixed and tested between Michael and Simon. (raised by @bonaventure-wong)
- @michael-bruck Share the sample RFQ he generated with Bonaventure only, as a reference for the company RFQ template.
- @bonaventure-wong Develop the simple one-page RFQ template he has described verbally but not yet written, so departments have something to work from. (raised by @michael-bruck)

## 🏔️ Long horizon

- Build the AI-native operating engine on Janus itself as the guinea pig, then productise and sell it as a SaaS offering — described as a digital twin of a company's processes run by AI agents — to companies that are lost on AI adoption. (owner: @bonaventure-wong; horizon: year)
- Pivot the group out of pure PropTech towards an AI-native data and services business, using PropTech and asset-management data access as the entry wedge with property managers and the JLLs of the world. (owner: @bonaventure-wong; horizon: year)
- Push the ISO implementation towards real-time auditing so Janus redefines what the standards look like and could itself become a real-time auditor. (owner: @bonaventure-wong; horizon: quarter)
- Build an HR and recruiting matching engine trained on rich hiring, career-history and training data, and offer it to the market as the secret sauce behind a talent platform. (owner: @bonaventure-wong; horizon: year)
- Spin the infrastructure and AI build team into a separate infrastructure company or domain that treats Janus as a paying customer, so the internal engagement becomes the template for serving external customers. (owner: @bonaventure-wong; horizon: year)
- Move n8n and the automation stack off the Hostinger development server onto client-owned clouds such as AWS for production, because clients will not let Janus touch their data; provisioning waits for a real infrastructure and DevOps team. (owner: @michael-bruck; horizon: quarter)
- Run facilitated ISO sessions department by department where Simon guides each group through explaining their process, with the recorded transcript becoming the prompt that generates the rest of the documentation inside a skills framework. (owner: @michael-bruck; horizon: weeks)
- Harden the internal engine into a sellable service: external data-in/data-out processing to minimise client security exposure, five-nines stability, plus GDPR, privacy and security compliance layers and a Janus SLA layer for latency and quality. (owner: @michael-bruck; horizon: quarter)

## Findings

- Figma has no textual representation of its diagrams, so every read/write cycle through MCP is token-intensive and cannot be round-tripped by agents; a text-described flowchart format (the same technique used in HTML, PostScript and computer-aided design) can be rendered to a visual only when a human or auditor needs it. (stated by @michael-bruck)
- Unexplained Anthropic API charges have hit Airwallex card 6076 since 23 April — roughly $50 on one day, about $88 on a Saturday, plus recurring $11 top-ups — and are not on Michael's card 4095, pointing at the infrastructure team and Lysander, even though Michael issued Lysander a key and a sandbox account he believed he controlled. (stated by @bonaventure-wong)
- Notion is the leading candidate for the process repository because it is multi-page, supports linking pages to each other and to external sources, has per-user access control, and Claude reads and writes it effectively — but it cannot render graphics, so flowcharts must be produced elsewhere and embedded. (stated by @michael-bruck)
- No department currently has documented processes — Michael expects that asking a department head to state their expense approval process would not produce an answer, and that expenses actually split into at least three distinct flows: invoices that must be paid, individual out-of-pocket or travel expense reports, and subscription payments that hit a card directly. (stated by @michael-bruck)
- Michael's standard first step for evaluating any tool before it enters the registry is a targeted deep-research pass that takes the requirements, reads all publicly available information plus third-party reviews and analysis, and produces a comparison report — which both raises the starting level of vendor conversations and works as an undisclosed truth check on what vendors claim. (stated by @michael-bruck)
- Michael generated a complete CRM RFQ/RFP with Claude from Andrew's requirements list in five to ten minutes, including the technical sections Andrew could not have written himself. (stated by @michael-bruck)
- OpenAI has split Codex out as a separate coding/agent UI alongside the ChatGPT app and released GPT-5.5 behind it; in Michael's limited testing it is impressive for writing software and its third-party and MCP integrations (he connected it to Gmail among others) are better than Claude's, but it is more expensive. (stated by @michael-bruck; confidence: medium)
- Michael reports that Google is behind on coding tooling to the point that it uses Claude as its own programming engine, and that Sergey Brin has taken over to address it. (stated by @michael-bruck; confidence: medium)
- The skills spec (Claude's, and now followed by OpenAI) is effectively a programming language that reads like English — do this, then that, if this then that — which means an ISO process flow could be converted directly into a skill, and Simon's existing tooling might be the basis for it. (stated by @michael-bruck; confidence: medium)
- Michael's implementation ladder for automating a documented process: rigid deterministic steps become Python code, steps needing analysis are handed to an LLM, and work needing real decision-making or cross-department coordination goes to an agent that calls the simpler tools. (stated by @michael-bruck)

## Open questions

- Which toolkit should Janus use to author and store its process specs so that token use stays low, agents can read and write them, and visuals can still be rendered inline? (raised by @michael-bruck)
- Is the property and asset-management data Janus collects meant to generate Janus's own billable hours, or to be handed to clients so they generate theirs — and how should the SaaS economics be structured around that? (raised by @bonaventure-wong)
- How should ISO document a process step that is deliberately lifted out of the main flow, such as expense approval happening in Slack rather than inside Airwallex? (raised by @bonaventure-wong)

## Tool mentions

- [[figma]] — considered for authoring process flowcharts but rejected as the source of truth because it has no text representation
- [[notion]] — leading candidate repository for linked process documentation, integrates well with Claude
- [[n8n]] — automation platform self-hosted by Janus, target for reusable applets and Codex-built workflows
- [[hostinger]] — hosting vendor chosen for the self-hosted development server in Malaysia at fixed cost
- [[airwallex]] — expense and card system whose approval flow must be documented for ISO, and where the unexplained API charges were spotted
- [[slack]] — proposed channel for expense approvals, raising the question of how an externalised approval step is documented for ISO
- [[openai-codex]] — separate OpenAI coding UI running GPT-5.5, under active evaluation against Claude Code including for n8n
- [[claude]] — used to generate the CRM RFQ in minutes and as the benchmark coding tool; also Google's reported internal programming engine
- [[anthropic-api]] — source of the unexplained recurring charges on card 6076 under investigation
- [[gemini]] — named alongside Claude as an adequate tool for a department head to generate an RFQ
- [[hubspot]] — CRM candidate in the RFQ shortlist
- [[pipedrive]] — CRM candidate in the RFQ shortlist
- [[salesforce]] — CRM candidate in the RFQ shortlist
- [[monday-com]] — CRM/work-management candidate singled out as very good in the RFQ shortlist
- [[google-sheets]] — cited as the free baseline a paid CRM must justify itself against
- [[aws]] — named as the production target once automation moves onto client-owned cloud

## Topics

- iso-implementation
- process-digitization
- ai-native-operating-model
- saas-productization
- rfq-procurement
- process-tooling-selection
- n8n-infrastructure
- ai-spend-control

## Related

- Person: [[simon-tarskih]] — external ISO consultant and facilitator; Bonaventure meets him 28 April to agree standards and review his process-tracking tool
- Person: [[andrew-soane]] — marketing lead who must run the CRM and agency RFQs and present three comparable quotes to Finance
- Person: [[ann-greed]] — told by Bonaventure to get the RFQ process going across the company
- Person: [[lysander-liu]] — infrastructure team member suspected of generating the unexplained Anthropic API charges on card 6076
- Vendor: [[hostinger]] — selected hosting vendor for the self-hosted n8n development server
- Vendor: [[notion]] — leading candidate repository for the digital process library
- Vendor: [[figma]] — rejected as source of truth for process specs due to lack of text representation
- Vendor: [[openai-codex]] — coding tool under evaluation against Claude, including for building n8n workflows
- Vendor: [[airwallex]] — expense and card platform whose approval flow must be documented under ISO
- Project: [[ai-native-saas-product]] — long-horizon productisation of the internal AI-native engine as an external SaaS offering
- Concept candidate: Ai Native Operating Model — the organising idea of the meeting: documented processes as the substrate for agents that run the company
- Concept candidate: Real Time Iso Auditing — Bonaventure's intent to push ISO towards continuous real-time audit so Janus could act as an auditor itself

## Related meetings

- related: [[2026-04-27-crm-platform-selection]] — Michael refers to a same-day conversation with Andrew on CRM platform selection and marketing agencies, which produced the requirements list and the Claude-generated RFQ discussed here

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KPM38BM7KG01CN02JWTEKJTZ)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.78
- Rationale: Full 920-line raw transcript read end to end: the v5 digest and meeting note are accurate and well-evidenced, both the AI-native-operating-model theme and the ISO 9004 strategy theme are genuinely central and substantiated (not a title fabrication), and no high-value decision/action/finding was missed. However the meeting's own processing has left concrete vault defects: two entries in frontmatter attendees are the same WeWork conference-room resource listed twice, there are now two near-duplicate RFQ decision pages both sourced only to this meeting, the 'Lysander' identity used in the sensitive card-6076 spend investigation is split across three low-confidence person pages (one of which the vault itself flags identity_confidence: low), and the iso-implementation project page central to this meeting is still an empty stub. These are fixable with linking/review, not a rewrite.
- Transcript coverage: full
- Applied:
  - linked concepts/ai-native-operations.md to sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md
  - linked projects/iso-implementation.md to sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md
- Recommended knowledge updates:
  - link_only: concepts/ai-native-operations (0.85)
  - enrich_existing: projects/iso-implementation (0.9)
- Review required:
  - other: sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md frontmatter attendees list - Frontmatter attendees list both 'dxb-wework-ideahub-room' and 'dxb-wework-cr02-ideahub' as if they were two distinct attendees. They are the same Google Calendar room resource (c_1884sqi5fjfuch7fmoromctbid992@resource.calendar.google.com, the Dubai WeWork IdeaHub room) — 'dxb-wework-ideahub-room' is only an alias absorbed into people/dxb-wework-cr02-ideahub.md, which is itself a non-person stub with person_status: external and confidence: low. The candidate-context attendee resolver already reached the same conclusion (status: unknown, stub_hint: 'Not a person ... should be filtered out of attendee lists'). Recommend dropping both entries from attendees; do not create or enrich any person page for either, and do not treat this as two separate resource accounts.
  - person_merge: people/lysander.md, people/lysander-liu.md, people/lysander-rosa.md - The transcript names only a bare first name, 'Lysander' (once mis-transcribed as 'Linzenda'), in the sensitive context of unexplained Anthropic API charges on Airwallex card 6076 pointing at the infrastructure team. The digest/meeting note resolved this to 'Lysander Liu' by surname inference from other meetings, but people/lysander-liu.md itself is marked identity_confidence: low, and a separate bare people/lysander.md stub also lists this exact meeting as a source — i.e. the same single mention has been attributed to two different person pages in parallel. A third page, people/lysander-rosa.md, adds a further possible identity. Given this is an active, unresolved financial-irregularity discussion naming an employee, the surname attribution should not be treated as settled; recommend a human identity-resolution pass to confirm whether lysander / lysander-liu / lysander-rosa are one, two, or three people before further enrichment or any action tied to spend accountability.
  - privacy: sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md frontmatter audience/sensitivity (currently audience: department, departments: [office-of-ceo], sensitivity: dept) - Per the v5 relaxed-classification guidance, routine internal syncs should default to department rather than ceo-only, and this meeting is already scoped to the narrow office-of-ceo department rather than broadcast company-wide, which is a reasonable reading. However the transcript contains two categories of genuinely CEO-sensitive content: (1) a live, unresolved suspected-misuse-of-company-card investigation naming a specific employee (Lysander) by first name, and (2) an unannounced major strategic pivot of the whole group away from PropTech toward an AI-native SaaS/HR-data business. Recommend a human check on whether department-level (office-of-ceo) audience is sufficiently restrictive for this specific meeting or whether ceo-only/restricted is more appropriate given the personnel-sensitive and pre-announcement strategic content; leaving as-is is defensible but not verified against the vault's audience taxonomy.

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- DXB Wework-8-CR02 (5) [Ideahub]: not confirmed by the transcript (inferred surname 'wework 8 cr02' is never said in the transcript); candidates: `dxb-wework-cr01`, `dxb-wework-cr02-ideahub`, `jdg-cr03`.
