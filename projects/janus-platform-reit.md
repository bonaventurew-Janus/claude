---
type: project
title: Janus Platform Reit
slug: janus-platform-reit
created: 2026-06-15
updated: 2026-09-24
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-07-02-singapore-reit-pipeline-starhill-haier-keppel, finance-package-to-ceo, 2026-09-07-ceo-roundtable-poc-and-knowledge-bank, 2026-06-15-catchup-grey-b, sources/meetings/2026-07-02-singapore-reit-pipeline-starhill-haier-keppel.md]
related: [2026-07-02-singapore-reit-pipeline-starhill-haier-keppel]
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-09-24
stub_fill_body_sha: ccfe1aa8df9039b6
---

# Janus Platform Reit

## Goal

Give Janus's platform a financial-reporting layer that speaks the language REIT and institutional asset-owner buyers actually use — net operating income (NOI), dividend-per-unit drivers, income-side levers and avoided-loss risk mitigation — rather than the standard energy-cost-savings pitch, so the platform can be sold into REIT portfolios such as Starhill Global and Keppel.

## Key decisions

- use-noi-dashboard-demo-in-client-proposals — use the offline NOI dashboard demo in live Starhill and Keppel proposals now, ahead of full productisation.
- starhill-pitch-income-levers-not-energy-savings — lead REIT pitches with income-side levers rather than energy savings where a client's energy savings are already locked up by an incumbent contract.

## Status

- Active, pre-product.
- As of 2026-06-15, an external tech/gaming advisor (Steve Gray) and Bonaventure scoped the platform strategy for REIT/large-portfolio buyers: federated AI models, flexible data-schema design for unknown future queries, and simulation-style 'what-if' dashboards to replace control-room operations, with Singapore and London identified as the primary REIT markets.
- As of 2026-07-02, Rosa Wu had built an offline HTML demo (NOI waterfall, pricing agent, agent insights) that Joyce Woo judged persuasive enough to fold into both the Starhill Global and Keppel proposals, even though a real product is waiting on the incoming CPO/CTO. Janus has never yet produced a financial report for any China client — the demo is currently the only financial-layer artefact that exists.
- Risk-prevention / avoided-loss value remains unpriced because a prevented failure never happens, so no real data exists to evidence it.

## Open questions

- How should Janus express risk prevention and avoided losses in monetary terms in client proposals, given the avoided loss never actually occurs?
- What data schema and storage model supports REIT-grade compliance while remaining flexible for unknown future queries?
- When does the dashboard demo become a real, client-facing product, and does that wait on the CPO/CTO hire?

## Related projects

- [[keppel-poc]]
- [[reit-commercialization]]

## Sources

- [[sources/meetings/2026-07-02-singapore-reit-pipeline-starhill-haier-keppel|2026-07-02-singapore-reit-pipeline-starhill-haier-keppel]] — `sources/meetings/2026-07-02-singapore-reit-pipeline-starhill-haier-keppel.md`
- [[people/bonaventure-wong/sources/laptop/pdfs/finance-package-to-ceo|finance-package-to-ceo]] — `people/bonaventure-wong/sources/laptop/pdfs/finance-package-to-ceo.md`
- [[sources/meetings/2026-09-07-ceo-roundtable-poc-and-knowledge-bank|2026-09-07-ceo-roundtable-poc-and-knowledge-bank]] — `sources/meetings/2026-09-07-ceo-roundtable-poc-and-knowledge-bank.md`
- [[sources/meetings/2026-06-15-catchup-grey-b|2026-06-15-catchup-grey-b]] — `sources/meetings/2026-06-15-catchup-grey-b.md`
