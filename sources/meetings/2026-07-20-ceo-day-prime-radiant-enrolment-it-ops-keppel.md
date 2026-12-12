---
type: source
source_type: meeting
title: "CEO Day: Prime Radiant Enrolment, IT Ops and Keppel"
slug: 2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel
created: 2026-07-20
captured_by: bonaventure-wong
attendees: [bonaventure-wong, michael-bruck, jehad-altoutou, andrey-timokhov, dhyey-m, euclid-wong, rosa-wu]
duration_min: 240
fireflies_id: 01KXZ8ZR4KTJF4V0QGYHG5GHFB
alternate_fireflies_ids: [01KXZKS4E779P0ATZ760W5K0K4]
merged_recordings_section: [01KXZKS4E779P0ATZ760W5K0K4]
audience: department
departments: [ai-office, it-ops, office-of-ceo, pm, training]
dept_scope: [ai-office, it-ops, office-of-ceo, pm, training]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-26T08:28:00Z"
parser_version: 6
summary: A continuous 240-minute Dubai boardroom capture spanning three distinct working sessions plus a long private lunch
topics: [prime radiant enrolment, speaker attribution, knowledge confidence rating, endpoint security, privileged access, device procurement, monday-com rollout, keppel poc closure, production environment takeover, certification curriculum]
decisions: [multi-source-corroboration-sets-task-confidence, meetings-stored-at-department-level-under-sources, meeting-recording-must-meet-singapore-data-residency, microsoft-defender-for-endpoint-over-third-party-edr, admin-by-request-self-approval-for-delivery-leads, monday-com-upgrade-to-pro-tier, monday-com-seat-for-every-employee, janus-takes-over-gen-production-environment-from-persagy, close-keppel-poc-separately-before-next-proposal, no-preparatory-work-with-steve-gray-until-he-formally-joins, keppel-as-white-label-technology-partner, prioritise-overseas-markets-over-uae, joyce-leads-singapore-proposal]
action_items_count: 15
confidence_overall: medium
original_title: "Jul 20, 12:06 PM"
related: [2026-07-20-it-ops-security-device-fleet-monday-upgrade, 2026-07-20-p-to-j-transition-ceo-weekly, 2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel, 2026-07-20-townhall-data-as-capital-ai-native-definition, prime-radiant, keppel]
people_review: pending
---

# CEO Day: Prime Radiant Enrolment, IT Ops and Keppel

**Date:** 2026-07-20
**Attendees:** [[bonaventure-wong]], [[michael-bruck]], [[jehad-altoutou]], [[andrey-timokhov]], [[dhyey-m]], [[euclid-wong]], [[rosa-wu]]
**Duration:** 240 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KXZ8ZR4KTJF4V0QGYHG5GHFB)

---

## Summary

A continuous 240-minute Dubai boardroom capture spanning three distinct working sessions plus a long private lunch. Session one was a walkthrough of the Prime Radiant enrolment release, which moved from 0.6 to 2.2: re-running Bonaventure Wong's vault took it from roughly 224 errors, 807 warnings and 10 orphans to zero, self-healing now ships fixes to the employee machine on release rather than requiring manual repair of each employee repository, and a new quality-assurance layer scores the output of the ten or eleven parsing agents and re-queues anything low-confidence. Meetings were migrated out of per-person folders into a single department-level sources tree, decisions now carry an explicit rationale (the Salesforce CRM drop was used as the worked example), and the ~789 MB knowledge base keeps immutable raw sources underneath every derived layer so claims can be traced back. The session's central defect was speaker attribution: Fireflies binds every in-room participant to the room's Google account, so three people in the Dubai room were all labelled JDGCR01, and the agreed posture is that attribution stays a low-confidence signal that can never on its own authorise something like a payment, with confidence rising only through independent corroborating sources. Michael Bruck wants Janus to build its own recording and identification layer, and Bonaventure ruled out any recorder that will not host in Singapore. Session two was the IT/Operations review: Microsoft Defender for Endpoint was enabled under the existing M365 licence after Andrey Timokhov discovered it was already covered, deliberately avoiding a paid third-party EDR; the Admin By Request pilot replaces rotating local-admin passwords with logged elevation requests checked against 20-plus antivirus engines and a file-reputation database, with self-approval to be limited to Lysander Liu and Rosa Wu for client-site travel; Monday.com was approved for the Pro tier because finance and HR need privacy controls, with a seat for every employee so departmental knowledge bases can drive tasks. Bonaventure rejected the proposed one-spare-laptop-per-six-machines ratio as a weak metric and redirected procurement to fully loaded per-person cost and cash flow, questioned whether Janus should ever join a client network for POC delivery instead of using dedicated laptops on mobile data, and flagged licence transferability to the sister entities as an audit exposure after a Microsoft spot-check precedent at Morgan Stanley. Session three was the Persagy-to-Janus CEO weekly: Rosa Wu presented a four-phase operations and reliability plan starting with a full takeover of the Gen digital production environment and locking Persagy engineers out of AWS, exposing that no test environment exists at all so everything deploys straight to production; a new infrastructure engineer found idle Brick-source resources still being billed in AWS and recovered more than his own salary; and the delivery-process document set with Emma McCall closes this week ahead of two weeks building a role-based certification curriculum that Bonaventure wants sold as a service and plugged into the Keppel POC. On Keppel the call was to close the current POC as a self-contained engagement with a scorecard, have Sammy send the closure email confirming extension to the next building, return the NDA by end of month, and only then open the next proposal, with Steve Gray given no preparatory work until he formally resigns and joins. Left open: how to decouple the brain from China contractually and legally now that Persagy want Janus to be the brain and themselves the hands, what Janus earns on introductions it makes to Keppel, whether the meeting rooms should keep their own Fireflies accounts, and why the Dubai recruitment funnel is producing almost no candidates.

## Decisions

- [[multi-source-corroboration-sets-task-confidence]] — Confidence comes from independent corroboration, not from a single transcript
- [[meetings-stored-at-department-level-under-sources]] — Meetings live once under sources, not per person
- [[meeting-recording-must-meet-singapore-data-residency]] — No meeting recorder that will not host in Singapore
- [[microsoft-defender-for-endpoint-over-third-party-edr]] — Use Defender for Endpoint under the existing M365 licence
- [[admin-by-request-self-approval-for-delivery-leads]] — Limit Admin By Request self-approval to two delivery leads
- [[monday-com-upgrade-to-pro-tier]] — Upgrade Monday.com to the Pro tier
- [[monday-com-seat-for-every-employee]] — Every employee gets a Monday.com seat
- [[janus-takes-over-gen-production-environment-from-persagy]] — Janus takes the Gen production environment over from Persagy
- [[close-keppel-poc-separately-before-next-proposal]] — Close the current Keppel POC before opening the next proposal
- [[no-preparatory-work-with-steve-gray-until-he-formally-joins]] — No preparatory work with Steve Gray until he formally joins
- [[keppel-as-white-label-technology-partner]] — Keppel fronts its own platform powered by Janus
- [[prioritise-overseas-markets-over-uae]] — Let overseas markets drive the business, not the UAE
- [[joyce-leads-singapore-proposal]] — Joyce Woo leads the Singapore proposal

## Action items

- [ ] @bonaventure-wong Approve the eight-laptop invoice from the BNI vendor in Slack (due: 2026-07-20; raised by @andrey-timokhov)
  - Why: The fleet is down to one spare and the vendor is holding eight laptops against payment, so a failure or a new joiner blocks immediately.
  - Definition of done: Invoice approved in Slack, payment released, vendor confirms the eight laptops have shipped.
  - Depends / related: Andrey Timokhov raised it; depends on the BNI laptop vendor and the finance payment run.
  - Owner reasoning: Direct delegation: Andrey raised the invoice, said he had posted it to Slack days earlier, and Bonaventure answered 'Or sign off that if you don't mind' and then 'Let me cheque'. Bonaventure's own daily brief also surfaced it as an item for today.
  - Parent task hint: IT device fleet and procurement
  - Related existing tasks: IT device fleet procurement
  - Dedupe search terms: BNI vendor, eight laptops, invoice approval, device fleet
  - Evidence: Speaker 8: "They're holding them for us on stock, waiting for payment."
- [ ] @andrey-timokhov Add Michael Bruck as a user on the production Monday.com workspace (raised by @michael-bruck; owner confidence: medium)
  - Why: Michael Bruck was never provisioned as a workspace user, so board updates reached Joyce Woo but not him.
  - Definition of done: Michael Bruck is in the workspace user list, joined to the shared boards, and confirms notifications arrive.
  - Depends / related: Depends on the Pro-tier upgrade and on Monday.com workspace admin rights.
  - Owner reasoning: First-person request from Michael Bruck directed at the IT side of the room; Andrey Timokhov owns Monday.com account administration in the same session, so he is the implementing owner even though he did not verbally accept it.
  - Parent task hint: Monday.com rollout and provisioning
  - Related existing tasks: Monday.com rollout
  - Dedupe search terms: Monday.com, Michael Bruck, workspace user, board access
  - Evidence: Speaker 1: "Oh, that's why they didn't add me as a user."
- [ ] @andrey-timokhov Submit the Monday.com Pro upgrade cost request to Ann Greed with a per-user price screenshot (raised by @bonaventure-wong)
  - Why: The Pro upgrade is approved but blocked until the corporate card limit covers the higher recurring cost; finance needs the price evidence.
  - Definition of done: Request with price screenshot filed with Ann Greed, card limit raised, Monday.com account on Pro.
  - Depends / related: Depends on Ann Greed and the Airwallex card limit approval; implements the Pro-tier upgrade decision.
  - Owner reasoning: Direct delegation from Bonaventure to the IT presenter, who had just quoted the 14-to-24 price difference and had said 'So we will review the card limits'.
  - Parent task hint: Monday.com rollout and provisioning
  - Related existing tasks: Monday.com rollout
  - Dedupe search terms: Monday.com Pro, card limit, Ann Greed, per-user price
  - Evidence: Speaker 8: "So we will review the card limits."
- [ ] @andrey-timokhov Buy a MacBook direct from Apple to validate Intune and Admin By Request on macOS (raised by @bonaventure-wong)
  - Why: IT has never had a Mac, so Intune enrolment and the Admin By Request agent are unverified on macOS; the machine likely goes to the new AI developer.
  - Definition of done: MacBook purchased from Apple, enrolled in Intune, Admin By Request elevation tested, configuration agreed with Michael Bruck.
  - Depends / related: Depends on a one-time Airwallex card and on Michael Bruck for the developer configuration.
  - Owner reasoning: First-person proposal by Andrey, immediately authorised by Bonaventure with 'Just do a request for a one time card', and Andrey then committed to finalising the configuration with Michael.
  - Parent task hint: Admin By Request pilot
  - Related existing tasks: Admin By Request pilot, IT device fleet procurement
  - Dedupe search terms: MacBook, Intune, Admin By Request, macOS enrolment
  - Evidence: Speaker 8: "I think we need one to set everything up to configure intune management and all the stuff"
- [ ] @andrey-timokhov Confirm Admin By Request pricing above the free 25-endpoint tier (due: 2026-07-21)
  - Why: The pilot is free under 25 endpoints but headcount growth will cross that line and the vendor publishes no pricing.
  - Definition of done: Per-endpoint price above 25 endpoints recorded in writing and compared against the projected headcount.
  - Depends / related: Depends on the Admin By Request vendor call and on the headcount plan.
  - Owner reasoning: First-person commitment: Andrey stated he already has the vendor call booked for the following day.
  - Parent task hint: Admin By Request pilot
  - Related existing tasks: Admin By Request pilot
  - Dedupe search terms: Admin By Request, endpoint pricing, 25 endpoints, privileged access
  - Evidence: Speaker 8: "So the tool is free for 25 endpoints."
- [ ] @andrey-timokhov Add Andrew Soane to the Cosmic card usage list (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Cosmic sits in Andrew Soane's marketing budget but the card was opened without limits by the CEO, so spend is not attributed or constrained.
  - Definition of done: Andrew Soane is an authorised user on the Cosmic card in Airwallex and the vendor resolves on transactions.
  - Depends / related: Depends on Andrew Soane and on Airwallex card administration; related to the Cosmic JS vendor record.
  - Owner reasoning: Direct delegation from Bonaventure to the IT presenter who had just said he had added the card to the platform and created the vendor accounts; Andrew Soane is the budget holder, not the executor.
  - Parent task hint: Airwallex corporate card rollout
  - Related existing tasks: Airwallex corporate card rollout
  - Dedupe search terms: Cosmic, Airwallex card, Andrew Soane, marketing budget
  - Evidence: Speaker 8: "Actually the first transaction for Cosmic already went down so now we can see the vendor's name in there"
- [ ] @ann-greed Issue the three outstanding Airwallex virtual card requests (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Four card requests were created for separate SaaS services and three are still outstanding, leaving subscriptions without dedicated cards.
  - Definition of done: All four requested virtual cards issued in Airwallex and mapped to their vendors.
  - Depends / related: Andrey Timokhov raised the requests; depends on the Airwallex approval workflow.
  - Owner reasoning: Direct delegation by Bonaventure, who said he had personally handled only the Cosmic card and that Ann could do the remainder; Ann was not present, so the assignment is second-hand.
  - Parent task hint: Airwallex corporate card rollout
  - Related existing tasks: Airwallex corporate card rollout
  - Dedupe search terms: Airwallex, virtual card request, SaaS subscriptions, Ann Greed
  - Evidence: Speaker 8: "I actually requested for four cars for. For every other."
- [ ] @dhyey-m Secure the Google Meet room licence through a UAE reseller (due: 2026-07-21; raised by @andrey-timokhov; owner confidence: medium)
  - Why: Regional distribution contracts block direct purchase from Google, and without the licence the Logitech room kit cannot be tested at full function.
  - Definition of done: Google Meet room licence purchased and applied; Logitech room system verified working end to end.
  - Depends / related: Depends on the UAE Google resellers and the Logitech equipment vendor, whose IT contact is on medical leave.
  - Owner reasoning: Speaker 9 reports first-person on the reseller conversations and is inferred to be Dhyey Mehta from the parallel IT review attendee list; the attribution is not labelled by Fireflies.
  - Parent task hint: Dubai meeting room AV setup
  - Related existing tasks: Meeting room AV setup
  - Dedupe search terms: Logitech, Google Meet licence, UAE reseller, meeting room
  - Evidence: Speaker 9: "We have to go through resellers."
- [ ] @IT and delivery teams Write a customer-side onboarding and connectivity checklist for POC delivery (raised by @bonaventure-wong; owner confidence: low)
  - Why: Keppel PLC onboarding is the one engagement where Janus is on the customer side; the requirements need capturing once so they are not rediscovered on site.
  - Definition of done: A written customer-side onboarding checklist covering network, access and device requirements, used at least once on the Keppel rollout.
  - Depends / related: Owner unresolved between IT/Operations and delivery. Depends on John Austin's view of the connectivity model and on the Keppel POC timeline.
  - Owner reasoning: Bonaventure addressed the room rather than a named person, and the work spans IT/Operations and the delivery team. No individual accepted it, and he separately said the device and network model would be checked with the CTO, so ownership is unresolved and this should not be assigned in Monday without a human decision.
  - Parent task hint: Keppel POC delivery
  - Related existing tasks: Keppel POC delivery, POC connectivity model
  - Dedupe search terms: onboarding checklist, customer network, POC connectivity, Keppel rollout
  - Evidence: Speaker 2: "Maybe we shouldn't be on that network."
- [ ] @bonaventure-wong Return the Keppel NDA with feedback by end of month (due: 2026-07-31)
  - Why: The NDA gates the next Keppel proposal and the post-closure working session; nothing beyond the current engagement can be scoped until it is executed.
  - Definition of done: NDA feedback returned to Keppel, 24-hour response window closed, document executed.
  - Depends / related: Depends on Sammy at Keppel sending the POC closure email; related to the Keppel POC closure.
  - Owner reasoning: First-person commitment: Bonaventure said he would get the NDA finished and send the reply back, and that the feedback still sitting with him is what is holding it.
  - Parent task hint: Keppel POC closure
  - Related existing tasks: Keppel POC closure, Keppel NDA
  - Dedupe search terms: Keppel NDA, POC closure, next proposal, working session
  - Evidence: Speaker 2: "But we get that done by the end of the month we should start have a work."
- [ ] @rosa-wu Align with John Austin on building a test environment between developers and production
  - Why: No test environment exists, so every change deploys straight into the production environment Janus is taking over from Persagy.
  - Definition of done: Test environment specification agreed with John Austin, build plan scheduled, deployments no longer going straight to production.
  - Depends / related: Depends on John Austin and on the Gen production environment takeover; part of phase one of the reliability plan.
  - Owner reasoning: First-person commitment by Rosa while presenting phase one of the operations and reliability plan.
  - Parent task hint: Operations and reliability plan phase one
  - Related existing tasks: Operations and reliability plan phase one, Gen production environment takeover
  - Dedupe search terms: test environment, production deployment, John Austin, Gen environment
  - Evidence: Speaker 6: "We need a test environment. Now we don't have."
- [ ] @rosa-wu Finalise the delivery-process document set with Emma McCall this week (due: 2026-07-24)
  - Why: The certification curriculum cannot be built until the delivery process is documented and clean; earlier versions carried untranslatable garbage from the Chinese source.
  - Definition of done: Delivery-process document set closed, version-marked as the clean baseline and handed to the certification workstream.
  - Depends / related: Depends on Emma McCall and on the manual clean-up of the Chinese-source versions.
  - Owner reasoning: First-person commitment by Rosa, who has been working with Emma McCall daily on the document set and rewrote the current version herself.
  - Parent task hint: Certification programme
  - Related existing tasks: Global project delivery standardisation, Certification programme
  - Dedupe search terms: delivery process documents, Emma McCall, international process, clean baseline
  - Evidence: Speaker 6: "So after this week the documents here is ready"
- [ ] @rosa-wu Build the role-based certification curriculum with Emma McCall (due: 2026-08-03)
  - Why: Internal certification is intended as a sellable service and as a competence-transfer proof point inside the Keppel POC, which requires a curriculum per role and level.
  - Definition of done: Curriculum mapping each role to required courses at each certification level, with a defined assessment and certification method.
  - Depends / related: Depends on Emma McCall and on the finalised delivery-process documents; feeds the Keppel POC narrative.
  - Owner reasoning: First-person commitment by Rosa, who named the next two weeks as her own workstream with Emma and said she would finalise it before going on holiday.
  - Parent task hint: Certification programme
  - Related existing tasks: Certification programme, Learning tracks certification programme
  - Dedupe search terms: certification curriculum, role levels, Emma McCall, expert familiarity awareness
  - Evidence: Speaker 6: "next week I will work with Emma on the certification"
- [ ] @rosa-wu Document the clean-up method used on the Chinese-source knowledge base versions (raised by @bonaventure-wong)
  - Why: Machine translation made the original Chinese documents worse and the cleaning judgement is tacit, so the next version will regress without a documented method.
  - Definition of done: A written, repeatable clean-up procedure stored alongside the document set, explaining how a clean version is identified and validated.
  - Depends / related: Depends on Emma McCall and the delivery-process document set; supports the confidence rating on that content.
  - Owner reasoning: Direct delegation: Bonaventure asked Rosa specifically, immediately after she explained that she and the team had decided to clean the versions by hand rather than with the AI.
  - Parent task hint: Certification programme
  - Related existing tasks: Global project delivery standardisation, Knowledge base quality
  - Dedupe search terms: Chinese source versions, document clean-up, translation garbage, knowledge base quality
  - Evidence: Speaker 6: "We found that there are some garbage inside different versions and some Chinese versions."
- [ ] @Matthew (recruiter) and HR Diagnose why the Dubai recruitment funnel is producing almost no candidates (raised by @bonaventure-wong; owner confidence: low)
  - Why: No meaningful candidate flow for months while the tech team is meant to be built this quarter; the CEO wants a cause, not a symptom.
  - Definition of done: Written diagnosis naming whether job descriptions, channels or market depth is the binding constraint, plus a corrected sourcing plan and target markets.
  - Depends / related: Owner ambiguous between the external recruiter referred to as Matthew and internal HR. Related to the hiring plan for the quarter.
  - Owner reasoning: Bonaventure named 'Matthew and HR' collectively. Several people named Matthew appear across Janus records and the transcript never disambiguates which one owns recruiting, and no HR representative was in the room, so this must not be auto-assigned in Monday.
  - Parent task hint: Janus Digital hiring plan
  - Related existing tasks: Singapore hiring, Janus Digital hiring plan
  - Dedupe search terms: recruitment funnel, candidate pipeline, job descriptions, sourcing channels, Dubai hiring
  - Evidence: Speaker 2: "Yeah but it's Matthew and HR to figure out how we're getting the talent pool."

## 🎯 This week

- @bonaventure-wong Hold the call with John Austin to cover the four-phase operations and reliability plan, cloud hardening for Singapore and the POC connectivity model, since the plan has been shared with him and he has not replied.
- @bonaventure-wong Hold the call with Steve Gray about his resignation timing and move, while keeping him out of any Keppel or platform work until he formally joins.
- @rosa-wu Complete the Keppel POC close-out pack, including the document set and the evaluation scorecard, within the next two weeks.
- @bonaventure-wong Use the absence of weekly updates in a department's knowledge base as the signal that Fireflies is not being used there, and follow up with the department head.
- @team Take action items straight from the vault digest into Monday.com rather than re-deriving them, now that each meeting note already carries decisions, directions and action items. (raised by @jehad-altoutou)

## 🏔️ Long horizon

- Build a Janus-owned meeting recording and speaker-identification layer instead of depending on a commercial recorder, so attribution stops being a low-confidence signal and the data can be hosted where clients require. (owner: @michael-bruck; horizon: quarter)
- Build a common secure platform foundation carrying the enterprise requirements every department system shares (single sign-on, security, governance, compliance), on which functional department systems of record are vibe-coded and driven by agents. (owner: @michael-bruck; horizon: quarter)
- Replace Monday.com with a Janus-owned dashboard once the knowledge base reliably generates tasks, with the interface being conversation through Slack rather than a vendor UI. (owner: @bonaventure-wong)
- Rebuild Xero from the ground up on an open-source immutable ledger, on the view that an immutable ledger sits at the bottom of every accounting system and the surrounding SaaS UI is bloat. (owner: @michael-bruck; horizon: year)
- Deliver the four-phase Dubai operations and reliability programme: environment takeover, then backup, centralised monitoring and disaster recovery, then an AI monitoring layer, then automated multi-region deployment so one global team replaces per-region maintenance. (owner: @rosa-wu; horizon: quarter)
- Productise internal certification and training as a sellable service for portfolio companies and clients, using the ingested knowledge base to certify that people actually understand the systems they operate. (owner: @rosa-wu; horizon: quarter)
- Move Janus from outsider to inside Keppel's inner circle by making Keppel's CEO the most important CEO there, starting with a four-way meeting involving Joyce Woo and Brian in August or September. (owner: @bonaventure-wong; horizon: quarter)
- Build the Janus tech team this quarter regardless of UAE market recovery, and reach overseas markets through globally investing asset owners such as Mubadala and PIF rather than waiting for local demand. (owner: @bonaventure-wong; horizon: quarter)

## Findings

- Re-running the enrolment on release 2.2 (up from 0.6) took Bonaventure Wong's vault from roughly 224 errors, 807 warnings and 10 orphans to zero, and self-healing now applies fixes on the employee machine whenever a release ships rather than requiring manual repair of each employee repository. (stated by @jehad-altoutou)
- A quality-assurance layer now sits over the ten or eleven parsing agents: it reads the accumulated history around each new meeting, checks whether decisions or tasks have changed, and re-queues work whose confidence score is too low. (stated by @jehad-altoutou; confidence: medium)
- Fireflies binds every person physically present in a meeting room to the room's Google account, so three separate people in the Dubai room were all recorded as the single identity JDGCR01 and cannot be separated afterwards. (stated by @michael-bruck)
- Microsoft Defender for Endpoint was already covered by the existing M365 licence, and enabling it added behavioural detection, a single console across every machine, alerting and weekly automated reviews at no additional cost over plain Defender Antivirus. (stated by @andrey-timokhov)
- The 240-minute recording ran unbroken from the Prime Radiant working session through roughly seventy minutes of private restaurant conversation covering family, health, personal finances and immigration, and then back into two internal business reviews. (stated by @bonaventure-wong)
- Commercial recording tools cannot solve in-room speaker identification because they identify by logged-in account, an assumption inherited from the period when everyone joined separately, and voice prints are treated as personally identifiable information. (stated by @michael-bruck)
- The knowledge base is around 789 MB, most of it immutable raw source files that never change, with derived knowledge layered on top so any claim can be traced back to its original source. (stated by @michael-bruck; confidence: medium)
- Admin By Request checks every elevation request against more than twenty antivirus engines and a file-reputation database before it reaches IT, is free up to 25 endpoints, and logs every action taken. (stated by @andrey-timokhov)
- Bonaventure Wong rejected the proposed ratio of one spare laptop per six or seven machines as a weak procurement metric, and redirected device planning to fully loaded cost per person and cash flow timing, noting that hiring decisions are now made on a fully loaded basis. (stated by @bonaventure-wong; confidence: medium)
- Microsoft runs external licence spot-checks with penalties for mismatches, a precedent Bonaventure Wong saw at Morgan Stanley where every laptop licence had to map to the correct named person. (stated by @bonaventure-wong; confidence: medium)
- UAE regional distribution contracts prevent Janus from buying Google Workspace and Meet licences directly, forcing purchase through resellers who add margin and delay; two resellers have been engaged and one has not responded because its IT contact is on medical leave. (stated by @dhyey-m; confidence: medium)
- There is no test environment between the developers and production, so every change is deployed directly into the production environment Janus is taking over from Persagy. (stated by @rosa-wu)
- A newly started infrastructure engineer audited AWS on his first day and found idle Brick-source resources that could not be removed but were still being billed; after a two-day internal review AWS agreed to set them aside and stop charging, recovering more than his salary. (stated by @euclid-wong)
- The delivery-process documents had to be cleaned by hand because the original Chinese source packed everything into single entries and machine translation made the output worse rather than better. (stated by @rosa-wu)
- Bonaventure Wong's automated daily brief runs at five in the morning across Gmail, Calendar, Fireflies, Slack and Drive and lands on his reMarkable; he moved the schedules off Fable onto Claude to control token spend, and said the brief removed any need for an executive assistant. (stated by @bonaventure-wong; confidence: medium)
- The Dubai talent pool for the specific roles Janus needs is judged very limited, with almost no candidates surfaced for months and typical notice periods of a month, which is why Bonaventure Wong suggested looking at London rather than assuming the constraint is local. (stated by @bonaventure-wong; confidence: medium)

## Open questions

- Should the Dubai meeting rooms keep their own Fireflies and Google accounts, or should every recording run under the account of the person who scheduled the meeting? (raised by @michael-bruck)
- How does Janus decouple the knowledge layer from China contractually, legally and commercially, now that Persagy want Janus to be the brain and themselves only the hands? (raised by @bonaventure-wong)
- Are the group's software licences transferable to the sister entities in each market, and is Janus permitted to buy centrally and on-sell them as a service? (raised by @bonaventure-wong)
- Should Janus join client networks for POC delivery at all, or use dedicated higher-specification POC laptops on mobile data that rotate between engagements? (raised by @bonaventure-wong)
- Does separating the development infrastructure from the business network require Janus to leave its current Dubai premises, or can it be achieved with VLANs on a shared network? (raised by @bonaventure-wong)
- What does Janus earn on the introductions and retrofit work it generates for Keppel? (raised by @bonaventure-wong)

## Blockers

- The Google Meet room licence cannot be purchased because UAE distribution contracts force the sale through resellers, and neither engaged reseller has confirmed, so the Logitech room hardware cannot be tested at full function. (blocks: [[it-ops]]; owner: @dhyey-m)
- Eight laptops are held on stock by the vendor pending payment while only one spare machine remains in the fleet, so device provisioning is blocked on Bonaventure Wong's invoice approval. (owner: @bonaventure-wong)
- Michael Bruck has no user account on the production Monday.com workspace, so he receives none of the board notifications and cannot validate the rollout he is pushing for. (blocks: [[michael-bruck]]; owner: @andrey-timokhov)
- The operations and reliability plan has been shared with John Austin in detail but he has not replied, so phase one sequencing and the test environment design are waiting on him. (blocks: [[persagy-janus-transition]]; owner: @jono-austin)
- No test environment exists between the developers and production, so every change on the environment being taken over from Persagy goes straight into production. (blocks: [[persagy-janus-transition]]; owner: @rosa-wu)
- Hiring in Dubai is blocked by an effectively empty candidate pipeline, with no meaningful flow of candidates over recent months. (blocks: [[janus-digital-hiring-plan]])

## Tool mentions

- [[fireflies]] — central to the meeting as the source of the speaker-attribution defect and as a data-residency risk
- [[monday-com]] — rollout, Pro-tier upgrade for privacy and a seat for every employee
- [[microsoft-defender-for-endpoint]] — enabled under the existing M365 licence for behavioural detection and single-console reporting
- [[admin-by-request]] — privileged-access pilot replacing rotating local-admin passwords
- [[intune]] — to be configured on a MacBook to validate macOS device management
- [[airwallex]] — corporate cards per SaaS vendor, with Cosmic as the first transaction resolving correctly
- [[claude]] — the interaction layer over the knowledge base, and the model the CEO moved his scheduled jobs onto
- [[obsidian]] — the visual layer over the vault, with the CEO arguing it is a display not the interface
- [[otter-ai]] — revisited as a transcription alternative, credited as the original and strong at voice recognition
- [[granola]] — named as the recorder Michael Bruck uses personally for his own work
- [[xero]] — targeted for a ground-up rebuild on an open-source immutable ledger
- [[aws]] — the environment being taken over from Persagy, and the source of a billing write-off after an audit
- [[unreal-engine]] — used as the analogy for Janus as the engine behind a partner's front end, and connected to BIM via the IFC format
- [[salesforce]] — cited as the worked example of a decision page, having been dropped as the CRM
- [[logitech]] — room hardware blocked on a Google Meet licence that resellers have not supplied
- [[cosmic-js]] — headless CMS subscription put on an Airwallex card against the marketing budget
- [[microsoft-365]] — the licence bundle found to already cover Defender for Endpoint

## Topics

- prime radiant enrolment
- speaker attribution
- knowledge confidence rating
- endpoint security
- privileged access
- device procurement
- monday-com rollout
- keppel poc closure
- production environment takeover
- certification curriculum

## Also in the second recording

_Added by janus-brain from the other page "P to J Transition CEO weekly meeting" of this meeting, merged into this page on 12 Dec 2026._

- **Decisions:** [[no-work-with-steve-until-he-formally-joins|Give Steve no work until he has resigned and formally joined]]
- **Longer horizon:** Use the joint venture with Keppel as the vehicle that carries this engine model into every buyer type - brand equities, real estate funds, operators and brand owners - and scale with a top-tier partner to earn reference rights for Janus. (owner: @bonaventure-wong; horizon: quarter)
- **Finding:** The technical detail Janus shares with a client is what drives their perception of breach and risk; the CEO position is that clients should be sold on outcome, because explaining how the model works is itself complex and does not help the buyer. (confidence: medium)

## Related

- Project: [[prime-radiant]] — the opening session was a walkthrough of the vault, its confidence model and the new digest sections
- Project: [[keppel-poc]] — POC closure, evaluation scorecard, NDA and the next proposal were discussed at length
- Project: [[persagy-janus-transition]] — the four-phase plan to take the Gen production environment over from Persagy
- Project: [[certification-programme]] — delivery-process documents closing this week and a role-based curriculum over the following two weeks
- Project: [[aws-migration]] — idle Brick-source resources found billing in the inherited AWS account and written off
- Project: [[group-entity-restructuring]] — licence transferability to sister entities raised as an audit exposure
- Project: [[janus-digital-hiring-plan]] — empty Dubai candidate pipeline and the decision to build the tech team this quarter
- Project: [[dubai-office-lease-exit]] — network segregation was tied to whether Janus stays in the current premises
- Vendor: [[fireflies]] — speaker attribution defect and Singapore data residency requirement discussed at length
- Vendor: [[monday-com]] — Pro-tier upgrade approved and a seat agreed for every employee
- Vendor: [[airwallex]] — corporate card issuance for SaaS vendors and the card cycle timing
- Vendor: [[keppel]] — white-label technology partner positioning and POC closure
- Vendor: [[persagy]] — production environment and app days being taken over from them
- Person: [[joyce-woo]] — to own the Keppel relationship build and to lead the Singapore proposal
- Person: [[jono-austin]] — CTO, to lead cloud hardening and the test environment, and has not yet replied to the reliability plan
- Person: [[steve-grey]] — joining from California, to receive no preparatory work until he formally resigns and joins
- Person: [[emma-mccall]] — co-owns the delivery-process documents and the certification curriculum
- Person: [[ann-greed]] — owns the three outstanding Airwallex card requests and the card limit increase
- Person: [[andrew-soane]] — to be added to the Cosmic card usage list, and cited as moving from Mailchimp to an agent-driven stack
- Person: [[lysander-liu]] — named with Rosa Wu as an Admin By Request self-approval delegate for client-site travel
- Person: [[henry-m]] — the new infrastructure engineer who found the idle AWS resources being billed
- Person: [[brian-keppel]] — target of the planned four-way Keppel meeting alongside Joyce Woo
- Person: [[sammy-keppel]] — to send the POC closure email confirming the extension to the next building
- Person: [[theresa-wong]] — visa paperwork forwarded to her during the session
- Person: [[dr-jiang]] — wants Janus to be the brain and Persagy only the hands
- Person: [[matthew]] — named with HR as owner of diagnosing the empty Dubai recruitment funnel

## Related meetings

- related: [[2026-07-20-it-ops-security-device-fleet-monday-upgrade]] — this room-account recording contains the same IT/Operations review session covering Defender for Endpoint, Admin By Request, the laptop invoice and the Monday.com upgrade
- related: [[2026-07-20-p-to-j-transition-ceo-weekly]] — this recording contains the same Persagy-to-Janus CEO weekly covering the reliability plan, the AWS audit, certification with Emma McCall and the recruitment pipeline
- related: [[2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]] — this recording contains the same Keppel engine-positioning discussion covering POC closure, the NDA and Steve Gray's onboarding
- related: [[2026-07-20-townhall-data-as-capital-ai-native-definition]] — same-day company townhall covering the Monday.com rollout wired to Prime Radiant and the Keppel NDA, both of which are carried forward in this session

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KXZ8ZR4KTJF4V0QGYHG5GHFB)

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- Speaker 1: not confirmed by the transcript (inferred surname 'bruck' is never said in the transcript); candidates: `michael-bickford`, `michael-bidford`, `michael-bigfoot`, `michael-bruck`, `michael-dxb-office`, `michael-long`, `michael-ray-gray`, `michael-redrey`, `michael-riadi`, `michael-riady`, `michael-riyadi`, `michael-yadi`.
- Speaker 5: not confirmed by the transcript (inferred surname 'altoutou' is never said in the transcript); candidates: `jehad-altoutou`.
- Speaker 8: not confirmed by the transcript (inferred surname 'timokhov' is never said in the transcript); candidates: `andrey-timokhov`.
- Speaker 9: not confirmed by the transcript (inferred surname 'mehta' is never said in the transcript); candidates: `dhyey-m`.
- Speaker 6: not confirmed by the transcript (inferred surname 'wu' is never said in the transcript); candidates: `rosa`, `rosa-wu`.
