---
type: source
source_type: meeting
title: AI Native - CEO
slug: 2026-05-12-ai-native-ceo
created: 2026-05-12
captured_by: bonaventure-wong
attendees: [michael-bruck, bonaventure-wong, jehad-altoutou, jdg-cr02]
duration_min: 67
fireflies_id: 01KQR6WH1PMFMJKZQNDQYT5NQG
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-06-04T13:46:11Z"
parser_version: 3
summary: "Michael walked Bonaventure through the state of the Prime Radiant 'brain' (128 wiki pages from 79 source files), the federation/mesh model for connecting departments, and the plan to roll the system out beyond AI Office"
topics: [prime-radiant, department-federation, marketing-rollout, crm-evaluation, singapore-strategy, iso-skill, html-output, contact-capture]
decisions: [2026-05-12-training-first-rollout, 2026-05-12-crm-off-critical-path]
action_items_count: 3
confidence_overall: medium
---

# AI Native - CEO

**Date:** 2026-05-12
**Attendees:** [[michael-bruck]], [[bonaventure-wong]], [[jehad-altoutou]], [[jdg-cr02]]
**Duration:** 67 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KQR6WH1PMFMJKZQNDQYT5NQG)

---

## Summary

Michael walked Bonaventure through the state of the Prime Radiant 'brain' (128 wiki pages from 79 source files), the federation/mesh model for connecting departments, and the plan to roll the system out beyond AI Office. They agreed to start the next department rollout with Training (Emma's team / Rosa's group) rather than Marketing, since training has fuller existing documentation, while still progressing Andrew/Marketing in parallel via Fireflies transcript ingestion and a CRM evaluation (ATO, Salesforce, Pipedrive, HubSpot, Monday). The CRM was explicitly kept off the critical path. Bonaventure pushed an employee/identity-centric architecture tied to org-chart authority for privacy, and framed Janus's external strategy around Singapore (REIT/asset-manager data, the PM's white paper, Foreign Minister Balakrishnan's personal LLM wiki) and a three-pillar message: capital, corporates/jobs, and worker upskilling. They also discussed adopting HTML over PowerPoint as the standard output format, contact-capture mechanisms (LinkedIn/NFC cards), evaluating FactSet as a data/signal source, and using a one-command ISO/brain skill to bootstrap each department. No major hard decisions were locked beyond rollout sequencing and CRM deferral.

## Decisions

- [[2026-05-12-training-first-rollout]] — Start next brain rollout with Training, not Marketing
- [[2026-05-12-crm-off-critical-path]] — Keep CRM off the critical path for marketing rollout

## Action items

- [ ] @michael-bruck Walk Andrew through the marketing brain setup deck and gather his feedback on the CRM requirements at the 3pm meeting. (due: 2026-05-12)
- [ ] @michael-bruck Have Andrew clarify what he actually needs from a CRM (capturing vs tracking, and what he is tracking for) rather than assuming features. (raised by @bonaventure-wong)
- [ ] @michael-bruck Evaluate FactSet (and possibly AlphaSense) as a news/signal data source, including its MCP/API access.

## 🎯 This week

- @michael-bruck Discuss the brain/Prime Radiant rollout with Rosa's team and Euclid's support staff, doing ISO and the brain together.
- @bonaventure-wong Have the ISO evaluation/readiness call with Simon to confirm prerequisites each department needs before adopting the system.

## 🏔️ Long horizon

- Build an employee/identity-centric architecture where privacy and sharing are governed by each user's authority on the org chart, with ISO layered underneath. (owner: @bonaventure-wong; horizon: quarter)
- Replicate the Prime Radiant as an adaptable template across all departments via a peer-to-peer mesh of shared folders, with personal vaults feeding department vaults. (owner: @michael-bruck; horizon: quarter)
- Position Janus's external strategy around Singapore as the AsiaPac fintech/REIT hub, driving data all the way up to the REIT level on the back of the PM's AI white paper. (owner: @bonaventure-wong; horizon: year)
- Frame Janus messaging on three pillars: capital/efficiency, corporates and job creation, and worker upskilling/certification so AI grows top line rather than cutting headcount. (owner: @bonaventure-wong; horizon: year)
- Adopt HTML as a standard output/rendering format (decks, dashboards) instead of PowerPoint because it is faster and cheaper on tokens. (owner: @michael-bruck; horizon: weeks)

## Findings

- The Prime Radiant brain now holds 128 wiki pages synthesized from 79 source files, with a daily lint that repairs broken links, garbled front matter, and orphaned files. (stated by @michael-bruck)
- Singapore's technological and fintech infrastructure is primed for Janus's products, whereas UAE's banking remains batch-based and closed (few families), making it a poor near-term fit. (stated by @bonaventure-wong; confidence: medium)
- Singapore's Foreign Minister (Balakrishnan) keynoting the AI Engineering Conference built and runs his own LLM wiki of his speeches on a Raspberry Pi; Bonaventure knows him personally as the former ambassador to UAE. (stated by @michael-bruck)
- Adoption of AI is a behavioural rather than technological problem; few people will build personal systems themselves the way the minister did. (stated by @bonaventure-wong; confidence: medium)
- FactSet is a far cheaper, AI-friendly alternative to Bloomberg (which runs ~$20k/month per terminal) and aggregates other news sources and integrates with agents/Perplexity. (stated by @michael-bruck; confidence: medium)
- Setting up the marketing department template took roughly half a day; rollout steps framed as weeks are realistically days. (stated by @michael-bruck)

## Open questions

- How should privacy and sharing boundaries be determined - by user authority per the org chart, and how does that map onto the department structure? (raised by @bonaventure-wong)
- How do we capture new contacts when nobody carries physical business cards - via LinkedIn QR, NFC cards/keychains, WhatsApp scan, or Slack? (raised by @bonaventure-wong)
- Should each individual also get a personal brain/vault in addition to their department's, and how do the personal and department instances coordinate? (raised by @michael-bruck)
- Is Andrew's CRM need actually a marketing campaign-management system rather than a sales CRM? (raised by @michael-bruck)

## Tool mentions

- [[obsidian]] — vault front-end for the brain, including mobile app for contact capture
- [[claude-cowork]] — agent accessing the vault / directory alongside Obsidian
- [[fireflies]] — meeting transcript ingestion as first data load into the brain
- [[linear]] — preferred task tracker / AI registry; CEO's pro-growth stance cited
- [[monday-com]] — CRM evaluation candidate and information capture
- [[salesforce]] — CRM evaluation candidate for marketing
- [[pipedrive]] — CRM evaluation candidate for marketing
- [[hubspot]] — CRM evaluation candidate for marketing
- [[factset]] — candidate news/signal data source, cheaper AI-friendly Bloomberg alternative
- [[mailchimp]] — cheaper email-only option judged too thin to capture full contact data
- [[notion]] — being dropped in favour of the more capable brain system
- [[google-drive]] — shared drive backing the marketing vault directory structure
- [[obsidian-web-clipper]] — manual article clipping into the marketing vault initially

## Topics

- prime-radiant
- department-federation
- marketing-rollout
- crm-evaluation
- singapore-strategy
- iso-skill
- html-output
- contact-capture

## Related

- Project: [[prime-radiant]] — the brain/wiki system that is the primary subject of the meeting
- Project: [[department-federation]] — mesh-network plan to connect department vaults
- Project: [[iso-compliance]] — top-priority workstream, one-command skill discussed
- Person: [[andrew-soane]] — marketing lead being onboarded; 3pm and prior 8th meetings referenced
- Person: [[simon-tarskih]] — ISO skill build and evaluation call owner
- Person: [[euclid-wong]] — consulted on rolling out to support staff with Rosa's team
- Person: [[ann-greed]] — cited as a potential 1:1 shared-directory partner for the CEO
- Person: [[joyce]] — mentioned as CEO for Singapore who needs cross-region access
- Person: [[emma]] — incoming head of training whose docs make training the first rollout target
- Person: [[rosa]] — team identified as good fit for combined ISO + brain rollout
- Person: [[vivian-balakrishnan]] — Singapore Foreign Minister with personal LLM wiki, potential government advocate
- Person: [[steve]] — lunch contact pitching central-bank data relevance, possible REIT collaborator
- Person: [[guang]] — cap-table member who opens Singapore doors
- Vendor: [[factset]] — discussed materially as a data/signal source
- Vendor: [[bloomberg]] — cost/AI-fit comparison baseline against FactSet
- Concept: [[ideal-customer-profile]] — marketing ICP/personas to seed the marketing brain
- Concept: [[html-output-format]] — proposed standard for decks and dashboards over PowerPoint

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KQR6WH1PMFMJKZQNDQYT5NQG)
