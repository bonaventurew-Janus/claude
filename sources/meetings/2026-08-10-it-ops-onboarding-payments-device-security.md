---
type: source
source_type: meeting
title: "IT Ops Onboarding, Payments and Device Security"
slug: 2026-08-10-it-ops-onboarding-payments-device-security
created: 2026-08-10
captured_by: bonaventure-wong
attendees: [bonaventure-wong, euclid-wong, andrey-timokhov, jdg-cr02-dxb-office]
duration_min: 25
fireflies_id: 01KZNHRQG1VSDQR6F71G39EZG4
audience: department
departments: [it-ops, office-of-ceo]
dept_scope: [it-ops, office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-15T08:27:52Z"
parser_version: 5
summary: "Bonaventure ran his standing IT/Operations check-in with Euclid Wong and the Dubai office IT staff (joined via the shared jdg-cr02 room account) shortly after losing access to his phone, which had cascaded into losing his banking OTP and therefore his ability to top up the company account"
topics: [onboarding, access provisioning, payment approvals, m365 licensing, device security, remote wipe, byod policy, reporting line]
decisions: [provision-steve-gray-ahead-of-september-start]
action_items_count: 6
confidence_overall: medium
original_title: IT  Meeting
people_review: pending
---

# IT Ops Onboarding, Payments and Device Security

**Date:** 2026-08-10
**Attendees:** [[bonaventure-wong]], [[euclid-wong]], [[andrey-timokhov]], [[jdg-cr02-dxb-office]]
**Duration:** 25 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KZNHRQG1VSDQR6F71G39EZG4)

---

## Summary

Bonaventure ran his standing IT/Operations check-in with Euclid Wong and the Dubai office IT staff (joined via the shared jdg-cr02 room account) shortly after losing access to his phone, which had cascaded into losing his banking OTP and therefore his ability to top up the company account. Onboarding dominated the first half: Peter's kit and accounts are fully prepared but held until Michael confirms his contract is signed, and Bonaventure overruled the plan to wait for Steve Gray's 1 September start date, directing IT to have him provisioned by Friday 14 August so he is operational on Monday 17 August, two weeks early, so that his work stops accumulating on his own AWS and platform and can be captured on company-controlled, compliant infrastructure with Rosa alongside him. On payments, the backlog is blocked on the bank access problem; the M365 monthly licences expiring Saturday were named the critical item, and Bonaventure committed to clearing everything by end of week and asked whether the fixed monthly M365 charge can be converted into a standing recurring payment rather than a monthly approval cycle. A credit-card creation request submitted on 23 July never reached his approval queue and had to be resubmitted live on the call, with Ann named as the stalled approval step. The meeting closed on device security: IT confirmed laptops can be wiped remotely once online but mobile devices only support a corporate-data delete command that Bonaventure's offline phone never received, and he asked for an HR-backed policy covering device location/lock features, backups, BYOD crossover phones and the legal constraints on carrying devices into certain countries. Separately, Bonaventure and Euclid noted the IT team is expected to report to John Austin as CTO from September once the appointment is confirmed after the Singapore meeting.

## Decisions

- [[provision-steve-gray-ahead-of-september-start]] — Provision Steve Gray two weeks before his 1 September start

## Action items

- [ ] @euclid-wong Provision Steve Gray's accounts and access by Friday 14 August (due: 2026-08-14; raised by @bonaventure-wong; owner confidence: medium)
  - Why: Steve Gray is already producing work on his own AWS and personal platform; until he is on company systems that output is neither captured nor compliant. Both Bonaventure and Michael are back on the 17th, so the handover window opens then.
  - Definition of done: Steve Gray can log into company Slack and agreed tooling on his laptop on Monday 17 August, with the granted tool list recorded by IT.
  - Depends / related: Depends on Steve Gray's signed contract, Michael Bruck confirming the arrival plan, and Rosa Wu being available to sit with him. Decided in the 2026-08-10 IT meeting, ahead of the contractual 1 September start date.
  - Owner reasoning: Bonaventure asked the two IT participants 'Can you guys do that?' rather than naming one person. Euclid is the IT/Operations lead and answered the provisioning question directly ('we have to just give him the access to on his own laptop'), so he is the accountable owner; the Dubai office staffer will likely execute.
  - Parent task hint: Steve Gray onboarding
  - Dedupe search terms: Steve Gray, onboarding, access provisioning, laptop
  - Evidence: Bonaventure Wong: So Friday and then on Monday 17th he should be all up and running.
- [ ] @euclid-wong Confirm Steve Gray's arrival and onboarding plan with Michael Bruck (due: 2026-08-14; raised by @bonaventure-wong; owner confidence: medium)
  - Why: Whether Steve is in Dubai or remote changes the hardware, network access and desk setup IT must prepare; IT had already received a related request from Michael.
  - Definition of done: Michael has confirmed whether Steve Gray is arriving in Dubai and on what date, and the provisioning plan reflects it.
  - Depends / related: Depends on Michael Bruck, who is reported away for about two weeks. Sub-item of Steve Gray onboarding.
  - Owner reasoning: Direct delegation from Bonaventure to the IT side of the call; Euclid acknowledged with 'Okay' immediately after, so he is treated as the owner, though the Dubai staffer had raised the underlying question.
  - Parent task hint: Steve Gray onboarding
  - Dedupe search terms: Steve Gray, Michael Bruck, arrival, Dubai office
  - Evidence: Bonaventure Wong: Yeah, just check with Mike. What's the plan? Is he flying in then?
- [ ] @IT (Dubai office) Confirm Peter's signed contract with Michael before releasing his prepared kit and accounts (raised by @bonaventure-wong; owner confidence: low)
  - Why: Peter's kit and accounts are already prepared and on hold; releasing them before the contract is executed would give an unsigned party company access.
  - Definition of done: Michael confirms Peter's contract is signed and Peter receives his prepared equipment and accounts.
  - Depends / related: Depends on Michael Bruck and Peter's contract signature. Owner is the Dubai IT staffer recorded under the shared jdg-cr02 room account - confirm identity before assigning.
  - Owner reasoning: Bonaventure gave this instruction in reply to the Dubai office speaker, who is recorded only under the shared jdg-cr02 room account, so the individual owner cannot be attributed from the transcript. Most likely Andrey Timokhov, but this needs confirmation before it is assigned in a task system.
  - Parent task hint: Peter onboarding
  - Dedupe search terms: Peter, contract signature, onboarding hold, equipment handover
  - Evidence: Bonaventure Wong: Coordinate with Mike on signing the contract before. Give him everything.
- [ ] @bonaventure-wong Pay the M365 licence invoice before Saturday's expiry (due: 2026-08-15)
  - Why: The M365 licences are a monthly bank-transfer commitment expiring Saturday; letting them lapse would cut off the core productivity and mail platform.
  - Definition of done: Payment has left the company account and IT confirms the licences did not lapse.
  - Depends / related: Depends on the bank account top-up that was blocked by the lost-phone OTP problem. Part of the pending payment requests backlog raised on 2026-08-10.
  - Owner reasoning: First-person commitment - Bonaventure is the approver and payer on the bank account and answered 'should be able to get it paid' when told of the Saturday deadline.
  - Parent task hint: Pending payment requests backlog
  - Related existing tasks: Pending payment requests backlog
  - Dedupe search terms: M365, Microsoft 365 licences, monthly subscription, bank payment
  - Evidence: jdg-cr02 DXB Office: So the most critical One was the M365 licenses, they expire on Saturday
- [ ] @bonaventure-wong Clear the pending payment-request backlog after topping up the account (due: 2026-08-14)
  - Why: Payments were held because bank access was lost after the phone incident and the remaining balance was reserved in case salaries had to be paid from it; vendors and staff are waiting on several requests plus back payments.
  - Definition of done: Account topped up and every queued payment request, including back payments, approved or explicitly declined.
  - Depends / related: Depends on restored bank access after the phone/OTP incident and on the salary cash reserve. Raised by the Dubai IT staffer on 2026-08-10.
  - Owner reasoning: First-person commitment; Bonaventure is the sole approver on the account and set his own end-of-week deadline.
  - Dedupe search terms: payment requests, account top-up, back payment, vendor payments
  - Evidence: Bonaventure Wong: So give me a few more days. By tomorrow I should be all okay with proceeding.
- [ ] @bonaventure-wong Meet Rosa Wu to get the BIM model assets ready for migration (due: 2026-08-11)
  - Why: The BIM model material and wider prompt library are part of the stack that must move off personal platforms onto company infrastructure before new hires work against it.
  - Definition of done: Bonaventure and Rosa have agreed what BIM assets exist and what state they must be in before porting.
  - Depends / related: Depends on Rosa Wu's availability and on IT deciding where the ported library will live. Sub-item of the library and prompt stack migration.
  - Owner reasoning: First-person commitment by Bonaventure, naming both the counterpart and the timing.
  - Parent task hint: Library and prompt stack migration to company infrastructure
  - Dedupe search terms: BIM model, Rosa Wu, library port, prompt library
  - Evidence: Bonaventure Wong: I was going to talk to Rosa tomorrow to get the BIM model stuff ready.

## 🎯 This week

- @euclid-wong IT works out where the ported prompt and BIM library will be stored, since the whole stack has to move onto company-controlled infrastructure. (raised by @bonaventure-wong)
- @IT and HR Check that every staff member has device location and lock features enabled on their phone and that their device backups are actually running. (raised by @bonaventure-wong)

## 🏔️ Long horizon

- The IT/Operations team is expected to report to John Austin as CTO from September, with Bonaventure moving them under him once the appointment is confirmed after the Singapore meeting. (owner: @bonaventure-wong; horizon: quarter)
- Move the incoming hire's work, the BIM models and the prompt library off personal accounts and personal AWS onto company-controlled, compliant infrastructure. (owner: @bonaventure-wong; horizon: weeks)
- Stand up a formal mobile and endpoint security policy with HR covering device protection, backups, BYOD crossover phones, and the legal limits on carrying company devices into certain countries as the company becomes more valuable. (horizon: quarter)

## Findings

- Losing a physical SIM cost Bonaventure his banking OTP channel and therefore his ability to reach the company bank account and release payments; his conclusion was that the company should standardise on eSIM. (stated by @bonaventure-wong)
- The company can remotely wipe laptops as soon as they reach the internet, but for mobile devices it can only send a command to delete corporate data, and that command was never delivered to Bonaventure's phone because the device stayed offline.
- Several staff have not enabled their phone's find-my/device-protection feature, and some are not aware the feature exists; others do not back up their devices at all. (stated by @bonaventure-wong; confidence: medium)
- The M365 licences are on a monthly commitment payable only by bank transfer, which is why the same amount returns for manual approval every month.
- A credit-card creation request submitted on 23 July never surfaced in Bonaventure's approval queue and appeared to have expired in the workflow, so it had to be resubmitted live during the call. (confidence: medium)
- The incoming hire is currently running his work on his own AWS account and his own platform, so the company neither captures nor controls that output today. (stated by @bonaventure-wong)

## Open questions

- Can the fixed monthly M365 licence charge be set up as a standing recurring bank payment instead of a manual approval every month? (raised by @bonaventure-wong)
- Will John Austin's appointment as CTO be confirmed after the Singapore meeting, and from when exactly does IT/Operations report to him? (raised by @bonaventure-wong)
- Which individual is behind the shared 'jdg-cr02 DXB Office' account that Fireflies records as a speaker in Dubai office meetings?

## Blockers

- All queued payment requests are held because Bonaventure lost bank access after the phone incident and could not top up the company account, while the remaining balance was reserved against the salary run. (owner: @bonaventure-wong)
- The credit-card creation request is sitting at Ann's approval step and has never reached Bonaventure, so the card cannot be issued until she clears it. (owner: @ann-greed)

## Tool mentions

- [[microsoft-365]] — monthly licence renewal expiring Saturday, payable only by bank transfer
- [[google-workspace]] — licence purchase request plus the mobile device management path for corporate-data wipe
- [[slack]] — part of the access set a new joiner needs on day one
- [[aws]] — the incoming hire's personal AWS account holds work that must move to company control
- [[fireflies]] — cited as already cloud-backed when reviewing where company data lives

## Topics

- onboarding
- access provisioning
- payment approvals
- m365 licensing
- device security
- remote wipe
- byod policy
- reporting line

## Related

- Person: [[michael-bruck]] — referenced as 'Mike'/'Michael' - must confirm Peter's contract signature and Steve Gray's arrival plan; reported away for about two weeks
- Person: [[rosa-wu]] — to be met on 11 August about the BIM model assets and to sit with the new hire during onboarding
- Person: [[ann-greed]] — holds the stalled credit-card approval and planned to raise recurring payments with Bonaventure
- Person: [[john-austin]] — incoming CTO the IT team is expected to report to from September, pending confirmation after the Singapore meeting
- Person: [[steve-gray]] — new hire with a signed contract and a 1 September start, to be provisioned early by 14 August
- Person: [[peter]] — new joiner whose equipment and accounts are prepared but held pending contract signature; surname not stated in the transcript
- Vendor: [[microsoft]] — M365 monthly licence commitment and the expiry risk driving the payment
- Vendor: [[google-workspace]] — licence request and the device management platform used for corporate-data wipe
- Vendor: [[aws]] — personal AWS environment holding work that must be migrated to company control

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KZNHRQG1VSDQR6F71G39EZG4)

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- `andrey-timokhov` is on the page, but Fireflies does not list them as a speaker.
- Fireflies lists `jdg-cr02` as a speaker, but the page does not.
