---
type: project
title: Ai Native Saas Product
slug: ai-native-saas-product
created: 2026-04-27
updated: 2026-09-26
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-08-24-ceo-knowledge-platform-commercialization, 2026-04-27-ceo-ai-native-iso-strategy, 2026-01-05-cmo-technology-partner-positioning, sources/meetings/2026-09-07-ceo-roundtable-poc-and-knowledge-bank.md, sources/meetings/2026-07-27-townhall-knowledge-base-bim-engine-market-expansion.md, sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md]
related: [2026-09-07-ceo-roundtable-poc-and-knowledge-bank, 2026-07-27-townhall-knowledge-base-bim-engine-market-expansion, 2026-04-27-ceo-ai-native-iso-strategy]
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-09-26
stub_fill_body_sha: 1817afc2f7e7e6e9
---

# Ai Native Saas Product

## Goal

Build the AI-native operating engine inside Janus itself as the proving ground, then productize and sell it externally. The 2026-04-27 framing was a SaaS / "digital twin of your processes with AI agents" offering pitched at property managers, banks and HR/recruiting firms, deliberately pivoting the company away from pure PropTech. By 2026-08-24 the framing had matured into a "bank vault for knowledge": bank-grade custody of a client's knowledge and IP (ledger, provenance, audit trail, role-based access), aimed eventually at a regulated, licensed position (MAS, data sovereignty) so Janus could be first to hold that kind of licence.

## Key decisions

- iso-top-priority — ISO implementation is the current top priority, since standards are meant to be the first layer the AI-native operating model is built on.
- processes-as-text-specs — Capture business processes as text/markdown specs (AI-readable), rendering visuals only when needed.
- rfq-minimum-three-quotes — Any RFQ/procurement process (including tooling for this project) requires a minimum of three comparable quotes.
- reject-proprietary-llm-knowledge-embedding — Reject the Microsoft-style pattern of embedding client knowledge into a proprietary LLM.
- lock-in-through-tools-not-data-ownership — Client owns their data; Janus's lock-in comes from the tools, not from holding data hostage.
- hostinger-first-aws-long-term-platform — Hostinger (Malaysia) for the first cloud deployment, AWS (including GovCloud for government clients) as the long-term platform.
- fintech-background-required-for-full-stack-hire — The full-stack engineering hire brought in to ruggedize the platform must have a FinTech background.
- prospect-qualification-threshold-and-relationship-sourcing — Qualify prospects at roughly $5B in assets or 50+ buildings, sourced from commercial-team and CEO relationships rather than inbound channels such as LinkedIn.

## Status

- As of 2026-08-24, active. The team (Bonaventure Wong, Jehad Altoutou, Michael Bruck) had converged on the "bank vault for knowledge" framing and platform direction (Hostinger first, AWS/GovCloud long term), with incoming CTO [[jono-austin]] and a FinTech-background full-stack hire tasked to ruggedize a system the team itself described as "nice, but not rugged enough" — still essentially RAG under the hood. [[keppel]] is the live example prospect: Brian (who runs Keppel's relevant department) said knowledge capture is exactly what they need and asked to sign an NDA before opening up further.
- Earlier, as of 2026-04-27, the project was at the strategy stage: agreeing to build the internal engine first (using Janus as its own guinea pig) and to test tooling (Figma vs. text specs vs. Notion) for capturing processes, with the ISO implementation (led by [[simon-tarskih]]) as the first concrete building block.

## Open questions

- What commercial model should the platform take — SaaS, outcome-based, or a bespoke per-client build? (raised 2026-08-24)
- What proprietary hook creates real switching cost, given the knowledge vault is built on open formats a client could in principle replicate? (raised 2026-08-24)
- Should the method that turns captured data into learning be kept confidential as the company's secret sauce? (raised 2026-08-24)
- Is the property/asset-management data Janus collects meant to generate Janus's own billable hours, or the client's, and how should that shape the SaaS economics? (raised 2026-04-27)
- Which toolkit should be used to author and store process specs, minimizing token usage while still supporting inline rendering and AI read/write? (raised 2026-04-27)

## Related projects

- [[prime-radiant]] — the underlying knowledge system whose commercialization is this project's subject.
- [[ai-registry]] — the AI tool registry used as the working model for the proposed Marketing Company Registry extension.
- [[keppel-key-account]] — the live enterprise prospect currently gated on an NDA.
- [[singapore-expansion]] — the Singapore team and October relocation thread discussed in the same meeting.
- [[bim-model-engine]] — the BIM engine discussed as another building block of the same platform ecosystem.

## Sources

- [[sources/meetings/2026-08-24-ceo-knowledge-platform-commercialization|2026-08-24-ceo-knowledge-platform-commercialization]] — `sources/meetings/2026-08-24-ceo-knowledge-platform-commercialization.md`
- [[sources/meetings/2026-04-27-ceo-ai-native-iso-strategy|2026-04-27-ceo-ai-native-iso-strategy]] — `sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md`
- [[sources/meetings/2026-01-05-cmo-technology-partner-positioning|2026-01-05-cmo-technology-partner-positioning]] — `sources/meetings/2026-01-05-cmo-technology-partner-positioning.md`
