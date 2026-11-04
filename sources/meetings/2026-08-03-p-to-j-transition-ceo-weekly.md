---
type: source
source_type: meeting
title: P to J Transition CEO Weekly
slug: 2026-08-03-p-to-j-transition-ceo-weekly
created: 2026-08-03
captured_by: bonaventure-wong
attendees: [bonaventure-wong, rosa-wu, euclid-wong]
duration_min: 46
fireflies_id: 01KYGEBCR2J6NCVH0TPW1M9G3B
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:18:14Z"
parser_version: 6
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
digest_body_sha: 2c2054b60c2dff34
related: [p-to-j-transition, persagy]
---

# P to J Transition CEO Weekly

**Date:** 2026-08-03
**Attendees:** [[bonaventure-wong]], [[rosa-wu]], [[euclid-wong]]
**Duration:** 46 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KYGEBCR2J6NCVH0TPW1M9G3B)

---

## Summary

Weekly Persagy-to-Janus transition call, taken by Bonaventure Wong from London (airport/car) with the Dubai office room. Keppel has flagged that its signed agreement sits with Persagy rather than Janus and has asked how to transfer it; Bonaventure routed this through Joyce Woo to Brian at Keppel rather than escalating to lawyers or to Sammy yet, on the grounds that Keppel must first issue a letter of request setting out its own procedure. The Dubai team reported the infrastructure workstream in three parts: an ISO-aligned security lockdown, a reliability build (there was previously no backup or monitoring), and cost reduction against a roughly US$12,000/month cloud run rate. AWS CloudWatch was switched on for two days, cost US$300 (a ~US$4,500/month run rate) and was cancelled in favour of a self-built monitoring stack wired into Slack; quick wins (~US$2,000/month) plus larger moves (~US$1,400/month) and a savings plan should reach about US$4,000/month saved, but Bonaventure ruled out any upfront-payment commitment and asked that the plan be checked with John first. On the commercial side UK spend is on hold while Singapore PoCs (e.g. Shangri-La) are funded, Wanda is stalled pending a reply and will be chased via a follow-up email and the Morgan Stanley contacts in London, and the training specification is to be finalised this week into Prime Radiant for Emma McCall's review. Bonaventure confirmed Steve owns the whole customer-facing platform (desktop, tablet, mobile) including the BIM onboarding funnel, CRM and customer knowledge base, with Keppel to be used as the reference interface for the front-end rebuild ahead of a 17 August working session when Michael Bruck is back.

## Decisions

- [[route-keppel-contract-transfer-through-joyce-and-brian]] — Route the Keppel contract transfer through Joyce and Brian, not lawyers
- [[self-built-monitoring-instead-of-aws-cloudwatch]] — Build monitoring in-house instead of enabling AWS CloudWatch (confidence: medium)
- [[no-upfront-payment-on-cloud-commitment-plans]] — No upfront payment on any cloud commitment plan
- [[uk-spend-on-hold-fund-singapore-pocs]] — Hold UK spend, fund Singapore PoCs
- [[steve-owns-customer-facing-platform-and-bim-funnel]] — Steve owns the whole customer-facing platform and BIM onboarding funnel

## Action items

- [ ] @rosa-wu Coordinate Keppel contract transfer request with Joyce Woo (raised by an unconfirmed speaker; owner confidence: medium)
  - Why: Keppel's signed agreement is with Persagy, not Janus. Until it is novated, a key account's commercial relationship sits on the legacy entity.
  - Definition of done: Joyce Woo owns the conversation with Brian at Keppel and Keppel has issued a written letter of request describing the transfer procedure it requires.
  - Depends / related: Depends on Joyce Woo, Brian at Keppel and Keppel's legal team. Bonaventure explicitly ruled out involving Sammy or Janus legal at this stage.
  - Owner reasoning: Direct delegation from Bonaventure to the Dubai-office speaker who raised the Keppel contact; that speaker is identified as Rosa Wu from Bonaventure addressing her by name during the same call, but the shared room account weakens attribution.
  - Parent task hint: Persagy to Janus contract novation
  - Related existing tasks: Persagy to Janus transition, Keppel key account
  - Dedupe search terms: keppel, contract transfer, persagy, letter of request, joyce woo
  - Evidence: Bonaventure Wong: You should coordinate with Joyce on this matter.
- [ ] @rosa-wu Finalise training specification and load it into Prime Radiant for Emma's review (due: 2026-08-07; owner confidence: medium)
  - Why: Emma McCall is filming for the next two weeks and needs the finalised specification in Prime Radiant to review; the certification also underpins the Keppel partnership pitch.
  - Definition of done: Finalised training spec loaded into Prime Radiant and handed to Emma McCall for review by end of week.
  - Depends / related: Depends on Emma McCall's review window and on Prime Radiant as the document store.
  - Owner reasoning: First-person commitment by the Dubai-office speaker identified as Rosa Wu; no one else was named as owner of the spec.
  - Parent task hint: Training certification programme
  - Related existing tasks: Certification programme, Training modules
  - Dedupe search terms: training specification, prime radiant, emma mccall, certification
  - Evidence: jdg-cr02 DXB Office: We can put everything into his radiant and wait for Emma to review this.
- [ ] @rosa-wu Validate a no-upfront AWS savings plan option with John before committing (raised by an unconfirmed speaker; owner confidence: medium)
  - Why: The savings plan is the biggest lever in the cloud cost programme, but the 52% discount tier requires a three-year commitment that was rejected.
  - Definition of done: A no-upfront, shorter-term AWS savings plan option is confirmed with John and put forward for approval before anything is purchased.
  - Depends / related: Depends on John for the plan analysis and on Bonaventure Wong for approval. Hard constraint: no upfront payment.
  - Owner reasoning: First-person commitment from the Dubai-office speaker immediately after Bonaventure imposed the no-upfront constraint; the constraint came from Bonaventure, the checking action from Rosa.
  - Parent task hint: Cloud infrastructure cost reduction programme
  - Related existing tasks: Cloud cost optimisation
  - Dedupe search terms: aws savings plan, no upfront, cloud cost, john
  - Evidence: Bonaventure Wong: No upfront pay, no upfront pay.
- [ ] @rosa-wu Package platform features, Persagy libraries and white papers for Steve's 17 August session (due: 2026-08-17; raised by an unconfirmed speaker; owner confidence: medium)
  - Why: Steve starts the BIM/platform mini-project on 17 August with Michael Bruck and needs the inherited Persagy libraries, current platform features and white papers as his starting inventory.
  - Definition of done: Material pack (libraries, tooling, platform features, white papers) delivered to Steve before 17 August.
  - Depends / related: Depends on Michael Bruck being back on 17 August and on the Persagy-side library inventory.
  - Owner reasoning: Bonaventure asked for material to be prepared for Steve for that day and the Dubai-office speaker (Rosa Wu) volunteered to share it; Michael Bruck brings the tools separately.
  - Parent task hint: BIM platform kickoff with Steve
  - Related existing tasks: BIM productisation, BIM model engine
  - Dedupe search terms: steve, bim libraries, platform features, white paper, 17 august kickoff
  - Evidence: Bonaventure Wong: The key thing is right now is to just prepare something for him for that day.
- [ ] (speaker unconfirmed) Send a follow-up email to Wanda (due: 2026-08-05; raised by an unconfirmed speaker)
  - Why: Wanda has not replied to the first email and the account is stalled on that single missing response.
  - Definition of done: Second follow-up email sent within a couple of days of 3 August and the reply tracked.
  - Depends / related: Related to the Morgan Stanley escalation and to the private equity white paper, which is intended as the substantive second update.
  - Owner reasoning: Explicit first-person commitment by Bonaventure, who owns the Wanda relationship and wrote the original email.
  - Parent task hint: Wanda account engagement
  - Related existing tasks: Wanda project, Wanda PoC
  - Dedupe search terms: wanda, follow-up email, non-reply
  - Evidence: Bonaventure Wong: I wrote an email, she hasn't replied.
- [ ] (speaker unconfirmed) Raise the Wanda delay with the Morgan Stanley contacts in London (due: 2026-08-03; raised by an unconfirmed speaker)
  - Why: Wanda is unresponsive by email; Morgan Stanley contacts being met in London the same day offer an alternative route to move it.
  - Definition of done: Wanda delay raised in the Morgan Stanley London meeting and the outcome captured.
  - Depends / related: Depends on the 3 August London meeting; related to the Wanda follow-up email.
  - Owner reasoning: First-person commitment; Bonaventure is the one meeting Morgan Stanley in London that same day.
  - Parent task hint: Wanda account engagement
  - Related existing tasks: Wanda project
  - Dedupe search terms: morgan stanley, wanda, london meeting, escalation
  - Evidence: Bonaventure Wong: I'm seeing the Morgan Stanley people today in London.
- [ ] (speaker unconfirmed) Confirm with Joyce whether Shangri-La was contacted for the Singapore PoC (due: 2026-08-04; raised by an unconfirmed speaker)
  - Why: Singapore PoCs are the only market currently receiving spend; the Shangri-La lead may be sitting idle after information was passed to Joyce.
  - Definition of done: Confirmed on the 4 August call whether Joyce contacted Shangri-La, with a next step agreed if she has not.
  - Depends / related: Depends on Joyce Woo and the scheduled 4 August call.
  - Owner reasoning: Bonaventure took the item off the Dubai team ('I can check') and assigned it to himself because he already has a call with Joyce scheduled.
  - Parent task hint: Singapore PoC pipeline
  - Related existing tasks: Singapore PoC programme
  - Dedupe search terms: shangri-la, singapore poc, joyce woo
  - Evidence: Bonaventure Wong: Any PoC for Singapore, make it happen like Shangri La.
- [ ] @andrew-soane Finish the private equity white paper for the Wanda follow-up (raised by an unconfirmed speaker; owner confidence: medium)
  - Why: Bonaventure is holding the second Wanda update until the private equity white paper is finished; a separate paper aimed at portfolio managers/investors is also in progress.
  - Definition of done: Private equity white paper finished and delivered to Bonaventure to send onward.
  - Depends / related: Blocks the second Wanda follow-up. Distinct from the portfolio-manager/investor paper, which is a separate piece.
  - Owner reasoning: Ownership inferred from Bonaventure stating he is waiting on Andrew to finish the paper; Andrew was not present to confirm a date.
  - Parent task hint: Investor white paper series
  - Related existing tasks: Investor white paper, AI for GP white paper
  - Dedupe search terms: private equity white paper, andrew soane, wanda update
  - Evidence: Bonaventure Wong: I have a white paper we're just putting together about private equity

## 🎯 This week

- @rosa-wu Execute the quick-win cloud cost reductions worth roughly US$2,000/month and work through the checklist of larger moves worth a further ~US$1,400/month.
- @rosa-wu Complete the security lockdown work against ISO security notification requirements as one of the three infrastructure workstreams running this week.
- @rosa-wu Extend the monitoring build into a fuller alerting system wired to Slack and review the shared architecture with the infrastructure team this week or next.
- Keppel: Keppel's contact is working with her own legal group on how the agreement can be transferred, and is expected to come back with the procedure. (raised by @rosa-wu)

## 🏔️ Long horizon

- Position Keppel as a partner running a whole building platform that is powered by Janus, with outcome-based elements and per-transaction charging rather than a one-off software sale. (horizon: quarter; speaker unconfirmed)
- Meet Brian and the Keppel team in Singapore between mid and end of August, arranged via Joyce Woo, to open the partnership conversation directly. (horizon: weeks; speaker unconfirmed)
- Open the UK retrofitting market through the largest government housing operator and bring Keppel in as the delivery partner, so Keppel can build real estate as a service while integrating Janus into its offering. (horizon: quarter; speaker unconfirmed)
- Use Emma McCall's training certification as an additional reason for Keppel to choose Janus as its partner. (owner: @emma-mccall; horizon: weeks)
- Build a single customer funnel from the platform interfaces into CRM and the customer knowledge base, able to carry engagements from one asset up to 500 assets. (horizon: quarter)

## Findings

- Keppel's existing agreement was signed with Persagy, not Janus, and Keppel itself raised the need to transfer it; Keppel's own legal group must define the transfer mechanism. (stated by @rosa-wu)
- Enabling AWS CloudWatch cost US$300 in two days, projecting to roughly US$4,500/month against a total cloud spend of about US$12,000/month, so it was switched off after the trial. (stated by @rosa-wu)
- The cloud/internet environment runs at roughly US$12,000 per month, with an identified path to saving up to about US$4,000 per month across quick wins, larger moves and a commitment plan. (stated by @rosa-wu)
- Before this workstream there was no backup and no monitoring on the infrastructure; reliability is now being built alongside an ISO-aligned security lockdown. (stated by @rosa-wu)
- AWS savings plans reach a maximum discount of about 52% only on a three-year commitment, which was judged too long a tie-in for Janus. (stated by @rosa-wu)
- The UK government housing operator Bonaventure is meeting has over 700,000 properties and close to a million including armed forces housing and facilities, and is looking for retrofitting. (speaker unconfirmed; confidence: medium)

## Open questions

- What procedure will Keppel's legal group require to transfer the existing agreement from Persagy to Janus, and will Janus accept it? (raised by @rosa-wu)
- Which AWS commitment term and coverage level should Janus take, given that upfront payment and the three-year term are both ruled out? (speaker unconfirmed)

## Blockers

- The Wanda engagement is stalled because Wanda has not replied to Bonaventure's email. (blocks: [[wanda]]; speaker unconfirmed)
- The Keppel contract transfer cannot proceed until Keppel's own legal group states the procedure for moving the agreement off Persagy. (blocks: [[keppel]])
- The substantive second update to Wanda is waiting on Andrew Soane finishing the private equity white paper. (blocks: [[wanda]]; owner: @andrew-soane)

## Tool mentions

- [[aws]] — cloud provider behind the ~US$12,000/month run rate and the savings-plan discount discussion
- [[aws-cloudwatch]] — managed monitoring trialled for two days and cancelled on cost
- [[slack]] — alerting destination for the self-built monitoring system
- [[prime-radiant]] — document store where the finalised training specification will be loaded for Emma's review

## Topics

- keppel contract novation
- persagy to janus transition
- cloud cost optimisation
- monitoring and reliability
- iso security lockdown
- platform and bim ownership
- uk and singapore pipeline
- training certification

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

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Bonaventure Wong: Fireflies gives this name to more than one voice; currently `bonaventure-wong`. Fireflies label matches the page; Fireflies gives this name to more than one speaker id, so statements on those voices are unattributed.
- Unattributed until confirmed: 10 in action items, 1 in blockers, 7 in decisions, 1 in findings, 3 in long horizon, 1 in open questions

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KYGEBCR2J6NCVH0TPW1M9G3B)
