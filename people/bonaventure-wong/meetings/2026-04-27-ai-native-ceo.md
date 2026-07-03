---
type: source
source_type: meeting
title: AI Native - CEO
slug: 2026-04-27-ai-native-ceo
created: 2026-04-27
captured_by: bonaventure-wong
attendees: [michael-bruck, bonaventure-wong, dxb-wework-ideahub-room]
duration_min: 52
fireflies_id: 01KPM38BM7KG01CN02JWTEKJTZ
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
sensitivity_reason: "AI-native strategy session covering ISO implementation, SaaS productization, and tooling evaluation — business-confidential, no personal salary or private data."
task_tracker: none
parsed_at: "2026-06-04T13:46:07Z"
parser_version: 3
summary: "Bonaventure and Michael discussed how to digitize Janus's business processes as the foundation for an AI-native operating model, starting with ISO implementation driven by Simon as facilitator"
topics: [iso-compliance, process-digitization, ai-native-strategy, saas-productization, rfq-procurement, tooling-evaluation, n8n-automation, api-cost-tracking]
decisions: [2026-04-27-processes-as-text-specs, 2026-04-27-rfq-minimum-three-quotes, 2026-04-27-iso-top-priority]
action_items_count: 4
confidence_overall: high
---

# AI Native - CEO

**Date:** 2026-04-27
**Attendees:** [[michael-bruck]], [[bonaventure-wong]], [[dxb-wework-ideahub-room]]
**Duration:** 52 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KPM38BM7KG01CN02JWTEKJTZ)

---

## Summary

Bonaventure and Michael discussed how to digitize Janus's business processes as the foundation for an AI-native operating model, starting with ISO implementation driven by Simon as facilitator. They debated tooling: Figma versus a text-describable flowchart format versus Notion as the repository, concluding processes should be captured as text/markdown specs (readable by AI) and rendered visually only when needed. Bonaventure framed the broader strategy: build the AI-native engine for Janus itself as a guinea pig, then sell it as a SaaS/digital-twin offering to other companies (e.g. property managers, banks, HR/recruiting), pivoting away from pure PropTech. They reviewed operational items: n8n automations now run on their own Hostinger server (fixed cost) with eventual migration to client clouds for production; an RFQ/procurement process requiring minimum three comparable quotes per ISO 9004 that each department head must own; and unexplained Anthropic API charges traced to the infrastructure team's card (Lysander) rather than Michael's. They also agreed to keep evaluating coding models, testing OpenAI Codex / GPT-5.5 against Claude, including for building n8n workflows. No tooling was finalized; key choices were deferred pending Bonaventure's meeting with Simon the next day.

## Decisions

- [[2026-04-27-processes-as-text-specs]] — Capture processes as text specs, render visuals on demand
- [[2026-04-27-rfq-minimum-three-quotes]] — RFQ process requires minimum three comparable quotes
- [[2026-04-27-iso-top-priority]] — ISO implementation is current top priority

## Action items

- [ ] @bonaventure-wong Meet with Simon to agree which ISO standards to implement and how to layer them, and to review the tooling/software he has built for tracking processes. (due: 2026-04-28)
- [ ] @bonaventure-wong Investigate and resolve the unexplained Anthropic API charges hitting the infrastructure team's card (6076), starting from 23 April.
- [ ] @michael-bruck Test OpenAI Codex / GPT-5.5 on building n8n workflows and report whether it can build them effectively versus Claude.
- [ ] @andrew-soane Produce a proper RFQ with three comparable CRM/agency quotes against a written brief and present to Finance for approval; do not rely on Michael's pre-generated RFQ. (raised by @bonaventure-wong)

## 🎯 This week

- @bonaventure-wong Have a call with Andrew about the CRM/agency RFQ process.
- @team Get all departments to pull their ISO documentation together, then decide on the tooling (the 'two boxes') and test it between Michael and Simon. (raised by @bonaventure-wong)
- @bonaventure-wong Come into the office tomorrow.

## 🏔️ Long horizon

- Build the AI-native operating engine for Janus itself as a guinea pig, then productize and sell it as a SaaS / 'digital twin of your processes with AI agents' offering to other companies. (owner: @bonaventure-wong; horizon: year)
- Pivot the company out of pure PropTech toward an AI-native data/services business, using PropTech and asset-management data access as the entry wedge ('camel's nose in the tent'). (owner: @bonaventure-wong; horizon: year)
- Push ISO implementation toward real-time auditing so Janus can redefine standards and potentially become a real-time auditor itself. (owner: @bonaventure-wong; horizon: quarter)
- Build an HR/recruiting engine (the 'secret sauce') trained on rich hiring/training data to offer as a talent-matching platform to other companies. (owner: @bonaventure-wong; horizon: year)
- Spin the infrastructure/AI build team into a separate infrastructure company/domain that treats Janus as a customer, creating a reusable template for serving external customers. (owner: @bonaventure-wong; horizon: year)
- Migrate n8n / automation infrastructure from the development Hostinger server onto client-owned clouds (e.g. AWS) for production once an infrastructure/DevOps team exists, since clients won't allow Janus to touch their data. (owner: @michael-bruck; horizon: quarter)
- Roll out facilitated ISO sessions department by department where Simon walks each group through documenting their processes, with transcripts becoming prompts to generate the rest within a skills framework. (owner: @michael-bruck; horizon: weeks)

## Findings

- Figma has no textual representation, making it token-intensive for Claude to read/write via MCP; Notion can host linked multi-page content and integrates well with Claude but cannot render graphics (charts must be embedded from Figma or another tool). (stated by @michael-bruck)
- The n8n automation stack is now running on their own Hostinger server (data center in Malaysia) as a fixed-cost hosting arrangement, chosen over alternatives because competitors' DevOps overhead was too high and expensive. (stated by @michael-bruck)
- Unexplained Anthropic API charges (e.g. ~$50 one day, ~$88 on a Saturday, recurring $11 top-ups) have been hitting card 6076 since 23 April, traced to the infrastructure team / Lysander rather than Michael's card (4095), despite Michael controlling the issued API key. (stated by @bonaventure-wong)
- OpenAI's Codex (separate coding UI) with GPT-5.5 is impressive for writing software and has notably strong third-party/MCP integrations (e.g. Gmail), better than Claude in Michael's limited testing, though more expensive. (stated by @michael-bruck; confidence: medium)
- Google is behind on coding tooling and uses Claude as its programming engine; Sergey Brin has reportedly taken over to address this, reinforcing the case to stay model-agnostic and continuously benchmark models against each other. (stated by @michael-bruck; confidence: medium)
- Skills (Claude's skill spec, also followed by OpenAI) are a powerful way to describe processes as near-English programming, and an ISO process flow could potentially be turned directly into a skill. (stated by @michael-bruck; confidence: medium)

## Open questions

- Which toolkit should be used to author and store process specs (Figma, a text-flowchart format, Notion, or something else), minimizing token usage while supporting inline rendering and AI read/write? (raised by @michael-bruck)
- Is the property/asset-management data Janus collects intended to generate Janus's own billable hours, or to be given to clients to generate their billable hours, and how should the SaaS economics be structured? (raised by @bonaventure-wong)
- What software should be used to keep track of the documented ISO processes if no suitable existing tool is found? (raised by @bonaventure-wong)
- How much should the AI Office help department heads (e.g. Andrew/Ed) who lack the training to do RFQs themselves, without slipping into doing it for them? (raised by @michael-bruck)

## Tool mentions

- [[figma]] — candidate for authoring process flowcharts, but rejected as token-intensive due to no text representation
- [[notion]] — proposed as the multi-page linked repository for digital processes; integrates well with Claude but cannot render graphics
- [[n8n]] — automation platform run on their own server; discussed building reusable applets and using Codex to build workflows
- [[hostinger]] — hosting vendor chosen for the development server (Malaysia data center, fixed cost)
- [[airwallex]] — expense/payment and approval system that must be documented as part of the ISO expense process
- [[slack]] — discussed as a channel for expense approvals that would need to be documented for ISO
- [[openai-codex]] — being tested as a coding/agent tool (GPT-5.5) versus Claude, including for building n8n workflows
- [[claude]] — primary AI used for generating RFQs, reading/writing process specs, and coding (Claude Code / cowork)
- [[anthropic-api]] — API access via Anthropic console; source of the unexplained recurring charges under investigation
- [[gemini]] — named as an alternative AI for doing RFQs alongside Claude
- [[hubspot]] — CRM platform candidate to be evaluated in the RFQ
- [[pipedrive]] — CRM platform candidate to be evaluated in the RFQ
- [[salesforce]] — CRM platform candidate to be evaluated in the RFQ
- [[monday-com]] — CRM/work-management platform candidate mentioned as very good for the RFQ
- [[google-sheets]] — cited as the minimal free alternative to a paid CRM contact list

## Topics

- iso-compliance
- process-digitization
- ai-native-strategy
- saas-productization
- rfq-procurement
- tooling-evaluation
- n8n-automation
- api-cost-tracking

## Related

- Person: [[simon-tarskih]] — ISO programme facilitator; Bonaventure meeting him next day to agree ISO standards and tooling
- Person: [[andrew-soane]] — marketing lead who must run the CRM/agency RFQ and present to Finance
- Person: [[ann-greed]] — told to get the RFQ process going for finance
- Person: [[lysander]] — infrastructure team member suspected of generating the unexplained Anthropic API charges
- Concept: [[iso-9004]] — management-system standard guiding the process-documentation and three-quote RFQ rules
- Concept: [[digital-twin-of-processes]] — the productized SaaS value proposition Janus intends to sell
- Concept: [[real-time-audit]] — strategic direction for the ISO implementation
- Vendor: [[hostinger]] — hosting vendor for the development server
- Vendor: [[airwallex]] — expense/payment system to be documented under ISO
- Vendor: [[openai-codex]] — coding tool under evaluation against Claude
- Project: [[ai-native-saas-product]] — core long-horizon initiative to productize the internal AI engine

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KPM38BM7KG01CN02JWTEKJTZ)
