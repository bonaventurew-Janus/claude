---
type: source
source_type: meeting
title: "CTO Update: Tech In-Housing and Keppel Rollout"
slug: 2026-07-28-cto-update-tech-in-housing-keppel-rollout
created: 2026-07-28
captured_by: bonaventure-wong
attendees: [bonaventurew, jona, bonaventure-wong, jon-austin]
duration_min: 181
fireflies_id: 01KYEGHE0VNW35QQS0DQY6CZ6Q
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-14T13:45:43Z"
parser_version: 5
summary: Weekly CTO check-in between Bonaventure Wong and Jon Austin covering the technology in-housing (onshoring) programme and the Singapore/Keppel go-to-market
topics: [technology-in-housing, offshore-separation, keppel-partnership, singapore-go-to-market, multi-tenancy, data-sovereignty, headcount-planning, cost-optimization]
decisions: [no-on-prem-or-single-tenant-offering, phased-separation-from-offshore-dev-partner, tech-org-layering-infrastructure-platform-model, hold-headcount-flat-during-in-housing, resequence-in-housing-plan-into-increments]
action_items_count: 9
confidence_overall: high
original_title: CTO update
related: [2026-07-21-cto-update, keppel, technology-in-housing]
child_meetings: [2026-07-21-cto-update]
---

# CTO Update: Tech In-Housing and Keppel Rollout

**Date:** 2026-07-28
**Attendees:** [[bonaventurew]], [[jona]], [[bonaventure-wong]], [[jono-austin]]
**Duration:** 181 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KYEGHE0VNW35QQS0DQY6CZ6Q)

---

## Summary

Weekly CTO check-in between Bonaventure Wong and Jon Austin covering the technology in-housing (onshoring) programme and the Singapore/Keppel go-to-market. The two agreed to stop offering single-tenant and on-premise deployments: Keppel's Urban Solutions CEO confirmed his real concern is data sovereignty (contracting with a Singapore entity, data staying in country), not owning the infrastructure, so the platform stays multi-tenant with the model held centrally. On separation from the offshore development partner (variously transcribed as Pasigi/Persegu), Bonaventure confirmed Janus is already legally and financially disconnected, PJ Group acts as the clean room and audit-readiness layer, and development stays offshore only as a short-term remedy while ownership migrates; he wants full disconnection in well under a year and no added headcount or development cost meanwhile. Jon assessed Rosa Wu's six-phase transition plan as substantively right but too linear, and will re-sequence it into incremental chunks and shorten delivery from four-to-six-week cycles toward two weeks; he also flagged that the plan's leadership decisions (endorse plan, approve budget, confirm collaboration with the offshore team, approve overseas GitHub repo and code migration) may never have reached Bonaventure. Bonaventure set out a three-layer technology org (infrastructure under Jon, platform under incoming Steve Grey, then model and apps) and asked Jon to propose the skeleton headcount needed to maintain and grow it. Unresolved: when to phase the full transition through and at what headcount, whether the in-house team sits in the UAE, Thailand or distributed, and edge deployment architecture. The Singapore trip and round table moved to 14 September 2026.

## Decisions

- [[no-on-prem-or-single-tenant-offering]] — Drop single-tenant and on-premise deployment as an offering
- [[phased-separation-from-offshore-dev-partner]] — Migrate ownership now, leave development offshore short-term behind a clean room
- [[tech-org-layering-infrastructure-platform-model]] — Structure the technology org in three layers
- [[hold-headcount-flat-during-in-housing]] — Hold headcount and development cost flat through the in-housing transition
- [[resequence-in-housing-plan-into-increments]] — Re-sequence the transition plan into incremental chunks

## Action items

- [ ] @jono-austin Write in-housing options paper with aggressive and tempered scenarios
  - Why: Bonaventure wants full separation from the offshore development partner well inside a year without disrupting a fast ramp-up, and asked for the plan on paper so both sides are aligned before budget or headcount is committed.
  - Definition of done: Options paper covering aggressive vs tempered in-housing scenarios, with speed-to-market vs commercial trade-offs, shared with Bonaventure and reviewed together.
  - Depends / related: Depends on Bonaventure's CEO-to-CEO discussion with the offshore partner and on Rosa Wu's existing six-phase transition plan.
  - Owner reasoning: First-person commitment; Jon volunteered to send a note and then to share a doc, and Bonaventure asked for it on paper so they could walk through it together.
  - Parent task hint: Technology in-housing (onshoring) programme
  - Related existing tasks: Technology in-housing / onshoring programme
  - Dedupe search terms: in-housing, onshoring, options paper, offshore separation, jon austin
  - Evidence: Jon Austin: So look, I, I can present an aggressive option and a more tempered option if you like.
- [ ] @jono-austin Re-sequence Rosa's six-phase transition plan with Rosa Wu (due: 2026-07-29)
  - Why: Jon assessed Rosa's plan as substantively correct but too linear; breaking it into increments delivers value earlier and lets the leadership decisions it needs be raised in smaller pieces.
  - Definition of done: Revised incrementally sequenced transition plan agreed with Rosa Wu and ready to present to Bonaventure.
  - Depends / related: Depends on Rosa Wu (plan author) and Euclid Wong, who is away in Hong Kong this week.
  - Owner reasoning: First-person commitment: Jon said he would catch up with Rosa (implying the following day, since Euclid is away), and Bonaventure agreed they should work the sequencing together.
  - Parent task hint: Technology in-housing (onshoring) programme
  - Related existing tasks: Rosa Wu six-phase platform ownership transition plan
  - Dedupe search terms: rosa wu, transition plan, six phases, re-sequence, platform ownership
  - Evidence: Jon Austin: I think it's, it's good in, in substance but probably just the order of things could be prioritised a little bit differently.
- [ ] @jono-austin Execute infrastructure cost optimization targeting USD 5k per month (due: 2026-08-07)
  - Why: The Singapore production environment is built to the offshore partner's specs and underutilised; Jon identified roughly USD 5,000 per month of avoidable spend and Bonaventure endorsed it as a good short-term project.
  - Definition of done: Optimization applied and monthly infrastructure spend reduced by approximately USD 5,000, evidenced in the next billing cycle.
  - Depends / related: Depends on access to the Singapore production environment and support from Rosa Wu and Euclid Wong.
  - Owner reasoning: First-person commitment by Jon, explicitly endorsed by Bonaventure as a good short-term project.
  - Parent task hint: Technology in-housing (onshoring) programme
  - Dedupe search terms: cost optimization, infrastructure spend, singapore environment, 5000 usd, underutilised
  - Evidence: Jon Austin: 5000 USD off your bottom line every month.
- [ ] @jono-austin Finish data sovereignty study paper for market-by-market guidance
  - Why: Keppel's CEO cared about data sovereignty rather than owning infrastructure; a per-market position is needed before rolling out beyond Singapore and the UK.
  - Definition of done: Internal paper giving a defensible per-market position on data residency, local contracting entity and hosting.
  - Depends / related: Depends on incoming legal counsel Peter and on the Keppel commercial discussions.
  - Owner reasoning: First-person status update on work Jon already owns and is actively progressing.
  - Parent task hint: Technology in-housing (onshoring) programme
  - Dedupe search terms: data sovereignty, data residency, market by market, sovereignty paper, keppel
  - Evidence: Jon Austin: Just things like data sovereignty study, still kind of work in progress.
- [ ] @jono-austin Document distributed vs in-house team model including ISO 27001 implications
  - Why: Bonaventure will accept a distributed team only if it does not disrupt the ramp-up, the culture, or infrastructure security; Jon has run multi-geography teams and sees a middle ground.
  - Definition of done: Written point of view on team topology options, ISO 27001 coverage and contractual/legal guardrails shared with Bonaventure.
  - Depends / related: Depends on the ISO 9001/27001 certification path and on incoming legal counsel Peter.
  - Owner reasoning: First-person commitment made in response to Bonaventure's concern that a distributed team must not disrupt culture or infrastructure security.
  - Parent task hint: Technology in-housing (onshoring) programme
  - Related existing tasks: ISO certification programme
  - Dedupe search terms: distributed team, iso 27001, team topology, guardrails, onshoring
  - Evidence: Jon Austin: So yeah, I can, I can document my, my kind of point of view on that and share it with you.
- [ ] @jono-austin Propose skeleton engineering headcount to maintain and grow the platform (raised by @bonaventure-wong)
  - Why: Bonaventure can only support the rollout once the headcount shape is defined; headcount is being held flat until the end state is known.
  - Definition of done: Named-role skeleton team proposal with seniority and location assumptions delivered to Bonaventure.
  - Depends / related: Depends on the unresolved question of whether the team sits in the UAE, Thailand or distributed, and on HR cost benchmarking (UAE and Thailand are comparable on cost of living).
  - Owner reasoning: Direct delegation from Bonaventure to Jon, who as CTO owns the infrastructure layer and the in-housing plan.
  - Parent task hint: Technology in-housing (onshoring) programme
  - Related existing tasks: Technology in-housing / onshoring programme
  - Dedupe search terms: skeleton team, headcount, engineering org, rollout staffing, seniority
  - Evidence: Bonaventure Wong: And also think about what that skeleton team looks like from a headcount that needs to kind of maintain it.
- [ ] @jono-austin Visit Beijing to scope transition with the offshore partner's founder and team (raised by @bonaventure-wong; owner confidence: low)
  - Why: Bonaventure sees an in-person session with the other founder and his team as the fastest way to surface what the transition is missing.
  - Definition of done: Beijing visit completed with a written transition gap list produced.
  - Depends / related: Gated on Bonaventure's CEO-to-CEO conversation with the offshore partner. Owner confirmation still needed - Jon did not explicitly accept in the meeting.
  - Owner reasoning: Proposed by Bonaventure and directed at Jon, but Jon did not explicitly accept it in the conversation and no date was set; treat as a proposal pending Jon's confirmation.
  - Parent task hint: Technology in-housing (onshoring) programme
  - Dedupe search terms: beijing, offshore partner, handover, transition gap, founder visit
  - Evidence: Bonaventure Wong: So I mean the next best way is for you to fly to Beijing and sit down with them
- [ ] @bonaventure-wong Finalise commercial terms with the Keppel Urban Solutions CEO
  - Why: The commercial outcome drives what Janus delivers into the market; the goal is a commercial (not legal) joint venture with roughly a 70/30 value share rather than a vendor relationship.
  - Definition of done: Commercial terms agreed with the Keppel Urban Solutions CEO and captured in writing.
  - Depends / related: Depends on incoming legal counsel Peter and is tied to the Singapore trip now set for 14 September 2026. The counterpart's name is garbled in the transcript and needs confirming.
  - Owner reasoning: First-person commitment by Bonaventure; this is a CEO-level commercial negotiation only he can hold.
  - Parent task hint: Keppel Singapore partnership
  - Related existing tasks: Keppel partnership / Singapore proof of concept
  - Dedupe search terms: keppel, urban solutions, commercial terms, joint venture, 70/30 share
  - Evidence: Bonaventure Wong: I need to beat with one liquid the CEO of the Urban Solution couple ... to finalise our commercial side of everything.
- [ ] @bonaventure-wong Hold CEO-to-CEO discussion on offshore partner separation
  - Why: Separation carries both company and long personal-relationship dimensions; Bonaventure wants to settle outstanding items himself before the technical plan is pushed.
  - Definition of done: CEO-to-CEO conversation held and separation position agreed, unblocking execution of the options paper.
  - Depends / related: Depends on the offshore partner's CEO and the PJ Group clean-room arrangements; gates Jon's in-housing options paper and any Beijing visit.
  - Owner reasoning: First-person commitment; Bonaventure explicitly reserved this conversation for himself given the long personal relationship with the other CEO.
  - Parent task hint: Technology in-housing (onshoring) programme
  - Related existing tasks: Technology in-housing / onshoring programme
  - Dedupe search terms: offshore partner, separation, ceo discussion, clean room, disconnection
  - Evidence: Bonaventure Wong: I mean, let, let myself and the other CEO talk this out.

## 🎯 This week

- @jono-austin Spend the rest of the week clarifying the remaining open questions at application and infrastructure level before presenting options.
- @jono-austin Run the short-term fixes and baseline maintenance work with Rosa Wu and Euclid Wong while the larger plan is re-sequenced.

## 🏔️ Long horizon

- Complete the disconnection from the offshore development partner in well under a year, replaced by a Janus-owned senior engineering team. (owner: @bonaventure-wong; horizon: year)
- Run the company with deliberately lower headcount and redirect the saving into higher salaries and bonuses to secure best-in-class people rather than profiting from underpaying. (owner: @bonaventure-wong; horizon: year)
- Reach roughly ten markets as the credibility threshold for large operators such as Keppel, Capital Land and Mubadala, with per-market feature localisation as a monthly innovation cadence. (owner: @bonaventure-wong; horizon: year)
- Use Singapore as the proving-ground market for product-market fit before wider rollout, on the basis of its infrastructure, regulatory environment and appetite for partnership. (owner: @bonaventure-wong; horizon: quarter)
- Build the Keppel relationship as a commercial (not legal) joint venture with a roughly 70/30 value share, deployed asset by asset across the group and then globally, instead of a vendor relationship. (owner: @bonaventure-wong; horizon: quarter)
- Replicate the headquarters-building showcase pattern into adjacent industries: land the group head office, then roll out across the wider estate, as already happening with the shipping line's vessels. (owner: @bonaventure-wong; horizon: year)
- Extend the platform beyond buildings to port infrastructure: ingest Singapore port data to manage just-in-time vessel arrival and fuelling and automate container-owner ESG reporting. (owner: @bonaventure-wong; horizon: year)
- Build ISO 9001 and ISO 27001 requirements into the architecture now so that certification later does not force significant rework. (owner: @jono-austin; horizon: quarter)
- The Singapore trip and partner round table have been pushed to 14 September 2026, with Jon expected to be there that week. (owner: @bonaventure-wong; horizon: weeks)

## Findings

- Keppel's stated wish to host the platform in its own data centre was really a data-sovereignty requirement: contracting with a Singapore entity and keeping data in country satisfies it, so no on-premise or single-tenant build is needed. (stated by @bonaventure-wong)
- The Singapore environment is a full production rollout built to the offshore partner's specifications but is currently underutilised. (stated by @jono-austin)
- Delivery is currently running on four-to-six week cycles; Jon believes it needs to move to roughly two-week cycles so a requirement can be turned into a demo- or POC-ready environment quickly. (stated by @jono-austin)
- Rosa Wu built a six-phase transition plan (standing on our own two feet; reliable and observable; automated and repeatable; our own code and resilience) whose leadership decisions - endorse the plan, approve budget, confirm collaboration with the offshore team, approve an overseas GitHub repository and code migration - may never have been presented to Bonaventure. (stated by @jono-austin)
- Janus is already legally and financially disconnected from the offshore partner, with PJ Group acting as the clean room and keeping everything ordered and logged for audit readiness. (stated by @bonaventure-wong)
- Current burn is effectively zero because costs are deferred, which is what allows the transition to be planned without new funding. (stated by @bonaventure-wong; confidence: medium)
- Jon's assessment is that the platform is robust and well engineered, arguably over-engineered, with the open questions sitting at application and infrastructure level rather than in the product itself. (stated by @jono-austin; confidence: medium)
- The platform currently appears to be a multi-tenant design, and Janus sells access to a centrally trained model rather than a boxed product; single tenancy was only introduced because the offshore partner sold it as a box within their own portfolio. (stated by @bonaventure-wong)
- Feature requirements are strongly market-specific: Bonaventure cited utility price-change intervals differing between Denmark and Korea (quoted as 90 and 97, units unclear in the transcript) as an example of what must be localised per market. (stated by @bonaventure-wong; confidence: medium)
- Bulk shipping operators carry large process inefficiencies Janus could address: Jon cited a Singapore-headquartered operator whose month-end close took 60 to 90 days, with eight or nine travelling vessel managers required to sign off port departures and USD 1,000 parts approvals passing through six or seven layers. (stated by @jono-austin; confidence: medium)
- The head-office-first land-and-expand pattern is already proven: the shipping line deployed at head office and then asked for rollout across its fleet. (stated by @bonaventure-wong)
- Jon proposed pace of innovation as a public, customer-facing metric: publishing monthly increments such as new integrations or extended backtest windows to demonstrate continuous iteration rather than a static product. (stated by @jono-austin; confidence: medium)
- HR leadership is being rebuilt: the previous HR hire did not work out on culture fit and approachability, Michael Long is joining as HR manager alongside a recruiter, and Theresa is expected to move over from a large law firm to complete a small global HR team that Bonaventure does not want to expand further. (stated by @bonaventure-wong)

## Open questions

- When should the full transition away from the offshore development partner be phased through, and what headcount does that require? (raised by @bonaventure-wong)
- Should the in-house engineering team be based in the UAE, in Thailand, or be distributed? (raised by @bonaventure-wong)
- What is the target edge deployment architecture for the platform? (raised by @jono-austin)

## Blockers

- Bonaventure has deferred taking work over from the offshore partner because his own organisation is not yet built out to receive it. (blocks: [[technology-in-housing]]; owner: @bonaventure-wong)
- Rosa Wu's transition plan is stalled pending four leadership decisions: endorse the plan, approve budget, confirm collaboration with the offshore team, and approve an overseas GitHub repository and code migration. (blocks: [[technology-in-housing]]; owner: @bonaventure-wong)
- Theresa's move into the Janus HR team is not confirmed until her long-service bonus at her current law firm vests. (blocks: [[theresa-wong]])

## Tool mentions

- [[github]] — an overseas repository and code migration require leadership approval in the transition plan
- [[starlink]] — cited as a bulk shipping operator's two-year connectivity achievement enabling IoT sensor aggregation at sea
- [[fpt]] — named as one outsourcing option for an engineering team, which Bonaventure is wary of

## Topics

- technology-in-housing
- offshore-separation
- keppel-partnership
- singapore-go-to-market
- multi-tenancy
- data-sovereignty
- headcount-planning
- cost-optimization

## Related

- Project: [[technology-in-housing]] — the main subject of the meeting; Jon explicitly named it an in-housing / onshoring exercise
- Project: [[keppel-singapore-poc]] — the Singapore proof of concept expanding in scope and driving feature readiness
- Vendor: [[keppel]] — primary partner; commercial joint venture and tenancy requirements discussed at length
- Vendor: [[pasigi]] — offshore development partner being separated from; name garbled across the transcript
- Vendor: [[pj-group]] — acts as the clean room and audit-readiness layer during separation
- Vendor: [[capitaland]] — named as one of the three major Singapore real estate groups Janus targets
- Vendor: [[mapletree]] — named as one of the three major Singapore real estate groups Janus targets
- Vendor: [[mubadala]] — target account and current employer of incoming legal counsel Peter
- Vendor: [[cosco]] — existing head-office deployment now expanding to the fleet
- Vendor: [[berge-bulk]] — Jon's prior engagement cited for maritime operational pain points
- Vendor: [[lendlease]] — cited as an international operator with a large Singapore footprint
- Vendor: [[dentons]] — Theresa's current employer; her long-service bonus gates her move to Janus
- Person: [[rosa-wu]] — authored the six-phase platform ownership transition plan being re-sequenced
- Person: [[euclid-wong]] — away in Hong Kong; will work with Jon on baseline maintenance
- Person: [[theresa-wong]] — expected to join the HR leadership team once her long-service bonus vests
- Person: [[steve-grey]] — incoming platform lead from the gaming industry, owning UI/UX, data and revenue mechanics
- Person: [[michael-long]] — joining as HR manager alongside a recruiter
- Concept candidate: Pace Of Innovation — proposed as a public customer-facing metric of monthly capability increments
- Concept candidate: Clean Room Separation — the mechanism by which PJ Group keeps Janus auditable during the offshore handover

## Related meetings

- follow-up: [[2026-07-21-cto-update]] — Jon opened by picking up the short-term fixes list agreed in the previous week's CTO update

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KYEGHE0VNW35QQS0DQY6CZ6Q)
