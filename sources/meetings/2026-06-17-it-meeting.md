---
type: source
source_type: meeting
title: IT Meeting
slug: 2026-06-17-it-meeting
created: 2026-06-17
captured_by: bonaventure-wong
attendees: [bonaventure-wong, andrey-timokhov, euclid-wong, jdg-dxb-office, dhyeym-internal]
duration_min: 88
fireflies_id: 01KTJSQ8K9A3RG4WQWAEMT5MJV
audience: department
departments: [office-of-ceo, it-ops]
dept_scope: [office-of-ceo, it-ops]
sensitivity: dept
task_tracker: none
parsed_at: "2026-06-17T13:23:59Z"
parser_version: 3
summary: "IT-Ops walked Bonaventure through office infrastructure, licensing, hardware procurement, and software governance"
topics: [m365-licensing, office-wifi, procurement-process, hardware-laptops, slack-app-governance, remote-access-licensing, infrastructure-strategy, facilities-ownership]
decisions: [2026-06-17-cancel-personal-m365-licences, 2026-06-17-no-petty-cash-weekly-requests, 2026-06-17-drop-gnomey-leave-app, 2026-06-17-approve-third-logmein-licence, 2026-06-17-defer-major-infra-to-august]
action_items_count: 6
confidence_overall: medium
migrated_from: people/bonaventure-wong/meetings/2026-06-17-it-meeting.md
canonicalized_at: "2026-07-15T11:16:10Z"
---

# IT Meeting

**Date:** 2026-06-17
**Attendees:** [[bonaventure-wong]], [[andrey-timokhov]], [[euclid-wong]], [[jdg-dxb-office]], [[dhyeym-internal]]
**Duration:** 88 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KTJSQ8K9A3RG4WQWAEMT5MJV)

---

## Summary

IT-Ops walked Bonaventure through office infrastructure, licensing, hardware procurement, and software governance. M365 paid licences were migrated onto the company tenant and the personal credit-card licences cancelled (to be reimbursed via Airwallex); IT proposed migrating to an annual M365 plan with monthly payments for a discount. WeWork shut down the team's own router, so IT presented a quote for a dedicated genusd WiFi network (AED 1000/mo) plus an optional VLAN (AED 500/mo + AED 2000 setup) on floor 8. Bonaventure declined a petty-cash card, ruling that miscellaneous/hardware purchases run weekly through Ann and a one-time card, and argued laptops/inventory should sit with Facilities/office-admin rather than IT. They agreed an HR leave app built by AI-native ('gnomey') is a non-production prototype that should be dropped in favour of a Slack marketplace app (Simplest Tracker), and that IT must sit in the loop for any future software the AI office builds. A third LogMeIn Resolve licence for Singapore was approved. Bigger infra options (Thailand/Malaysia, DIFC, on-prem server room) were deferred to an August decision.

## Decisions

- [[2026-06-17-cancel-personal-m365-licences]] — Move M365 onto company tenant, cancel personal-card licences
- [[2026-06-17-no-petty-cash-weekly-requests]] — No petty-cash card; weekly Friday purchase requests
- [[2026-06-17-drop-gnomey-leave-app]] — Drop in-house leave app, use a Slack marketplace tracker
- [[2026-06-17-approve-third-logmein-licence]] — Approve third LogMeIn Resolve licence for Singapore
- [[2026-06-17-defer-major-infra-to-august]] — Defer major infrastructure decision to August

## Action items

- [ ] @andrey-timokhov Send Bonaventure the WeWork link/document to subscribe to and set up the dedicated floor-8 WiFi network.
- [ ] @andrey-timokhov Research infrastructure options across DIFC, DWTC and Thailand (including co-location and dedicated-line/bandwidth limitations) and report back. (raised by @bonaventure-wong)
- [ ] @bonaventure-wong Follow up with Ann about the budget Excel sheet, broken down by headcount, full month-to-month, and department.
- [ ] @andrey-timokhov Investigate Slack marketplace leave/vacation-tracker apps (e.g. Simplest Tracker) as a replacement for the in-house leave app, avoiding subscription options. (raised by @bonaventure-wong)
- [ ] @andrey-timokhov Check with HR for the list of new hires (including Michael's new MacBook hire) before ordering laptops. (raised by @bonaventure-wong)
- [ ] @andrey-timokhov Figure out why the recently purchased silver laptops shipped with US plug chargers and consolidate accessory needs into one request. (raised by @bonaventure-wong)

## 🎯 This week

- @andrey-timokhov Submit minor-purchase / accessory requests to Ann on Friday for the one-time purchase card. (raised by @bonaventure-wong)
- @andrey-timokhov Test the smaller Logitech unit arriving from Logitech tomorrow and return the current one.
- @andrey-timokhov Submit the M365 reimbursement on Bonaventure's behalf via Airwallex for the cancelled personal-card licences.

## 🏔️ Long horizon

- Bring a CTO on board (ex-AWS ~13-15 yrs, ex-Standard Chartered) to architect and rebuild the platform UI/UX by year-end, adding ~10-15 headcount. (owner: @bonaventure-wong; horizon: quarter)
- Build per-person AI agents that self-monitor IT/security across every market, repurposing manual-monitoring headcount budget to the IT team. (owner: @andrey-timokhov)
- Eventually offer the monitoring/management AI agents as a service to the market, tested internally first. (owner: @bonaventure-wong; horizon: year)
- Possibly stand up a 12-month Thailand or Malaysia site for cheaper bandwidth/infrastructure to bridge while keeping UAE tax substance. (owner: @bonaventure-wong; horizon: year)
- Migrate M365 to an annual plan with monthly payments for a discount, retaining ability to add users. (owner: @andrey-timokhov; horizon: weeks)
- Shift laptop/hardware inventory ownership and onboarding/offboarding sign-in-out to a per-market Facilities/office-admin role. (owner: @bonaventure-wong)

## Findings

- WeWork banned and shut down the team's own router port; a separate genusd WiFi network costs AED 1000/mo, plus AED 500/mo and AED 2000 one-time for a VLAN across LAN ports, enabled per-floor (floor 8) only. (stated by @andrey-timokhov)
- A Claude review of the in-house leave app's GitHub found it home-crafted, not enterprise-ready, lacking security, on patchwork hosting (Hostinger/Resend) - a prototype, not production-ready. (stated by @andrey-timokhov)
- Microlabs laptop price rose from 5k to ~6-7k and still ships with Windows Home; alternate vendor Almond quoted ExpertBook P5 'enterprise-grade' hardware, also recommended by the Singapore team. (stated by @andrey-timokhov; confidence: medium)
- WeWork cannot interconnect different offices on the same network and only two UAE providers (Etisalat and du) exist, making dedicated bandwidth a pricey duopoly. (stated by @bonaventure-wong)
- IT decided to keep a 1-per-7 spare ratio for hardware (e.g. one spare laptop per seven in production) plus per-office spare cables/tools/accessories for emergencies. (stated by @andrey-timokhov; confidence: medium)

## Open questions

- Should all software-build requests route through IT-Ops first before going to the AI-native office? (raised by @bonaventure-wong)
- Does the new office-admin / Facilities role per market need an IT background? (raised by @bonaventure-wong)
- What should IT's evaluation/sandbox process be before onboarding a new product or AI agent (deployable on Mac/PC, mobile, etc.)? (raised by @bonaventure-wong)
- Why was the in-house leave app built and requested in the first place, given priorities differ between teams? (raised by @bonaventure-wong)

## Blockers

- Computers in the Dubai office cannot transfer large data between each other because there is no local network; transfers rely on undersized 32GB thumb drives. (owner: @andrey-timokhov)
- The in-house leave app is stuck and cannot be re-enabled cleanly; HR keeps asking for it back while IT considers it unsupportable. (blocks: [[2026-06-17-drop-gnomey-leave-app]]; owner: @andrey-timokhov)

## Tool mentions

- [[microsoft-365]] — licences migrated to company tenant; annual-plan migration proposed
- [[airwallex]] — reimbursement tool to repay Bonaventure for personal-card M365 licences
- [[logitech]] — conferencing bar/camera being trialled; smaller unit incoming for testing
- [[monday-com]] — invitation sent to Bonaventure; he confirmed accepting it
- [[slack]] — marketplace leave/vacation apps evaluated to replace in-house app; IT to support
- [[simplest-tracker]] — candidate Slack marketplace leave tracker to replace the in-house app
- [[logmein-resolve]] — remote-access licensing; third licence approved for Singapore edge server
- [[fireflies]] — admin meetings were visible to everyone; privacy settings need tightening
- [[hostinger]] — where the in-house leave app is hosted; cited as patchwork infrastructure
- [[resend]] — email service the in-house leave app depends on
- [[obsidian]] — Bonaventure's knowledge base reading Fireflies/Slack, cited as a model to emulate

## Topics

- m365-licensing
- office-wifi
- procurement-process
- hardware-laptops
- slack-app-governance
- remote-access-licensing
- infrastructure-strategy
- facilities-ownership

## Related

- Person: [[andrew-soane]] — requested laptop stands; to be consulted on DIFC infrastructure incentives
- Person: [[ann-greed]] — owns budget Excel sheet and processes weekly purchase requests / cards
- Person: [[michael-bruck]] — hiring one more person who will need a MacBook
- Person: [[mariam-mahmood]] — manages the Slack annual-leave-request workflow in HR
- Person: [[simon-tarskih]] — AI-office/ISO; team building the leave app and AI agents treated as external needing IT sign-off
- Vendor: [[wework]] — office provider; banned team router, quoting dedicated WiFi/VLAN
- Vendor: [[microlabs]] — current laptop vendor whose price rose to ~7k with Windows Home
- Vendor: [[almond]] — alternate laptop vendor quoting ExpertBook P5 enterprise hardware
- Vendor: [[difc]] — innovation hub offering rental/visa/licensing incentives for relocation
- Concept: [[ai-monitoring-agents]] — proposed per-person self-monitoring agents and agents-as-a-service
- Concept: [[software-adoption-process]] — IT to define business-owner-driven request/evaluation process for new software

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KTJSQ8K9A3RG4WQWAEMT5MJV)
