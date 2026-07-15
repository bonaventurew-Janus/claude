---
type: source
source_type: meeting
title: Discussion/Meeting with Jon Austin (11am SG time)
slug: 2026-05-22-discussionmeeting-with-jon-austin-11am-sg-time
created: 2026-05-22
captured_by: bonaventure-wong
attendees: [bonaventure-wong, mariam-mahmood, jono-austin]
duration_min: 61
fireflies_id: 01KRYYRMD2BGZ0TJW2DMX0N84Q
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-06-04T13:35:20Z"
parser_version: 3
summary: "Exploratory CTO-candidate conversation between Bonaventure Wong (CEO) and Jono Austin, a Singapore-based CTO with an AWS and financial-services background"
topics: [cto-hiring, singapore-market, edge-infrastructure, data-ownership, federation-of-models, regulatory-compliance, go-to-market, platform-architecture]
decisions: []
action_items_count: 1
confidence_overall: high
migrated_from: people/bonaventure-wong/meetings/2026-05-22-discussionmeeting-with-jon-austin-11am-sg-time.md
canonicalized_at: "2026-07-15T11:16:10Z"
---

# Discussion/Meeting with Jon Austin (11am SG time)

**Date:** 2026-05-22
**Attendees:** [[bonaventure-wong]], [[mariam-mahmood]], [[jono-austin]]
**Duration:** 61 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KRYYRMD2BGZ0TJW2DMX0N84Q)

---

## Summary

Exploratory CTO-candidate conversation between Bonaventure Wong (CEO) and Jono Austin, a Singapore-based CTO with an AWS and financial-services background. Bonaventure walked through Janus's positioning as an enterprise-AI platform that turns operational building data into audited, board-ready financial data, recapping a strong Singapore trip including endorsement signals from MAS and meetings with Keppel, CapitaLand, and Shangri-La. He framed the first 90 days as stabilizing the Singapore market (AWS, edge connectivity, regulatory compliance, multi-tenant data isolation) before building new features, with a longer arc of forking market-specific model deployments (UK next) and a federation-of-models architecture. They discussed data ownership (raw data stays with clients, the trained model belongs to Janus), role-based access control, edge infrastructure economics (~$15-20K/month per building target ARR), and certifying system integrators as a sales channel. Jono signaled strong interest, said the multi-geography/multi-regulator short-term work is squarely in his wheelhouse but he'd want to build out a high-performing platform team rather than execute solo, and agreed to write up his view of the first 90 days for Singapore. No hiring decision was made; they agreed to continue the discussion.

## Action items

- [ ] @jono-austin Write up his view of what the first 90 days for the Singapore market should look like and send it to Bonaventure. (raised by @bonaventure-wong)

## 🎯 This week

- @bonaventure-wong Travel to Beijing on Wednesday night and return over the weekend, then schedule a follow-up discussion with Jono the following week.

## 🏔️ Long horizon

- Use Singapore as the first market blueprint, then roll the deployment model out to the UK as the second market and into roughly 30 countries by the end of next year. (owner: @bonaventure-wong; horizon: year)
- Architect deployments so each market runs a forked, market-specific model with no cross-market raw-data training, while financial-layer data can be aggregated across markets. (owner: @bonaventure-wong; horizon: quarter)
- Build a certification/training program for system integrators and IoT vendors so they become a default-compatible sales channel that adds AI to installed devices. (owner: @bonaventure-wong)
- Stand up an organizational structure with a CTO over the technology/R&D department, a chief AI officer over AI modelling, and a platform lead for the unified dashboard layer. (owner: @bonaventure-wong)
- Build a consultancy/value-added-services business on top of the platform (e.g. digital property valuation reports, equipment lifecycle advice) leveraging Janus's IoT and operational data. (owner: @bonaventure-wong)

## Findings

- MAS effectively endorsed Janus during the Singapore trip given the existing proof of concept at Keppel South Central, located one street from MAS. (stated by @bonaventure-wong; confidence: medium)
- Janus expects Singapore to spin up close to 40 buildings in early next year, with Shangri-La wanting the platform globally, not just for Singapore. (stated by @bonaventure-wong; confidence: medium)
- Target baseline economics are roughly $15-20K per month per building as ARR, which Jono notes is a rounding error for large REIT/conglomerate clients. (stated by @bonaventure-wong)
- Janus's data model: raw client data belongs to the client, but the trained model is Janus's technology; the company aims to own data along the full value chain rather than farming it out. (stated by @bonaventure-wong)
- ISO 27001 and SOC 2 do not cover the data-custody and access-control assurances enterprise clients need, so Janus must build its own compliance story with demonstrable technology controls. (stated by @jono-austin)
- There are 500,000 properties operated by a sister company whose financial data still needs to be surfaced to the board/IC level, raising the question of Singapore's role in that data flow. (stated by @bonaventure-wong; confidence: medium)
- Jono is currently running three fully remote asynchronous at-will projects about six to eight hours a day, so his availability is flexible. (stated by @jono-austin)

## Open questions

- Does Singapore play the role of surfacing the sister company's 500,000-property financial data up to the board/IC, and how much of that data is shown and to whom? (raised by @bonaventure-wong)
- Beyond operational and financial data, what other data domains should Janus capture as it expands its data points? (raised by @bonaventure-wong)
- How does the multi-market data architecture work cross-border once a second market (UK) is live, including what data is allowed to move in and out under data-sovereignty rules? (raised by @bonaventure-wong)

## Blockers

- Hiring people on the ground in each market is the biggest constraint on expansion, and long candidate notice periods (two to six months) make timely hiring difficult. (blocks: [[office-of-ceo]]; owner: @bonaventure-wong)

## Tool mentions

- [[aws]] — core cloud infrastructure for the Singapore market and cited as a roadmap for data-custody messaging
- [[claude-code]] — Jono mentioned actively using it to build something during the call
- [[stripe]] — cited as an architecture model for a reusable core with market-specific edge cases
- [[airwallex]] — cited alongside Stripe as a platform with a reusable core handling market-specific edge cases

## Topics

- cto-hiring
- singapore-market
- edge-infrastructure
- data-ownership
- federation-of-models
- regulatory-compliance
- go-to-market
- platform-architecture

## Related

- Person: [[jono-austin]] — prospective CTO candidate; primary counterpart in the meeting
- Vendor: [[keppel]] — proof-of-concept site at Keppel South Central, next to MAS
- Vendor: [[capitaland]] — Bonaventure meeting CapitaLand / Capital Analytics CEO
- Vendor: [[shangri-la]] — wants the platform rolled out globally, not just Singapore
- Vendor: [[mas]] — regulator that informally endorsed Janus and is top of the regional tree
- Vendor: [[adia]] — Abu Dhabi investor wanting all properties surfaced across every market
- Concept: [[federation-of-models]] — core AI architecture of specialized models with a supervisor
- Concept: [[role-based-access-control]] — proposed model for scoping data access across the platform
- Concept: [[data-sovereignty]] — key cross-border constraint for multi-market deployments

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KRYYRMD2BGZ0TJW2DMX0N84Q)
