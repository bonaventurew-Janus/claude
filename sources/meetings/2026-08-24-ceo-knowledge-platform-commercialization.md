---
type: source
source_type: meeting
title: CEO Knowledge Platform Commercialization Strategy
slug: 2026-08-24-ceo-knowledge-platform-commercialization
created: 2026-08-24
captured_by: bonaventure-wong
attendees: [bonaventure-wong, jehad-altoutou, michael-bruck]
duration_min: 57
fireflies_id: 01M0SGGWKGSGZ19TZ32FM94D3F
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-08T13:19:46Z"
parser_version: 5
summary: "Bonaventure Wong, Jehad Altoutou and Michael Bruck used the CEO catch-up to work through how the Prime Radiant knowledge system becomes a commercial product"
topics: [knowledge-commercialization, bank-vault-for-knowledge, keppel, cloud-architecture, crm-enrichment, bim, lead-qualification, singapore-team]
decisions: [reject-proprietary-llm-knowledge-embedding, lock-in-through-tools-not-data-ownership, hostinger-first-aws-long-term-platform, fintech-background-required-for-full-stack-hire, prospect-qualification-threshold-and-relationship-sourcing]
action_items_count: 3
confidence_overall: high
original_title: AI Native - CEO
people_review: pending
related: [prime-radiant]
---

# CEO Knowledge Platform Commercialization Strategy

**Date:** 2026-08-24
**Attendees:** [[bonaventure-wong]], [[jehad-altoutou]], [[michael-bruck]]
**Duration:** 57 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01M0SGGWKGSGZ19TZ32FM94D3F)

---

## Summary

Bonaventure Wong, Jehad Altoutou and Michael Bruck used the CEO catch-up to work through how the Prime Radiant knowledge system becomes a commercial product. The framing they converged on is a "bank vault for knowledge": bank-grade custody of a client's knowledge and IP with a ledger, provenance, audit and role-based access, eventually regulated and licensed (MAS, data sovereignty) so Janus can be first to hold that licence. They rejected the Microsoft pattern of embedding knowledge into proprietary LLMs, settling instead on open formats plus tool-level lock-in: the client owns the data, but the data is only usable through Janus tools. Platform direction was set as Hostinger servers in Malaysia for the first cloud deployment with AWS (including GovCloud for government clients) as the long-term target, and incoming CTO Jono Austin plus a FinTech-background full-stack engineer will ruggedize a system the team admits is "nice, but not rugged enough". On go-to-market, Bonaventure set a qualification bar of roughly $5B in assets or 50+ buildings and ruled out LinkedIn-sourced inbound, arguing leads must come from commercial-team and CEO relationships; Keppel is the live example, where Brian said knowledge capture is exactly what they are looking for and asked to sign an NDA before opening up. Two operational threads carried over: Bonaventure's second Monday.com setup run never finished because he closed his laptop, and the team wants a Marketing Company Registry that auto-enriches any company mentioned in conversation into the CRM the way the AI tool registry already works. Unresolved: the commercial model (SaaS vs outcome vs bespoke), what proprietary hook makes switching costly when the vault is open Markdown, and whether the data-to-learning method should be kept confidential.

## Decisions

- [[reject-proprietary-llm-knowledge-embedding]] — Reject Microsoft-style proprietary LLM knowledge embedding
- [[lock-in-through-tools-not-data-ownership]] — Lock in through tools, not by holding client data hostage
- [[hostinger-first-aws-long-term-platform]] — Hostinger Malaysia first, AWS as the long-term platform
- [[fintech-background-required-for-full-stack-hire]] — Require a FinTech background for the full-stack engineer hire
- [[prospect-qualification-threshold-and-relationship-sourcing]] — Qualify prospects at $5B or 50+ buildings, source from relationships

## Action items

- [ ] @bonaventure-wong Resume the interrupted Monday.com setup run (due: 2026-08-24; raised by @jehad-altoutou)
  - Why: The board-populating Monday.com setup run was interrupted when the laptop lid closed; only the Singapore item was created.
  - Definition of done: Setup run completes and the boards are fully populated beyond the Singapore entry.
  - Depends / related: Depends on the original setup chat session and on Bonaventure's laptop being open, since processing does not yet run in the cloud.
  - Owner reasoning: Jehad raised that the setup never completed and told Bonaventure how to resume it; Bonaventure made a first-person commitment to check it the same day, and the work can only be done from his machine.
  - Parent task hint: Monday.com rollout for the office of the CEO
  - Related existing tasks: Monday.com onboarding for Bonaventure Wong
  - Dedupe search terms: monday.com setup, board population, bonaventure onboarding
  - Evidence: Jehad Altoutou: just go back to that same chat and just say continue and it should pick up.
- [ ] @jehad-altoutou Run platform architecture session with Jono Austin (owner confidence: medium)
  - Why: Jono Austin is the incoming CTO shaping pre-production and production deployment; he needs hands-on use of the system before architecting the long-term platform.
  - Definition of done: Session held, Jono is actively using the system, and a long-term architecture direction is documented.
  - Depends / related: Depends on Jono's availability, system account provisioning, and the parallel FinTech full-stack engineer hire.
  - Owner reasoning: First-person commitment from the AI-office side that explicitly names Jehad as one of two owners. The speaker label is unreliable here - the speaker says 'Jahad and I', which means Michael Bruck's turns are merged into the Jehad label - so treat this as jointly owned by Jehad and Michael.
  - Parent task hint: Ruggedized knowledge platform build
  - Related existing tasks: Long-term knowledge platform architecture, Full-stack engineer recruitment
  - Dedupe search terms: jono austin, platform architecture, cto onboarding, gov cloud
  - Evidence: Jehad Altoutou: we'll architect the longer term platform
- [ ] @bonaventure-wong Send structured follow-up emails to the London contacts
  - Why: Reasoning-rich, system-drafted emails are getting noticeably better engagement than hand-written ones; the London contacts need pre-meeting context and a summary of what was shared.
  - Definition of done: Emails sent to the London contacts with summary and next steps, and reflected in the CRM.
  - Depends / related: Depends on the knowledge vault, the documents already shared, and CRM/mailbox sync.
  - Owner reasoning: Explicit first-person commitment by Bonaventure; these are his relationships and his outbound emails.
  - Parent task hint: capital-raising
  - Related existing tasks: Capital raising outreach
  - Dedupe search terms: london, follow-up email, investor outreach, email quality
  - Evidence: Bonaventure Wong: I'm giving them a summary already in that email.

## 🎯 This week

- @AI office Take the Marketing Company Registry idea to Andrew Soane: mirror the AI tool registry so any company mentioned in a conversation is auto-added to the CRM and enriched with research. (raised by @jehad-altoutou)
- @bonaventure-wong Get the Keppel NDA over the line so Brian's team can open up about what they actually need.
- @bonaventure-wong Show the AI office the system-generated Keppel NDA redline, which set out the amendments and the reasoning behind each of them.
- @bonaventure-wong Catch up with Andrew, the former MTR architect now back in Hong Kong, about the BIM and architect side of the market. (raised by @jehad-altoutou)
- @bonaventure-wong Bonaventure expects to be back around 5 September, routing via the UK first.

## 🏔️ Long horizon

- Build and commercialize a 'bank vault for knowledge' - bank-grade custody of a client's knowledge and IP, with a ledger, provenance, audit trail and full logging of who used what. (owner: @bonaventure-wong; horizon: year)
- Pursue a regulated, licensed position for knowledge custody - governance, compliance, MAS engagement and data sovereignty - so Janus can be the first licensed player in the category. (owner: @bonaventure-wong; horizon: year)
- Reposition Janus away from prop tech and toward being an AI data company that takes clients all the way to autonomously run operations, compliance, governance, finance and board reporting. (owner: @bonaventure-wong; horizon: year)
- Architect global infrastructure on AWS with per-region spin-up carrying local law, accounting and compliance features, including GovCloud for government-only deployments. (owner: @jehad-altoutou; horizon: quarter)
- Move the Obsidian vault and the Claude processing layer into the cloud so analysis and learning continue when the user's laptop is closed, with local and cloud copies syncing. (owner: @jehad-altoutou; horizon: weeks)
- Make the BIM the hub for an asset's whole ecosystem - engineering and HVAC data, council, fire and health sign-off, contracts and commerce - rather than a visualization artifact.
- Open an architect-firm channel: give architects the data and tooling to make evidence-backed proposals to their own clients, and harvest the resulting relationships and building data as pipeline. (horizon: quarter)
- Bonaventure relocates to Singapore temporarily for about a month from October to get the Singapore team connected, resourced and pushing. (owner: @bonaventure-wong; horizon: weeks)

## Findings

- Keppel is well ahead on innovation - building internally and with third-party vendors - but has not solved knowledge capture, and Brian, who runs that department, said this is exactly what they are looking for and asked to sign an NDA so they can talk openly. (stated by @bonaventure-wong)
- Emails drafted with the knowledge system are getting materially better engagement from investors and counterparties than hand-written ones, because they carry structure, the underlying reasoning and a summary of whatever was shared - recipients read that as time and thought invested. (stated by @bonaventure-wong)
- The email quality gap inside the company traces to missing knowledge access rather than missing tools - a colleague with the same tools produces thinner output because she does not have the knowledge layer behind it. (stated by @bonaventure-wong)
- Off-the-shelf systems of record do not expose interfaces that AI can actually control, which is why Janus is building its own HR, accounting and CRM-adjacent layers while leaving the client's systems of record intact as ground truth. (stated by @jehad-altoutou)
- The Singapore team feels isolated and is not getting the value from the CRM, because the Obsidian knowledge layer that makes the CRM useful is not yet in place for them. (stated by @bonaventure-wong)
- Hostinger, the host for the first cloud deployment, keeps its servers physically in Malaysia, but which data centre is not known. (stated by @jehad-altoutou)
- 'Hollywood BIM' is the industry term for a BIM that only visualizes a building and carries no real data behind it - a distinction learned from Andrew, the former MTR architect. (stated by @jehad-altoutou)
- The current system is still essentially RAG in basic terms and is not rugged enough for enterprise deployment; the foundation has to be built underneath it before it is sold. (stated by @jehad-altoutou)
- The current Prime Radiant system traces back to the 71 Capital investment demo, where transcripts were collected and fed in - that was the origin of the approach, which has evolved since. (stated by @jehad-altoutou; confidence: medium)
- AWS GovCloud is expensive but is the deployment path identified for government-only clients, who are expected to pay for it. (stated by @bonaventure-wong; confidence: medium)

## Open questions

- What commercial model should the knowledge platform take - SaaS, outcome-based, or a bespoke per-client platform? (raised by @bonaventure-wong)
- What proprietary hook makes switching costs high, given the knowledge vault is built on open formats that clients could replicate? (raised by @jehad-altoutou)
- Should the method that turns captured data into learning be kept confidential as the company's secret sauce? (raised by @jehad-altoutou)

## Blockers

- The deeper Keppel engagement cannot start until the NDA is executed - Brian will only open up about their requirements once it is signed. (blocks: [[keppel-key-account]]; owner: @bonaventure-wong)
- Bonaventure's Monday.com setup is stuck half-finished because the run stopped when he closed his laptop lid and there is no cloud execution to continue it. (blocks: [[bonaventure-wong]]; owner: @bonaventure-wong)
- All Claude-based processing requires Bonaventure's laptop to be open, so his work stalls whenever he is mobile or between meetings. (blocks: [[prime-radiant]]; owner: @jehad-altoutou)

## Tool mentions

- [[monday-com]] — Bonaventure's setup run left incomplete; the system is expected to update Monday after each conversation
- [[aws]] — long-term platform target, including GovCloud for government-only deployments
- [[hostinger]] — host for the initial cloud deployment, with servers physically in Malaysia
- [[obsidian]] — the knowledge layer that makes the CRM valuable; to run both locally and in the cloud
- [[claude]] — the processing layer that currently requires a local laptop and needs to move to the cloud
- [[github]] — where the vault data already sits in the cloud today
- [[fireflies]] — described as one of the sensors feeding signals into the knowledge system
- [[microsoft]] — cited as the lock-in pattern to avoid - embedding knowledge into proprietary small LLMs instead of open formats
- [[linear]] — named as a system of record holding ground truth, and where researched tools get added
- [[linkedin]] — explicitly rejected as a lead source for the commercial team
- [[slack]] — the AI office's internal messaging channel, where the AI agents message each other

## Topics

- knowledge-commercialization
- bank-vault-for-knowledge
- keppel
- cloud-architecture
- crm-enrichment
- bim
- lead-qualification
- singapore-team

## Related

- Project: [[prime-radiant]] — the knowledge system whose commercialization was the subject of the meeting
- Project: [[ai-registry]] — the AI tool registry used as the model for the proposed Marketing Company Registry
- Project: [[keppel-key-account]] — live enterprise opportunity gated on the NDA
- Project: [[bim-model-engine]] — BIM discussed at length as the hub for an asset's ecosystem
- Project: [[singapore-expansion]] — Singapore team disconnection and Bonaventure's October relocation
- Project: [[ai-native-saas-product]] — the productization and SaaS-versus-bespoke discussion
- Vendor: [[keppel]] — prospective enterprise client; Brian asked to sign an NDA before opening up
- Vendor: [[hostinger]] — initial cloud host with Malaysian servers
- Vendor: [[aws]] — long-term platform including GovCloud
- Person: [[jono-austin]] — incoming CTO shaping pre-production, production and GovCloud deployment
- Person: [[brian]] — runs the Keppel department that wants knowledge capture and proposed the NDA
- Person: [[andrew-soane]] — owner of the CRM work; the Marketing Company Registry idea is to be taken to him
- Person: [[joyce-woo]] — cited as an example of tool access without knowledge access producing thinner emails
- Person: [[steve]] — referenced on delivering the BIM side and on compressing turnaround with the right data sets; surname not stated
- Person: [[andrew-mtr]] — former MTR architect now back in Hong Kong; source of the Hollywood BIM distinction and a possible BIM-side resource
- Person: [[bruce]] — cited as the eidetic-recall benchmark the system aims to give everyone
- Concept candidate: Knowledge Bank Vault — defined in the meeting as bank-grade custody of company knowledge with ledger, provenance and audit
- Concept candidate: Hollywood Bim — defined as a BIM that only visualizes and carries no real data
- Concept candidate: Marketing Company Registry — defined as a CRM-side registry that auto-adds and enriches any company mentioned in conversation

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01M0SGGWKGSGZ19TZ32FM94D3F)

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- `michael-bruck` is on the page, but Fireflies does not list them as a speaker.
