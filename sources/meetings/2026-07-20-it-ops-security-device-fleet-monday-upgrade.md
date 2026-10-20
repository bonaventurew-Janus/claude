---
type: source
source_type: meeting
title: "IT Ops Security, Device Fleet and Monday Upgrade"
slug: 2026-07-20-it-ops-security-device-fleet-monday-upgrade
created: 2026-07-20
captured_by: bonaventure-wong
attendees: [andrey-timokhov, bonaventure-wong, euclid-wong, dhyey-m]
duration_min: 59
fireflies_id: 01KXZG518MEVN85V6PRZ37CGW8
audience: department
departments: [2026-06-09-finance, it-ops, office-of-ceo]
dept_scope: [2026-06-09-finance, it-ops, office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-20T08:13:08Z"
parser_version: 5
summary: Andrey Timokhov ran the weekly IT review for Bonaventure Wong with Euclid Wong and Dhyey Mehta
topics: [endpoint security, privileged access, device procurement, licensing compliance, monday-com upgrade, poc connectivity, corporate cards, knowledge base]
decisions: [microsoft-defender-for-endpoint-over-third-party-edr, admin-by-request-self-approval-for-delivery-leads, monday-com-upgrade-to-pro-tier, monday-com-seat-for-every-employee]
action_items_count: 9
confidence_overall: medium
original_title: IT Meeting
related: [2026-07-13-it-meeting]
child_meetings: [2026-07-13-it-meeting]
---

# IT Ops Security, Device Fleet and Monday Upgrade

**Date:** 2026-07-20
**Attendees:** [[andrey-timokhov]], [[bonaventure-wong]], [[euclid-wong]], [[dhyey-m]]
**Duration:** 59 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KXZG518MEVN85V6PRZ37CGW8)

---

## Summary

Andrey Timokhov ran the weekly IT review for Bonaventure Wong with Euclid Wong and Dhyey Mehta. Two security changes shipped: Microsoft Defender Antivirus is now on every Windows machine and, after discovering the existing M365 licence already covers Microsoft Defender for Endpoint, Andrey enabled the endpoint tier last Wednesday for behavioural detection, a single console and alerting, deliberately avoiding a paid third-party EDR that would cost money, time and skills the team does not yet have. The Admin By Request pilot removes the rotating local-admin password workflow by routing elevation requests to IT with an automatic check against 20-plus antivirus engines and a file-reputation database; the agreed extension is self-approval for two delivery leads only (the transcript renders their names as 'Lissandra and Froza'), so client-site installs in other time zones are not blocked, with every action logged. Bonaventure pushed hard on the device and connectivity model for PoC delivery, questioning whether Janus should join client networks at all or use dedicated higher-spec PoC laptops on mobile data, and asked for a customer-side onboarding checklist with the Keppel rollout as the test case. Procurement is tight: one spare laptop remains, an eight-laptop invoice is held by the vendor pending Bonaventure's approval, and he rejected the proposed one-spare-per-six-or-seven-machines ratio as a weak metric, redirecting the conversation to fully loaded per-person cost and cash flow, and to whether licences bought centrally can legally be transferred or on-sold to the sister entities in each market. He approved the Monday.com upgrade to Pro because the tier is priced per account rather than per seat and the privacy controls are needed for 2026-06-09-finance and HR, and confirmed every employee gets a seat so departmental knowledge bases can drive tasks. Open operational items: three of four requested Airwallex platform cards are still pending with Ann, the Logitech/Google Meet room licence cannot be bought because regional distribution forces purchase through resellers who have not yet responded, and a MacBook must be bought direct from Apple to validate Admin By Request and Intune on macOS.

## Decisions

- [[microsoft-defender-for-endpoint-over-third-party-edr]] — Use Microsoft Defender for Endpoint under the existing M365 licence instead of a paid third-party...
- [[admin-by-request-self-approval-for-delivery-leads]] — Limit Admin By Request self-approval to two delivery leads
- [[monday-com-upgrade-to-pro-tier]] — Upgrade Monday.com to the Pro tier
- [[monday-com-seat-for-every-employee]] — Give every employee a Monday.com seat tied to their department

## Action items

- [ ] @bonaventure-wong Approve the eight-laptop vendor invoice in Slack (due: 2026-07-20; raised by @andrey-timokhov)
  - Why: Only one spare laptop remains and the vendor is holding eight machines pending payment, so hiring and replacement capacity is constrained until this is approved.
  - Definition of done: Invoice approved, payment released and shipment confirmed by the vendor.
  - Depends / related: Depends on Andrey Timokhov's Slack request and 2026-06-09-finance processing by Ann Greed. Related to the spare-ratio and fully loaded per-person cost discussion.
  - Owner reasoning: Bonaventure is the approver in the payment chain and read the item off his own task list as due today; Andrey raised it and is waiting on him.
  - Parent task hint: IT hardware fleet and spares
  - Related existing tasks: Approve invoice for eight new laptops
  - Dedupe search terms: laptop invoice, eight laptops, hardware procurement, spare laptops
  - Evidence: Bonaventure Wong: Approve invoice for eight new laptops andreyt in Slack.
- [ ] @andrey-timokhov Convert the IT-finance hardware approval group DM into a private Slack channel (raised by @bonaventure-wong)
  - Why: An invoice approval was missed because it was sent as a group direct message, and DM content is not captured into the knowledge base.
  - Definition of done: Private IT-and-finance Slack channel created with the right members and the approval thread migrated.
  - Depends / related: Depends on Slack admin rights. Related to Monday.com rollout and departmental knowledge base work.
  - Owner reasoning: Direct delegation: Bonaventure instructed that the conversation move to a private channel and Andrey offered to convert it, then said he would create it later.
  - Parent task hint: Slack channel structure and knowledge capture
  - Dedupe search terms: private channel, IT 2026-06-09-finance channel, slack direct message, approval capture
  - Evidence: Bonaventure Wong: Okay, you can't capture everything if you're doing direct message.
- [ ] @andrey-timokhov Get Admin By Request pricing beyond the free 25-endpoint tier (due: 2026-07-21)
  - Why: The privileged-access pilot runs on a free 25-endpoint tier with unpublished paid pricing, so the cost at full headcount is unknown.
  - Definition of done: Per-endpoint pricing documented and a stay-or-pay recommendation issued.
  - Depends / related: Depends on the vendor call and the company headcount plan. Related to the fully loaded per-person IT cost model.
  - Owner reasoning: First-person commitment: Andrey has already booked the vendor call for the following day.
  - Parent task hint: Admin By Request privileged access rollout
  - Related existing tasks: Admin By Request pilot
  - Dedupe search terms: admin by request, endpoint pricing, privileged access, 25 endpoints
  - Evidence: Andrey Timokhov: So the tool is free for 25 endpoints.
- [ ] @andrey-timokhov Buy one MacBook direct from Apple to validate Intune and Admin By Request on macOS
  - Why: IT has never managed a Mac and needs one test device to prove Intune enrolment and Admin By Request before issuing Macs to developers.
  - Definition of done: MacBook bought from Apple, enrolled in Intune, Admin By Request validated on macOS.
  - Depends / related: Depends on a one-time purchase approval and on Michael Bruck confirming the configuration for the new AI developer.
  - Owner reasoning: First-person plan from Andrey, approved on the spot by Bonaventure telling him to raise a one-time request.
  - Parent task hint: Device management coverage for macOS
  - Dedupe search terms: macbook, intune, macos enrolment, admin by request mac
  - Evidence: Andrey Timokhov: We should probably buy directly from Apple. I think that's the safest way.
- [ ] @andrey-timokhov Confirm the MacBook configuration with Michael Bruck for the new AI developer
  - Why: The test MacBook will become the new AI developer's working machine, so the specification has to match what Michael Bruck's team needs.
  - Definition of done: Specification and intended user confirmed by Michael Bruck before purchase.
  - Depends / related: Depends on Michael Bruck and the AI developer start date. Sub-item of the macOS device management task.
  - Owner reasoning: First-person commitment by Andrey on behalf of IT.
  - Parent task hint: Device management coverage for macOS
  - Dedupe search terms: macbook configuration, michael bruck, ai developer device
  - Evidence: Andrey Timokhov: So we'll talk to Michael to finalize the configuration.
- [ ] @andrey-timokhov Review Airwallex card limits and clear the three pending platform card requests with Ann (raised by @bonaventure-wong)
  - Why: Only one of four requested platform cards was issued, and monthly cycle limits have already caused declines when a vendor charges twice in a period.
  - Definition of done: Three remaining cards issued with agreed limits and cycle dates recorded.
  - Depends / related: Depends on Ann Greed and the Airwallex approval workflow. Related to the Cosmic vendor-recognition issue.
  - Owner reasoning: Andrey raised the four card requests and committed in first person to reviewing the limits with Ann, who owns the finance-side approval.
  - Parent task hint: Airwallex platform subscription cards
  - Related existing tasks: Airwallex card expense approvals
  - Dedupe search terms: airwallex cards, card limits, platform subscriptions, ann greed
  - Evidence: Andrey Timokhov: I actually requested for four cards for every other service as well. Those three are still pending.
- [ ] @andrey-timokhov Submit the Monday.com Pro upgrade request with a per-user price screenshot (raised by @bonaventure-wong)
  - Why: The Pro upgrade was approved verbally but 2026-06-09-finance needs evidence of the per-user price difference before processing, and Michael Bruck is waiting on it.
  - Definition of done: Request submitted with pricing screenshot and the account live on Pro for all employees.
  - Depends / related: Depends on Ann Greed processing the request. Related to the departmental knowledge base and task rollout.
  - Owner reasoning: Direct delegation from Bonaventure to Andrey, who raised the upgrade on Michael Bruck's behalf.
  - Parent task hint: Monday.com company-wide rollout
  - Related existing tasks: Monday.com rollout
  - Dedupe search terms: monday.com upgrade, pro tier, per user price, ann greed
  - Evidence: Andrey Timokhov: Currently it's 14 to 24.
- [ ] @andrey-timokhov Complete the overdue Box shared drive and Google Workspace setup for JD Singapore (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Singapore entity storage and workspace provisioning is flagged overdue on the CEO task list while the market is actively being stood up.
  - Definition of done: Box shared drive and Google Workspace live for JD Singapore with access confirmed.
  - Depends / related: Depends on the JD Singapore entity setup and Google Workspace licensing. Related to the per-market licensing question.
  - Owner reasoning: The task was read aloud from Bonaventure's generated task list and names Andrey as the person to chase; Andrey did not verbally confirm it in the meeting, so ownership is delegated rather than accepted.
  - Parent task hint: Singapore entity IT provisioning
  - Related existing tasks: JD Singapore board setup
  - Dedupe search terms: JD Singapore, box shared drive, google workspace, entity provisioning
  - Evidence: Bonaventure Wong: Chase andreyt digital box shared drive and Google workspace setup overdue for JD Singapore board.
- [ ] @dhyey-m Secure the Logitech and Google Meet room licence through an authorised reseller (due: 2026-07-21; raised by @andrey-timokhov)
  - Why: Room hardware cannot be fully tested without the licence, and regional distribution rules force purchase through a reseller who has not yet confirmed.
  - Definition of done: Licence purchased and applied, room hardware fully functional.
  - Depends / related: Depends on the reseller confirmation and a backup vendor whose IT contact is on medical leave.
  - Owner reasoning: Dhyey is running the vendor conversations and reported the status in first person.
  - Parent task hint: Meeting room hardware and licensing
  - Related existing tasks: Meeting room AV setup
  - Dedupe search terms: logitech licence, google meet room, reseller, room hardware
  - Evidence: Andrey Timokhov: Well, Logitech is still pending. We're waiting for the license. No one is willing to sell to us.

## 🎯 This week

- @IT and delivery Draft a customer-side onboarding checklist for PoC deployments covering what Janus needs from the client before engineers arrive, starting with network and connectivity requirements. (raised by @bonaventure-wong)
- @IT and CTO Work through the PoC device and connectivity model with the CTO: whether to issue dedicated higher-specification PoC laptops that rotate between engagements instead of personal employee machines, and whether to use mobile data rather than joining the client network. (raised by @bonaventure-wong)
- @andrey-timokhov Refine the spare-device ratio and the fully loaded per-person IT cost so hardware requests can be justified against cash flow rather than a fixed spares-per-headcount rule. (raised by @bonaventure-wong)

## 🏔️ Long horizon

- Once Janus has its own office network rather than a serviced-office connection, separate development infrastructure from business systems using physically separate VLANs; this is gated on the current lease, which has roughly eighteen months left. (owner: @andrey-timokhov; horizon: year)
- Move from ad-hoc scanning to scheduled full-device scans every couple of weeks across the fleet now that Defender for Endpoint consolidates reporting into one console. (owner: @andrey-timokhov; horizon: weeks)
- Consider building Janus's own meeting capture and transcription layer instead of depending on third-party services, since every vendor in the market is itself reassembling the same underlying providers and the value sits in the layer on top. (owner: @bonaventure-wong)
- Build one departmental knowledge base per function, each owned by its department head and feeding tasks with due dates into Monday.com, so the CEO works from a single dashboard rather than checking each tool and person individually. (owner: @bonaventure-wong; horizon: quarter)
- Treat Slack rather than Claude as the durable interaction surface for the knowledge system, because the model layer can change at any time while the communication layer persists. (owner: @bonaventure-wong)
- If the personal pilot of mobile and knowledge synchronisation works, roll the same model out company-wide, then use it as the on-ramp that converts REIT and asset-portfolio-manager clients onto the Janus platform by making knowledge capture the first product. (owner: @bonaventure-wong; horizon: quarter)
- Position Janus as the ingestion and indexing layer over whatever model-building tooling the market produces, rather than competing on building the models, now that general AI tools can generate comparable output from photographs. (owner: @bonaventure-wong)

## Findings

- The existing M365 licence already covered Microsoft Defender for Endpoint, a behavioural-detection tier above the basic Defender antivirus, including a single console for all machines, alerting and weekly automatic reviews. It was switched on at no additional cost. (stated by @andrey-timokhov)
- Admin By Request replaces the rotating local-admin password workflow: users run an application as administrator, the request is routed to IT via Slack, the app and email, and the file is automatically checked against more than twenty antivirus engines and a file-reputation database before the approver sees it. Every elevation is logged. The tool is free up to 25 endpoints and the paid pricing is unpublished. (stated by @andrey-timokhov)
- Monday.com's Pro tier is applied per account rather than per user, so the board-privacy controls needed for 2026-06-09-finance and HR cannot be bought for only the users who need them; the whole company has to move from 14 to 24 per seat. (stated by @andrey-timokhov)
- Fireflies does not perform voice-print identification, so speakers must be labelled by hand after every recording and any single meeting's output stays low confidence. Confidence rises only when the same topic appears across several independent meetings, and that corroboration is what should promote an item into an actual task. (stated by @bonaventure-wong)
- Google and Logitech room licences cannot be purchased directly in the region because of a legacy distribution contract, so everything must go through resellers who add margin, and so far no reseller has actually completed a sale. (stated by @dhyey-m)
- Microsoft licence spot-checks are a live compliance exposure. Bonaventure has been through an external Microsoft audit at a previous company where every single laptop licence had to map to the correct named person, with financial penalties for any gap. (stated by @bonaventure-wong; confidence: medium)
- The device fleet has only one spare laptop remaining. IT proposed a standing ratio of one spare per six or seven machines, which would mean three spares in Dubai plus one in Singapore, and used rising interview volume and hardware prices as the justification. (stated by @andrey-timokhov)
- Airwallex card controls create two recurring friction points: a new vendor does not resolve by name until its first transaction posts, and card limits cycle monthly, so a service that bills twice within one cycle gets declined. (stated by @andrey-timokhov; confidence: medium)
- Fable is materially more expensive than Claude for the same scheduled knowledge jobs. A one-off desktop and cloud drive clean-up generated heavy token usage, so Bonaventure moved his recurring schedules off Fable onto Claude and scaled the remaining Fable work down. (stated by @bonaventure-wong; confidence: medium)
- General-purpose AI tooling can now produce from photographs the same kind of model output that previously took Janus around two months of manual work, at far lower cost, although accuracy is unverified. (stated by @bonaventure-wong; confidence: medium)
- Michael Bruck accepted a Monday.com invitation before it was actually sent, which created a separate account and left multiple workspaces with content not appearing where expected. (stated by @andrey-timokhov)
- The 5G wireless router line had gone offline because automatic payment was never enabled; roughly two months of charges were outstanding and were settled during the meeting, after which auto-payment was switched on. The line is used for town halls, during office Wi-Fi outages and for heavy downloads. (stated by @bonaventure-wong)

## Open questions

- Can software licences purchased centrally by the group be transferred to, or resold as a service to, the sister entities in each market, and what licence-term and tax constraints apply? (raised by @bonaventure-wong)
- What is the fully loaded IT cost per employee across hardware, licences and accessories, and how does that total scale at one hundred headcount? (raised by @bonaventure-wong)
- For PoC deployments, should Janus engineers connect to the client's own network at all, or work from dedicated PoC laptops on mobile data with the client's engineers connecting inward to Janus instead? (raised by @bonaventure-wong)

## Blockers

- The Logitech and Google Meet room licence cannot be bought: regional distribution rules prevent buying direct from Google, no reseller has yet agreed to sell, and one candidate vendor's IT contact is on medical leave. (owner: @dhyey-m)
- The vendor is holding eight ordered laptops on stock pending payment, while IT is down to a single spare machine. (owner: @bonaventure-wong)

## Tool mentions

- [[microsoft-365]] — existing licence found to already cover the endpoint security tier
- [[microsoft-defender-for-endpoint]] — enabled fleet-wide for behavioural detection and single-console reporting
- [[admin-by-request]] — privileged access pilot replacing rotating local admin passwords
- [[intune]] — needed to bring a test MacBook under device management
- [[monday-com]] — upgrade to Pro approved for company-wide task tracking
- [[airwallex]] — platform subscription cards, vendor recognition and monthly limit cycles
- [[cosmic-js]] — first platform card issued against it; vendor name only resolved after the first charge
- [[cloudflare]] — questioned in the platform stack; used for DNS and site security rather than hosting
- [[vercel]] — identified as the actual hosting platform for the website
- [[logitech]] — meeting room hardware blocked on an unobtainable licence
- [[google-workspace]] — setup overdue for the JD Singapore entity; regional reseller constraint on Google licences
- [[zendesk]] — integration with the HR system in progress with developers
- [[fireflies]] — meeting capture feeding the knowledge base; lacks voice-print speaker identification
- [[claude]] — scheduled knowledge jobs moved onto it from Fable; also noted generating models from photos
- [[fable]] — judged expensive for recurring scheduled jobs; workload scaled down
- [[obsidian]] — nine separate departmental knowledge vaults, read by Claude via folder access
- [[remarkable]] — destination for the weekly work summary
- [[slack]] — approval routing and the directive to replace direct messages with captured channels

## Topics

- endpoint security
- privileged access
- device procurement
- licensing compliance
- monday-com upgrade
- poc connectivity
- corporate cards
- knowledge base

## Related

- Person: [[michael-bruck]] — pressing for the Monday.com upgrade and owns the configuration of the MacBook destined for his new AI developer
- Person: [[jehad-altoutou]] — invited to Monday.com and named as one of the two people who chose the website platform stack
- Person: [[ann-greed]] — 2026-06-09-finance approver for the Airwallex card requests and the Monday.com upgrade
- Person: [[theresa-wong]] — cited as complaining about the proliferation of Slack channels
- Vendor: [[microsoft-365]] — licence entitlement drove the endpoint security decision and the cross-entity transfer question
- Vendor: [[monday-com]] — Pro upgrade approved and a seat committed for every employee
- Vendor: [[airwallex]] — platform subscription cards, limits and vendor recognition discussed at length
- Vendor: [[logitech]] — room hardware licence blocked on reseller availability
- Vendor: [[fireflies]] — capture quality and lack of voice print discussed as a structural limitation
- Vendor: [[intune]] — device management to be extended to macOS via a test MacBook
- Project: [[keppel-poc]] — named as the test case for the client-connection and delivery model in PoC rollouts
- Project: [[department-federation]] — departmental knowledge bases feeding Monday boards discussed as the operating model

## Related meetings

- follow-up: [[2026-07-13-it-meeting]] — recurring weekly IT review; Andrey opens by reporting the security work completed since the previous week's meeting

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KXZG518MEVN85V6PRZ37CGW8)
