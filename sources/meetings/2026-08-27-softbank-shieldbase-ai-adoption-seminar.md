---
type: source
source_type: meeting
title: SoftBank Shieldbase AI Adoption Seminar
slug: 2026-08-27-softbank-shieldbase-ai-adoption-seminar
created: 2026-08-27
captured_by: bonaventure-wong
attendees: [Bonaventurew, bonaventure-wong]
duration_min: 159
fireflies_id: 01M1128C6WZGR7WSJPFXKYD50M
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-08T13:19:48Z"
parser_version: 5
summary: "This recording captures an external AI-adoption seminar in Singapore hosted by SoftBank / SB Telecom Singapore, with Isao Inoue introducing SoftBank's ambition to be the world's number one artificial-super-intelligence platform provider, followed by Diego, founder and CEO of Shieldbase, presenting a"
topics: [ai-adoption, poc-failure-modes, data-governance, model-risk, ai-strategy-ownership, softbank, shieldbase, singapore]
decisions: []
action_items_count: 0
confidence_overall: medium
original_title: "Aug 27, 03:34 PM"
---

# SoftBank Shieldbase AI Adoption Seminar

**Date:** 2026-08-27
**Attendees:** [[bonaventure-wong]], [[bonaventure-wong]]
**Duration:** 159 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01M1128C6WZGR7WSJPFXKYD50M)

---

## Summary

This recording captures an external AI-adoption seminar in Singapore hosted by SoftBank / SB Telecom Singapore, with Isao Inoue introducing SoftBank's ambition to be the world's number one artificial-super-intelligence platform provider, followed by Diego, founder and CEO of Shieldbase, presenting a ten-point framework on why enterprise AI proofs-of-concept fail. Diego's argument grouped the failures into strategy, technology and workforce problems: no clear business challenge tied to P&L, nobody assigned to own the AI strategy, fragmented or un-digitised data, over-trust in a single frontier model, and pilots built on use cases that were never designed to reach production. In the Q&A he argued that sole IT ownership of a pilot predicts failure, that vendor zero-retention promises cover API and enterprise plans rather than consumer front-ends, and that companies need their own policy separating data that may reach frontier models from data that must stay on self-hosted, open-source or proxied models. No Janus decisions or dated commitments were taken in the session; the Janus-side value is competitive intelligence, notably that the vendors present build structured, vector-based memory while the Janus side observed that their own knowledge layer is "more meshed" and that email response latency has moved from days to hours. Roughly half of the 159-minute recording is post-event travel, dinner and social conversation with largely unusable audio, and every speaker is captured under a generic label (Speaker 1 to Speaker 4), so the few follow-ups mentioned cannot be attributed to a named owner.

## 🎯 This week

- @team Raise the meshed-versus-vector memory question with Michael Bruck and set its priority, having seen how the enterprise AI vendors at the seminar structure their memory layer.
- @team Introduce the seminar attendee who asked for contact details by email to Matthew.

## 🏔️ Long horizon

- Keep developing the Janus knowledge layer as a meshed, interconnected memory rather than the structured vector retrieval that the enterprise AI vendors at this seminar are shipping, and treat that difference as the product differentiator.

## Findings

- Frontier-model vendors' zero-retention promises apply only to API and enterprise plans; data entered through the consumer front end is retained and used under those products' terms. (stated by @diego-shieldbase)
- Making the IT or technical team the sole owner of an AI pilot predicts failure; ownership has to be shared with the business units whose KPIs the pilot moves, with sponsorship from the top. (stated by @diego-shieldbase)
- The most common root cause of failed enterprise AI adoption is that no one is assigned to own the AI strategy, so there is no vision to move a POC toward anything meaningful. (stated by @diego-shieldbase)
- AI adoption must be tied to how the company actually makes money, expressed as a P&L commitment, rather than justified as a chatbot over documents. (stated by @diego-shieldbase)
- Shieldbase models AI return on investment as a simple before-and-after efficiency comparison producing a multiplier, quoted in the range of roughly 150 to 350 percent, specifically to give management a defensible number rather than a random claim. (stated by @diego-shieldbase; confidence: medium)
- Zillow is cited as the cautionary case where a company trusted a model that was fabricating numbers and ran into very large losses. (stated by @diego-shieldbase; confidence: medium)
- Shieldbase recommends a multi-model strategy with benchmarking between models rather than dependence on a single model, noting that open-source models are now close to frontier level. (stated by @diego-shieldbase; confidence: medium)
- Existing human approval and review steps should be mapped into the AI product rather than removed, because the review both protects important decisions and feeds quality signal back to the tool. (stated by @diego-shieldbase)
- Data fragmentation is treated as a symptom of how a company operates rather than an accident, and running a pilot on fragmented data is unlikely to produce real adoption. (stated by @diego-shieldbase)
- For companies still running mostly manual operations, Shieldbase's recommended starting points are claims processing, back-office paperwork and OCR-related processes. (stated by @diego-shieldbase; confidence: medium)
- A pilot has to be designed for production from day one; discussing a POC with no production path is one of the named failure signs. (stated by @diego-shieldbase)
- SoftBank positions itself as aiming to be the world's number one artificial-super-intelligence platform provider, backing that with investment in OpenAI, the acquisition of ABB for physical AI, hyperscale AI data centres in the United States and France, and over a thousand enterprise AI deployments; SB Telecom Singapore has been co-selling with Shieldbase across APAC for more than a year. (stated by @isao-inoue; confidence: medium)
- The Janus side observed that competitor memory layers are vector-based and structured while the Janus approach is meshed and connective, and that since running their AI clone against their own knowledge base, email responses have been arriving within hours rather than days. (confidence: medium)

## Open questions

- Which categories of company data may be sent to frontier-model API endpoints, and which must be restricted to self-hosted, open-source, or proxied models?

## Blockers

- Fireflies captured every speaker in this recording under a generic label, so the follow-ups raised cannot be attributed to a named owner and no action items could be assigned from a 159-minute session. (owner: @bonaventure-wong)

## Tool mentions

- [[shieldbase]] — presenting vendor; agentic AI platform pitched as an AI operating system for enterprise adoption
- [[softbank]] — event host, positioning itself as an artificial-super-intelligence platform provider
- [[treasure-data]] — named in SoftBank's AI solution catalogue for data-driven marketing
- [[sierra]] — named in SoftBank's AI solution catalogue for call-centre operations
- [[microsoft-copilot]] — cited as the anti-pattern of adopting a tool in place of having an AI strategy
- [[openai]] — named as a SoftBank investment and as an example of frontier-model data-retention terms

## Topics

- ai-adoption
- poc-failure-modes
- data-governance
- model-risk
- ai-strategy-ownership
- softbank
- shieldbase
- singapore

## Related

- Person: [[diego-shieldbase]] — founder and CEO of Shieldbase; delivered the main presentation and answered the Q&A
- Person: [[isao-inoue]] — leads SoftBank APAC business; opened the session (name transcribed inconsistently as Kisa/Kisao/Isao)
- Person: [[michael-bruck]] — named as the person to talk to in order to prioritise the meshed-memory approach after the event
- Vendor: [[shieldbase]] — presenting vendor, subject of most of the session
- Vendor: [[softbank]] — event host and APAC channel partner for Shieldbase
- Vendor: [[openai]] — cited as a SoftBank investment and a frontier-model data-retention example
- Vendor: [[microsoft]] — Copilot cited as the default-tool-instead-of-strategy anti-pattern
- Vendor: [[treasure-data]] — listed in SoftBank's enterprise AI solution catalogue
- Vendor: [[cbre]] — head of London investments recalled as an existing contact during the post-event conversation
- Project: [[prime-radiant]] — the meshed knowledge layer contrasted against the vendors' vector-based memory
- Concept candidate: Human In The Loop — recommended as a design requirement for important decisions and workflows

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01M1128C6WZGR7WSJPFXKYD50M)
