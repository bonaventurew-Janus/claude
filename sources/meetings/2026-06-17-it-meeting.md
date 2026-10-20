---
type: source
source_type: meeting
title: IT Meeting
slug: 2026-06-17-it-meeting
created: 2026-06-17
captured_by: bonaventure-wong
attendees: [bonaventure-wong, unidentified-jdg-cr01, unidentified-andrey, euclid-wong, dhyeym-internal]
duration_min: 88
fireflies_id: 01KTJSQ8K9A3RG4WQWAEMT5MJV
audience: department
departments: [it-ops, office-of-ceo]
dept_scope: [it-ops, office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-10-05T09:00:22Z"
parser_version: 5
summary: "An 88-minute CEO / IT-Ops working session between Bonaventure Wong and the Dubai office, who joined on the shared 'jdg-cr01-janusd-com DXB Office' room account"
topics: [dubai-office-network, wework-connectivity, microsoft-365-licensing, it-procurement-governance, facilities-vs-it-ownership, shadow-it, leave-tracking-app, development-infrastructure-location]
decisions: [cancel-personal-m365-licences, no-petty-cash-weekly-requests, wework-dedicated-wifi-floor-8, no-development-infrastructure-in-dubai-office, defer-major-infra-to-august, hardware-inventory-owned-by-facilities, drop-gnomey-leave-app, it-signoff-gate-for-internal-software-builds, approve-third-logmein-licence]
action_items_count: 12
confidence_overall: high
related: [2026-06-17-dubai-it-infrastructure-procurement-review]
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [unidentified-andrey]
people_binding_sha: 9b67a05fc526b5c8
meeting_qa_at: 2026-10-05T09:08:47Z
meeting_qa_status: awaiting-curator
meeting_qa_blocked_count: 5
meeting_qa_blocked_on: "ambiguous_source, other, person_merge, topic_merge"
meeting_qa_version: 1
meeting_qa_score: 0.9
digest_body_sha: d6d44e1e06f2c431
---

# IT Meeting

**Date:** 2026-06-17
**Attendees:** [[bonaventure-wong]], Unidentified speaker (unconfirmed: jdg-cr01@janusd.com), Unidentified speaker (unconfirmed: Andrey), [[euclid-wong]], [[dhyeym-internal]]
**Duration:** 88 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KTJSQ8K9A3RG4WQWAEMT5MJV)

---

## Summary

An 88-minute CEO / IT-Ops working session between Bonaventure Wong and the Dubai office, who joined on the shared 'jdg-cr01-janusd-com DXB Office' room account. IT opened by flagging that Fireflies meetings recorded by workspace admins are visible to every user and asked Bonaventure to tighten his privacy settings. Microsoft 365 is now fully on the company tenant with the licences previously charged to Bonaventure's personal credit card cancelled and a reimbursement to be filed through Airwallex; a migration from monthly commitment to an annual plan paid monthly (~20% discount) was proposed but never approved. The dominant thread was the Dubai network: WeWork detected and banned Janus's own router and shut the port, so staff connect through personal WeWork accounts, there is no Janus LAN, machines cannot talk to each other (a multi-gigabyte transfer this week fell back to 32GB thumb drives) and laptops cannot be pre-staged before a user signs in. WeWork quoted ~1,000/month for a dedicated hidden SSID, +500/month to bring wired LAN ports onto the same VLAN and 2,000 one-time setup, with floor-level granularity only; Bonaventure approved the floor-8 Wi-Fi, deferred the wired VLAN, ruled that no development work will sit in the Dubai WeWork, and set an August deadline to choose between UAE colocation, DIFC (offering rental/licensing/visa incentives but blocked by the existing two-year DWTC commitment) and a cheaper 12-month Thailand or Malaysia bridge site - because the incoming CTO needs a target architecture to rebuild the platform UI by year end at roughly 10-15 added headcount. On procurement he refused IT's request for a petty-cash card, replacing it with one batched purchase request to Ann Greed every Friday against a one-time card, and moved hardware inventory and check-in/check-out to Facilities / office administration under HR while IT keeps specification, imaging, software and security. Laptop sourcing (Microlabs up from ~5k to 6-7k and still shipping Windows Home, versus Almoe's enterprise-grade ASUS ExpertBook P5) was deferred to end of month pending the HR new-hire list. Finally the AI office's in-house leave app - reviewed via its GitHub repo with Claude and judged an insecure prototype stitched across Hostinger, Resend and a separate database - will be dropped for an off-the-shelf Slack marketplace tracker (Simplest Tracker looked strongest), and IT must sign off before the AI office builds anything else. Left unresolved: whether the per-market office-administrator role Joyce Woo is hiring needs an IT background, what IT's sandbox and evaluation gate looks like, and where development infrastructure ultimately lives.

## Decisions

- [[cancel-personal-m365-licences]] — Consolidate Microsoft 365 licensing on the company tenant
- [[no-petty-cash-weekly-requests]] — No petty-cash card for IT; one batched purchase request every Friday
- [[wework-dedicated-wifi-floor-8]] — Take WeWork's dedicated floor-8 Wi-Fi, defer the wired VLAN
- [[no-development-infrastructure-in-dubai-office]] — No development infrastructure in the Dubai WeWork office
- [[defer-major-infra-to-august]] — Decide the development-infrastructure location in August
- [[hardware-inventory-owned-by-facilities]] — Facilities and office administration own hardware inventory; IT owns specification and build
- [[drop-gnomey-leave-app]] — Drop the in-house leave app for a Slack marketplace tracker
- [[it-signoff-gate-for-internal-software-builds]] — IT sign-off required before the AI office builds internal software
- [[approve-third-logmein-licence]] — Approve a third LogMeIn Resolve licence for Singapore

## Action items

- [ ] @bonaventure-wong Set Fireflies meeting privacy so admin recordings are not visible workspace-wide
  - Why: Fireflies meetings recorded by workspace admins are visible to every user in the workspace, exposing CEO-level meeting content company-wide.
  - Definition of done: Fireflies privacy is set to participants-only and a non-participant can no longer open a recent CEO meeting.
  - Depends / related: Depends on Fireflies workspace admin settings. Related to the shared jdg-cr01-janusd-com room-account speaker-label problem raised in the same meeting.
  - Owner reasoning: Directly delegated to Bonaventure by the Dubai IT side and only he can change his own Fireflies account privacy. He opened the settings during the call but never confirmed the change was saved.
  - Parent task hint: Fireflies workspace privacy and speaker-label hygiene
  - Dedupe search terms: fireflies, privacy setting, participants only, meeting visibility, admin recording
  - Evidence: jdg-cr01-janusd-com DXB Office: So you need to go to your Firefly settings and change.
- [ ] @IT-Ops Dubai (jdg-cr01-janusd-com room account; most likely Andrey) Submit Airwallex reimbursement for M365 licences charged to Bonaventure's personal card (raised by @bonaventure-wong; owner confidence: low)
  - Why: Bonaventure personally funded Microsoft 365 licences before the corporate tenant was in place; those seats are now cancelled and the outlay is still outstanding.
  - Definition of done: Airwallex claim submitted on Bonaventure's behalf with receipts attached and approved by 2026-06-09-finance.
  - Depends / related: Depends on Airwallex assistant access, the original receipts and 2026-06-09-finance approval from Ann Greed. Part of the Microsoft 365 tenant licensing migration.
  - Owner reasoning: First-person commitment, but spoken from the shared Dubai room account so the individual cannot be identified with certainty. The speaker holds assistant rights on Bonaventure's Airwallex profile and Bonaventure addresses 'Andre' directly later in the call, so Andrey is the most likely owner - confirm before assigning.
  - Parent task hint: Microsoft 365 tenant licensing migration
  - Dedupe search terms: airwallex, reimbursement, microsoft 365, licence, personal credit card
  - Evidence: jdg-cr01-janusd-com DXB Office: I can submit it on your behalf.
- [ ] @IT-Ops Dubai (jdg-cr01-janusd-com room account; most likely Andrey) Send Bonaventure the WeWork dedicated Wi-Fi subscription link and agreement (raised by @bonaventure-wong; owner confidence: low)
  - Why: The CEO approved the dedicated floor-8 SSID but needs WeWork's subscription link and agreement to sign it off; staff are meanwhile on personal WeWork accounts.
  - Definition of done: Subscription link and agreement sent to Bonaventure covering the floor-8 SSID only, with the VLAN line item excluded.
  - Depends / related: Depends on the WeWork account manager and Bonaventure's signature. Implements the decision to take Wi-Fi on floor 8 only and defer the wired VLAN.
  - Owner reasoning: First-person commitment from the Dubai room account immediately after Bonaventure gave his approval; the individual speaker cannot be resolved from the shared label.
  - Parent task hint: Dubai office network setup
  - Dedupe search terms: wework, wifi, ssid, subscription, floor 8, dubai office network
  - Evidence: jdg-cr01-janusd-com DXB Office: I will send a link they sent us to get this WI fi part done.
- [ ] @IT-Ops Dubai (jdg-cr01-janusd-com room account; most likely Andrey) Research hosting and connectivity options across DIFC, DWTC and Thailand (raised by @bonaventure-wong; owner confidence: low)
  - Why: Bonaventure must choose in August between UAE hosting, DIFC and an offshore bridge site so the incoming CTO has a target architecture; UAE connectivity is an expensive Etisalat/du duopoly.
  - Definition of done: Written comparison of DIFC, DWTC/WeWork, Thailand and external colocation covering bandwidth, latency, dedicated-line availability and cost, delivered before the August decision.
  - Depends / related: Depends on Andrew Soane (DIFC relationship), the WeWork DWTC account manager, the two-year DWTC commitment and UAE tax substance requirements.
  - Owner reasoning: Direct delegation from Bonaventure to the Dubai IT side, who had already offered to explore external infrastructure; the shared room label prevents naming the individual.
  - Parent task hint: Development infrastructure location decision (August)
  - Dedupe search terms: difc, dwtc, thailand, colocation, dedicated line, bandwidth
  - Evidence: Bonaventure Wong: Just look at dic, look at dwtc, look at Thailand, those three things infrastructure wise and then.
- [ ] @bonaventure-wong Ask Ann Greed to split the IT budget workbook into three sheets
  - Why: Bonaventure has never received the IT budget workbook and the version IT worked from had no breakdown, so per-head cost, department opex and subscription opex cannot be separated.
  - Definition of done: Ann Greed asked in writing for the three-sheet structure and the revised workbook delivered to Bonaventure.
  - Depends / related: Depends on Ann Greed and on the IT headcount plan that will sit under the incoming CTO.
  - Owner reasoning: First-person commitment made twice by Bonaventure, who is also covering the CFO seat and therefore owns the 2026-06-09-finance conversation with Ann.
  - Parent task hint: IT budget and opex model
  - Dedupe search terms: it budget, ann greed, opex, headcount cost, subscription cost, excel workbook
  - Evidence: Bonaventure Wong: I haven't seen the Excel sheet actually.
- [ ] @IT-Ops Dubai (jdg-cr01-janusd-com room account) Batch outstanding IT accessory requests into one Friday purchase request to Ann (due: 2026-06-19; raised by @bonaventure-wong; owner confidence: low)
  - Why: Petty cash was refused, so minor IT purchases are batched into one weekly Friday request that keeps the approval trail and departmental cost allocation intact.
  - Definition of done: Single combined purchase request with Ann Greed by Friday and a one-time card issued against it.
  - Depends / related: Depends on Ann Greed processing it and Bonaventure's final approval. Covers the Logitech USB cable, UK-plug chargers, a larger external hard drive and Andrew Soane's laptop stand.
  - Owner reasoning: Direct delegation to the Dubai IT side, who accepted with 'we'll put it all together' and confirmed the Friday cadence; the individual owner cannot be resolved from the shared room label.
  - Parent task hint: Weekly IT purchase request cycle
  - Dedupe search terms: purchase request, ann greed, usb cable, uk plug charger, external hard drive, laptop stand
  - Evidence: jdg-cr01-janusd-com DXB Office: Okay, so we submit every Friday.
- [ ] @IT-Ops Dubai (jdg-cr01-janusd-com room account) Determine why recent laptop orders shipped with US-plug chargers (raised by @bonaventure-wong; owner confidence: low)
  - Why: The last several laptop orders arrived with US-plug chargers while staff need UK plugs, forcing a replacement accessory purchase on every batch.
  - Definition of done: Root cause identified with the vendor and the purchasing specification updated so the next order ships with the correct plug type.
  - Depends / related: Depends on the Microlabs and Almoe order records and on the laptop procurement specification.
  - Owner reasoning: Direct delegation to the Dubai IT side; the individual owner cannot be resolved from the shared room label.
  - Parent task hint: Laptop procurement standard and specification
  - Dedupe search terms: laptop charger, uk plug, us plug, microlabs, procurement specification
  - Evidence: Bonaventure Wong: Why do they have a US plug anyways?
- [ ] @IT-Ops Dubai (jdg-cr01-janusd-com room account) Confirm the HR new-hire list before the end-of-month laptop order (due: 2026-06-30; raised by @bonaventure-wong; owner confidence: low)
  - Why: The laptop purchase was deferred to end of month and must be sized against the real hiring pipeline - about five units for three Singapore joiners plus spares, plus a MacBook.
  - Definition of done: Confirmed HR new-hire list in hand and the laptop/MacBook quantity split presented for end-of-month approval.
  - Depends / related: Depends on HR, Michael Bruck's additional hire, the Microlabs and Almoe quotations and the one-spare-per-seven stocking ratio.
  - Owner reasoning: Direct delegation to the Dubai IT side; the individual owner cannot be resolved from the shared room label.
  - Parent task hint: Laptop and MacBook procurement round
  - Dedupe search terms: new hire list, laptop order, macbook, expertbook, almoe, singapore joiners
  - Evidence: Bonaventure Wong: Checked with HR, what's who, what's the list of new hires?
- [ ] @IT-Ops Dubai (jdg-cr01-janusd-com room account) Evaluate Slack marketplace leave trackers and recommend a replacement (raised by @bonaventure-wong; owner confidence: low)
  - Why: The in-house leave app is an unsupportable prototype and HR is still blocked; the Slack marketplace already offers many equivalent trackers.
  - Definition of done: Shortlist with cost, admin and data-handling notes put to Bonaventure and HR, with one option recommended and HR's required feature set confirmed.
  - Depends / related: Depends on Slack admin rights, HR's feature requirements and Mariam Mahmood's existing Slack annual-leave workflow.
  - Owner reasoning: Direct delegation to the Dubai IT side, who accepted on the call; the individual owner cannot be resolved from the shared room label.
  - Parent task hint: Replace the in-house leave application
  - Related existing tasks: Re-enable or replace the HR leave application
  - Dedupe search terms: slack marketplace, leave tracker, vacation tracker, simplest tracker, hr leave app
  - Evidence: jdg-cr01-janusd-com DXB Office: Yeah, yeah, we'll investigate that.
- [ ] @IT-Ops Dubai (jdg-cr01-janusd-com room account) Draft the new-software adoption and evaluation process (raised by @bonaventure-wong; owner confidence: low)
  - Why: An internal team built a leave app without consulting IT and IT cannot support the result; a documented intake and evaluation gate stops the pattern repeating.
  - Definition of done: Written process covering intake, build-versus-buy check, IT evaluation criteria, sandbox testing, platform coverage, payment approval and sign-off, shared with the AI office and HR.
  - Depends / related: Depends on the AI office accepting the gate and Bonaventure approving it. Implements the decision that IT signs off before internal software builds.
  - Owner reasoning: IT-Ops stated they had already started building this process and Bonaventure pushed them to define the evaluation and sandbox criteria; the individual owner cannot be resolved from the shared room label.
  - Parent task hint: IT governance: software adoption and vendor onboarding
  - Related existing tasks: New software adoption process
  - Dedupe search terms: software adoption process, build versus buy, it sign off, sandbox evaluation, vendor onboarding
  - Evidence: jdg-cr01-janusd-com DXB Office: We started developing the adoption process for new software.
- [ ] @IT-Ops Dubai (jdg-cr01-janusd-com room account) Purchase a third LogMeIn Resolve licence for the Singapore edge server (raised by @bonaventure-wong; owner confidence: low)
  - Why: Both existing LogMeIn Resolve licences are allocated (Dubai IT and Lysander Liu's team), leaving no remote access path to the Singapore edge server.
  - Definition of done: Third annual seat purchased, provisioned and confirmed working against the Singapore edge server.
  - Depends / related: Depends on Ann Greed for payment and the annual renewal cycle. Approved verbally by Bonaventure in this meeting.
  - Owner reasoning: Requested by the Dubai IT side and approved by Bonaventure on the call; the individual owner cannot be resolved from the shared room label.
  - Parent task hint: Remote access tooling licences
  - Dedupe search terms: logmein resolve, remote access licence, singapore edge server, third licence
  - Evidence: jdg-cr01-janusd-com DXB Office: So we need a third licence.
- [ ] @IT-Ops Dubai (jdg-cr01-janusd-com room account) Test the smaller Logitech room bar and recommend the standard unit (due: 2026-06-18; owner confidence: low)
  - Why: The larger Logitech bar captures full-room audio well; a smaller loan unit arrives for comparison before Janus commits to a meeting-room standard.
  - Definition of done: Both units trialled on live calls and a written model recommendation with pricing sent to Bonaventure.
  - Depends / related: Depends on Almoe delivering the loan unit and on the USB cable needed to connect the bar to the screen.
  - Owner reasoning: First-person IT-Ops commitment from the shared Dubai room account; no individual named.
  - Parent task hint: Dubai meeting room AV standardisation
  - Dedupe search terms: logitech, meeting room bar, av hardware, almoe, conference camera
  - Evidence: jdg-cr01-janusd-com DXB Office: Speaking of Logitech, they will send us a C smaller unit tomorrow.

## 🎯 This week

- @IT-Ops Dubai (jdg-cr01-janusd-com room account) Bring the Microsoft 365 annual-commitment proposal back for an explicit go/no-go - annual plan paid monthly, roughly 20% discount, new users still addable on the same terms. It was presented in this meeting but never approved.
- @bonaventure-wong Communicate the leave-app decision to the AI-native office and HR so the in-house app is formally retired rather than left stuck.
- @bonaventure-wong Give final approval on the new corporate card request that IT submitted to Ann Greed once she has processed it.
- @bonaventure-wong Raise meeting-recording and tool-usage discipline in Singapore with Andrew Soane, where nobody records and tool usage is unmonitored.
- @bonaventure-wong Move the recruitment authorisation form off paper signing into a digital workflow; Bonaventure parked this mid-meeting to deal with later.

## 🏔️ Long horizon

- Choose in August where Janus hosts development capacity - UAE colocation, DIFC, or a 12-month Thailand or Malaysia bridge site staffed by temporary secondment that brings features and forks back - so the incoming CTO can architect and rebuild the platform UI and feature set by year end at roughly 10-15 additional headcount. (owner: @bonaventure-wong; horizon: quarter)
- Onboard the incoming CTO - described as roughly 13-15 years at AWS and 8 years at Standard Chartered Bank - to drive infrastructure architecture, monitoring and the platform rebuild, while Bonaventure is currently covering CFO, legal and CTO responsibilities himself. (owner: @bonaventure-wong; horizon: quarter)
- Build a per-person AI monitoring agent so a small IT team can continuously self-assess security, connectivity, latency and tool usage across every market at roughly 100 staff, with the headcount cost avoided repurposed into the IT team's own compensation.
- Package the internal IT monitoring agents as a commercial agents-as-a-service offering once proven on Janus itself, including real-time network switch and packet-priority management. (owner: @bonaventure-wong; horizon: year)
- Migrate Microsoft 365 from the current monthly commitment to an annual plan paid monthly for roughly a 20% discount, keeping the ability to add users on the same terms. (horizon: weeks)
- Stand up a per-market office-administration role under Facilities that owns hardware check-in and check-out, consumables and local support, piloting the model in Singapore before extending it across roughly ten countries; Joyce Woo is hiring for this role. (owner: @bonaventure-wong; horizon: quarter)
- Make a certification part of onboarding through Emma McCall's training modules so every new joiner completes it before coming on board; current staff are grandfathered. (horizon: quarter)
- Replace local retail laptop buying with a global vendor contract so specification and support terms are consistent across markets, with IT owning specification and Facilities owning inventory.

## Findings

- The AI office's in-house leave application was reviewed by giving its GitHub repository to Claude, which found it home-crafted, not enterprise-ready, with no security integration and stitched across Hostinger for hosting, Resend for email and a separate database platform chosen for the builder's convenience. IT concluded it is a demonstration prototype it cannot take on for application support, backups or hardening, and that the team was never consulted on whether or how to build it.
- WeWork detected and banned Janus's own router in the Dubai office, shut down the port and sent someone to verify the equipment was switched off. Their quotation is roughly 1,000 per month for a dedicated hidden Janus SSID, a further 500 per month to bring wired LAN ports onto the same VLAN, and 2,000 one-time setup. Granularity is floor-level only - they can enable it on floor 8 but not on floor 9 and cannot restrict it to the Janus area - and they cannot interconnect different WeWork offices onto one network.
- Everyone in the Dubai office currently reaches the internet through their personal WeWork accounts, which is insecure and forces staff to remember a WeWork password. There is no Janus LAN, so IT cannot configure a machine before the user signs in and computers cannot talk to each other - a multi-gigabyte transfer between two machines this week had no network path, and the laptops have no built-in Ethernet ports for a direct cable workaround.
- Fireflies meetings recorded by workspace admins are visible to every user in the workspace by default. IT discovered this and flagged it to Bonaventure during the call.
- Microsoft 365 licences were paid and added to the Janus tenant immediately, and the seats previously charged to Bonaventure's personal credit card have been cancelled, so the company is now fully on company-provided licences. The stated next step is migrating from the monthly commitment to an annual plan paid monthly for roughly a 20% discount while still being able to add users on the same terms; the only downside identified was wanting to leave Microsoft within twelve months, which was judged unlikely.
- IT held its own internal meeting the previous week and set a stocking policy: one spare for every seven units in production, starting with laptops, plus a standard per-office kit of cables, tools and accessories held for emergencies. (confidence: medium)
- Microlabs pricing for the same laptop model has risen from around 5,000 to 6,000-7,000 and the machines still ship with Windows Home. Almoe - the vendor that supplied the Logitech bar - quoted an ASUS ExpertBook P5 described as enterprise-grade hardware with support included, and the same model is recommended by the Singapore team. Current need is roughly five units: three Singapore joiners plus spares, with at least one MacBook on top. (confidence: medium)
- Apple Device Management has been deployed for MacBooks, so new MacBook purchases can be enrolled into central management. (confidence: medium)
- UAE connectivity is effectively a duopoly between Etisalat and du and is expensive, whereas Thailand and Malaysia have more provider competition and better bandwidth pricing. DIFC's innovation hub is willing to offer rental discounts, licensing and visa incentives as part of its 2.0 development toward autonomously managed buildings, but Janus is committed to a two-year contract at DWTC where the real-estate footprint is small enough that WeWork is the only option and space has to be fought for. (stated by @bonaventure-wong; confidence: medium)
- LogMeIn Resolve was brought in to replace a Chinese remote-access tool that was in place before Janus took over, and both current seats are allocated - one to Dubai IT and one to Lysander Liu's team - leaving the Singapore edge server without remote access. (confidence: medium)
- Bonaventure stated that once engineers are in place, thumb drives will not be permitted on security grounds and a security guard will check hardware in and out, with external hard drives tolerated for occasional bulk transfers in the meantime. (stated by @bonaventure-wong; confidence: medium)
- Singapore has no recording or tool-usage discipline: nobody monitors tool usage, Matthew is believed not to be using Janus tooling, and he photographs meetings rather than recording them, so client and vendor conversations are not captured in the knowledge base. (stated by @bonaventure-wong; confidence: medium)

## Open questions

- Should the per-market office-administrator role Joyce Woo is hiring carry IT responsibilities, or should IT support stay centralised? (raised by @bonaventure-wong)
- What evaluation and sandbox process should IT run before onboarding a new product or AI agent? (raised by @bonaventure-wong)
- Where should Janus host development infrastructure - UAE colocation, DIFC, or a 12-month bridge site in Thailand or Malaysia? (raised by @bonaventure-wong)

## Blockers

- The Dubai office has no Janus network, so computers cannot transfer large volumes of data to each other; the team falls back to 32GB thumb drives that are too small, and the laptops have no Ethernet ports for a direct-cable workaround.
- The in-house leave application is stuck and disabled, HR keeps asking for it to be re-enabled, and IT will not take it on because it cannot be supported - leaving HR without the feature until a Slack marketplace replacement is chosen. (blocks: [[drop-gnomey-leave-app]])
- Bonaventure could not install the chosen Slack leave tracker himself during the call, so adding a marketplace app depends on Slack admin rights held by IT. (blocks: [[drop-gnomey-leave-app]])

## Tool mentions

- [[microsoft-365]] — licences migrated onto the company tenant; annual-plan migration proposed for ~20% discount
- [[wework]] — landlord that banned the team's router and quoted the dedicated SSID and VLAN
- [[airwallex]] — reimbursement route for the M365 licences paid on Bonaventure's personal card
- [[fireflies]] — admin-recorded meetings visible to all users; privacy settings need tightening
- [[logitech]] — conferencing bar on trial in the Dubai room; smaller unit arriving for comparison
- [[monday-com]] — invitation sent to Bonaventure, who confirmed he accepted it on the call
- [[slack]] — marketplace leave trackers evaluated as the replacement for the in-house app; existing annual-leave workflow already runs there
- [[claude]] — used to review the in-house leave app's GitHub repository and judge its production readiness
- [[github]] — where the in-house leave app's source sits; shared for the code review
- [[hostinger]] — hosting for the in-house leave app, cited as patchwork infrastructure chosen for the builder's convenience
- [[logmein]] — remote-access tool; third Resolve licence approved for the Singapore edge server
- [[microlabs]] — incumbent laptop vendor whose price rose from ~5k to 6-7k, still shipping Windows Home
- [[almoe]] — alternate hardware vendor quoting the ASUS ExpertBook P5 as enterprise-grade, also recommended by the Singapore team
- [[obsidian]] — Bonaventure's knowledge base reading his Fireflies and Slack, held up as the model others should follow

## Topics

- dubai-office-network
- wework-connectivity
- microsoft-365-licensing
- it-procurement-governance
- facilities-vs-it-ownership
- shadow-it
- leave-tracking-app
- development-infrastructure-location

## Related

- Person: [[ann-greed]] — owns the IT budget workbook, processes the weekly purchase request and issues the one-time card
- Person: [[andrew-soane]] — requested a laptop stand and holds the DIFC relationship through which infrastructure incentives must be chased
- Person: [[michael-bruck]] — hiring one more person who will need a MacBook, sizing the end-of-month order
- Person: [[mariam-mahmood]] — runs the existing Slack annual-leave request workflow found during the marketplace search
- Person: [[joyce-woo]] — hiring the office-administration role that would own hardware check-in and check-out per market
- Person: [[lysander-liu]] — holds the second LogMeIn Resolve licence with his team, which is why a third was needed
- Person: [[emma-mccall]] — incoming training lead whose modules would carry the new onboarding certification
- Person: [[euclid-wong]] — credited with the idea of one office-administration role per market
- Vendor: [[wework]] — banned the team's router and quoted the dedicated Wi-Fi and VLAN pricing
- Vendor: [[difc]] — innovation hub offering rental, licensing and visa incentives as a relocation option
- Vendor: [[microlabs]] — incumbent laptop vendor under price-rise review
- Vendor: [[almoe]] — alternate hardware vendor quoting the ExpertBook P5 and supplying the Logitech loan unit
- Vendor: [[etisalat]] — one of the two UAE connectivity providers making dedicated bandwidth expensive
- Vendor: [[du]] — the other UAE connectivity provider in the duopoly
- Decision: [[it-signoff-gate-for-internal-software-builds]] — restated and reinforced in this meeting using the leave app as the worked example
- Decision: [[hardware-inventory-owned-by-facilities]] — ownership boundary set during this meeting

## Related meetings

- related: [[2026-06-17-dubai-it-infrastructure-procurement-review]] — DUPLICATE RECORDING: same 2026-06-17 CEO/IT-Ops session, same participants and same agenda, captured under a different fireflies_id (01KVAD42KHEA27GGP5NH1XKS5K, 70 min) and already parsed at parser_version 5. The two notes should be merged by a curator.

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Andrey: could be more than one person; candidates: `andrey-timokhov`. Inferred surname 'timokhov' is never said in the transcript.
- Euclid Wong: inferred from context; currently `euclid-wong`. Inferred name verified in transcript.
- dhyeym: inferred from context; currently `dhyeym-internal`. Inferred name verified in transcript.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KTJSQ8K9A3RG4WQWAEMT5MJV)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.9
- Rationale: The repaired note (parser_version 5) is high-fidelity: all 1,103 transcript lines were read, pre-call chatter was correctly excluded, decisions/actions/findings match the transcript, and the parser already self-flagged most ambiguities (Andrey binding, Almoe/Almond spelling, WeWork currency, John Austin identity, the duplicate-meeting problem). This manifest's value-add is (1) four safe link_only source-provenance fixes on shared-slug decision pages, (2) a precise inventory of decision/question/person slugs that are duplicated across this recording and its sibling capture sources/meetings/2026-06-17-dubai-it-infrastructure-procurement-review.md (fireflies_id 01KVAD42KHEA27GGP5NH1XKS5K), with canonical recommendations, and (3) a pre-existing person-binding risk (owner: andrey-timokhov set on four decision pages despite the surname never being spoken) that predates this repair and should be reconsidered. No merge, rename or delete is proposed; all duplicate findings are routed to review_required. The meeting correctly remains audience: department / departments: [it-ops, office-of-ceo] per owner directive covering security posture, vendor pricing and infrastructure cost - no privacy change is proposed.
- Transcript coverage: full
- Applied:
  - withdrew inferred binding dhyeym-internal pending curator confirmation
  - linked decisions/wework-dedicated-wifi-floor-8.md to sources/meetings/2026-06-17-it-meeting.md
  - linked decisions/hardware-inventory-owned-by-facilities.md to sources/meetings/2026-06-17-it-meeting.md
  - linked decisions/it-signoff-gate-for-internal-software-builds.md to sources/meetings/2026-06-17-it-meeting.md
  - linked decisions/no-development-infrastructure-in-dubai-office.md to sources/meetings/2026-06-17-it-meeting.md
- Recommended knowledge updates:
  - link_only: decisions/wework-dedicated-wifi-floor-8 (0.95)
  - link_only: decisions/hardware-inventory-owned-by-facilities (0.95)
  - link_only: decisions/it-signoff-gate-for-internal-software-builds (0.95)
  - link_only: decisions/no-development-infrastructure-in-dubai-office (0.9)
- Review required:
  - topic_merge: sources/meetings/2026-06-17-it-meeting.md and sources/meetings/2026-06-17-dubai-it-infrastructure-procurement-review.md - CRITICAL DUPLICATE: both notes capture the same 2026-06-17 CEO/IT-Ops session under different fireflies_ids (01KTJSQ8K9A3RG4WQWAEMT5MJV, 88 min vs 01KVAD42KHEA27GGP5NH1XKS5K, 70 min). Four decisions already share one canonical slug each across both notes (wework-dedicated-wifi-floor-8, hardware-inventory-owned-by-facilities, it-signoff-gate-for-internal-software-builds, no-development-infrastructure-in-dubai-office - fixed via link_only above), but two decisions and one question were independently promoted to two different pages each: no-petty-cash-weekly-requests vs no-petty-cash-weekly-batched-it-purchasing (recommend canonical: no-petty-cash-weekly-batched-it-purchasing), drop-gnomey-leave-app vs retire-inhouse-leave-app-for-slack-marketplace (recommend canonical: retire-inhouse-leave-app-for-slack-marketplace), and should-the-per-market-office-administrator-role-joyce-woo-is-hiring-carr vs should-the-office-administrator-role-joyce-woo-is-hiring-for-carry-it-re (recommend canonical: should-the-office-administrator-role-joyce-woo-is-hiring-for-carry-it-re). This meeting also carries three decisions with no counterpart in the sibling note (cancel-personal-m365-licences, defer-major-infra-to-august, approve-third-logmein-licence) that should be preserved when the notes are merged, since the sibling note only captured their underlying facts as findings/action items, not as first-class decisions. A curator should merge the two source notes, retire one fireflies_id, and redirect/retire the four non-canonical decision/question pages listed above. No merge, rename or delete is performed by this manifest.
  - person_merge: people/dhyeym-internal.md - Likely the same person as people/dhyey-m.md (Dhyey Mehta), created as a redundant stub by this meeting's parse instead of resolving to the existing, multiply-sourced page already used correctly by the sibling recording of this same session. See duplicate_checks entry for evidence.
  - ambiguous_source: decisions/no-petty-cash-weekly-requests.md, decisions/drop-gnomey-leave-app.md, decisions/cancel-personal-m365-licences.md, decisions/approve-third-logmein-licence.md - These four pre-existing decision pages (sourced only from this meeting, created/updated before this repair) all set owner and/or decided_by to andrey-timokhov, but every IT-side line in the transcript is attributed to the shared room account 'jdg-cr01 DXB Office' carrying at least three distinct voices, and Andrey's surname 'Timokhov' is never spoken. Bonaventure addresses 'Andre' directly twice (lines ~950 and elsewhere); the second reply is an ambiguous 'No, no.' This repaired meeting note itself correctly withholds the attribution (people_review: pending, unresolved_speakers: [unidentified-andrey], no andrey-timokhov wikilink in Attendees or Related), and the parser's own digest emits owner_slug/assignee_slug as empty strings for these items. The four decision pages predate that caution and should be reconsidered by a curator - this manifest does not propose changing them, per the instruction never to enrich/link a doubtful person binding.
  - topic_merge: lessons/it-signoff-before-internal-software-builds.md vs lessons/it-signoff-before-internal-software-builds-c12c1d.md - Byte-identical lesson pages, likely a parser-retry duplicate rather than a cross-meeting one. Recommend keeping it-signoff-before-internal-software-builds (clean slug) and retiring the -c12c1d copy. Surfaced here because it sits in the same shadow-IT/leave-app cluster this meeting discusses.
  - other: people/john-austin.md, people/jon-austin.md, people/jono-austin.md - Likely three stub pages for the same incoming-CTO candidate referenced in this meeting's long-horizon items. The parser correctly declined to bind a link given the ambiguity; a curator should merge the three stubs so a future meeting about the CTO onboarding can bind correctly.
