---
type: source
source_type: meeting
title: Meeting/Discussion with Jon
slug: 2026-06-11-meeting-discussion-with-jon
created: 2026-06-11
captured_by: bonaventure-wong
attendees: [bonaventure-wong, michael-dxb-office, jono-austin]
duration_min: 72
fireflies_id: 01KTTQ3BMPBDZD60A1AZNGCVVP
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-06-12T01:09:18Z"
parser_version: 3
summary: "Bonaventure introduced Michael (AI-native team at DXB) and Jono Austin (Australian tech advisor) to collaborate on scaling the company's AI capabilities"
topics: [institutional-memory, llm-wiki, ai-agents, edge-inference, open-source-crm, hermes-framework, multi-cloud, knowledge-scaling]
decisions: [2026-06-11-adopt-hermes-framework, 2026-06-11-twenty-crm-over-salesforce, 2026-06-11-llm-wiki-continual-learning]
action_items_count: 4
confidence_overall: high
---

# Meeting/Discussion with Jon

**Date:** 2026-06-11
**Attendees:** [[bonaventure-wong]], [[michael-dxb-office]], [[jono-austin]]
**Duration:** 72 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KTTQ3BMPBDZD60A1AZNGCVVP)

---

## Summary

Bonaventure introduced Michael (AI-native team at DXB) and Jono Austin (Australian tech advisor) to collaborate on scaling the company's AI capabilities. Michael shared the team's institutional memory system built on markdown-based LLM wiki with continual learning, which ingests meeting transcripts and syncs via GitHub. The group discussed moving from RAG to edge-based inference, evaluating open-source CRMs (Twenty) over enterprise systems, and testing frameworks like Hermes and Nanoplan for safer agent access. Key challenge: scaling knowledge base connectivity across 10-20 countries by year-end while maintaining operational coherence.

## Decisions

- [[2026-06-11-adopt-hermes-framework]] — Evaluate Hermes as agentic framework
- [[2026-06-11-twenty-crm-over-salesforce]] — Select Twenty (open-source CRM) over Salesforce/HubSpot
- [[2026-06-11-llm-wiki-continual-learning]] — Institutional memory via LLM wiki with continual learning, not RAG

## Action items

- [ ] @michael-dxb-office Evaluate Hermes framework for agentic AI abstraction and test integration with Claude Agent SDK (raised by @jono-austin)
- [ ] @michael-dxb-office Test Nanoplan containerized solution as safer interface for non-technical users accessing the memory system
- [ ] @Jahad / Michael Fine-tune and validate Twenty CRM code quality and customize for company needs (raised by @michael-dxb-office)
- [ ] @jono-austin Provide guidance and review on website architecture using Cloudflare workers and static HTML generation (raised by @michael-dxb-office)

## 🎯 This week

- @michael-dxb-office Continue proving functionality and robustness of the institutional memory/wiki system in production before expanding globally (raised by @bonaventure-wong)
- @michael-dxb-office Evaluate Hermes and Nanoplan tools for deployment to support scaled agentic access
- @team Continue building and testing the knowledge base scaling strategy ahead of 10-20 country expansion (raised by @bonaventure-wong)

## 🏔️ Long horizon

- Scale institutional knowledge base to support 10-20 countries by end of 2026, maintaining connectivity and operational coherence across distributed satellite offices (owner: @bonaventure-wong; horizon: quarter)
- Build multi-cloud infrastructure (AWS, GCP, Azure) to meet data sovereignty requirements in different regions (owner: @michael-dxb-office; horizon: quarter)
- Commercialize the LLM wiki + institutional memory system as a product offering to other enterprises (owner: @michael-dxb-office)
- Transition from enterprise monolith systems (Salesforce, Workday) to modular open-source and AI-native platforms (Twenty, Hermes, custom agents) (horizon: quarter)

## Findings

- Markdown + GitHub-based wiki system with linting and progressive discovery is more maintainable and transparent than RAG for building institutional memory (stated by @michael-dxb-office)
- Continual learning loop (each meeting feeds back into wiki, model distills knowledge) outperforms one-shot RAG queries for knowledge retention (stated by @michael-dxb-office)
- Enterprise banks (Top 4 in Australia) are spending 250-280 million annually on Claude with gated access for non-technical staff and unfettered tech access (stated by @jono-austin)
- Claude excels at presentation generation via HTML + CSS (embedding images as SVG) but struggles with infrastructure provisioning and cloud instance setup (stated by @michael-dxb-office)
- Newer Nvidia RTX Spark (ARM + Nvidia GPU) and laptops enable practical edge inference, supporting on-device institutional memory processing (stated by @jono-austin; confidence: medium)
- Build versus buy needle has shifted massively toward custom tooling with open-source foundations due to AI advancement and cost (stated by @jono-austin)
- Temporal (durable workflow engine, commercial open-source) reached 5.5 billion valuation despite being free to use, validating open-source business model (stated by @jono-austin)

## Open questions

- How do we best coordinate and synchronize the institutional memory system across department-level and company-wide hierarchies? (raised by @michael-dxb-office)
- How should non-technical users safely access and modify the system without breaking it? (raised by @michael-dxb-office)
- What is the optimal deployment pattern for headless CRM and agent-facing systems in our architecture? (raised by @michael-dxb-office)

## Blockers

- Git lock contention in the markdown wiki when multiple users push/pull changes simultaneously, blocking smooth multi-user adoption (owner: @michael-dxb-office)
- System brittleness when deployed on-device (laptop) requires manual intervention by engineers, blocking non-technical user adoption (owner: @michael-dxb-office)
- Claude has limited capability in infrastructure provisioning (cloud instances, Terraform, multi-AZ setup) creating a gap in tooling automation

## Tool mentions

- [[claude-api]] — Core LLM for institutional memory wiki, presentation generation, and agentic AI
- [[linear]] — Project tracking system replacing Jira, integrates with meeting transcripts for automated task/project updates
- [[gemini]] — Alternative LLM tested alongside Claude for institutional memory tasks
- [[hermes]] — Agentic framework being evaluated for multi-provider integration and enterprise guard rails
- [[nanoplan]] — Containerized agent framework for safer non-technical user access via Slack
- [[twenty-crm]] — Open-source CRM being adopted for marketing and sales, replacing Salesforce
- [[cloudflare]] — Recommended for lightweight static site hosting with workers for content management
- [[github]] — Version control and sync mechanism for markdown wiki, push/pull workflow for multi-user collaboration
- [[slack]] — UI layer for accessing institutional memory and agent-driven workflows
- [[markdown]] — Core file format for all institutional knowledge, linting, and progressive discovery in the wiki system
- [[anthropic-sdk]] — Planned framework for building agents directly instead of relying on Claude Code wrappers
- [[temporal]] — Commercial open-source workflow engine referenced as successful monetization model for developer tools

## Topics

- institutional-memory
- llm-wiki
- ai-agents
- edge-inference
- open-source-crm
- hermes-framework
- multi-cloud
- knowledge-scaling

## Related

- Project: [[institutional-memory-wiki]] — Primary initiative: building LLM wiki with continual learning for meeting transcripts
- Project: [[ai-native-infrastructure]] — Broad mandate to transform company operations using AI at all levels
- Project: [[global-expansion-2026]] — Scaling to 10-20 countries by year-end with satellite offices
- Vendor: [[anthropic]] — Claude API is core to institutional memory and agentic AI
- Vendor: [[twenty]] — Open-source CRM being standardized for marketing and sales
- Vendor: [[cloudflare]] — Recommended infrastructure for global website and content management
- Vendor: [[linear]] — Project tracking system replacing Jira, integrates with memory system
- Person: [[jono-austin]] — External advisor on fintech architecture, open-source adoption, Hermes evaluation
- Concept: [[continual-learning-llm]] — Core concept replacing RAG: knowledge distills and improves with each meeting ingestion
- Concept: [[on-device-inference]] — Edge-based AI processing on individual and department levels before cloud aggregation
- Concept: [[markdown-knowledge-base]] — Simple, transparent, lintable file format for institutional memory instead of proprietary databases

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KTTQ3BMPBDZD60A1AZNGCVVP)
