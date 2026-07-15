---
type: source
source_type: meeting
title: AI Native - CEO
slug: 2026-06-16-ai-native-ceo
created: 2026-06-16
captured_by: bonaventure-wong
attendees: [bonaventure-wong, jehad-altoutou, michael-bruck]
duration_min: 47
fireflies_id: 01KTJ8Q63X0R8RMY8EGDJMADK1
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-06-17T09:23:49Z"
parser_version: 3
summary: "Bonaventure and Jehad discussed Prime Radiant knowledge-base architecture, orphaned attachments requiring cleanup, and a major strategic focus on REIT/real estate market commercialization using AI-driven dynamic pricing and asset simulation"
topics: [prime-radiant-architecture, reit-commercialization, cloud-migration, process-documentation, knowledge-base-design, ai-native-tools]
decisions: [2026-06-16-prime-radiant-cloud-migration, 2026-06-16-reit-focus-strategy, 2026-06-16-iso-process-documentation-pilot]
action_items_count: 4
confidence_overall: high
migrated_from: people/bonaventure-wong/meetings/2026-06-16-ai-native-ceo.md
canonicalized_at: "2026-07-15T11:16:10Z"
---

# AI Native - CEO

**Date:** 2026-06-16
**Attendees:** [[bonaventure-wong]], [[jehad-altoutou]], [[michael-bruck]]
**Duration:** 47 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KTJ8Q63X0R8RMY8EGDJMADK1)

---

## Summary

Bonaventure and Jehad discussed Prime Radiant knowledge-base architecture, orphaned attachments requiring cleanup, and a major strategic focus on REIT/real estate market commercialization using AI-driven dynamic pricing and asset simulation. They outlined a cloud migration roadmap (from laptop-based Obsidian to VPS/AWS), recruitment process formalization with a new ISO lead, and the need for cross-departmental knowledge sharing. Key finding: REITs represent a high-margin opportunity; asset managers with AI will outcompete those without.

## Decisions

- [[2026-06-16-prime-radiant-cloud-migration]] — Migrate Prime Radiant from laptop-based to cloud VPS infrastructure
- [[2026-06-16-reit-focus-strategy]] — Focus commercialization roadmap on REIT/real estate market vertical
- [[2026-06-16-iso-process-documentation-pilot]] — Hire ISO lead for process documentation and standardization pilot

## Action items

- [ ] @jehad-altoutou Prepare flowchart template and input/output evaluation process for ISO lead to use as reference for process documentation exercise (raised by @bonaventure-wong)
- [ ] @jehad-altoutou Run lint operation on Prime Radiant knowledge base to identify and clean up orphaned attachments
- [ ] @jehad-altoutou Coordinate with Euclid Wong and Andrey Timokhov to get leave-request automation service live on production (currently on Hostinger dev server; needs IT-Ops to bring up production instance)
- [ ] @Mariam Mahmood Send recruiting requisition form to Bonaventure for JD approval (prerequisite for posting) (raised by @jehad-altoutou)

## 🎯 This week

- @jehad-altoutou Continue iterative development with Lysander Rosa on data preparation for Prime Radiant knowledge-base ingestion
- @bonaventure-wong Prepare for arrival of training group (Emma and others) on 2026-06-29; set up for AI data centre and Bitcoin data centre POCs
- @team Focus on Singapore REIT 20-year-old REIT engineering POC and AI data centre POC execution (raised by @bonaventure-wong)

## 🏔️ Long horizon

- Evolve Prime Radiant from single-user laptop-based knowledge base to enterprise cloud service with multi-department federation, APIs, and shared storage (owner: @jehad-altoutou; horizon: quarter)
- Build AI-driven agents-as-service offering for real estate (REITs, malls, retail) focused on dynamic pricing, asset simulation, and revenue optimization (owner: @bonaventure-wong; horizon: quarter)
- Establish company-wide ISO-compliant process documentation standard and automate process-to-workflow conversion using AI skills (owner: @bonaventure-wong; horizon: quarter)
- Implement continual learning loop: feed deep research, domain knowledge, and client data back into Prime Radiant to strengthen knowledge base over time

## Findings

- Prime Radiant currently has significant orphaned image attachments (yellow dots in visualization); these represent unindexed, unconnected content that may provide value if examined or require cleanup (stated by @jehad-altoutou)
- Asset managers with AI capabilities will outcompete and acquire asset managers without AI; tax erosion is the key pain point driving urgency for real-time data and AI-driven optimization (stated by @bonaventure-wong)
- Co-work (Claude via Claude Code) is reading Bonaventure's mind accurately based on his conversation history and knowledge base, demonstrating effective personalization and context retention (stated by @bonaventure-wong; confidence: medium)
- Leave-request automation system has been built and tested successfully by HR (Mariam) but IT-Ops (Euclid, Andrey) want to verify testing independently before promoting to production (stated by @jehad-altoutou)
- Cross-departmental data sharing will require metadata-based linking or Monday.com as a shared substrate; current architecture is fragmented by department (stated by @jehad-altoutou; confidence: medium)

## Open questions

- What format/methodology (step-by-step, flowcharts, Excel sheets, boxes) should teams use to document their processes for ISO standardization? (raised by @bonaventure-wong)
- How will we maintain data sovereignty and privacy in the cloud-hosted Prime Radiant architecture? (raised by @bonaventure-wong)
- What will the UI/UX look like for cloud-hosted Prime Radiant? Will it be Slack-based, a custom GUI, or something else? (raised by @jehad-altoutou)
- Can we enable Gemini to access Prime Radiant via API, or must users manually feed deep-research reports back in via markdown? (raised by @jehad-altoutou)

## Blockers

- Leave-request automation service cannot be promoted to production until IT-Ops (Euclid, Andrey) verify testing on their system; currently blocked by access/testing framework disagreement (blocks: [[leave-request-automation]]; owner: @euclid-wong)
- Process documentation rollout cannot begin until ISO lead clearly articulates methodology and demonstrates on easy win (leave request); teams don't know how to document (owner: @bonaventure-wong)

## Tool mentions

- [[obsidian]] — Single-user knowledge base for Prime Radiant; contains orphaned attachments requiring lint cleanup
- [[claude-code]] — Core tool for AI-native workflow; reads user's mind based on conversation history; primary vehicle for knowledge-base interaction
- [[gemini]] — Deep research tool; not directly accessing Prime Radiant but enables external research to be fed back into knowledge base
- [[monday-com]] — Potential shared substrate for cross-departmental data sharing; alternative to direct Prime Radiant federation
- [[slack]] — Potential UI component for cloud-hosted Prime Radiant; currently mentioned for team communication
- [[hostinger]] — Current VPS provider for leave-request automation dev server; proposed for initial cloud-hosted Prime Radiant MVP
- [[headless-obsidian]] — Technical approach for running Obsidian server-side without GUI for cloud deployment

## Topics

- prime-radiant-architecture
- reit-commercialization
- cloud-migration
- process-documentation
- knowledge-base-design
- ai-native-tools

## Related

- Project: [[prime-radiant]] — primary subject of entire meeting; knowledge-base architecture, cloud migration, multi-dept federation
- Project: [[reit-commercialization]] — major strategic focus; dynamic pricing, asset simulation, revenue optimization for real estate vertical
- Project: [[iso-process-standardization]] — process documentation and workflow automation initiative; new ISO lead onboarding
- Project: [[leave-request-automation]] — candidate easy-win for ISO documentation; currently on dev, blocked on IT-Ops production verification
- Person: [[lysander-rosa]] — iterative development partner for Prime Radiant data preparation; session planned this week
- Person: [[steve-monahan]] — visiting next week; shared white paper correlating to REIT strategy; considering REIT POC
- Person: [[mariam-mahmood]] — preparing recruiting requisition form for ISO lead JD; awaiting approval from Bonaventure
- Person: [[andrew-soane]] — using Janus-branded deck-generation skill; CRM vendor evaluation discussion deferred to him
- Person: [[euclid-wong]] — IT-Ops; blocking on leave-request automation production verification; involved in server setup
- Person: [[andrey-timokhov]] — IT-Ops; coordinating leave-request automation production deployment with Euclid
- Concept: [[continual-learning-network-effect]] — strategic theme: knowledge base strengthens over time as client data and research loop back in; creates lock-in
- Concept: [[ai-with-asset-managers]] — core REIT thesis: asset managers with AI will outcompete and acquire those without; tax margin erosion is key driver

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KTJ8Q63X0R8RMY8EGDJMADK1)
