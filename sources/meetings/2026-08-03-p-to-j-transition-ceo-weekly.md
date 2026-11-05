---
type: source
source_type: meeting
title: P to J Transition CEO Weekly — 3 Aug 2026
slug: 2026-08-03-p-to-j-transition-ceo-weekly
created: 2026-08-03
recorded_at: "2026-08-03T12:00:00Z"
captured_by: bonaventure-wong
attendees: [bonaventure-wong, rosa-wu, euclid-wong]
duration_min: 46
fireflies_id: 01KYGEBCR2J6NCVH0TPW1M9G3B
fireflies_url: "https://app.fireflies.ai/view/01KYGEBCR2J6NCVH0TPW1M9G3B"
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:18:14Z"
parser_version: 6
page_layout: 2
summary: "Weekly Persagy-to-Janus transition call, taken by Bonaventure Wong from London (airport/car) with the Dubai office room"
topics: [keppel contract novation, persagy to janus transition, cloud cost optimisation, monitoring and reliability, iso security lockdown, platform and bim ownership, uk and singapore pipeline, training certification]
decisions: [route-keppel-contract-transfer-through-joyce-and-brian, self-built-monitoring-instead-of-aws-cloudwatch, no-upfront-payment-on-cloud-commitment-plans, uk-spend-on-hold-fund-singapore-pocs, steve-owns-customer-facing-platform-and-bim-funnel]
action_items_count: 8
confidence_overall: medium
original_title: P to J Transition CEO weekly meeting
people_review: pending
speaker_resolution: inferred
merged_speaker_ids: [Bonaventure Wong]
people_binding_sha: 8b2737a05edb3938
related: [p-to-j-transition, persagy]
digest_body_sha: 4f8d4a7a84b814eb
---

# P to J Transition CEO Weekly — 3 Aug 2026

**Source:** Fireflies recording, 46 minutes, with [[bonaventure-wong|Bonaventure Wong]], [[rosa-wu|Rosa Wu]] and [[euclid-wong|Euclid Wong]]. Some speakers were identified from the transcript, not from Fireflies labels. Written by janus-brain from the transcript.

## Summary

Weekly Persagy-to-Janus transition call, taken by Bonaventure Wong from London (airport/car) with the Dubai office room. Keppel has flagged that its signed agreement sits with Persagy rather than Janus and has asked how to transfer it; Bonaventure routed this through Joyce Woo to Brian at Keppel rather than escalating to lawyers or to Sammy yet, on the grounds that Keppel must first issue a letter of request setting out its own procedure. The Dubai team reported the infrastructure workstream in three parts: an ISO-aligned security lockdown, a reliability build (there was previously no backup or monitoring), and cost reduction against a roughly US$12,000/month cloud run rate. AWS CloudWatch was switched on for two days, cost US$300 (a ~US$4,500/month run rate) and was cancelled in favour of a self-built monitoring stack wired into Slack; quick wins (~US$2,000/month) plus larger moves (~US$1,400/month) and a savings plan should reach about US$4,000/month saved, but Bonaventure ruled out any upfront-payment commitment and asked that the plan be checked with John first. On the commercial side UK spend is on hold while Singapore PoCs (e.g. Shangri-La) are funded, Wanda is stalled pending a reply and will be chased via a follow-up email and the Morgan Stanley contacts in London, and the training specification is to be finalised this week into Prime Radiant for Emma McCall's review. Bonaventure confirmed Steve owns the whole customer-facing platform (desktop, tablet, mobile) including the BIM onboarding funnel, CRM and customer knowledge base, with Keppel to be used as the reference interface for the front-end rebuild ahead of a 17 August working session when Michael Bruck is back.

## Decisions and directions

- **Route the Keppel contract transfer through Joyce and Brian, not lawyers.** The Keppel request to move its agreement from Persagy to Janus will be handled commercially by Joyce Woo speaking to Brian at Keppel, with Keppel expected to issue a letter of request and state its own procedure before any legal team or Sammy is brought in. See [[route-keppel-contract-transfer-through-joyce-and-brian]].
- **Build monitoring in-house instead of enabling AWS CloudWatch.** AWS CloudWatch monitoring, originally proposed by John, was switched off after a two-day trial and Janus will instead run a self-built monitoring stack with automated Slack alerting. Not fully settled. See [[self-built-monitoring-instead-of-aws-cloudwatch]].
- **No upfront payment on any cloud commitment plan.** Any AWS savings plan Janus takes must be a no-upfront-payment commitment, and the three-year option offering up to ~52% discount is rejected as too long a tie-in. See [[no-upfront-payment-on-cloud-commitment-plans]].
- **Hold UK spend, fund Singapore PoCs.** UK activity is on hold with no money being spent there; discretionary spend goes to Singapore PoCs such as Shangri-La instead. See [[uk-spend-on-hold-fund-singapore-pocs]].
- **Steve owns the whole customer-facing platform and BIM onboarding funnel.** Steve is confirmed as owner of everything customer-facing across desktop, tablet and mobile, including BIM customer onboarding, the CRM funnel and the customer knowledge base, and Keppel will be used as the reference interface for the front-end rebuild. See [[steve-owns-customer-facing-platform-and-bim-funnel]].

## By Tue 4 Aug

- [ ] **Raise the Wanda delay with the Morgan Stanley contacts in London.** Morgan Stanley is a route into the Wanda relationship that does not depend on Wanda answering email directly, so it is the fastest available unblock. Owner: not confirmed. Due Mon 3 Aug.
- [ ] **Confirm with Joyce whether Shangri-La was contacted for the Singapore PoC.** Singapore PoCs are the only funded market right now, so a PoC lead like Shangri-La sitting untouched is a direct loss of the one spend priority. Owner: not confirmed. Due Tue 4 Aug.

## This week

- [ ] **Send a follow-up email to Wanda.** The Wanda engagement is stalled purely on a non-reply, so nothing downstream can move until contact is re-established. Owner: not confirmed. Due Wed 5 Aug.
- Execute the quick-win cloud cost reductions worth roughly US$2,000/month and work through the checklist of larger moves worth a further ~US$1,400/month. Owner: [[rosa-wu|Rosa Wu]].
- Complete the security lockdown work against ISO security notification requirements as one of the three infrastructure workstreams running this week. Owner: [[rosa-wu|Rosa Wu]].
- Extend the monitoring build into a fuller alerting system wired to Slack and review the shared architecture with the infrastructure team this week or next. Owner: [[rosa-wu|Rosa Wu]].
- Keppel's contact is working with her own legal group on how the agreement can be transferred, and is expected to come back with the procedure. Owner: Keppel.

## Longer horizon

- Position Keppel as a partner running a whole building platform that is powered by Janus, with outcome-based elements and per-transaction charging rather than a one-off software sale. Owner: not confirmed. Horizon: quarter.
- Meet Brian and the Keppel team in Singapore between mid and end of August, arranged via Joyce Woo, to open the partnership conversation directly. Owner: not confirmed. Horizon: weeks.
- Open the UK retrofitting market through the largest government housing operator and bring Keppel in as the delivery partner, so Keppel can build real estate as a service while integrating Janus into its offering. Owner: not confirmed. Horizon: quarter.
- Use Emma McCall's training certification as an additional reason for Keppel to choose Janus as its partner. Owner: [[emma-mccall|Emma McCall]]. Horizon: weeks.
- Build a single customer funnel from the platform interfaces into CRM and the customer knowledge base, able to carry engagements from one asset up to 500 assets. Horizon: quarter.

## Context

- Keppel's existing agreement was signed with Persagy, not Janus, and Keppel itself raised the need to transfer it; Keppel's own legal group must define the transfer mechanism. (Rosa Wu)
- Enabling AWS CloudWatch cost US$300 in two days, projecting to roughly US$4,500/month against a total cloud spend of about US$12,000/month, so it was switched off after the trial. (Rosa Wu)
- The cloud/internet environment runs at roughly US$12,000 per month, with an identified path to saving up to about US$4,000 per month across quick wins, larger moves and a commitment plan. (Rosa Wu)
- **Before this workstream there was no backup and no monitoring on the infrastructure.** Reliability is now being built alongside an ISO-aligned security lockdown. (Rosa Wu)
- AWS savings plans reach a maximum discount of about 52% only on a three-year commitment, which was judged too long a tie-in for Janus. (Rosa Wu)
- The UK government housing operator Bonaventure is meeting has over 700,000 properties and close to a million including armed forces housing and facilities, and is looking for retrofitting. (speaker not confirmed, not certain)
- **Blocked: The Wanda engagement is stalled because Wanda has not replied to Bonaventure's email.** Blocks [[wanda]]. Owner: not confirmed.
- **Blocked.** The Keppel contract transfer cannot proceed until Keppel's own legal group states the procedure for moving the agreement off Persagy. Blocks [[keppel]].
- **Blocked.** The substantive second update to Wanda is waiting on Andrew Soane finishing the private equity white paper. Blocks [[wanda]]. Owner: [[andrew-soane|Andrew Soane]].

## Open questions

- What procedure will Keppel's legal group require to transfer the existing agreement from Persagy to Janus, and will Janus accept it? (Rosa Wu)
- Which AWS commitment term and coverage level should Janus take, given that upfront payment and the three-year term are both ruled out? (speaker not confirmed)

## External / other-department follow-ups

- [ ] **Coordinate Keppel contract transfer request with Joyce Woo.** Keppel's contract counterparty is still Persagy, so revenue and delivery obligations for a key account sit on the wrong entity until the transfer is executed. Owner: [[rosa-wu|Rosa Wu]] (not certain).
- [ ] **Finalise training specification and load it into Prime Radiant for Emma's review.** Emma McCall is filming over the next two weeks and cannot finalise the training material until the specification is reviewable in Prime Radiant, and the training certification is being positioned as a differentiator in the Keppel partnership. Owner: [[rosa-wu|Rosa Wu]] (not certain). Due Fri 7 Aug.
- [ ] **Validate a no-upfront AWS savings plan option with John before committing.** The savings plan is the largest single lever in a cost programme targeting roughly US$4,000/month of savings, but the deepest discount (~52%) is a three-year tie-in that Bonaventure rejected. Owner: [[rosa-wu|Rosa Wu]] (not certain).
- [ ] **Package platform features, Persagy libraries and white papers for Steve's 17 August session.** Steve is being stood up on 17 August to scope how Janus builds BIM from his side, and he needs to know what libraries and platform assets already exist from the Persagy inheritance before he designs anything. Owner: [[rosa-wu|Rosa Wu]] (not certain). Due Mon 17 Aug.
- [ ] **Finish the private equity white paper for the Wanda follow-up.** The white paper is the content Bonaventure intends to use as the second, substantive touch with Wanda, so the follow-up sequence is gated on it. Owner: [[andrew-soane|Andrew Soane]] (not certain).

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01KYGEBCR2J6NCVH0TPW1M9G3B).

## Related

- Project: [[p-to-j-transition]] — the recurring Persagy-to-Janus transition weekly this meeting belongs to
- Project: [[prime-radiant]] — target store for the finalised training specification
- Project: [[keppel-key-account]] — contract novation, partnership model and reference UI all centre on Keppel
- Project: [[uk-market-entry]] — UK spend paused; government housing retrofit opportunity discussed
- Project: [[singapore-poc-programme]] — Singapore PoCs named as the funded spend priority
- Project: [[certification-programme]] — training specification and Emma's certification positioned as a Keppel differentiator
- Project: [[ai-native-infrastructure]] — security, reliability and cost workstreams reported in full
- Project: [[bim-productisation]] — Steve's 17 August BIM mini-project and platform ownership
- Vendor: [[keppel]] — contract transfer request and partnership strategy, roughly half the meeting
- Vendor: [[persagy]] — legacy counterparty on the Keppel agreement and source of the inherited libraries
- Vendor: [[aws]] — cloud cost base, CloudWatch cancellation and savings-plan terms
- Vendor: [[shangri-la]] — named as the Singapore PoC to make happen
- Vendor: [[wanda]] — stalled engagement pending email reply and white paper
- Vendor: [[fairfax]] — UK investment being closed
- Vendor: [[round-hill-capital]] — Chief Investment Officer meeting on Thursday
- Person: [[joyce-woo]] — assigned to carry the Keppel contract transfer to Brian and to arrange the Singapore meetings
- Person: [[brian-keppel]] — the Keppel counterpart who should lead the transfer conversation
- Person: [[steve]] — named owner of the customer-facing platform and BIM onboarding; only the first name is given in the transcript
- Person: [[michael-bruck]] — returning on 17 August and bringing the tools to Steve's BIM kickoff
- Person: [[emma-mccall]] — reviewing the training specification and filming over the next two weeks
- Person: [[andrew-soane]] — finishing the private equity white paper
- Person: [[john-cto]] — proposed the AWS CloudWatch monitoring and is to be consulted on the savings plan; identity inferred from first name only

## Tool mentions

- [[aws]] — cloud provider behind the ~US$12,000/month run rate and the savings-plan discount discussion
- [[aws-cloudwatch]] — managed monitoring trialled for two days and cancelled on cost
- [[slack]] — alerting destination for the self-built monitoring system
- [[prime-radiant]] — document store where the finalised training specification will be loaded for Emma's review

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed on this page.

- Bonaventure Wong: Fireflies gives this name to more than one voice; currently `bonaventure-wong`. Fireflies label matches the page; Fireflies gives this name to more than one speaker id, so statements on those voices are unattributed.
- Unattributed until confirmed: 10 in action items, 1 in blockers, 7 in decisions, 1 in findings, 3 in long horizon, 1 in open questions

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.
