---
type: source
source_type: meeting
title: "CEO-CTO Update: Prime Radiant Cloud and IT Spend — 28 Oct 2026"
slug: 2026-10-28-cto-update-prime-radiant-cloud-it-spend
created: 2026-10-28
recorded_at: "2026-10-28T06:00:00Z"
captured_by: bonaventure-wong
attendees: [bonaventure-wong, jon-austin]
duration_min: 89
fireflies_id: 01M5CKJHFAM4SRCVQSMXA3P52G
fireflies_url: "https://app.fireflies.ai/view/01M5CKJHFAM4SRCVQSMXA3P52G"
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-06T05:33:35Z"
parser_version: 6
page_layout: 5
summary: "Jon Austin has a rough architecture for a cloud-hosted Prime Radiant but is holding it until Naz has spent a week inside the product and can check his work, and Bonaventure Wong confirmed that infrastructure and deployment decisions sit with Jon's team while the AI Office group on janusd.io stays re"
topics: [prime-radiant, cloud architecture, data sovereignty, pj decoupling, certification, budget, it spend, meeting-room hardware]
decisions: [infrastructure-decisions-sit-with-the-cto-team, phase-the-prime-radiant-cloud-rollout, close-the-prime-radiant-wiki-to-output-only, no-annual-subscriptions-month-to-month-only, stop-deploying-huawei-meeting-room-screens, cover-mobile-plans-for-on-call-it-staff-only, keep-country-level-domains-for-ip-protection]
action_items_count: 11
confidence_overall: high
original_title: CTO update
related: [2026-10-21-cto-update, 2026-10-27-client-roundtable, prime-radiant]
child_meetings: [2026-10-21-cto-update]
people_review: clear
speaker_resolution: labelled
people_binding_sha: 9a99eb6bca7b714c
meeting_qa_blocked_on: "ambiguous_source, other, person_merge, privacy"
meeting_qa_version: 1
meeting_qa_score: 0.82
meeting_qa_blocked_count: 11
meeting_qa_at: 2026-11-13T07:33:12Z
meeting_qa_status: awaiting-curator
digest_body_sha: 9dcc671dc651b2bf
---

# CEO-CTO Update: Prime Radiant Cloud and IT Spend — 28 Oct 2026

**Source:** Fireflies recording, 89 minutes, with [[bonaventure-wong|Bonaventure Wong]] and [[jono-austin|Jon Austin]]. Speakers as labelled in Fireflies. Written by janus-brain from the transcript.

## Summary

Jon Austin has a rough architecture for a cloud-hosted Prime Radiant but is holding it until Naz has spent a week inside the product and can check his work, and Bonaventure Wong confirmed that infrastructure and deployment decisions sit with Jon's team while the AI Office group on janusd.io stays research and development. Phase one is deliberately narrow: get Prime Radiant running on the cloud and prove access from Singapore and London, with the wiki closed so users see outputs rather than editable internals. How a federated, multi-jurisdiction Prime Radiant handles data sovereignty, the tax residence of C-level decisions and cross-region latency is unresolved and needs legal, tax and finance on the Singapore assumption.

On delivery, Jon presents the plan to move source-code management and IP off PJ to Euclid, Rosa and Henry on Friday and executes the first step next week, with PJ staying for roughly three more releases before the capability moves in-house; he also has a first draft of the technical and security pack due Friday ahead of Monday's JLL meeting, and picks up certification with Emma next week. The back half cleared spend: Steve's AED 2,000 laptop upgrade and the on-call IT mobile plans go ahead on month-to-month billing, the 5G backup router is cancelled, country-level domains stay for IP protection, and the AUD 13,500 Logitech purchase waits until the device is retested against a WeWork screen instead of the Huawei one.

## Decisions and directions

- **Infrastructure and deployment decisions sit with the CTO's team, not the AI Office.** Jon's team leads how Prime Radiant's infrastructure and deployment look, while the janusd.io AI Office group stays research and development on the product itself. See infrastructure-decisions-sit-with-the-cto-team.
- **Phase the Prime Radiant cloud rollout, starting with cloud access from Singapore.** The first phase is to make Prime Radiant work on the cloud and prove access from each location, rather than designing the full multi-jurisdiction federation up front. Not fully settled: the federation and data-sovereignty design behind later phases is still open, and the hosting jurisdiction depends on legal, tax and finance advice that has not been taken. See phase-the-prime-radiant-cloud-rollout.
- **Close the Prime Radiant wiki so users see outputs, not editable internals.** The wiki layer must not be left open for people to read and change; users should only see the output the product produces. Not fully settled: bonaventure said he had told 'them' without naming who implements the change, so no owner was confirmed in the meeting. See close-the-prime-radiant-wiki-to-output-only.
- **Buy subscriptions month to month, never on annual prepaid plans.** Company policy is that no subscription or plan is bought annually or prepaid, even when the monthly price is higher. See no-annual-subscriptions-month-to-month-only.
- **Stop deploying Huawei all-in-one meeting screens and standardise on the building's screens.** No further Huawei meeting-room screens will be deployed to any market, and the Dubai room reverts to the WeWork screen connected the WeWork way. See stop-deploying-huawei-meeting-room-screens.
- **Cover mobile plans for the on-call IT staff only.** The base mobile plan is reimbursed for the two IT engineers who are expected to be on call, and for nobody else. See [[cover-mobile-plans-for-on-call-it-staff-only]].
- **Keep the country-level domains for IP protection and operate only on .com and .io.** Country-code domains such as the Netherlands one are renewed as brand and IP protection, while day-to-day operations stay on the .com and .io domains. See keep-country-level-domains-for-ip-protection.

## Action items

### By Thu 29 Oct

- [ ] **Explain the domain-portfolio policy to Ann on tomorrow's call.** Owner: [[bonaventure-wong|Bonaventure Wong]]. Due Thu 29 Oct.
  - Why: Finance challenged the domain renewal invoice without context; the portfolio exists for brand and IP protection.
  - Definition of done: Ann briefed on the policy and renewals proceeding without further challenge.
  - Depends / related: Depends on Jon's written explanation going out first; relates to the GoDaddy renewal invoice.
  - Owner reasoning: First-person commitment by Bonaventure, who already has a call with Ann scheduled for the next day.
  - Search terms: domain renewals, GoDaddy, country-code domains, IP protection
  - Evidence: Bonaventure Wong: I'll talk to her about the domain stuff that shouldn't even come up.

### This week

- [ ] **Draft the technical and security pack for customer conversations.** Owner: [[jono-austin|Jon Austin]]. Due Fri 30 Oct. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: Customer meetings including JLL on Monday need a technical and security pack; Bonaventure asked to be ahead of this rather than producing it under pressure.
  - Definition of done: First draft of the technical and security pack shared with Bonaventure Wong.
  - Depends / related: Depends on platform architecture detail and Bonaventure's review; related to the JLL meeting on Monday.
  - Owner reasoning: First-person commitment by Jon against an item Bonaventure had put on the list.
  - Search terms: security pack, technical pack, customer conversations, platform
  - Evidence: Jon Austin: So I'll have a first draft of that ready Friday.
- [ ] **Present the PJ source-code and IP decoupling plan to Euclid, Rosa and Henry.** Owner: [[jono-austin|Jon Austin]]. Due Fri 30 Oct.
  - Why: Moving source-code management and IP under Janus Digital is the first step in decoupling from PJ; the people executing it need to sign off the plan first.
  - Definition of done: Plan presented to Euclid, Rosa and Henry with the first execution step agreed for the following week.
  - Depends / related: Depends on Euclid, Rosa and Henry; part of the P to J transition.
  - Owner reasoning: Jon has been building the plan himself and committed in the first person to presenting it.
  - Parent task: P To J Transition
  - Related existing tasks: P To J Transition
  - Search terms: source code management, IP transfer, PJ decoupling, Janus Digital
  - Evidence: Jon Austin: So I'm going to present that with EU slid Rosa and Henry on Friday
- [ ] **Finalise next year's technology budget with Ann and review it with Michael.** Owner: [[jono-austin|Jon Austin]]. Due Fri 30 Oct.
  - Why: Bonaventure wants costed departmental wish lists consolidated by finance; Jon wants a realistic proposition, not a guess.
  - Definition of done: Costed next-year technology budget agreed with Ann and reviewed with Michael.
  - Depends / related: Depends on Ann in finance and on Michael's review; part of the company budget forecast.
  - Owner reasoning: First-person commitment by Jon; Ann holds the budget workbook and Michael is the second reviewer.
  - Parent task: Company Budget Forecast
  - Related existing tasks: Company Budget Forecast
  - Search terms: budget, next year, technology spend, finance
  - Evidence: Jon Austin: she's still working on it, so I'll catch up with her either tomorrow or Friday.
- [ ] **Cancel the 5G backup router in the Dubai office.** Owner: [[jono-austin|Jon Austin]]. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: About AED 300 a month for a backup that duplicates what staff phones already provide; WeWork resolves building outages quickly.
  - Definition of done: Service cancelled, monthly charge stopped, SIM returned to Bonaventure.
  - Depends / related: Depends on Andre in IT/Ops and on the SIM contract held by Bonaventure.
  - Owner reasoning: Jon proposed cancelling it and said he would take it back and cancel it; Bonaventure, who pays for it, agreed.
  - Search terms: 5G router, backup internet, Dubai office, WeWork
  - Evidence: Jon Austin: But my view is just get rid of it.
- [ ] **Unblock the on-call IT mobile plans and move them to monthly billing.** Owner: [[jono-austin|Jon Austin]].
  - Why: Cover for on-call IT staff was agreed earlier but stalled in finance; a 12-month prepaid plan would breach the month-to-month policy.
  - Definition of done: Both engineers on monthly plans at about AED 167 per month, approved and reimbursed by finance.
  - Depends / related: Depends on Ann in finance and the two IT engineers; related to the no-annual-subscriptions decision.
  - Owner reasoning: Jon said in the first person that he would sort it after Bonaventure confirmed the plans are covered.
  - Search terms: mobile plan, on call, IT engineers, reimbursement
  - Evidence: Jon Austin: But I'll sort it. I think it's sitting with Anne at the moment, so.
- [ ] **Swap the Huawei meeting-room screen for the WeWork screen and retest the Logitech device.** Owner: Andre (IT/Ops, Dubai) (not certain). Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: The Logitech device has only been tested against the company's own Huawei screen, which will not be deployed elsewhere; the purchase decision needs a test on a standard WeWork screen.
  - Definition of done: WeWork screen reinstated and connected, Logitech retested against it, result reported.
  - Depends / related: Depends on the WeWork screen-share setup; blocks the AUD 13,500 Logitech purchase decision.
  - Owner reasoning: Bonaventure delegated it through Jon to the IT engineer he called 'Andre'; only a first name was spoken, so no roster binding was made, and Jon is the relay rather than the owner.
  - Search terms: Huawei screen, WeWork screen, Logitech, meeting room, Dubai
  - Evidence: Bonaventure Wong: You've got to tell Andre, remove our Huawei screen and put back WeWork screen and connect it through WeWork.
- [ ] **Source a spare iPhone on the latest iOS for mobile app testing.** Owner: [[bonaventure-wong|Bonaventure Wong]]. Raised by [[jono-austin|Jon Austin]].
  - Why: Mobile app testing needs an iOS device; the team only has Android and shipping a device internationally was ruled out.
  - Definition of done: An iPhone running the latest iOS handed to the mobile testing team.
  - Depends / related: Depends on finding a spare device locally; related to the mobile iOS app work.
  - Owner reasoning: Jon asked whether Bonaventure had a spare iPhone and Bonaventure committed in the first person to finding one locally rather than shipping Jon's cracked device.
  - Parent task: Janus Mobile Ios App
  - Related existing tasks: Janus Mobile Ios App
  - Search terms: iPhone, iOS device, mobile testing, test device
  - Evidence: Jon Austin: No, they need an iOS device to test the mobile.
- [ ] **Send finance the written rationale for the domain renewals.** Owner: [[jono-austin|Jon Austin]].
  - Why: Finance queried the renewal invoice; a written rationale stops the question recurring each cycle.
  - Definition of done: Email with the domain-portfolio rationale sent to finance, copying Bonaventure.
  - Depends / related: Depends on the current domain list and the GoDaddy invoice; precedes Bonaventure's call with Ann.
  - Owner reasoning: First-person commitment by Jon, who proposed sending the email before Bonaventure joins the conversation.
  - Search terms: domain rationale, GoDaddy invoice, domain portfolio, finance
  - Evidence: Jon Austin: Let me send the email and then you can jump in if you need to.
- [ ] **Check with Rosa on the status of the Keppel POC change requests.** Owner: [[jono-austin|Jon Austin]] (not certain). Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: Change turnaround through PJ runs two to four weeks; knowing how many Keppel asks are UI/UX versus core changes sizes the actual risk.
  - Definition of done: Keppel change-request list split into UI/UX and core changes with turnaround estimates.
  - Depends / related: Depends on Rosa and the PJ change-request process; part of the Keppel POC.
  - Owner reasoning: Bonaventure directed Jon to check with Rosa, then said 'I'll check' before correcting himself back to 'check with Rosa', so the speaker wavered on who makes the call.
  - Parent task: Keppel Poc
  - Related existing tasks: Keppel Poc, Keppel Singapore Poc
  - Search terms: Keppel, change requests, UI UX, POC, turnaround
  - Evidence: Bonaventure Wong: But do check with Rosa to see what's happened on that particular arrangement.
- [ ] **Release the AED 2,000 laptop upgrade for Steve.** Owner: [[jono-austin|Jon Austin]] (not certain). Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: Held request now approved by Bonaventure; the engineer needs the machine for his BIM and digital twin work.
  - Definition of done: Laptop upgrade ordered and the spend recorded against the IT budget.
  - Depends / related: Depends on IT/Ops to execute and finance to record; approved verbally by Bonaventure.
  - Owner reasoning: Bonaventure approved it in the meeting and Jon said he would summarise and follow up on all the administrative items with the IT team; the purchase itself will be executed by IT.
  - Search terms: laptop upgrade, Steve, AED 2000, hardware request
  - Evidence: Jon Austin: So there was still the pending request for an upgrade on Steve's laptop.
- **Execute the first PJ decoupling step.** Move source-code management and the IP under Janus Digital once Friday's plan is agreed. Owner: [[jono-austin|Jon Austin]].
- **Dig into certification with Emma.** Work out how the programme becomes a customer-facing tool and how its data reaches the digital platform. Owner: [[jono-austin|Jon Austin]].
- **Country-level deployment automation.** Keep building it solo so a market like the UK does not take six weeks to stand up. Owner: [[jono-austin|Jon Austin]].
- **Hold the cloud architecture for Naz.** Give him a week inside Prime Radiant, review it together, then bring Henry in to implement. Owner: [[jono-austin|Jon Austin]].
- Decide on the Logitech purchase next week, after the device has been retested against a WeWork screen. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Send Bonaventure the IT year in review so it can go into Prime Radiant.** Owner: [[jono-austin|Jon Austin]].

### Longer horizon

- **Bring software changes in-house.** Keep PJ for about three more releases, then transition the capability internally. Owner: [[jono-austin|Jon Austin]]. Horizon: quarter.
- **Data sovereignty as the product.** Per-jurisdiction Prime Radiant mirrors, synced over a private network, become something the company sells. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **One brain across jurisdictions.** Every contribution compounds, so a user in any market draws on global rather than local decisions. Owner: [[bonaventure-wong|Bonaventure Wong]].
- Certification to POC customers in three to six months, with its data flowing into the digital platform like BIM. Owner: [[jono-austin|Jon Austin]]. Horizon: quarter.
- **Spin-outs need clean IT handoffs.** Certification and SSI are expected to be spun out and handed to their own IT departments. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Two-week change turnaround.** Any change raised in a customer conversation should be resolvable within two weeks. Owner: [[jono-austin|Jon Austin]]. Horizon: quarter.
- **Budget on a live dashboard.** Tooling and departmental spend visible to everyone rather than exchanged over email. Owner: [[bonaventure-wong|Bonaventure Wong]].

## Blockers

- Jon will not finalise the Prime Radiant cloud architecture until someone with low-level product knowledge can check it; he is waiting for Naz to spend a week inside Prime Radiant. Blocks [[prime-radiant]]. Owner: [[jono-austin|Jon Austin]].
- The reimbursement for the on-call IT engineers' mobile plans is stuck in finance and the prepaid renewal is only a couple of weeks away. Owner: [[jono-austin|Jon Austin]].
- Customer-driven changes during the Singapore POC have to go through PJ, which Jon names as an actual problem for turnaround time. Blocks [[keppel-poc]]. Owner: [[jono-austin|Jon Austin]].

## Findings

- **Change turnaround through PJ runs two to four weeks.** A request goes out, comes back, and still needs testing on our side. (Jon Austin)
- **Keppel wants a proactive digital twin.** The building should surface what matters rather than make the user search or read a dashboard. (Bonaventure Wong)
- **The meeting-room pilot ran in the wrong environment.** The Logitech device has only ever been tested against our own Huawei screen. (Bonaventure Wong)
- **Beta users split on tolerance.** Some early Prime Radiant users accept rough edges, others read them as a broken product. (Bonaventure Wong, not certain)
- **Janus Digital is the easy first customer.** Most things hub in one jurisdiction, so the internal deployment avoids the hard sovereignty questions. (Jon Austin)
- **The AI Office group sits outside janusd.com by design.** Its own domain, its own Slack, treated as research and development. (Bonaventure Wong)
- **Only two domains are operational.** .com and .io are in use, everything else in the portfolio is defensive. (Jon Austin)

## Open questions

- Where should the Prime Radiant cloud instance be domiciled, and what are the tax implications when C-level decisions are made against a server in another jurisdiction? (Bonaventure Wong)
- How should Prime Radiant federate across jurisdictions so that knowledge compounds globally without creating silos or breaching data-sovereignty rules? (Bonaventure Wong)
- Does a user in London get acceptable latency and output quality from a Singapore-hosted Prime Radiant, especially when the answer has to be assembled from several federated instances? (Bonaventure Wong)

## Context

- **Prime Radiant cloud architecture.** Jon has a draft but holds it until Naz has a week inside the product; Jon's team owns infrastructure and deployment, the AI Office stays R&D.
- **Data sovereignty and federation.** Unresolved. Phase one is cloud access from Singapore, with London latency tested later; legal, tax and finance get pulled in on the Singapore assumption.
- **PJ decoupling.** Jon presents the source-code and IP move on Friday and executes the first step next week, keeping PJ for about three more releases.
- **Certification.** Jon picks it up with Emma next week; he judges it the least complex area, with certification data flowing into the digital platform like BIM.
- **Meeting-room hardware.** The AUD 13,500 Logitech purchase is deferred. Bonaventure's late position replaced the general cost debate - swap the Huawei screen for the WeWork screen and retest there first.
- **Admin spend.** Steve's laptop upgrade and the on-call IT mobile plans approved month-to-month, the 5G backup router cancelled, country-level domains kept for IP protection.
- **Where should a cloud-hosted Prime Radiant live, and how should it be federated across jurisdictions?**
  - Bonaventure Wong: Wants country-by-country mirrors whose decisions are routed and synced over a private rather than public network, so decision-making can be placed outside the user's jurisdiction and the tax and sovereignty exposure is managed. He sees that design as the sellable product, and argues that one brain across jurisdictions is the whole point of Prime Radiant. (32:01, 37:03, 41:03)
  - Jon Austin: Calls it a difficult design with no good answer yet; part of it is conventional role-based access control. He argues a browser-based client-server model already weakens the local-data problem, and that implementing internally for janusd.com as the first customer is straightforward because most things hub in one jurisdiction. More solutioning is needed before committing. (34:21, 36:51, 41:57, 42:38)
  - Not settled: It depends on legal, tax and finance advice on the Singapore hosting assumption, and on whether federated instances can be queried without degrading output. Phase one is narrowed to getting the cloud version working and proving cross-region access.
- **Should the company buy Logitech meeting-room devices for its offices, or rely on laptops and headsets?**
  - Jon Austin: A cash-conservative startup could have everyone dial in from a laptop with a cheap headset, but the devices earn their place in rooms Janus actually manages: the audio captures a full town hall and works in the small room with the poor microphone, and the brand is available in every country. (62:03, 64:53, 67:12, 69:00, 70:27)
  - Bonaventure Wong: The camera is not the real cost - the screen is, and the all-in-one Huawei screen at close to AED 20,000 does not work and will not be deployed elsewhere. The device has only ever been tested against that screen, so the test environment is wrong; retest on the WeWork screen before spending. (63:19, 68:36, 69:50, 71:03)
  - Not settled: Bonaventure decides next week once the Logitech device has been retested against a WeWork screen rather than the company's own Huawei screen.
- **Can customer-driven product changes be turned around fast enough while PJ still owns software changes?**
  - Jon Austin: Sees a real risk: a change request to PJ takes two to four weeks plus testing on our side, which is too slow for a live POC. He wants any change raised in a customer conversation resolved inside a two-week window and is flagging the gap now. (55:23, 55:52, 58:46)
  - Bonaventure Wong: Thinks the risk is overstated for this POC: changes should be batched and made when agreed, and the Keppel asks are mostly front-end UI/UX rather than hard changes. The Keppel experience so far has been controlled without major changes. (56:19, 58:30, 59:16)
  - Not settled: Jon will check with Rosa and split the Keppel requests into UI/UX versus core changes; batching is the agreed mitigation but the two-week target is not yet achievable.

## Fact-check

Not checked: this meeting is private.

## Topics

- prime-radiant
- cloud architecture
- data sovereignty
- pj decoupling
- certification
- budget
- it spend
- meeting-room hardware

## Related

- Project: [[prime-radiant]] — primary subject: the cloud-hosted internal rollout and its architecture
- Project: [[certification-programme]] — Jon picks it up next week and wants it customer-facing within three to six months
- Project: [[p-to-j-transition]] — moving source-code management and IP off PJ, presented Friday and executed next week
- Project: [[keppel-poc]] — change requests and digital twin presentation asks discussed at length
- Project: [[singapore-poc-programme]] — Rosa named as key, with change turnaround flagged as the main risk
- Project: [[company-budget-forecast]] — Jon's technology wish list and Ann's next-year budget
- Project: [[uk-market-entry]] — named as the test case for country-level deployment automation
- Project: [[janus-mobile-ios-app]] — an iOS test device is needed for the mobile app
- Concept: [[data-sovereignty]] — the framing for where Prime Radiant is hosted and how decisions are routed
- Vendor: [[logitech]] — proposed meeting-room device purchase, deferred
- Vendor: [[wework]] — office provider whose screens and wifi become the standard
- Vendor: [[godaddy]] — domain registrar whose renewal invoice was queried
- Vendor: [[jll]] — meeting brought forward to Monday, driving the security pack deadline
- Vendor: [[cbre]] — Bonaventure still hoping to meet their contact
- Vendor: [[keppel]] — POC client whose change requests and digital twin expectations were discussed
- Person: [[michael-bruck]] — AI Office lead Jon needs to walk the architecture through, and a reviewer on the budget
- Person: [[jehad-altoutou]] — named with Michael as the AI Office pair to take the sovereignty design offline (heard as 'Jihad')
- Person: [[emma-mccall]] — produced the certification material Jon will build the productisation plan around
- Person: [[ann-greed]] — owns next year's budget and queried the domain renewal invoice
- Person: [[rosa-wu]] — named as key on the Singapore POC and holder of the Keppel change-request status
- Person: [[euclid-wong]] — audience for Friday's PJ decoupling plan (heard as 'EU slid')
- Person: [[andrey-timokhov]] — IT/Ops engineer behind the device, mobile-plan and domain requests and the year in review (heard as 'Andre')

## Related meetings

- follow-up: 2026-10-21-cto-update — Jon refers to the spend request having been pushed off for a week at the previous CTO update
- related: 2026-10-27-client-roundtable — Jon refers to the roundtable call the day before, where he nearly raised short-term execution versus long-term vision

## Tool mentions

- [[logitech]] — proposed AUD 13,500 meeting-room device purchase, deferred pending a retest
- [[wework]] — building wifi, meeting rooms and the standard screen the company will revert to
- huawei — all-in-one meeting screen at close to AED 20,000 that will no longer be deployed
- [[godaddy]] — domain renewal invoice that finance queried
- [[claude]] — named as the tool used to build and update the certification programme

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M5CKJHFAM4SRCVQSMXA3P52G).
