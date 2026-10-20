---
type: source
source_type: meeting
title: AI-Native Stack Intro with Jono Austin
slug: 2026-06-11-ai-native-stack-intro-jono-austin
created: 2026-06-11
captured_by: bonaventure-wong
attendees: [bonaventure-wong, jono-austin, jdg-cr02, michael-bruck, rishipal-singh, sunshine-v, mariam-mahmood]
duration_min: 61
fireflies_id: 01KTTQPTPAW5QV0VNYGKX7VQQ6
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-30T04:13:43Z"
parser_version: 5
summary: "Bonaventure Wong convened an introduction between Jono Austin (incoming CTO, external at this point) and the AI Office lead speaking from the Dubai room account, framing Janus's internal AI-native stack as a deliberate sandbox on a separate domain and Slack that is meant to become a commercial offer"
topics: [ai-native-operating-model, institutional-memory, agent-frameworks, build-vs-buy, crm-selection, cloud-infrastructure, data-sovereignty, enterprise-ai-adoption, engineering-hiring, website-rebuild]
decisions: [guard-non-technical-access-behind-containerized-agent, reject-salesforce-for-marketing-crm, claude-generated-html-decks-replace-powerpoint]
action_items_count: 3
confidence_overall: high
original_title: Meeting/Discussion with Jon
people_review: pending
speaker_resolution: inferred
people_binding_sha: be342fb84cd9e050
meeting_qa_score: 0.84
meeting_qa_at: 2026-10-05T09:08:47Z
meeting_qa_version: 1
meeting_qa_status: awaiting-curator
meeting_qa_blocked_on: "person_merge, topic_merge"
meeting_qa_blocked_count: 2
digest_body_sha: 864add56b7fc4de0
---

# AI-Native Stack Intro with Jono Austin

**Date:** 2026-06-11
**Attendees:** [[bonaventure-wong]], [[jono-austin]], [[jdg-cr02]], [[michael-bruck]], [[rishipal-singh]], [[sunshine-v]], [[mariam-mahmood]]
**Duration:** 61 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KTTQPTPAW5QV0VNYGKX7VQQ6)

---

## Summary

Bonaventure Wong convened an introduction between Jono Austin (incoming CTO, external at this point) and the AI Office lead speaking from the Dubai room account, framing Janus's internal AI-native stack as a deliberate sandbox on a separate domain and Slack that is meant to become a commercial offering - AI agents as a service for institutions, starting with financial reporting from operating level to IC/board level and then marketing, HR, certification and training. The AI Office walked through the institutional-memory build: every meeting transcript ingested into an LLM wiki of several thousand markdown files with frontmatter for progressive discovery, a CLAUDE.md rulebook, lint passes for broken links and orphans, Linear for project tracking, and continual distillation rather than RAG. The system currently runs on individual laptops synced through GitHub and is explicitly not ready for global use: the repo has a tendency to lock, and every install or fix means an engineer working directly on someone's machine, so the stated target is containerised cloud hosting with Slack as the user-facing interface and a sandboxed agent (Nano Claw, after Open Claw was judged too dangerous) in front of Claude Cowork, because a non-technical user has already broken the system once. Jono recommended the open-source Hermes framework as a provider-agnostic abstraction and guardrail layer; Michael committed to evaluating it and plugging it into the Claude Agent SDK, and shared that Claude is strong at applications and documents but bad at cloud provisioning, where Jono's Cloudflare Workers and Terraform experience is the counterweight. Jono also offered to help design the new multi-market website (static HTML output, per-market presence including locally resolving IP addresses) and reported that a top-four Australian bank is spending roughly USD 250-280M per trailing twelve months on Claude, gating non-technical staff behind Microsoft Teams while giving technical staff unfettered access, and found around 9,000 vulnerabilities in a temporary Mythos run. On procurement, Salesforce was rejected outright, Twenty (open source, repo reviewed and rated good, co-founder call held) and Attio remain the CRM shortlist with the Attio demo still pending, and both sides converged on the view that the build-versus-buy needle has swung to build for internal tools. Left unresolved: the coordination layer that would roll department knowledge bases up to CEO level, how 10-20 satellite offices stay connected to a deliberately thin knowledge base, and the Twenty-versus-Attio choice.

## Decisions

- [[guard-non-technical-access-behind-containerized-agent]] — Non-technical staff reach the memory system through a guarded agent in Slack, not Claude Cowork
- [[reject-salesforce-for-marketing-crm]] — Salesforce rejected for the marketing CRM
- [[claude-generated-html-decks-replace-powerpoint]] — Presentations are generated as styled HTML and printed to PDF instead of PowerPoint

## Action items

- [ ] @michael-bruck Evaluate Hermes as the agent abstraction layer for the Prime Radiant stack (raised by @jono-austin; owner confidence: medium)
  - Why: Jono Austin recommended Hermes as a provider-agnostic abstraction that handles persistence, user preferences, environmental constraints and guardrails - the gaps in the current on-device agent stack. It was already on the tracker but untouched.
  - Definition of done: Hermes trialled against the Prime Radiant agent stack, with a written adopt/reject recommendation covering fit with the Claude Agent SDK and the Nano Claw container approach.
  - Depends / related: Depends on Jono Austin's hands-on experience, the Nano Claw prototype, the Claude Agent SDK and the AI Office engineer. Related to the agent front-end / Slack interface work.
  - Owner reasoning: First-person commitment by the AI Office lead speaking from the Dubai room account, after Jono raised Hermes twice and asked him to look at it; the binding of that room account to michael-bruck is inferred from Bonaventure's handover and the michaelb@janusd.com participant email, so confidence is medium rather than high.
  - Parent task hint: Prime Radiant agent front-end and middleware layer
  - Related existing tasks: Adopt/evaluate Hermes framework, Agent front-end for the institutional memory system
  - Dedupe search terms: hermes, agent abstraction layer, claude agent sdk, nano claw, prime radiant
  - Evidence: **jdg-cr02 DXB Office** [23:56]: I'll definitely take a look at it.
- [ ] @Jono Austin Share Cloudflare and static-site architecture guidance for the multi-market Janus website (raised by @michael-bruck; owner confidence: medium)
  - Why: Janus needs a global website plus per-market local presence (including locally resolving IP addresses) and an easy content-update path for the new marketing hire; reviewed CMS options were judged outdated and Claude is unreliable at cloud provisioning.
  - Definition of done: A concrete recommended stack and content-update workflow from Jono Austin, received by Michael and actionable by the AI Office.
  - Depends / related: Depends on Michael Bruck sharing requirements and on the marketing hire's needs. Related to the website rebuild and the finding that agents provision infrastructure badly.
  - Owner reasoning: Jono volunteered directly after the website requirement was described and the offer was accepted on the call; he is external at this point and has no roster or Monday account, so assignee_slug is null and the owner is carried narratively.
  - Parent task hint: Janus website rebuild
  - Related existing tasks: Company website rebuild, Website content management system selection
  - Dedupe search terms: cloudflare workers, static html website, local presence ip, website content management, jono austin
  - Evidence: **Jono Austin** [34:41]: So yeah look more than happy to, to, to have a look and you know, give a hand if, if I can.
- [ ] @michael-bruck Source a full-stack engineer for the AI Office, starting with Vacuum Labs contacts (owner confidence: medium)
  - Why: The AI Office is two people and the current engineer cannot cover cloud/platform work; the cloud migration of Prime Radiant and its integrations need a genuine full-stack engineer. Jono's read is that this skill set stays scarce and valuable.
  - Definition of done: Shortlist of full-stack/platform candidates contacted, at least one in interview for the AI Office role.
  - Depends / related: Depends on the Vacuum Labs alumni network and headcount approval from Bonaventure Wong. Related to the Prime Radiant cloud migration.
  - Owner reasoning: First-person statement of intent by the AI Office lead, who also said he is already going through the Vacuum Labs contact list; the room-account-to-person binding keeps confidence at medium.
  - Parent task hint: AI Office team build-out
  - Related existing tasks: AI Office engineering hire, AI-native office hiring
  - Dedupe search terms: full stack engineer, vacuum labs, ai office hire, platform engineering
  - Evidence: **jdg-cr02 DXB Office** [39:45]: I'm looking for a full stack engineer that can actually build the stuff that we need.

## 🎯 This week

- @michael-bruck Take the Attio demo as the second half of the CRM evaluation alongside Twenty.
- @Jono Austin Do a deep dive on Anthropic's newly released Fable model and feed back what it changes for the agent stack. (raised by @jono-austin)

## 🏔️ Long horizon

- Move the institutional-memory system off individual laptops into containerised cloud hosting so it can be supported centrally and rolled out globally. (owner: @michael-bruck; horizon: quarter)
- Commercialise the internal AI-native stack as AI agents as a service for large institutions, starting with financial data from operating level to IC/board level and extending into marketing, HR, certification and training. (owner: @bonaventure-wong; horizon: year)
- Scale Janus to 10 countries by the end of 2026 and 20 thereafter, with a deliberately thin knowledge base as the connective tissue between satellite offices. (owner: @bonaventure-wong; horizon: year)
- Build the knowledge system as a hierarchy - individual (on-device, small models on unified-memory Macs), department, then company-wide - with department level as the current focus. (owner: @michael-bruck; horizon: quarter)
- Design the platform to be multi-cloud because Janus will enter markets with data-sovereignty rules where AWS is unavailable and only Azure or a local provider exists. (owner: @michael-bruck)

## Findings

- Both sides concluded the build-versus-buy needle has swung hard to build for internal tools: take an open-source product and extend it rather than buy an enterprise suite of which you use a few percent, because internal tools need to be functional, not five-nines. (stated by @jono-austin)
- Claude is strong at application and document work but repeatedly fails at cloud infrastructure provisioning - Janus could not get it to stand up cloud instances, CloudFront and Vercel - whereas Cloudflare Workers deployments have worked consistently for Jono and Terraform generation works but needed a human team to clean up. (stated by @michael-bruck)
- A top-four Australian bank has unleashed Claude across the organisation at roughly USD 250-280 million per trailing twelve months, gating non-technical staff through interfaces such as Microsoft Teams for compliance and risk control while giving anyone in technology unfettered access. (stated by @jono-austin; confidence: medium)
- That same bank was given temporary access to Mythos and it identified around 9,000 vulnerabilities across their internal and external estate, sending them into a panic; Jono's counterpoint is that this class of AI-chained exploit discovery depends on source-code access, so a black-box perimeter is still protective. (stated by @jono-austin; confidence: medium)
- The knowledge base is shared by pushing each person's copy to GitHub and pulling it back down, and the repository has a tendency to lock - which is the stated reason the system is not yet ready for global usage. (stated by @michael-bruck)
- Because the vault is plain markdown with frontmatter and a CLAUDE.md rulebook, the stack is model-agnostic: copying CLAUDE.md to AGENTS.md lets Gemini and Antigravity work against the same knowledge base, and the vendor lock-in lives in the harness and the data, not the model. (stated by @michael-bruck)
- Running the wiki on individual laptops makes support a manual, on-machine job - the team has to go into people's computers - and the system was installed on Bonaventure's laptop two days before a trip, kept alive by Python scripts and cron jobs. (stated by @michael-bruck)
- The website requirement is not just localised content: each market needs a genuine local presence including IP addresses that resolve locally, so Singapore clients see a local footprint, and the content-management systems reviewed were judged outdated. (stated by @michael-bruck; confidence: medium)
- Twenty CRM is fully open source (its founders sold a previous company to Airbnb), the AI Office engineer reviewed the repository and rated the code good, and a co-founder call has already happened; both Twenty and Attio support running headless for agents as well as with a full GUI. (stated by @michael-bruck)
- Edge hardware is becoming a credible deployment target - the RTX/DGX Spark class of combined ARM and Nvidia GPU machines and the laptop ranges launched behind it - supporting a model where local work is inferred and distilled locally and only the distillate rolls up to an enterprise layer. (stated by @jono-austin; confidence: medium)
- LLMs are poor at architectural trade-offs, so multi-cloud and data-sovereignty design remains a human job; Jono also notes DevOps, SRE and platform engineering have collapsed into one role that stays durable for roughly the next decade. (stated by @jono-austin; confidence: medium)

## Open questions

- What is the coordination layer that rolls individual and department knowledge bases up to the CEO level? (raised by @michael-bruck)
- How do satellite offices across 10-20 countries stay connected to a deliberately thin central knowledge base? (raised by @bonaventure-wong)
- Should Janus standardise on Twenty or Attio for the CRM? (raised by @michael-bruck)
- Should the agent layer be built on Hermes plugged into the Claude Agent SDK rather than running users through Claude Cowork? (raised by @michael-bruck)

## Blockers

- GitHub-based sync of the knowledge vault locks under concurrent use, which is the stated reason the system cannot be rolled out beyond the current small group. (blocks: [[prime-radiant]]; owner: @michael-bruck)
- Because the system runs on individual laptops, every install and every fault requires an engineer to work directly on a user's machine, capping how many people the two-person AI Office can onboard. (blocks: [[prime-radiant]]; owner: @michael-bruck)

## Tool mentions

- [[nano-claw]] — containerised agent prototype intended to sit in front of the memory system
- [[openclaw]] — assessed and rejected as too dangerous for internal non-technical access
- [[claude-cowork]] — what non-technical staff should not be placed directly in front of
- [[claude]] — the LLM behind the on-device wiki, the HTML deck skill, and the Australian bank's org-wide rollout
- [[obsidian]] — provides the wiki linking layer over the on-disk markdown vault
- [[github]] — sync mechanism between individual copies of the vault; source of the locking problem
- [[linear]] — project tracker chosen because it works better with AI than the alternative
- [[slack]] — intended UI for the knowledge system; retained for compliance despite painful manual app configuration
- [[attio]] — second shortlisted CRM, demo pending
- [[salesforce]] — rejected after the sales conversation
- [[cloudflare]] — recommended by Jono as the deployment target that agents handle reliably
- [[gemini]] — individual-level AI access for all staff; also reads the same vault via an AGENTS.md copy
- [[antigravity]] — connected to the markdown vault to demonstrate model-agnosticism
- [[xero]] — named as 2026-06-09-finance's system of record / ledger the knowledge layer must integrate with
- [[microsoft-teams]] — how the Australian bank gates Claude access for non-technical staff
- [[vacuum-labs]] — Michael's former network, now a sourcing pool for the full-stack engineer hire
- [[odoo]] — the open-source business suite Jono uses himself

## Topics

- ai-native-operating-model
- institutional-memory
- agent-frameworks
- build-vs-buy
- crm-selection
- cloud-infrastructure
- data-sovereignty
- enterprise-ai-adoption
- engineering-hiring
- website-rebuild

## Related

- Project: [[prime-radiant]] — the institutional-memory system that is the main subject of the call
- Project: [[institutional-memory-wiki]] — the LLM-wiki build walked through in detail
- Project: [[crm-selection]] — Salesforce rejected, Twenty and Attio shortlisted
- Project: [[company-website]] — global plus per-market website need that Jono offered to advise on
- Project: [[global-expansion-2026]] — 10 countries by year end then 20, with the knowledge base as connective tissue
- Vendor: [[nano-claw]] — containerised agent prototype for guarded access
- Vendor: [[attio]] — shortlisted CRM with demo pending
- Vendor: [[cloudflare]] — recommended deployment target for the website
- Vendor: [[vacuum-labs]] — Michael's former employer and candidate pool for the engineer hire
- Vendor: [[mission-plus]] — organisation behind Rishipal Singh and Jono Austin's engagement
- Person: [[chris-ash]] — named as the Mox contact who started the referral chain that led to Jono
- Decision: [[github-synced-knowledge-base]] — the sync design whose locking problem was reported as blocking rollout

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Michael Bruck: inferred from context; currently `michael-bruck`. Email michaelb@janusd.com is on no person page; michael-bruck is the parser's choice.
- Rishipal Singh: inferred from context; currently `rishipal-singh`. Email rishipal.singh@mission.plus is on no person page; rishipal-singh is the parser's choice.
- Jono Austin: inferred from context; currently `jono-austin`. Email jono@austin.tc is on no person page; jono-austin is the parser's choice.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KTTQPTPAW5QV0VNYGKX7VQQ6)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.84
- Rationale: Spot-checked evidence quotes (Salesforce 'big thumbs down', 'You don't need PowerPoint', the full-stack-engineer line, Bonaventure's 'Let you go, Michael' handover) all match the transcript exactly, and the three decisions, findings and open questions are well supported. The room-account binding of 'jdg-cr02 DXB Office' to michael-bruck is correctly medium-confidence in the digest but is in fact independently confirmed elsewhere in the vault (see review_required note). The substantive problem is not this digest's accuracy but that this is one of at least three separate Fireflies recordings of what looks like the same 2026-06-11 call, which has already produced duplicate lesson pages and sits on top of an already-tracked person-identity fragmentation issue. Revise = hold on further enrichment of the affected pages until a curator resolves the duplication; no content in this digest needs repair.
- Transcript coverage: full
- Applied:
  - withdrew inferred binding jono-austin pending curator confirmation
- Review required:
  - topic_merge: sources/meetings/2026-06-11-ai-native-stack-intro-jono-austin.md, sources/meetings/2026-06-11-meeting-discussion-with-jon.md, sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp.md - These three meeting notes are almost certainly the same live call between Bonaventure Wong, Michael Bruck (as the 'jdg-cr02 DXB Office' room account) and Jono Austin on 2026-06-11, captured by three different Fireflies sessions (fireflies_id 01KTTQPTPAW5QV0VNYGKX7VQQ6, 61 min; 01KTK75758K6MQQ42NZ6NE3F18, 181 min; 01KTTQ3BMPBDZD60A1AZNGCVVP, 72 min). All three carry near-identical summaries, the same decision set (guard-non-technical-access-behind-containerized-agent, reject-salesforce-for-marketing-crm, claude-generated-html-decks-replace-powerpoint, plus markdown-llm-wiki-over-rag-for-institutional-memory on two of them), and the same Hermes/Twenty-vs-Attio/Australian-bank/Cloudflare content. The 181-minute sibling's own prior QA pass (.state/meeting-qa-enrichment/2026-06-11-meeting-discussion-with-jon.json, meeting_qa_status: awaiting-curator) independently cross-checked both diarizations and found spoken content ends at ~60:57 in both, confirming the 181-minute duration is an idle recording tail rather than 3x the content — i.e. this is very likely one real conversation over-captured, not three separate meetings. Do not auto-merge: a curator needs to pick one canonical meeting record (the 61- or 72-minute capture looks like the cleaner candidate) and decide how to fold or cross-reference the others so future decision/question/lesson extraction stops fragmenting across all three.
  - person_merge: people/jono-austin.md - This meeting's digest binds the Fireflies label 'Jono Austin' to people/jono-austin.md with high confidence, which is correct given the direct name match and email jono@austin.tc. However, the vault's own .review-queue/people-identity-fragmentation-2026-09-27.md already documents that the incoming CTO is 'stored five times' (john-austin, jono-austin, jon-austin, incoming-cto, john-cto pages) and flags this as needing a human merge. This meeting's binding is not wrong, but it is writing onto one of five unmerged fragments, so further enrichment should wait for the curator merge referenced in that review file rather than deepen the fragment that happens to match this meeting's spelling.
