---
type: source
source_type: meeting
title: "IT Ops Review: Slack Governance and Office Rollout"
slug: 2026-05-25-it-meeting
created: 2026-05-25
captured_by: bonaventure-wong
attendees: [bonaventure-wong, andrey-timokhov, euclid-wong, dhyey-m]
duration_min: 37
fireflies_id: 01KSF76YJ4X9TYX1XTCANRV7F2
audience: department
departments: [it-ops, office-of-ceo]
dept_scope: [it-ops, office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-10-01T01:13:48Z"
parser_version: 5
summary: "Bonaventure Wong reviewed IT Ops with Andrey Timokhov, Euclid Wong and Dhyey Mehta across four threads: budget structure, Slack governance, conference-room AV procurement, and the Singapore office rollout"
topics: [slack governance, shadow it, it budget, conference room av, wework facilities, singapore office, it service desk adoption, subscription billing]
decisions: [it-budget-planned-globally-first, single-global-subscription-card-no-singapore-card, remove-and-reonboard-unapproved-slack-app, app-handover-requires-docs-and-policy-check, hire-slack-specialist-it-stays-on-infrastructure, standalone-all-in-one-conference-unit-per-office, singapore-wework-eight-desks]
action_items_count: 14
confidence_overall: medium
original_title: IT Meeting
related: [2026-05-25-finance-meeting, slack]
child_meetings: [2026-05-25-finance-meeting]
people_review: pending
speaker_resolution: labelled
people_binding_sha: 9ffa5f5a44d2f209
digest_body_sha: df22d3d562ab0b4b
---

# IT Ops Review: Slack Governance and Office Rollout

**Date:** 2026-05-25
**Attendees:** [[bonaventure-wong]], [[andrey-timokhov]], [[euclid-wong]], [[dhyey-m]]
**Duration:** 37 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KSF76YJ4X9TYX1XTCANRV7F2)

---

## Summary

Bonaventure Wong reviewed IT Ops with Andrey Timokhov, Euclid Wong and Dhyey Mehta across four threads: budget structure, Slack governance, conference-room AV procurement, and the Singapore office rollout. On budget, Bonaventure ruled that IT plans globally first and itemises per market only as offices open, and that a separate Singapore payment card is unnecessary because all subscriptions (Google Workspace and similar) are identical - IT tags spend as global with seat counts and Finance allocates it per onboarded person. The largest governance issue was an HR holiday-request Slack app that had been installed and was in live use without IT knowing it existed, authorised under Andrey's own credentials after a developer asked him for his ID; Bonaventure ordered it removed and re-introduced through a documented approval process, with a full audit of all existing Slack app connections, and said Janus will hire a dedicated Slack specialist so IT Ops can stay on infrastructure rather than applications. On hardware, the team favoured a standalone all-in-one Logitech-class conference and whiteboard unit (Google-licensed, power plus optional internet, remote health checks, whiteboard streamed into recorded Google Meet for traceability) at roughly 30k versus 20-26k for a board-plus-computer setup, with one unit planned per country office across about ten markets; a formal quote is still outstanding. For Singapore, Bonaventure raised the WeWork booking from two desks to eight (around $3,000) and asked for bundled-credit pricing and a written workspace policy before he returns next week to onboard Joyce Woo and Matthew onto the Singapore entity. Left unresolved: whether IT needs a paid sandbox or should verify apps inside the building team's environment, whether Fireflies grants recording access to group-invited attendees, and who formally approves and releases new Slack apps.

## Decisions

- [[it-budget-planned-globally-first]] — Plan the IT budget globally, itemise per market only on office opening
- [[single-global-subscription-card-no-singapore-card]] — Keep one global subscription card instead of a Singapore-specific card
- [[remove-and-reonboard-unapproved-slack-app]] — Delete the unapproved HR holiday-request Slack app and re-onboard it through a documented process
- [[app-handover-requires-docs-and-policy-check]] — Apps handed to IT must ship with install and usage docs and a policy check
- [[hire-slack-specialist-it-stays-on-infrastructure]] — Hire a dedicated Slack specialist so IT Ops stays on infrastructure
- [[standalone-all-in-one-conference-unit-per-office]] — Standardise on one standalone all-in-one conference unit per country office
- [[singapore-wework-eight-desks]] — Take eight WeWork desks in Singapore rather than two

## Action items

- [ ] @andrey-timokhov Diagnose Joyce Woo's unstable home network connection
  - Why: Joyce Woo's connection is unstable even between her laptop and her own home router, degrading every call she joins. IT suspects the home network rather than Janus infrastructure and needs to confirm it.
  - Definition of done: Root cause identified with router evidence; fix applied, or the fault confirmed as Joyce's home ISP/router and escalated accordingly.
  - Depends / related: Depends on Joyce Woo's availability and on her sending the router screenshots Andrey requested. Related to the IT service desk adoption push - this should become the first real ticket.
  - Owner reasoning: First-person commitment: Andrey is already running the diagnosis, asked Joyce to restart the router and said he would continue when she is back.
  - Dedupe search terms: Joyce Woo, home network, connection instability, router
  - Evidence: **Andrey Timokhov** [00:32]: So even her connection from laptop to her home router is unstable.
- [ ] @andrey-timokhov Ask Joyce Woo to raise her connectivity issue through the IT service desk (raised by @bonaventure-wong; owner confidence: medium)
  - Why: The IT service desk has had no genuine tickets since launch, only solicited tests. Bonaventure wants Joyce's real connectivity fault routed through it so the channel starts being used instead of ad-hoc calls.
  - Definition of done: Joyce Woo's connectivity problem exists as a submitted ticket in the IT service desk queue.
  - Depends / related: Depends on Joyce Woo. Sub-item of IT service desk adoption. Related to the Joyce home-network diagnosis task.
  - Owner reasoning: Direct delegation from Bonaventure to the IT side of the room; Andrey is the person already in contact with Joyce about the fault, so the instruction lands on him rather than Euclid.
  - Parent task hint: IT service desk adoption
  - Dedupe search terms: IT service desk, Joyce Woo, ticket, first real ticket
  - Evidence: **Bonaventure Wong** [11:16]: So we need to make sure everyone is well aware of this so everyone comes on board.
- [ ] @andrey-timokhov Audit all installed Slack apps and revoke unapproved connections (raised by @bonaventure-wong)
  - Why: An unapproved HR holiday-request app was discovered running in Slack, authorised under an individual's credentials. The rest of the app estate has never been reviewed, so the exposure is unknown.
  - Definition of done: Written inventory of every connected Slack app with authorising member and approval status; all unapproved connections revoked.
  - Depends / related: Depends on Slack workspace admin access. Sub-item of Slack governance and app approval process. Precedes the re-onboarding of the holiday-request app.
  - Owner reasoning: Direct delegation from Bonaventure to IT; Andrey is the Slack administrator and, as the authorising member on the holiday-request app, is the one who can see and revoke the existing grants.
  - Parent task hint: Slack governance and app approval process
  - Dedupe search terms: Slack app audit, revoke authorised members, unapproved integrations, Slack workspace
  - Evidence: **Bonaventure Wong** [07:40]: So for example, you know there are apps that are connected that were not approved and disconnect and then start again.
- [ ] @andrey-timokhov Remove and re-onboard the HR holiday-request Slack app as a documented pilot (raised by @bonaventure-wong)
  - Why: The HR holiday-request Slack app reached production without IT approval and is in live use. Bonaventure wants it torn down and rebuilt through a documented process, using it as the low-risk pilot for app governance.
  - Definition of done: Old connection revoked; app reinstalled with defined permissions and named users; a reusable written app-onboarding procedure published.
  - Depends / related: Depends on the Slack app audit, on HR as owning department, and on install/usage documentation from the developer. Sub-item of Slack governance and app approval process.
  - Owner reasoning: Direct delegation from Bonaventure to IT, and Andrey is the authorising member whose credentials the app currently runs under, so only he can remove it cleanly.
  - Parent task hint: Slack governance and app approval process
  - Dedupe search terms: holiday request app, Slack app onboarding, vacation request, app approval process
  - Evidence: **Bonaventure Wong** [08:15]: Document it.
- [ ] @andrey-timokhov Test whether Fireflies grants recording access to group-invited attendees (raised by @bonaventure-wong)
  - Why: IT wants to invite town halls via a group instead of naming every attendee, but Fireflies currently only grants recording access to listed participants. If group invites break that, the company loses its meeting record silently.
  - Definition of done: Documented answer on whether group-invited members get Fireflies recording access, evidenced by a test meeting.
  - Depends / related: Depends on Google Workspace group creation and Fireflies configuration. Gates the town-hall distribution group work.
  - Owner reasoning: Direct delegation immediately after Andrey raised the uncertainty himself; Andrey owns the Fireflies and Google Workspace configuration.
  - Dedupe search terms: Fireflies, Google group invite, recording access, town hall invite
  - Evidence: **Andrey Timokhov** [04:15]: To a meeting as a group, then will Fireflies give them access to the recording?
- [ ] @andrey-timokhov Work with HR to add IT steps to the employee onboarding checklist (raised by @bonaventure-wong; owner confidence: medium)
  - Why: The IT service desk has no real usage because staff do not know it exists. Bonaventure wants IT provision and new-feature education embedded in onboarding, triggered when an account is created rather than announced once.
  - Definition of done: IT onboarding steps including the service desk introduction are in the HR onboarding checklist and delivered to the next new joiner.
  - Depends / related: Depends on HR owning the onboarding sequence. Dhyey Mehta proposed the checklist approach. Sub-item of IT service desk adoption.
  - Owner reasoning: Direct delegation from Bonaventure to the IT side; Bonaventure explicitly told them to take ownership until a Slack specialist is hired. Dhyey Mehta proposed the checklist mechanism, but Andrey is the named owner of the interim responsibility.
  - Parent task hint: IT service desk adoption
  - Dedupe search terms: onboarding checklist, IT service desk, HR onboarding, new account trigger
  - Evidence: **Dhyey Mehta** [11:38]: So basically we are trying to make some document or maybe some checklist.
- [ ] @bonaventure-wong Grant Euclid Wong owner-level Airwallex access to historical transactions (raised by @euclid-wong)
  - Why: Euclid was given admin but not owner-level Airwallex permissions, so he cannot retrieve previous transactions. That blocks the subscription cost breakdown IT is preparing for Finance.
  - Definition of done: Euclid Wong can open historical Airwallex transactions himself without going through Bonaventure.
  - Depends / related: Depends on Euclid sending the reminder on Slack and on Bonaventure as account owner. Related to the global subscription card decision and the Finance cost allocation.
  - Owner reasoning: First-person commitment by Bonaventure, and he is the Airwallex account owner - nobody else can grant the permission.
  - Dedupe search terms: Airwallex, Euclid Wong, owner permissions, historical transactions
  - Evidence: **Andrey Timokhov** [12:56]: You only gave admin permissions.
- [ ] @andrey-timokhov Tag subscription expenses as global with seat counts for Finance (raised by @bonaventure-wong; owner confidence: medium)
  - Why: With one global card instead of a Singapore card, the market split must come from expense metadata. Finance links the tagged cost to each person's onboarding record and charges it out.
  - Definition of done: Every subscription expense carries a global tag and seat count in its description, enabling Finance to produce a per-market allocation unaided.
  - Depends / related: Depends on Finance and on Airwallex access. Follows the decision to keep a single global subscription card. Interim manual step until the Slack-based automation exists.
  - Owner reasoning: Direct delegation to the person currently doing the expense coding in Airwallex; Andrey is the one who described the invoicing workflow and its problems.
  - Dedupe search terms: subscription expense tagging, Airwallex, seat count, global allocation
  - Evidence: **Bonaventure Wong** [14:17]: How many seats and to specialize for your expense.
- [ ] @andrey-timokhov Obtain a formal quote for the all-in-one conference unit
  - Why: The vendor never quoted a price; the team's 30k figure came from a web search, against 20-26k for board plus computer. The per-office rollout across about ten markets cannot be budgeted without a real quote.
  - Definition of done: Written vendor quote listing hardware, cabling, per-unit price and worldwide delivery terms for the all-in-one unit.
  - Depends / related: Depends on the AV vendor met at the Logitech office and on the confirmed all-in-one configuration. Sub-item of the conference room AV rollout. Feeds the global IT budget.
  - Owner reasoning: First-person commitment: Andrey said the team would get a quote from the vendor, and he is the one running the hardware evaluation.
  - Parent task hint: Conference room AV rollout
  - Dedupe search terms: conference unit quote, all-in-one board, Logitech, AV hardware pricing
  - Evidence: **Andrey Timokhov** [19:38]: We found that it's around 30k.
- [ ] @andrey-timokhov Send the AV vendor Janus's enterprise laptop requirements (raised by @euclid-wong; owner confidence: medium)
  - Why: The vendor claims worldwide laptop supply, but their Asus quotes were consumer machines priced above the existing supplier. A written enterprise specification is needed before the claim can be tested.
  - Definition of done: Vendor has the written Janus enterprise laptop specification and has returned a quote against it.
  - Depends / related: Joint work with Euclid Wong. Depends on an agreed enterprise laptop specification. Sub-item of global hardware procurement.
  - Owner reasoning: Euclid started the sentence and Andrey completed it, so both are jointly handling the vendor; Andrey is named here because he ran the laptop-pricing comparison and holds the specification detail.
  - Parent task hint: Global hardware procurement
  - Dedupe search terms: laptop requirements, enterprise laptop, Asus quote, hardware vendor
  - Evidence: **Andrey Timokhov** [23:55]: Were not enterprise laptops.
- [ ] @euclid-wong Ask WeWork for bundled credit pricing and global usage terms (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Eight to ten desks will consume the credit balance quickly - only 19 credits remain - and rooms cost 2-4 credits per hour versus 1 for a desk. The bundle economics are needed to size the commitment across markets.
  - Definition of done: Written WeWork bundled-credit options with per-bundle credit counts, price, and confirmation that credits are usable globally.
  - Depends / related: Depends on the WeWork account manager and on expected headcount per market. Sub-item of the WeWork global workspace programme. Feeds the workspace policy.
  - Owner reasoning: Direct delegation from Bonaventure to the room; Euclid is assigned because he handles the facilities and logistics relationships and responded in that thread. Andrey could equally take it, so this is not a high-confidence binding.
  - Parent task hint: WeWork global workspace programme
  - Dedupe search terms: WeWork credits, bundled credits, global usage, desk booking cost
  - Evidence: **Bonaventure Wong** [26:34]: but it has to be global usage session because the the seven or eight seater is only 14 credits.
- [ ] @andrey-timokhov Write a WeWork credit-usage breakdown and workspace policy for new markets (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Janus is opening roughly ten offices and access is currently improvised - Bonaventure and Joyce split a day's booking in half just to both get in. A documented credit model and policy makes market access predictable.
  - Definition of done: Written policy covering per-market office onboarding, required facilities, credit consumption per booking type, and WeWork delivery support, shared with the onboarding team.
  - Depends / related: Depends on the WeWork bundled-credit answer and Euclid Wong's facilities input. Sub-item of the WeWork global workspace programme.
  - Owner reasoning: Direct delegation to the room; Andrey is named because he is the one who acknowledged the instruction immediately after it was given. Euclid is a co-contributor on the facilities side.
  - Parent task hint: WeWork global workspace programme
  - Dedupe search terms: workspace policy, WeWork credits breakdown, market office onboarding, facilities policy
  - Evidence: **Bonaventure Wong** [30:23]: If I booked a room, it's two to four credits per hour.
- [ ] @euclid-wong Secure eight WeWork desks at the Singapore site (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Singapore is a priority market that will draw visiting staff on top of the local hires, and the identified site has no meeting rooms, so desk capacity must absorb visitors. Bonaventure raised the plan from two desks to eight.
  - Definition of done: Eight WeWork desks contracted at the Singapore site with monthly cost confirmed and start date aligned to entity onboarding.
  - Depends / related: Depends on desk availability, the Singapore entity onboarding timing and budget confirmation. Sub-item of the WeWork global workspace programme.
  - Owner reasoning: Direct delegation in response to Euclid's own proposal of two desks; Euclid owns the facilities booking, so the revised instruction lands on him.
  - Parent task hint: WeWork global workspace programme
  - Dedupe search terms: Singapore WeWork, eight desks, office booking, Battery Street
  - Evidence: **Bonaventure Wong** [33:53]: I think it's $3,000.
- [ ] @andrey-timokhov Prepare Singapore entity onboarding for Joyce Woo and Matthew (due: 2026-06-01; raised by @bonaventure-wong; owner confidence: medium)
  - Why: Singapore is the next market to go live. Bonaventure wants the onboarding executed on his return rather than started then. Joyce Woo sits on the Hong Kong entity and must be switched, and Matthew joins on the Singapore side.
  - Definition of done: Joyce Woo moved to the Singapore entity, Matthew's account staged, and onboarding ready to execute the week Bonaventure returns.
  - Depends / related: Depends on Bonaventure's return, Singapore entity setup and the HR onboarding process. Matthew's surname was not stated in the transcript. Sub-item of the Singapore office launch.
  - Owner reasoning: Direct delegation to the IT side of the room; Andrey is named because account and entity onboarding sits with him, but Bonaventure addressed the group rather than one person.
  - Parent task hint: Singapore office launch
  - Dedupe search terms: Singapore entity, Joyce Woo, Matthew, account onboarding
  - Evidence: **Bonaventure Wong** [24:41]: Switch Joyce off hours here and put her on that one with Matthew to join.

## 🎯 This week

- @euclid-wong Set up a managed distribution group so company-wide invitations such as town halls no longer require adding every person individually - held until the Fireflies recording-access test comes back.
- @IT Keep expensing and coding subscriptions manually for now, treating the exercise as a way to learn how the costs break down before the Slack-based automation is built. (raised by @bonaventure-wong)
- @bonaventure-wong Return next week and personally complete the Singapore entity onboarding with the IT team once the preparation is in place.

## 🏔️ Long horizon

- Replace manual Airwallex subscription handling with a fully automated agent operating behind Slack; the current manual expense coding is deliberately treated as training input for that agent. (owner: @bonaventure-wong; horizon: quarter)
- Open an office in each of roughly ten countries, each equipped with a single standalone conference unit, with Asia and Europe time zones handled differently for town halls. (owner: @bonaventure-wong; horizon: year)
- Keep IT Ops focused on infrastructure rather than application management, handing Slack and app-layer work to a dedicated specialist once hired. (owner: @bonaventure-wong; horizon: quarter)
- Consider WeWork's enterprise arrangement - renting and fitting out a whole managed floor with access to all shared facilities - as Janus grows over the next three years. (owner: @bonaventure-wong; horizon: year)

## Findings

- The IT service desk has been live but has received no genuine tickets - the only requests so far were ones Andrey solicited himself, and none were technical. (stated by @andrey-timokhov)
- An HR holiday/vacation-request Slack app was running in production without IT's knowledge, authorised under Andrey's own credentials after a developer asked him for his ID for development purposes; Bonaventure had already rejected a real holiday request through it believing it was a test. (stated by @andrey-timokhov)
- Joyce Woo's connectivity problem is in her home network - even the link from her laptop to her own home router is unstable - and the diagnosis is being confirmed by testing with her directly. (stated by @andrey-timokhov)
- The standalone all-in-one conference unit carries its own Google licence and runs without a computer - it needs only power and an optional internet connection, supports remote health checks and restarts, and streams whiteboard content into a recorded Google Meet session so discussions can be traced back later. (stated by @andrey-timokhov)
- Pricing gathered so far: the all-in-one solution is around 30k from a web search, while the board plus a computer came to roughly 20-26k - a difference small enough that the all-in-one is preferred, but no vendor quote has been issued. (stated by @andrey-timokhov; confidence: medium)
- Subscription vendors do not reliably send a single monthly invoice, which breaks the expense reconciliation; several products including Dropbox expose a dedicated billing email field that copies every invoice to a designated recipient. (confidence: medium)
- WeWork credit economics: a hot desk costs one credit for the whole day, meeting rooms cost two to four credits per hour, a seven-to-eight person room is only 14 credits, and Janus has 19 credits left; the identified Singapore site has seven seats and no meeting rooms. (stated by @bonaventure-wong)
- WeWork access rules are restrictive in practice: a room can only be booked on site by someone holding a hot desk even though the app allows the booking, and a person added as a guest cannot enter locked areas - Bonaventure and Joyce worked around it by each booking half a day. (stated by @bonaventure-wong)
- The AV vendor's laptop offer did not hold up: the Asus quotes they sent were all consumer rather than enterprise machines and were priced above Janus's existing supplier, despite their claim of worldwide connections with all laptop vendors. (stated by @andrey-timokhov)

## Open questions

- Should IT stand up a dedicated sandbox to test applications before launch, or verify them inside the building team's own environment before pulling them over? (raised by @euclid-wong)
- Does Fireflies grant recording access to people invited to a meeting via a group, or only to individually listed participants? (raised by @andrey-timokhov)
- Who approves a new Slack app for release, and in what form is it released - a channel post, a workspace-wide app, or an app scoped to specific channels? (raised by @bonaventure-wong)

## Blockers

- Euclid Wong cannot retrieve previous Airwallex transactions because he was given only admin permissions; Bonaventure Wong holds account ownership and must grant the access. (blocks: [[euclid-wong]]; owner: @bonaventure-wong)
- The diagnosis of Joyce Woo's home network is stalled because she restarted the router and then left for another meeting before sending the evidence Andrey asked for. (owner: @andrey-timokhov)

## Tool mentions

- [[slack]] — central governance subject - unapproved apps, app approval and release process, and a planned Slack specialist hire
- [[fireflies]] — recording access model questioned for group-based meeting invitations
- [[airwallex]] — subscription payment account - permissions gap and future Slack-based automation
- [[google-workspace]] — cited as the example of a subscription that is identical across markets, justifying one global card
- [[dropbox]] — billing email field proposed as the fix for irregular subscription invoicing
- [[logitech]] — preferred conference hardware vendor on quality, cost and flexibility
- [[wework]] — global workspace provider - credit economics, Singapore site selection and enterprise floor option
- [[asus]] — laptops quoted by the vendor turned out to be consumer rather than enterprise models

## Topics

- slack governance
- shadow it
- it budget
- conference room av
- wework facilities
- singapore office
- it service desk adoption
- subscription billing

## Related

- Person: [[joyce-woo]] — subject of the unresolved home-network connectivity fault and the account being moved to the Singapore entity
- Person: [[michael-bruck]] — named as the source of applications handed over to IT for deployment and testing
- Person: [[lysander-liu]] — referenced as one of the people Andrey asked to file a test IT service desk request (rendered 'Lizander' in the transcript)
- Person: [[rosa-wu]] — mentioned in passing during the device and onboarding discussion at the end of the meeting
- Vendor: [[slack]] — app governance was the largest single topic of the meeting
- Vendor: [[wework]] — workspace provider for the Singapore office and the wider market rollout
- Vendor: [[logitech]] — preferred conference AV vendor pending a formal quote
- Vendor: [[airwallex]] — subscription payment account with an unresolved permissions gap
- Vendor: [[fireflies]] — recording access model gates the move to group-based meeting invitations
- Vendor: [[dropbox]] — billing email capability proposed to fix invoice routing to Finance
- Vendor: [[google-workspace]] — the reference subscription for the global-card cost model

## Related meetings

- follow-up: [[2026-05-25-finance-meeting]] — Bonaventure closed this session by sending the group straight into a finance meeting, where the subscription cost allocation discussed here continues

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KSF76YJ4X9TYX1XTCANRV7F2)

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- Dhyey Mehta: the page's parse named `dhyey-mehta`; it is `dhyey-m`.
