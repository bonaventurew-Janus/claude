---
type: source
source_type: meeting
title: P to J Transition CEO weekly meeting
slug: 2026-05-19-p-to-j-transition-ceo-weekly-meeting
created: 2026-05-19
captured_by: bonaventure-wong
attendees: [euclid-wong, bonaventure-wong, rosa-wu, jdg-cr02, joyce-wu]
duration_min: 65
fireflies_id: 01KRASZT5SZ4FRDBCBS9HGJR7J
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-06-04T13:35:20Z"
parser_version: 3
summary: Weekly CEO sync between Bonaventure Wong and Rosa Wu covering the Singapore/China transition
topics: [iso-process-mapping, training-environment, hiring, singapore-transition, uae-market, poc-reporting, infrastructure-cost, investor-visit]
decisions: [2026-05-19-iso-start-with-one-sample-flow, 2026-05-19-refocus-headcount-on-singapore]
action_items_count: 9
confidence_overall: medium
migrated_from: people/bonaventure-wong/meetings/2026-05-19-p-to-j-transition-ceo-weekly-meeting.md
canonicalized_at: "2026-07-15T11:16:10Z"
---

# P to J Transition CEO weekly meeting

**Date:** 2026-05-19
**Attendees:** [[euclid-wong]], [[bonaventure-wong]], [[rosa-wu]], [[jdg-cr02]], [[joyce-wu]]
**Duration:** 65 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KRASZT5SZ4FRDBCBS9HGJR7J)

---

## Summary

Weekly CEO sync between Bonaventure Wong and Rosa Wu covering the Singapore/China transition. On ISO, Rosa has completed an initial process-mapping/documentation pass, but Bonaventure flagged that her written workflow output is incorrect and must become a form/flowchart (source-input-activity-output); he asked her to pick one simple process (model verification) and have Simon walk her through it before scaling, and noted Jehad is building an ISO skill template. The team is building a separate AWS-based simulated training/demo environment (deployed model from China, simulated building data, translation, reconfiguration, testing) targeted May-June, with discussion of cutting cost by using a fixed-IP server at WeWork or another country instead of an expensive AWS edge server. Rosa will forward the combined Persuke/OneDA POC report (with a Janus intro) to Andrew, and Bonaventure committed to getting it out by the next day. Hiring is bottlenecked (HR/Mariam overloaded, few digital-delivery candidates, AI matching over-rates candidates lacking logical thinking) so Bonaventure plans to onboard a recruiter, ask Joyce for local recruitment firms, and refocus headcount on Singapore for now while UAE stays on hold until a Sept/Oct rebound. A Beijing investor visit with Dr. John was discussed for the upcoming Friday, focused on the Keppel POC outcomes.

## Decisions

- [[2026-05-19-iso-start-with-one-sample-flow]] — Start ISO mapping with one simple sample flow via Simon
- [[2026-05-19-refocus-headcount-on-singapore]] — Refocus hiring and headcount on Singapore, hold UAE

## Action items

- [ ] @rosa-wu Pick one simple process (model verification) and work through it with Simon to produce an ISO-structured form/flowchart. (raised by @bonaventure-wong)
- [ ] @bonaventure-wong Talk to Simon to set up the one-sample ISO walkthrough for Rosa and circle back to her. (due: 2026-05-19)
- [ ] @rosa-wu List more details on what proprietary components sit in the edge server, for contracting and licensing review. (raised by @bonaventure-wong)
- [ ] @euclid-wong Talk to WeWork about whether a fixed IP and a small server in their IT room are possible and at what cost. (raised by @bonaventure-wong)
- [ ] @rosa-wu Forward the combined Persuke/OneDA POC report to Andrew for review before sending.
- [ ] @bonaventure-wong Get the POC report finalized and sent out. (due: 2026-05-20; raised by @rosa-wu)
- [ ] @rosa-wu Research which jobs/professions require logical thinking to refine the trainer/digital-delivery job descriptions. (raised by @bonaventure-wong)
- [ ] @bonaventure-wong Talk to HR about onboarding a recruiter in Singapore to help source candidates. (due: 2026-05-19)
- [ ] @rosa-wu Send a rough itinerary and logistics for the Beijing investor visit once confirmed with Beijing. (raised by @bonaventure-wong)

## 🎯 This week

- @rosa-wu Continue building the AWS-based simulated training/demo environment (simulated building data, translation, reconfiguration, testing) for May-June.
- @bonaventure-wong Check whether WeWork can provide a fixed IP at the office as a cheaper alternative to an AWS edge server.
- @bonaventure-wong Talk to John on Friday about stabilizing AWS and potentially bringing him on board for the Singapore operation.
- @team Prepare for and present the Keppel POC outcomes (first part of the workshop) to Dr. John for the Beijing investor visit. (raised by @bonaventure-wong)

## 🏔️ Long horizon

- Scale to operating in 10 countries by end of the year, gated first on securing Singapore funding. (owner: @bonaventure-wong; horizon: year)
- Re-engage the UAE market hard next year if a real rebound appears around September/October. (owner: @bonaventure-wong; horizon: year)
- Build regional connectivity hubs to support on-site training as demand scales across markets. (owner: @bonaventure-wong)
- Structure operator contracts so the operator procures and delivers the edge server, connection, and SLA rather than Janus. (owner: @bonaventure-wong)
- Persuke/Wonder to build AI agents on top of OneDA's APIs and sell agent-as-a-service to business units, potentially reusable by Janus. (horizon: quarter)
- Defer hiring developers/CTO for Dubai until roughly August/September once Persuke hands off a cutoff version of the platform. (owner: @bonaventure-wong; horizon: quarter)

## Findings

- The AI candidate-matching engine rated a digital-delivery candidate as perfect despite her lacking logical thinking, which surfaced only in interview; soft skills like logical thinking are not captured. (stated by @rosa-wu)
- Hiring is bottlenecked at HR because Mariam is overloaded, and there are very few digital-delivery candidates available. (stated by @bonaventure-wong)
- AWS edge servers are the most expensive option and Alibaba Cloud the cheapest; a fixed IP would let the team run a simulated edge server far cheaper. (stated by @rosa-wu)
- A Slack-sourced URL submission auto-pulls metadata (requester, time, company synopsis) which constitutes the real input for the AI-tool evaluation process; Slack is the source. (stated by @bonaventure-wong; confidence: medium)
- Front-end developers can effectively be replaced by AI tooling, but a higher-end experienced engineer is still needed, and backend developers can also cover the front end. (stated by @rosa-wu; confidence: medium)

## Open questions

- How should logical-thinking and other soft skills be filtered for candidates — built into the JD upfront or assessed via a questionnaire afterward? (raised by @rosa-wu)
- What proprietary components actually sit in the edge server, for the purposes of contracting and licensing? (raised by @bonaventure-wong)
- Should the team still recruit a developer/CTO in Dubai now, or wait? (raised by @rosa-wu)

## Blockers

- Training materials and a trained team are not ready, so Janus cannot serve customers (including Keppel) even if work is offered. (blocks: [[office-of-ceo]]; owner: @rosa-wu)
- Building the simulated training environment requires a fixed IP / edge server, which is currently unresolved and cost-constrained on AWS. (owner: @euclid-wong)
- HR capacity (Mariam overloaded) is blocking candidate sourcing for project manager and digital delivery roles. (owner: @mariam-mahmood)

## Tool mentions

- [[aws]] — training/demo environment hosting; edge server cost flagged as high
- [[alibaba-cloud]] — cited as the cheapest cloud option versus AWS
- [[tencent-cloud]] — second environment for cross-environment testing alongside AWS
- [[slack]] — identified as the source system feeding metadata into the AI-tool evaluation process
- [[wework]] — explored for fixed IP and on-site server hosting to cut infra cost
- [[google-drive]] — ISO process documentation links each input/action/output to Drive folders

## Topics

- iso-process-mapping
- training-environment
- hiring
- singapore-transition
- uae-market
- poc-reporting
- infrastructure-cost
- investor-visit

## Related

- Person: [[simon-tarskih]] — to walk Rosa through one ISO sample flow; owns ISO workflow tables
- Person: [[jehad-altoutou]] — building an ISO skill template to convert workflows to flowcharts
- Person: [[michael-bruck]] — previously onboarded through the same one-sample ISO walkthrough
- Person: [[andrew-soane]] — to review the combined Persuke/OneDA POC report before sending
- Person: [[mariam-mahmood]] — HR, named as overloaded bottleneck for candidate sourcing
- Person: [[dr-john]] — Beijing investor / REIT board member to be presented Keppel POC outcomes
- Person: [[emma]] — joining end of June; training to start once she is on board
- Person: [[susie]] — role for which a replacement is still being sought
- Project: [[iso-process-mapping]] — primary topic; converting workflows to ISO forms/flowcharts
- Project: [[training-environment]] — AWS-based simulated building/demo environment for May-June
- Project: [[keppel-poc]] — showcase POC outcomes to present to investors
- Vendor: [[persuke]] — currently builds the platform/infrastructure; reports to OneDA
- Vendor: [[oneda]] — recipient of the POC report; APIs for agent-as-a-service
- Concept: [[agent-as-a-service]] — AI agents built on OneDA APIs sold to business units

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KRASZT5SZ4FRDBCBS9HGJR7J)
