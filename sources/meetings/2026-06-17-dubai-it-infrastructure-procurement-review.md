---
type: source
source_type: meeting
title: Dubai IT Infrastructure and Procurement Review
slug: 2026-06-17-dubai-it-infrastructure-procurement-review
created: 2026-06-17
captured_by: bonaventure-wong
attendees: [bonaventurew@janusd.com, andreyt@janusd.com, euclidw@janusd.com, jdg-cr01@janusd.com, dhyeym@janusd.com, bonaventure-wong, andrey-timokhov, euclid-wong, jdg-cr01-dxb-office, dhyey-m]
duration_min: 70
fireflies_id: 01KVAD42KHEA27GGP5NH1XKS5K
audience: department
departments: [it-ops, office-of-ceo]
dept_scope: [it-ops, office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-27T08:17:56Z"
parser_version: 5
summary: "A 70-minute CEO/IT-Ops working session between Bonaventure Wong and the Dubai office (joining on the shared 'jdg-cr01 DXB Office' room account) covering office networking, licensing, procurement governance, ownership boundaries and shadow IT"
topics: [dubai-office-it, wework-network, microsoft-365-licensing, it-procurement, facilities-vs-it-ownership, shadow-it, leave-tracking-app, offshore-dev-infrastructure]
decisions: [wework-dedicated-wifi-floor-8, no-petty-cash-weekly-batched-it-purchasing, hardware-inventory-owned-by-facilities, retire-inhouse-leave-app-for-slack-marketplace, it-signoff-gate-for-internal-software-builds, no-development-infrastructure-in-dubai-office]
action_items_count: 13
confidence_overall: high
original_title: IT  Meeting
meeting_qa_blocked_count: 1
meeting_qa_score: 0.85
meeting_qa_status: awaiting-curator
meeting_qa_blocked_on: other
meeting_qa_at: 2026-09-30T04:26:46Z
meeting_qa_version: 1
---

# Dubai IT Infrastructure and Procurement Review

**Date:** 2026-06-17
**Attendees:** [[bonaventurew@janusd.com]], [[andreyt@janusd.com]], [[euclidw@janusd.com]], [[jdg-cr01@janusd.com]], [[dhyeym@janusd.com]], [[bonaventure-wong]], [[andrey-timokhov]], [[euclid-wong]], jdg-cr01-dxb-office, [[dhyey-m]]
**Duration:** 70 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KVAD42KHEA27GGP5NH1XKS5K)

---

## Summary

A 70-minute CEO/IT-Ops working session between Bonaventure Wong and the Dubai office (joining on the shared 'jdg-cr01 DXB Office' room account) covering office networking, licensing, procurement governance, ownership boundaries and shadow IT. IT opened by flagging that Fireflies meetings recorded by workspace admins are visible to every user and asked Bonaventure to set his privacy to participants-only. Microsoft 365 licences are now fully on the corporate tenant with the personally-funded ones cancelled and a reimbursement to be filed through Airwallex; a proposed migration to an annual commitment paid monthly (~20% discount) was tabled but never approved. The dominant thread was the Dubai network: WeWork banned Janus's own router and shut the port, so staff connect via personal WeWork accounts with no Janus LAN, no machine-to-machine transfer and no way to pre-stage laptops. WeWork quoted ~1,000/month for a dedicated hidden SSID, +500/month to bring wired ports onto the same VLAN and 2,000 one-time setup, with floor-level granularity only. Bonaventure approved the floor-8 Wi-Fi, deferred the wired VLAN, and ruled that no development infrastructure will sit in the Dubai WeWork at all - setting an August deadline to choose between UAE colocation, DIFC (offering incentives but blocked by a two-year DWTC lease) and a cheaper 12-month Thailand/Malaysia bridge site, because the incoming CTO needs a target architecture to rebuild the platform and UI by year end at ~10-15 added headcount. On procurement he refused IT's petty-cash card, replacing it with one batched purchase request to Ann Greed every Friday against a one-time card, and moved hardware inventory, check-in/check-out and consumables to Facilities/office administration under HR while IT keeps specification, imaging, software and security. Laptop sourcing (Microlabs up from ~5k to 6-7k and still Windows Home, versus Almoe's enterprise-grade ASUS ExpertBook) was deferred to end of month pending the HR new-hire list. Finally, the AI office's in-house leave app - reviewed via Claude and judged an insecure prototype patched across Hostinger, Resend and a separate database - will be dropped for an off-the-shelf Slack marketplace tracker, and IT must now sign off before the AI office builds anything. Unresolved: whether Joyce Woo's new office-administrator role should carry IT duties per market, what IT's evaluation and sandbox gate looks like, and where development infrastructure ultimately lives.

## Decisions

- [[wework-dedicated-wifi-floor-8]] — Take WeWork's dedicated Janus Wi-Fi on floor 8 only, defer the wired VLAN
- [[no-petty-cash-weekly-batched-it-purchasing]] — No petty cash for IT; batch minor purchases into one weekly Friday request
- [[hardware-inventory-owned-by-facilities]] — Facilities/office administration owns hardware inventory; IT owns specs and build
- [[retire-inhouse-leave-app-for-slack-marketplace]] — Drop the in-house leave app and replace it with a Slack marketplace tracker
- [[it-signoff-gate-for-internal-software-builds]] — IT sign-off required before the AI office builds internal software
- [[no-development-infrastructure-in-dubai-office]] — No development infrastructure in the Dubai WeWork office

## Action items

- [ ] @bonaventure-wong Set Fireflies meeting privacy to participants-only
  - Why: Fireflies meetings recorded by workspace admins are visible to every user in the workspace, exposing CEO-level meeting content company-wide.
  - Definition of done: Fireflies privacy is set to participants-only and a non-participant can no longer open a recent meeting.
  - Depends / related: Depends on Fireflies workspace admin settings. Related to the broader Fireflies speaker-label cleanup raised in this meeting.
  - Owner reasoning: Directly delegated to Bonaventure by the Dubai IT side, and only he can change his own Fireflies account privacy. He opened the settings screen during the call but never confirmed the change was saved.
  - Parent task hint: Fireflies workspace privacy and speaker-label hygiene
  - Dedupe search terms: fireflies, privacy setting, participants only, meeting visibility
  - Evidence: jdg-cr01 DXB Office [03:24]: we saw how the Fireflies meetings of those who are admins and Fireflies are visible for everyone.
- [ ] @IT-Ops Dubai (jdg-cr01 room account; most likely Andrey Timokhov) Submit Airwallex reimbursement for M365 licences charged to Bonaventure's personal card (raised by @bonaventure-wong; owner confidence: low)
  - Why: Bonaventure paid for Microsoft 365 licences personally before the corporate tenant was funded; those licences are now cancelled and the outlay must be reimbursed.
  - Definition of done: Airwallex claim submitted on Bonaventure's behalf and approved by finance.
  - Depends / related: Depends on Airwallex delegate access, the original receipts and finance approval from Ann Greed. Part of the M365 tenant licensing migration.
  - Owner reasoning: First-person commitment, but made from the shared Dubai room account so the individual cannot be identified with certainty. Bonaventure addresses 'Andre' directly later in the call, and Andrey Timokhov holds the Airwallex assistant role described here, so he is the most likely owner. Confirm before assigning.
  - Parent task hint: Microsoft 365 tenant licensing migration
  - Dedupe search terms: airwallex, reimbursement, microsoft 365, licence, credit card
  - Evidence: jdg-cr01 DXB Office [06:42]: We have cancelled those licences that were paid with your credit card.
- [ ] @IT-Ops Dubai (jdg-cr01 room account; most likely Andrey Timokhov) Send Bonaventure the WeWork dedicated Wi-Fi subscription link and agreement (raised by @bonaventure-wong; owner confidence: low)
  - Why: The CEO approved the dedicated floor-8 Janus SSID but needs the WeWork subscription link and agreement to sign it off.
  - Definition of done: Subscription link and agreement sent to Bonaventure, scoped to Wi-Fi only without the wired VLAN add-on.
  - Depends / related: Depends on the WeWork account manager and Bonaventure's signature. Implements the decision to take Wi-Fi on floor 8 only.
  - Owner reasoning: First-person commitment from the Dubai room account immediately after Bonaventure gave his approval; the individual speaker cannot be resolved from the shared label.
  - Parent task hint: Dubai office network setup
  - Dedupe search terms: wework, wifi, ssid, subscription, floor 8, dubai office
  - Evidence: jdg-cr01 DXB Office [11:45]: Some sign a document. Yeah, but just give your blessings.
- [ ] @IT-Ops Dubai (jdg-cr01 room account) Test the smaller Logitech room bar and recommend the standard unit (due: 2026-06-18; owner confidence: low)
  - Why: The larger Logitech bar works well and captures full-room audio; a smaller loan unit arrives for comparison before Janus commits to a model.
  - Definition of done: Both units trialled on live calls and a written model recommendation with pricing is sent to Bonaventure.
  - Depends / related: Depends on Almoe delivering the loan unit and on the USB cable needed to connect the bar to the screen.
  - Owner reasoning: Raised as an IT-Ops commitment from the shared Dubai room account; no individual named. Vendor Almoe is supplying the loan unit.
  - Parent task hint: Dubai meeting room AV standardisation
  - Dedupe search terms: logitech, meeting room bar, av hardware, almoe
  - Evidence: jdg-cr01 DXB Office [06:06]: So we'll test the small one and I think we will be ready to make decision
- [ ] @IT-Ops Dubai (jdg-cr01 room account; most likely Andrey Timokhov) Research hosting and connectivity options across DIFC, DWTC and Thailand (raised by @bonaventure-wong; owner confidence: low)
  - Why: Bonaventure must choose in August between UAE hosting, DIFC and an offshore bridge site so the incoming CTO has a target architecture; UAE connectivity is an expensive duopoly.
  - Definition of done: Written comparison of DIFC, DWTC/WeWork, Thailand and external colocation covering bandwidth, latency, dedicated-line availability and cost, delivered before August.
  - Depends / related: Depends on DIFC innovation hub contacts (via Andrew Soane), the WeWork DWTC account manager, the two-year lease and UAE tax substance requirements.
  - Owner reasoning: Direct delegation from Bonaventure to the Dubai IT side, who had already offered to explore external infrastructure; the shared room label prevents naming the individual.
  - Parent task hint: Development infrastructure location decision (August)
  - Dedupe search terms: difc, dwtc, thailand, colocation, dedicated line, bandwidth
  - Evidence: Bonaventure Wong [22:12]: But if we're going to move our knowledge repository onto the cloud, we need really good access
- [ ] @IT-Ops Dubai (jdg-cr01 room account), via Andrew Soane Ask DIFC for infrastructure limitations and incentive terms (raised by @bonaventure-wong; owner confidence: low)
  - Why: DIFC offered rental, licensing and visa incentives and is a candidate location, but its infrastructure ceiling is unknown and UAE connectivity is a duopoly.
  - Definition of done: Written answer from DIFC on connectivity limitations and the incentive package, shared with Bonaventure before August.
  - Depends / related: Depends on Andrew Soane, who owns the DIFC relationship, and is constrained by the existing two-year WeWork DWTC contract.
  - Owner reasoning: Bonaventure delegates the infrastructure questions to the Dubai IT side but routes the relationship through Andrew Soane, who DIFC was supposed to come back to. Two-party ownership with the individual IT owner unresolved because of the shared room label.
  - Parent task hint: Development infrastructure location decision (August)
  - Dedupe search terms: difc, innovation hub, incentives, andrew soane, connectivity limitation
  - Evidence: Bonaventure Wong [20:43]: So they are willing to open up and give us some like I guess rental discount licencing visas that kind of stuff.
- [ ] @bonaventure-wong Ask Ann Greed to split the IT budget into three sheets
  - Why: Bonaventure has not seen the IT budget workbook and the version IT worked from had no breakdown, so per-head cost, department opex and subscription opex cannot be separated.
  - Definition of done: Ann Greed asked in writing for the three-sheet structure and the revised workbook delivered to Bonaventure.
  - Depends / related: Depends on Ann Greed and on the IT headcount plan that will sit under the incoming CTO.
  - Owner reasoning: First-person commitment by Bonaventure, twice, and he is the one holding the CFO responsibilities while the seat is vacant.
  - Parent task hint: IT budget and opex model
  - Dedupe search terms: it budget, ann greed, opex, headcount cost, subscription cost
  - Evidence: Bonaventure Wong [23:24]: I haven't seen the Excel sheet actually. I don't know, Anne hasn't sent it to me.
- [ ] @IT-Ops Dubai (jdg-cr01 room account) Batch outstanding IT accessory requests into one Friday purchase request to Ann (due: 2026-06-19; raised by @bonaventure-wong; owner confidence: low)
  - Why: Petty cash was refused, so all minor IT purchases are batched into one weekly Friday request that keeps the approval trail and departmental cost allocation intact.
  - Definition of done: Single combined purchase request with Ann Greed by Friday and a one-time card issued against it.
  - Depends / related: Depends on Ann Greed processing it and Bonaventure's final approval. Covers the Logitech USB cable, UK-plug chargers, external hard drive and Andrew Soane's laptop stand.
  - Owner reasoning: Direct delegation to the Dubai IT side, who accepted with 'we'll put it all together' and later confirmed 'so we submit every Friday'. The individual owner cannot be resolved from the shared room label.
  - Parent task hint: Weekly IT purchase request cycle
  - Dedupe search terms: purchase request, ann greed, usb cable, uk plug charger, external hard drive, laptop stand
  - Evidence: Bonaventure Wong [32:25]: you make a request on Friday to Ann and then we give you the one time card to make that purchase.
- [ ] @IT-Ops Dubai (jdg-cr01 room account) Determine why recent laptop orders shipped with US-plug chargers (raised by @bonaventure-wong; owner confidence: low)
  - Why: The last several laptop orders arrived with US-plug chargers, forcing repeat replacement purchases for UK-plug chargers on every batch.
  - Definition of done: Root cause identified and the purchasing specification updated so the next order ships with UK plugs.
  - Depends / related: Depends on the Microlabs/Almoe order records and on the laptop procurement specification.
  - Owner reasoning: Direct delegation to the Dubai IT side; individual owner not resolvable from the shared room label.
  - Parent task hint: Laptop procurement standard and specification
  - Dedupe search terms: laptop charger, uk plug, us plug, microlabs, procurement specification
  - Evidence: jdg-cr01 DXB Office [30:37]: So all these silver colour laptops, they came with US chargers.
- [ ] @IT-Ops Dubai (jdg-cr01 room account) Confirm the HR new-hire list before the end-of-month laptop order (due: 2026-06-30; raised by @bonaventure-wong; owner confidence: low)
  - Why: The laptop purchase was deferred to end of month and must be sized against the real hiring pipeline, including Michael Bruck's additional hire who needs a MacBook.
  - Definition of done: Confirmed HR new-hire list in hand and the laptop/MacBook quantity split presented for end-of-month approval.
  - Depends / related: Depends on HR (Theresa Wong / Mariam Mahmood), Michael Bruck, the Almoe and Microlabs quotations, and the one-spare-per-seven-units stocking ratio.
  - Owner reasoning: Direct delegation to the Dubai IT side; individual owner not resolvable from the shared room label.
  - Parent task hint: Q3 laptop and MacBook procurement
  - Dedupe search terms: new hire list, laptop order, macbook, expertbook, almoe, singapore joiners
  - Evidence: Bonaventure Wong [50:15]: I know Michael is going to hire us one more person which will need a MacBook
- [ ] @IT-Ops Dubai (jdg-cr01 room account) Evaluate Slack marketplace leave trackers and propose a replacement (raised by @bonaventure-wong; owner confidence: low)
  - Why: The in-house leave app is an unsupportable prototype and HR is still blocked; the Slack marketplace already offers many equivalent trackers.
  - Definition of done: Shortlist with cost, admin and data-handling notes put to Bonaventure and HR, with one option recommended and HR's required feature set confirmed.
  - Depends / related: Depends on Slack admin rights (the CEO could not install the app himself), HR's feature requirements and Mariam Mahmood's existing Slack leave workflow.
  - Owner reasoning: Direct delegation to the Dubai IT side, who responded 'investigate that'. Individual owner not resolvable from the shared room label.
  - Parent task hint: Replace the in-house leave application
  - Related existing tasks: Re-enable / replace the HR leave application
  - Dedupe search terms: slack marketplace, leave tracker, vacation tracker, simplest tracker, hr leave app
  - Evidence: Bonaventure Wong [57:25]: And of course, don't go for, you know, subscription ones if we don't have to.
- [ ] @IT-Ops Dubai (jdg-cr01 room account) Draft the software adoption and evaluation process for new tools (raised by @bonaventure-wong; owner confidence: low)
  - Why: An internal team built a leave app without consulting IT and IT cannot support the result; a documented intake and evaluation gate stops the pattern repeating.
  - Definition of done: Written process covering intake, build-versus-buy check, IT evaluation criteria, sandbox testing, payment approval and sign-off, shared with the AI office and HR.
  - Depends / related: Depends on the AI office accepting the gate and on Bonaventure approving it. Implements the decision that IT signs off before internal builds.
  - Owner reasoning: IT-Ops stated they had already started developing this process and Bonaventure pushed them to define the evaluation and sandbox criteria. Individual owner not resolvable from the shared room label.
  - Parent task hint: IT governance: software adoption and vendor onboarding
  - Related existing tasks: New software adoption process
  - Dedupe search terms: software adoption process, build versus buy, it sign off, sandbox evaluation, vendor onboarding
  - Evidence: Bonaventure Wong [58:05]: should all the requests goes to you guys before it goes to AI native. That's where the process is missing.
- [ ] @IT-Ops Dubai (jdg-cr01 room account) Purchase a third LogMeIn Resolve licence for the Singapore edge server (raised by @bonaventure-wong; owner confidence: low)
  - Why: Both existing LogMeIn Resolve licences are allocated (Dubai IT and Lysander Liu's team), leaving no remote access path to the Singapore edge server.
  - Definition of done: Third seat purchased, provisioned and confirmed working against the Singapore edge server.
  - Depends / related: Depends on Ann Greed for payment and on the annual licence renewal cycle. Approved verbally by Bonaventure in this meeting.
  - Owner reasoning: Requested by the Dubai IT side and approved by Bonaventure in the call ('That's fine'). Individual owner not resolvable from the shared room label.
  - Parent task hint: Remote access tooling licences
  - Dedupe search terms: logmein resolve, remote access licence, singapore edge server, third licence
  - Evidence: jdg-cr01 DXB Office [63:37]: We need one more licences for DA because one licence I use, second licence went to Lisander and his team.

## 🎯 This week

- @IT-Ops Dubai Come back to Bonaventure with the Microsoft 365 annual-commitment proposal (annual plan paid monthly, roughly 20% discount, new users added on the same terms) for an explicit go/no-go; it was presented in the meeting but never approved.
- @bonaventure-wong Decide the laptop and MacBook purchase at the end of the month, choosing between Microlabs (now 6,000-7,000 and still Windows Home) and Almoe's enterprise-grade ASUS ExpertBook, against the confirmed hiring pipeline.
- @bonaventure-wong Approve the new corporate card request for the Dubai IT team once Ann Greed has processed it and routed it up for final approval.
- @bonaventure-wong Talk to Andrew Soane about recording and tooling discipline in Singapore, where nobody records meetings or tracks tool usage and Matthew only takes photographs.
- @bonaventure-wong Move recruitment authorisation off paper signing and into a Slack workflow; Bonaventure parked this mid-meeting to deal with later.

## 🏔️ Long horizon

- Choose in August where Janus hosts development capacity - UAE colocation, DIFC, or a 12-month Thailand/Malaysia bridge site staffed by temporary secondment - so the incoming CTO can architect and rebuild the platform and UI by year end at roughly 10-15 additional headcount. (owner: @bonaventure-wong; horizon: quarter)
- Onboard the incoming CTO (roughly 13-15 years at AWS and 8 years at Standard Chartered Bank) to drive infrastructure architecture, monitoring and the platform rebuild; Bonaventure is currently covering CFO, legal and CTO responsibilities himself. (owner: @bonaventure-wong; horizon: quarter)
- Build per-person AI monitoring agents so a small IT team can continuously self-assess security, connectivity and tool usage across all markets at ~100 staff, with the headcount cost avoided repurposed into the IT team's own compensation.
- Package the internal IT monitoring agents as a commercial agents-as-a-service offering once they have been proven on Janus itself, including real-time network and packet-priority management. (owner: @bonaventure-wong; horizon: year)
- Make a service certification part of onboarding through Emma McCall's training modules, so every new joiner completes it before coming on board; current staff are grandfathered. (owner: @emma-mccall; horizon: quarter)
- Replace local retail laptop buying with a global vendor contract so specification and support terms are consistent across markets, with IT owning specification and Facilities owning inventory.
- Use Singapore as the pilot market for IT operating discipline - recording, tool usage tracking and post-setup maintenance - before rolling the model out across roughly ten countries. (owner: @bonaventure-wong; horizon: weeks)

## Findings

- The AI office's in-house leave application was reviewed via its GitHub repository using Claude and found to be a home-crafted prototype: not enterprise ready, no security integration, and stitched across Hostinger for hosting, Resend for email and a separate database platform, chosen for the builder's convenience rather than supportability. IT concluded it cannot take it on for application-level support, backups or hardening, and the team was never consulted on whether or how to build it.
- WeWork detected and banned Janus's own router in the Dubai office and shut down the port, sending someone to verify everything was switched off. Their quotation is roughly 1,000 per month for a dedicated hidden Janus SSID, a further 500 per month to bring wired LAN ports onto the same VLAN, and 2,000 one-time setup. Granularity is floor-level only - they can enable it on floor 8 but not restrict it to the Janus area - and they cannot interconnect different WeWork offices into one network.
- Everyone in the Dubai office currently connects to the internet using their personal WeWork accounts, which is insecure and forces staff to remember a WeWork password. There is no Janus LAN, so machines cannot be pre-configured before a user signs in and computers cannot talk to each other - a multi-gigabyte transfer between two machines this week had no network path, and the laptops have no built-in Ethernet ports for a direct cable workaround.
- Fireflies meetings recorded by workspace admins are visible to every user in the workspace by default, which IT discovered and flagged to Bonaventure during this call.
- Microsoft 365 licences have been paid and added immediately to the Janus tenant, and the licences previously charged to Bonaventure's personal credit card have been cancelled, so the company is now fully on company-provided licences. The stated next step is migrating from the current monthly commitment to an annual plan paid monthly for roughly a 20% discount, still allowing new users to be added on the same terms; the only downside would be wanting to leave Microsoft within twelve months, which was judged unlikely.
- IT held its own internal meeting the previous week and set a stocking policy: one spare for every seven units in production, starting with laptops, plus a standard per-office kit of cables, tools and accessories held for emergencies. (confidence: medium)
- Laptop pricing at Microlabs for the same model has risen from around 5,000 to 6,000-7,000 and the machines still ship with Windows Home. Almoe - the vendor that supplied the Logitech bar - quoted an ASUS ExpertBook described as enterprise-grade hardware with enterprise support, and the same model is recommended by the Singapore team. Current need is about five units: three Singapore joiners plus spares. (confidence: medium)
- Apple Device Management has been deployed for MacBooks, so new MacBook purchases can be enrolled into central management. (confidence: medium)
- UAE connectivity is effectively a duopoly and expensive, whereas Thailand and Malaysia have more provider competition and better bandwidth pricing. DIFC's innovation hub is willing to offer rental discounts, licensing and visa incentives as part of its 2.0 development toward autonomously managed buildings, but Janus is locked into a two-year WeWork contract at DWTC, where the real-estate footprint is small enough that WeWork is the only option and space has to be fought for. (stated by @bonaventure-wong; confidence: medium)
- Singapore has no recording or tool-usage discipline: nobody is monitoring tool usage, Matthew is believed not to be using Janus tooling, and he photographs meetings rather than recording them, so client and vendor conversations such as the Wang Ling Kit discussion are not captured. (stated by @bonaventure-wong; confidence: medium)

## Open questions

- Should the office-administrator role Joyce Woo is hiring for carry IT responsibilities in each market, or should IT support stay centralised? (raised by @bonaventure-wong)
- What evaluation and sandbox process should IT run before onboarding a new product or AI agent? (raised by @bonaventure-wong)
- Where should Janus host development infrastructure - UAE colocation, DIFC, or a 12-month bridge site in Thailand or Malaysia? (raised by @bonaventure-wong)
- Why was the in-house leave application requested and built in the first place, and who asked for it? (raised by @bonaventure-wong)
- Can Fireflies speaker labels be corrected so that Dubai IT commitments are attributable to named individuals rather than to the shared room account?

## Blockers

- WeWork banned Janus's own router and shut down the port, so the Dubai office has no Janus-controlled network: machines cannot be pre-configured before user sign-in and computers cannot communicate with each other.
- HR keeps asking for the in-house leave application to be re-enabled, but IT will not take it on because it is an unsupportable prototype, leaving HR without leave tracking until a Slack marketplace replacement is chosen.
- Bonaventure could not install the Slack leave-tracker app himself because he does not hold Slack admin rights, so the replacement app cannot be trialled without an admin.
- Ann Greed has not sent Bonaventure the IT budget spreadsheet, and the template IT worked from contained no breakdown, so IT cost cannot be correlated to headcount or separated from department salaries and subscriptions. (owner: @ann-greed)

## Tool mentions

- [[fireflies]] — admin-recorded meetings visible workspace-wide; privacy to be set to participants-only
- [[monday-com]] — Bonaventure confirmed he received and accepted the workspace invitation
- [[microsoft-365]] — licences moved onto the corporate tenant; annual-commitment migration proposed for ~20% discount
- [[wework]] — banned Janus's router and quoted a monthly dedicated SSID plus VLAN package for the Dubai office
- [[logitech]] — meeting-room bar on trial; a smaller unit arrives for comparison before standardising
- [[airwallex]] — expense platform through which IT will file Bonaventure's M365 licence reimbursement
- [[slack]] — marketplace named as the source of the replacement leave tracker; also proposed for recruitment authorisation
- [[hostinger]] — hosting the in-house leave app, chosen for the builder's convenience rather than supportability
- [[claude]] — used to review the leave app's GitHub repository and judge its production readiness
- [[almoe]] — AV and hardware vendor; supplied the Logitech bar and quoted the enterprise-grade ASUS ExpertBook
- [[microlabs]] — incumbent laptop supplier; price up from ~5k to 6-7k and still shipping Windows Home
- [[apple-device-management]] — deployed for the MacBook fleet, giving the Mac side a central management path
- [[obsidian]] — Bonaventure's personal knowledge base fed by recordings, Fireflies and Slack; held up as the model for the team

## Topics

- dubai-office-it
- wework-network
- microsoft-365-licensing
- it-procurement
- facilities-vs-it-ownership
- shadow-it
- leave-tracking-app
- offshore-dev-infrastructure

## Related

- Person: [[ann-greed]] — owns the IT budget workbook and the weekly purchase-request and one-time-card process
- Person: [[joyce-woo]] — hiring the office-administration role that would own hardware inventory per market
- Person: [[andrew-soane]] — holds the DIFC relationship and requested a laptop stand; Singapore recording discipline to be discussed with him
- Person: [[michael-bruck]] — hiring an additional person who will need a MacBook in the next order
- Person: [[emma-mccall]] — owns the onboarding training modules and the proposed service certification
- Person: [[mariam-mahmood]] — runs the existing annual leave request workflow in Slack
- Person: [[lysander-liu]] — his team holds the second LogMeIn Resolve licence
- Person: [[andrey-timokhov]] — addressed by name as 'Andre' from the Dubai room; most likely primary IT-Ops speaker
- Person: [[euclid-wong]] — referenced by name in the Dubai room during the infrastructure discussion
- Person: [[john-austin]] — named as the prospective CTO expected to propose the infrastructure scenario
- Vendor: [[wework]] — controls the Dubai office network and quoted the dedicated SSID and VLAN package
- Vendor: [[microsoft]] — M365 tenant licensing and the proposed annual commitment
- Vendor: [[almoe]] — quoted the ASUS ExpertBook and supplied the Logitech room bar
- Vendor: [[microlabs]] — incumbent laptop supplier whose pricing has risen
- Vendor: [[logitech]] — meeting-room AV hardware on trial in Dubai
- Vendor: [[logmein]] — remote-access licensing for Dubai, Lysander's team and the Singapore edge server
- Vendor: [[airwallex]] — expense and reimbursement platform used for the M365 claim
- Vendor: [[hostinger]] — hosts the in-house leave app being retired
- Vendor: [[difc]] — offering rental, licensing and visa incentives as an alternative Dubai location
- Concept candidate: Software Adoption Process — defined in the meeting as business-owner problem statement, SaaS-first check, IT evaluation and sign-off before any build

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KVAD42KHEA27GGP5NH1XKS5K)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.85
- Rationale: The digest itself is careful and high-fidelity: it correctly withholds individual attribution for the shared 'jdg-cr01 DXB Office' room account, flags every garbled proper noun (WeWork quote currency, leave-app name, unresolved colocation vendors) and reports three read-through passes. The one real problem is structural, not textual: this meeting and sources/meetings/2026-06-17-it-meeting.md (fireflies_id 01KTJSQ8K9A3RG4WQWAEMT5MJV) cover the same Dubai IT working session content — same attendees, same date, same topics (WeWork Wi-Fi/VLAN, no-petty-cash weekly batching, dropping the in-house leave app for a Slack tracker, August infra decision, third LogMeIn licence) — and produced duplicate decision pages in the vault with no cross-links. meeting_relationships is empty in this digest, so the parser never noticed the sibling meeting.
- Transcript coverage: full
- Applied:
  - linked decisions/no-petty-cash-weekly-batched-it-purchasing.md to sources/meetings/2026-06-17-dubai-it-infrastructure-procurement-review.md
  - linked decisions/retire-inhouse-leave-app-for-slack-marketplace.md to sources/meetings/2026-06-17-dubai-it-infrastructure-procurement-review.md
  - linked decisions/no-development-infrastructure-in-dubai-office.md to sources/meetings/2026-06-17-dubai-it-infrastructure-procurement-review.md
- Recommended knowledge updates:
  - link_only: decisions/no-petty-cash-weekly-batched-it-purchasing (0.95)
  - link_only: decisions/retire-inhouse-leave-app-for-slack-marketplace (0.95)
  - link_only: decisions/no-development-infrastructure-in-dubai-office (0.85)
- Review required:
  - other: sources/meetings/2026-06-17-dubai-it-infrastructure-procurement-review.md and sources/meetings/2026-06-17-it-meeting.md, plus the four decision-page pairs listed in duplicate_checks - A human (or a later high-confidence pass with access to both raw Fireflies recordings) should confirm whether these are genuinely two separate meetings on the same day or one conversation captured twice, and whether the near-duplicate decision pages (petty cash, leave app, infra timing, LogMeIn licence) should eventually be consolidated. No merge or archive is proposed here per instructions — only cross-linking.
