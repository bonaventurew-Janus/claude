---
type: source
source_type: meeting
title: P to J Transition CEO Weekly Meeting
slug: 2026-08-03-p-to-j-transition-ceo-weekly-meeting
created: 2026-08-03
captured_by: bonaventure-wong
attendees: [jdg-cr02@janusd.com, euclidw@janusd.com, bonaventurew@janusd.com, rosaw@janusd.com, bonaventure-wong, rosa-wu, euclid-wong, jdg-cr02-dxb-room]
duration_min: 39
fireflies_id: 01KZ3RGHN6Z0SWN8EK3SFZ75BS
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-25T08:21:17Z"
parser_version: 5
summary: "Weekly Persagy-to-Janus transition call, taken by Bonaventure Wong from a London airport and taxi with the Dubai office room account"
topics: [keppel contract novation, persagy to janus transition, aws cost optimisation, monitoring and reliability, iso security lockdown, platform and bim ownership, uk and singapore pipeline, training certification]
decisions: [route-keppel-contract-transfer-through-joyce-and-brian, self-built-monitoring-instead-of-aws-cloudwatch, no-upfront-payment-on-cloud-commitment-plans, uk-spend-on-hold-fund-singapore-pocs, steve-owns-customer-facing-platform-and-bim-funnel, keppel-poc-as-reference-for-platform-ui-rebuild]
action_items_count: 8
confidence_overall: medium
original_title: P to J Transition CEO weekly meeting
related: [2026-08-03-p-to-j-transition-ceo-weekly, 2026-07-21-cto-update-aws-security-and-cost-review]
parent_meeting: 2026-07-21-cto-update-aws-security-and-cost-review
meeting_qa_score: 0.6
meeting_qa_status: awaiting-curator
meeting_qa_version: 1
meeting_qa_blocked_on: "other, person_merge, topic_merge"
meeting_qa_blocked_count: 4
meeting_qa_at: 2026-09-25T08:31:04Z
---

# P to J Transition CEO Weekly Meeting

**Date:** 2026-08-03
**Attendees:** [[jdg-cr02@janusd.com]], [[euclidw@janusd.com]], [[bonaventurew@janusd.com]], [[rosaw@janusd.com]], [[bonaventure-wong]], [[rosa-wu]], [[euclid-wong]], [[jdg-cr02-dxb-room]]
**Duration:** 39 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KZ3RGHN6Z0SWN8EK3SFZ75BS)

---

## Summary

Weekly Persagy-to-Janus transition call, taken by Bonaventure Wong from a London airport and taxi with the Dubai office room account. Keppel flagged that its signed agreement sits with the legacy Persagy entity and asked how to move it to Janus; Bonaventure ruled that the request be routed through Joyce Woo to Brian at Keppel, that Sammy and lawyers stay out for now, and that Keppel must first issue a letter of request setting out its own transfer procedure. The Dubai team reported the infrastructure programme in three parts - an ISO-aligned security lockdown, a reliability build (there was previously no backup and no monitoring), and cost reduction against an AWS run rate of about US$12,000 per month. AWS CloudWatch was trialled for two days, cost US$300 (a projected US$4,500 per month) and was cancelled in favour of a self-built monitoring stack with Slack alerting; quick wins of about US$2,000 per month plus larger structural moves of about US$1,400 per month and a savings plan would total roughly US$4,000 per month saved, but Bonaventure imposed a hard no-upfront-payment constraint and the plan is to be checked with John first. Commercially, UK spend is on hold while Singapore PoCs are funded, Wanda is stalled pending a reply and will be chased both by email and via the Morgan Stanley contacts Bonaventure was meeting in London that day, and the specification is to be finalised this week into Prime Radiant for Emma McCall's two-week review window. Bonaventure confirmed Steve owns the entire customer-facing platform - desktop, tablet and mobile, plus the BIM onboarding funnel into CRM and the customer knowledge base - with the Keppel interface as the reference for the front-end rebuild ahead of a 17 August working session when Michael Bruck is back. He also framed the Keppel end state: a Janus-powered platform sold on outcomes with Keppel sharing 70% with their own people, and Keppel brought into UK retrofit work with the largest UK government housing operator, whom he was meeting on the Thursday.

## Decisions

- [[route-keppel-contract-transfer-through-joyce-and-brian]] — Route the Keppel contract transfer through Joyce and Brian, not lawyers
- [[self-built-monitoring-instead-of-aws-cloudwatch]] — Build monitoring in-house instead of enabling AWS CloudWatch
- [[no-upfront-payment-on-cloud-commitment-plans]] — No upfront payment on any AWS commitment plan
- [[uk-spend-on-hold-fund-singapore-pocs]] — Hold UK spend, fund Singapore PoCs
- [[steve-owns-customer-facing-platform-and-bim-funnel]] — Steve owns the whole customer-facing platform and the BIM onboarding funnel
- [[keppel-poc-as-reference-for-platform-ui-rebuild]] — Use the Keppel interface as the reference for the front-end rebuild

## Action items

- [ ] @rosa-wu Hand the Keppel contract transfer request to Joyce Woo (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Keppel's signed agreement is with Persagy rather than Janus; Keppel's contact has asked how to transfer it, and until that is done a key account sits on the legacy entity.
  - Definition of done: Joyce Woo owns the conversation with Brian at Keppel and Keppel has issued a written letter of request describing the transfer procedure.
  - Depends / related: Depends on Joyce Woo, Brian at Keppel and Keppel's legal group. Bonaventure explicitly ruled out involving Sammy or lawyers at this stage.
  - Owner reasoning: Direct delegation from Bonaventure to the Dubai-office speaker who reported the Keppel contact. That speaker is most likely Rosa Wu - Bonaventure addresses Rosa by name about the room microphone during the same report - but all Dubai speech sits under the shared room account, so attribution is not certain.
  - Parent task hint: Persagy to Janus contract novation
  - Related existing tasks: Persagy to Janus transition, Keppel key account
  - Dedupe search terms: keppel, contract transfer, persagy, letter of request, joyce woo
  - Evidence: Bonaventure Wong: You should coordinate with Joyce on this matter.
- [ ] @rosa-wu Finalise the specification version and load it into Prime Radiant for Emma's review (due: 2026-08-07; owner confidence: medium)
  - Why: Emma McCall reviews over the next two weeks; the specification must be finalised and in Prime Radiant to use that window, and the certification underpins the Keppel partner pitch.
  - Definition of done: Finalised specification loaded into Prime Radiant and handed to Emma McCall for review by end of week.
  - Depends / related: Depends on Emma McCall's two-week review window and on Prime Radiant as the document store.
  - Owner reasoning: First-person commitment from the Dubai-office speaker ('we can finalize a version in this week'), most likely Rosa Wu; no one else was named as owner of the specification. Attribution is weakened by the shared room account.
  - Parent task hint: Training certification programme
  - Related existing tasks: Certification programme, Training modules
  - Dedupe search terms: specification, prime radiant, emma mccall, certification review
  - Evidence: jdg-cr02 DXB Office: We can put everything into prime radiant and wait for Emma to review this.
- [ ] @rosa-wu Check a no-upfront AWS savings plan option with John before committing (raised by @bonaventure-wong; owner confidence: medium)
  - Why: The savings plan is the biggest lever in the cloud cost programme, but the maximum discount needs a three-year tie-in that was rejected and upfront payment is banned.
  - Definition of done: A no-upfront, shorter-term AWS savings plan option confirmed with John and put forward for approval before anything is purchased.
  - Depends / related: Depends on John for the plan analysis and Bonaventure Wong for approval. Hard constraints: no upfront payment, no three-year term.
  - Owner reasoning: First-person commitment from the Dubai-office speaker immediately after Bonaventure imposed the no-upfront constraint; the constraint is Bonaventure's, the checking action is the Dubai team's, most likely Rosa Wu. The counterpart's name is rendered 'Drone' here and 'John' earlier in the same report, so his identity is ASR-uncertain.
  - Parent task hint: Cloud infrastructure cost reduction programme
  - Related existing tasks: AWS cost optimisation, AWS migration
  - Dedupe search terms: aws savings plan, no upfront, cloud cost, 52% discount
  - Evidence: Bonaventure Wong: No upfront pay. No upfront pay.
- [ ] @rosa-wu Package current platform features, libraries and white papers for Steve's 17 August session (due: 2026-08-17; raised by @bonaventure-wong; owner confidence: medium)
  - Why: Steve starts the BIM and platform mini-project on 17 August with Michael Bruck and needs the inherited libraries, current platform features and white papers as his starting inventory.
  - Definition of done: Material pack (libraries, tooling, platform features, white papers) delivered to Steve before 17 August.
  - Depends / related: Depends on Michael Bruck being back on 17 August and on the Persagy-side library inventory.
  - Owner reasoning: Bonaventure asked for material to be prepared for Steve for that day and the Dubai-office speaker volunteered in the first person to share it; Michael Bruck brings the tooling separately. Speaker most likely Rosa Wu via the shared room account.
  - Parent task hint: BIM and platform kickoff with Steve
  - Related existing tasks: BIM productisation, BIM model engine
  - Dedupe search terms: steve gray, bim libraries, platform features, white paper pack, 17 august kickoff
  - Evidence: Bonaventure Wong: The key thing is right now is to just prepare something for him for that day.
- [ ] @bonaventure-wong Raise the Wanda delay with the Morgan Stanley contacts in London (due: 2026-08-03)
  - Why: Wanda is unresponsive by email; the Morgan Stanley contacts met in London the same day offer an alternative route to move the account.
  - Definition of done: Wanda delay raised in the Morgan Stanley London meeting and the outcome captured.
  - Depends / related: Depends on the 3 August London meeting; related to the Wanda follow-up email and the private equity white paper.
  - Owner reasoning: Explicit first-person commitment; Bonaventure is the one meeting Morgan Stanley in London the same day and owns the Wanda relationship.
  - Parent task hint: Wanda account engagement
  - Related existing tasks: Wanda project, Wanda PoC
  - Dedupe search terms: morgan stanley, wanda, london meeting, escalation
  - Evidence: Bonaventure Wong: I will bring this up with them and see if they can help if there's any delays.
- [ ] @bonaventure-wong Send a second follow-up email to Wanda (due: 2026-08-05)
  - Why: Wanda has not replied to the first email and the account is stalled on that single missing response.
  - Definition of done: Second follow-up email sent within a couple of days of 3 August and the reply tracked.
  - Depends / related: Related to the Morgan Stanley escalation and to the private equity white paper intended as the substantive second update.
  - Owner reasoning: Explicit first-person commitment by Bonaventure, who wrote the original email and owns the relationship.
  - Parent task hint: Wanda account engagement
  - Related existing tasks: Wanda project
  - Dedupe search terms: wanda, follow-up email, non-reply, private equity white paper
  - Evidence: Bonaventure Wong: But then I will try to send another email maybe in this couple of days as well to follow up.
- [ ] @bonaventure-wong Confirm with Joyce whether Shangri-La was contacted for the Singapore PoC (due: 2026-08-04)
  - Why: Singapore PoCs are the only funded market; the Shangri-La lead may be idle after information was passed to Joyce.
  - Definition of done: Confirmed on the 4 August call whether Joyce contacted Shangri-La, with a next step agreed if she has not.
  - Depends / related: Depends on Joyce Woo and the scheduled 4 August call.
  - Owner reasoning: Bonaventure took the item off the Dubai team, who offered to check, and assigned it to himself because he already has a call with Joyce scheduled for the next day.
  - Parent task hint: Singapore PoC pipeline
  - Related existing tasks: Singapore PoC programme
  - Dedupe search terms: shangri-la, singapore poc, joyce woo
  - Evidence: Bonaventure Wong: Didn't you send the information to Joyce? Did she contact them?
- [ ] @andrew-soane Finish the private equity white paper for the Wanda follow-up (raised by @bonaventure-wong; owner confidence: low)
  - Why: Bonaventure is holding the second Wanda update until the private equity white paper is finished; a separate paper aimed at portfolio managers and investors is also in progress.
  - Definition of done: Private equity white paper finished and delivered to Bonaventure to send onward.
  - Depends / related: Blocks the Wanda second update. Distinct from the portfolio-manager/investor paper discussed in the same exchange.
  - Owner reasoning: The name is rendered 'Android' by the transcription; Andrew Soane is the marketing owner of Janus white papers, which makes him the near-certain referent, but the attribution is an inference from an ASR garble rather than a clear naming in the transcript.
  - Parent task hint: Private equity white paper
  - Related existing tasks: Investor white paper, AI for GP white paper
  - Dedupe search terms: private equity white paper, wanda, andrew soane, investor collateral
  - Evidence: Bonaventure Wong: I'm just waiting for Android to finish that and then I'll send that as a second

## 🎯 This week

- @bonaventure-wong Meet the largest UK government housing operator on Thursday to explore retrofitting, with a view to bringing Keppel in on the delivery side.
- @bonaventure-wong Hold the Fairfax meeting with the Chief Investment Officer and the Round Hill side, expected Thursday, as part of closing the investment.
- @Dubai infrastructure team Walk the shared monitoring architecture through with the reviewer this week or next and agree the design before building the more complex alerting tier.
- @Dubai infrastructure team Apply the AWS quick wins that are available immediately and worth close to US$2,000 per month, keeping the larger structural moves for a controlled next step.
- @Dubai infrastructure team Continue building the monitoring system, including the more complex alert tier and the Slack integration so failures surface immediately and automatically.

## 🏔️ Long horizon

- Build Keppel into a Janus-powered platform partnership sold on outcomes, where Keppel shares 70% with their own people and can keep a lean team with strong margins because Janus carries the technical delivery. (owner: @bonaventure-wong; horizon: quarter)
- Open the UK market to Keppel through government housing retrofit work and a large London development, so Keppel can build retrofitting-as-a-service and real-estate-as-a-service with Janus integrated into their offering. (owner: @bonaventure-wong; horizon: quarter)
- Consolidate BIM customer onboarding into a single funnel through the platform interface into the CRM and customer knowledge base, across desktop, tablet and mobile, supporting outcome-based and per-transaction charging. (horizon: quarter)
- Use the training certification Emma is building as a differentiator in partner selection, presented alongside the platform when Janus pitches Keppel. (owner: @emma-mccall; horizon: quarter)
- Meet Brian and the Keppel side in Singapore between mid and end August, arranged by Joyce, to open the partnership conversation in person. (owner: @joyce-woo; horizon: weeks)

## Findings

- Keppel's existing agreement was signed with Persagy rather than Janus, and Keppel itself raised the need to transfer it; Keppel's own legal group has to define the transfer mechanism, not Janus.
- Enabling AWS CloudWatch cost US$300 in two days, projecting to roughly US$4,500 per month against a total cloud spend of about US$12,000 per month, so it was switched off after the trial.
- The AWS environment runs at about US$12,000 per month, with an identified path to roughly US$4,000 per month of savings: about US$2,000 from immediate quick wins, about US$1,400 from larger structural moves, and the remainder from a commitment plan.
- Before this workstream there was no backup and no monitoring on the infrastructure; reliability is now being built alongside an ISO-aligned security lockdown.
- AWS savings plans reach their maximum discount of about 52% only on a three-year commitment, which was judged too long a tie-in for Janus.
- The UK government housing operator Bonaventure is meeting has over 700,000 properties and close to a million including armed forces housing and facilities, and is actively looking for retrofitting. (stated by @bonaventure-wong; confidence: medium)
- Steve's immediate platform task is a more dynamic front-end UI/UX, with the Keppel interface as the reference to rebuild from and then showcase back to Keppel as the reason to partner. (stated by @bonaventure-wong; confidence: medium)

## Open questions

- What procedure will Keppel's legal group require to transfer the existing agreement from Persagy to Janus, and will Janus accept that procedure? (raised by @bonaventure-wong)
- Which AWS commitment term and coverage level should Janus take, given that upfront payment and the three-year term are both ruled out? (raised by @bonaventure-wong)

## Blockers

- The Wanda engagement is stalled because Wanda has not replied to Bonaventure's email. (blocks: [[wanda-project]]; owner: @bonaventure-wong)
- The Keppel contract transfer cannot proceed until Keppel's own legal group states the procedure for moving the agreement off Persagy. (blocks: [[keppel]]; owner: @joyce-woo)
- The substantive second update to Wanda is waiting on the private equity white paper being finished. (blocks: [[wanda-project]]; owner: @andrew-soane)

## Tool mentions

- [[aws]] — cloud provider behind the ~US$12,000 per month run rate and the savings-plan discount discussion
- [[aws-cloudwatch]] — managed monitoring trialled for two days and cancelled on cost
- [[slack]] — alerting destination for the self-built monitoring system
- [[prime-radiant]] — document store where the finalised specification will be loaded for Emma's review

## Topics

- keppel contract novation
- persagy to janus transition
- aws cost optimisation
- monitoring and reliability
- iso security lockdown
- platform and bim ownership
- uk and singapore pipeline
- training certification

## Related

- Project: [[persagy-janus-transition]] — the recurring Persagy-to-Janus transition weekly this meeting belongs to; the Keppel contract still sits on the legacy entity
- Project: [[keppel-key-account]] — contract novation, partnership model and the reference UI rebuild all centre on Keppel
- Project: [[ai-native-infrastructure]] — the ISO security lockdown, monitoring build and AWS cost reduction were reported in full
- Project: [[iso-certification]] — the security lockdown is being done against ISO security certification requirements
- Project: [[bim-productisation]] — Steve's 17 August BIM and platform mini-project and the customer onboarding funnel
- Project: [[certification-programme]] — the specification going into Prime Radiant for Emma's review and used as a Keppel differentiator
- Project: [[prime-radiant]] — named as the store for the finalised specification documents
- Project: [[uk-market-entry]] — UK spend paused while the government housing retrofit opportunity is explored
- Vendor: [[keppel]] — roughly half the meeting: contract transfer, partnership strategy, reference interface, UK retrofit delivery
- Vendor: [[persagy]] — legacy counterparty on the Keppel agreement and source of the inherited libraries
- Vendor: [[aws]] — cloud cost base, CloudWatch cancellation and savings-plan terms
- Vendor: [[shangri-la]] — named as the Singapore PoC to make happen
- Vendor: [[morgan-stanley]] — contacts being met in London the same day, to be used to unstick Wanda
- Vendor: [[fairfax]] — investment being closed; CIO meeting expected Thursday
- Vendor: [[round-hill-capital]] — counterpart in the Thursday Fairfax investment meeting
- Person: [[joyce-woo]] — assigned to carry the Keppel transfer request to Brian and to arrange the Singapore meetings; separate call scheduled for 4 August
- Person: [[brian-keppel]] — the Keppel counterpart who should lead the transfer conversation face to face
- Person: [[sammy-keppel]] — explicitly to be kept out of the contract transfer conversation at this stage
- Person: [[steve-gray]] — named owner of the customer-facing platform and BIM onboarding funnel; starts 17 August
- Person: [[michael-bruck]] — returning on 17 August and bringing the tooling to Steve's BIM kickoff
- Person: [[emma-mccall]] — reviewing the specification over the next two weeks; her training certification is a partner differentiator
- Person: [[andrew-soane]] — finishing the private equity white paper that gates the second Wanda update; rendered as 'Android' in the transcript
- Concept: [[outcome-based-pricing]] — the Keppel model is outcome-based, with Keppel sharing 70% with their own people and per-transaction charging on some features

## Related meetings

- related: [[2026-08-03-p-to-j-transition-ceo-weekly]] — duplicate Fireflies recording of the same 2026-08-03 CEO weekly (fireflies_id 01KYGEBCR2J6NCVH0TPW1M9G3B, 46 min) already parsed into the vault; same agenda and same decisions - the two notes should be merged or one retired
- parent: [[2026-07-21-cto-update-aws-security-and-cost-review]] — the Dubai team referenced a prior infrastructure meeting as the origin of the three security/reliability/cost workstreams reported here; the exact meeting is inferred from the AWS security and cost review, not named in the transcript

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KZ3RGHN6Z0SWN8EK3SFZ75BS)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.6
- Rationale: This is a second, independently-parsed Fireflies recording of a CEO weekly already canonical under sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly.md. The transcript coverage against this note's own raw transcript is solid, but the note is a duplicate whose ingestion has already spawned duplicate lesson, question, and decision pages elsewhere in the vault. No vault edits proposed beyond link/flag actions; a human must pick the canonical note.
- Transcript coverage: full
- Recommended knowledge updates:
  - defer_review: lessons/meter-managed-cloud-services-before-adopting (0.9)
  - defer_review: questions/what-procedure-will-keppel-s-legal-group-require-to-transfer-the-existin (0.9)
  - link_only: decisions/keppel-poc-as-reference-for-platform-ui-rebuild (0.75)
  - link_only: projects/p-to-j-transition (0.75)
- Rejected noise:
  - finding: Room-account mic left open post-call; no semantic content, correctly excluded from the digest.
- Review required:
  - other: sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly-meeting.md vs sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly.md - Confirmed duplicate: two Fireflies bots recorded the same 2026-08-03 CEO weekly live call, not two different sessions. Recommendation: keep sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly.md (46 min, fireflies_id 01KYGEBCR2J6NCVH0TPW1M9G3B) as canonical because it is already the deeply-linked record across people/, projects/, decisions/, vendors/, and questions/ pages, while sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly-meeting.md (39 min, fireflies_id 01KZ3RGHN6Z0SWN8EK3SFZ75BS, this fire's note) is essentially isolated except for pages its own duplicate parse just created. Before any retirement decision, a human should manually carry over this note's two unique items into the canonical note: (1) the decision keppel-poc-as-reference-for-platform-ui-rebuild (evidenced in transcript, absent from canonical's Decisions list) and (2) the finding on Steve's immediate task being a 'more dynamic front-end UI/UX' using Keppel as the reference (absent from canonical's Findings list). Do not merge or delete either note automatically; do not move either to private/ — company meetings stay in the tracked tree per owner directive.
  - topic_merge: lessons/meter-managed-cloud-services-before-adopting.md, lessons/meter-managed-cloud-services-before-adopting-e34cd9.md, lessons/meter-managed-cloud-services-before-adopting-357519.md - Three near-identical lesson pages for the same lesson, one of them freshly created by this duplicate meeting's parse. Needs a human/dedup pass to consolidate to a single slug once the meeting-duplicate question above is resolved.
  - topic_merge: questions/what-procedure-will-keppel-s-legal-group-require-to-transfer-the-existin.md vs questions/what-procedure-will-keppel-s-legal-group-require-to-transfer-the-existin-f96989.md - Same open question spawned twice (once per meeting-note duplicate), with different raised_by attribution (rosa-wu vs bonaventure-wong) reflecting the two notes' differing speaker-attribution guesses for the same Dubai-room utterance. Consolidate once canonical meeting note is decided.
  - person_merge: people/steve.md vs the new note's [[steve-gray]] wikilink (no steve-gray.md page exists) - Canonical note conservatively links [[steve]] and explicitly notes only a first name is given in the transcript. This note's Related section links [[steve-gray]], asserting a surname ('Steve Gray') that is not actually spoken anywhere in the raw transcript for this fireflies_id. That surname appears to be inferred from other meetings, not this one. A human should confirm the surname before treating steve-gray as authoritative from this meeting.
