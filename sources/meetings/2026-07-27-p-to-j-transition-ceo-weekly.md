---
type: source
source_type: meeting
title: P to J Transition CEO Weekly — 27 Jul 2026
slug: 2026-07-27-p-to-j-transition-ceo-weekly
created: 2026-07-27
recorded_at: "2026-07-27T12:15:00Z"
captured_by: bonaventure-wong
attendees: [euclid-wong, bonaventure-wong, rosa-wu, jdg-cr02]
duration_min: 33
fireflies_id: 01KYHR4M24RJY7HD47V59DD1Z2
fireflies_url: "https://app.fireflies.ai/view/01KYHR4M24RJY7HD47V59DD1Z2"
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:18:10Z"
parser_version: 6
page_layout: 2
summary: "Weekly Persagy-to-Janus transition review between the Dubai office and the CEO side, covering infrastructure, delivery org design, and the Keppel commercial model"
topics: [aws-migration, tencent-cloud-exit, cloud-security, keppel-partnership, poc-commercials, bim-ai-modeling, delivery-org-structure, morgan-stanley]
decisions: [aws-developer-backdoor-treated-as-housekeeping, tencent-cloud-assets-consolidate-into-aws, single-communication-channel-through-pj, third-party-construction-and-hardware-out-of-janus-scope, no-outsourcing-of-modeling-work, defer-replacing-sister-company-rd-support, no-free-pocs, keppel-white-label-partnership-70-30, da-handled-without-joint-legal-meeting]
action_items_count: 8
confidence_overall: medium
original_title: P to J Transition CEO weekly meeting
people_review: clear
speaker_resolution: labelled
people_binding_sha: 3b812a654f4e248d
related: [p-to-j-transition, persagy, keppel]
digest_body_sha: 3965a8720c669ef1
---

# P to J Transition CEO Weekly — 27 Jul 2026

**Source:** Fireflies recording, 33 minutes, with [[euclid-wong|Euclid Wong]], [[bonaventure-wong|Bonaventure Wong]], [[rosa-wu|Rosa Wu]] and [[jdg-cr02|jdg-cr02 DXB Office]]. Speakers as labelled in Fireflies. Written by janus-brain from the transcript.

## Summary

Weekly Persagy-to-Janus transition review between the Dubai office and the CEO side, covering infrastructure, delivery org design, and the Keppel commercial model. On AWS, the security review from John surfaced a back door opened so China-based developers could reach the environment; the call was to treat it as housekeeping with verified end-of-day closure rather than an architectural failure, and to route every cross-party communication through PJ so Janus retains the knowledge trail. The AWS cutover is incomplete: the BIM family library, the test environment, the source code repository and image storage are still on Tencent Cloud and must be rebuilt in AWS within roughly three months, which will raise AWS spend. On delivery structure, third-party construction, hardware and accessory suppliers were placed outside Janus scope (the client sources them; Janus publishes compatibility requirements and audits), outsourcing of modeling work was rejected outright in favour of AI plus a digital delivery engineer who checks the output, and the sister company's R&D, procurement and modeling support stays in place as backup until AI quality proves out. Keppel signed the phase-one POC closure and agreed to pay, and the target commercial shape is a non-legal joint venture where Keppel fronts the platform and takes 70% of net profit with Janus at 30% and absorbing feature build-out; how profit and business origination are actually defined was left unresolved. Remaining items: a Morgan Stanley meeting in London on 3 August, a company-structure paper going to the CTO on Wednesday, stalled candidate interviews while Matthew is out of the country on a visa run, and a DA that the CEO side refused to escalate into a two-legal-team meeting.

## Decisions and directions

- **Handle the China developer back door as verified housekeeping, not an architecture change.** The temporary back door opened in AWS for China-based developers will be framed and remediated as housekeeping, with someone confirming at the end of each day that the access is closed rather than left open. See [[aws-developer-backdoor-treated-as-housekeeping]].
- **Rebuild remaining Tencent Cloud assets inside AWS within three months.** The BIM family library, test environment, source code repository and image storage still sitting on Tencent Cloud will be rebuilt and migrated into AWS on PJ's roughly three-month plan, accepting the resulting increase in AWS cost. See [[tencent-cloud-assets-consolidate-into-aws]].
- **Route all cross-party infrastructure communication through PJ.** John, the sister company and the Janus teams will not communicate directly with each other about the transition; every exchange goes through PJ so Janus keeps a single, documented knowledge trail. See [[single-communication-channel-through-pj]].
- **Client sources construction and hardware suppliers; Janus sets compatibility and audits.** Outside the POC, third-party constructors, hardware and accessory suppliers are sourced by the client rather than by Janus; Janus publishes the compatibility and connectivity requirements and flags gaps at audit time. Not fully settled. See [[third-party-construction-and-hardware-out-of-janus-scope]].
- **No offshore outsourcing of modeling; AI builds, a local engineer verifies.** Modeling work will not be outsourced to the Philippines, Thailand or any other low-cost location; AI produces the models and a locally hired digital delivery engineer checks the output for a short engagement. See [[no-outsourcing-of-modeling-work]].
- **Keep sister-company R&D, procurement and modeling as backup for now.** Janus will not try to replace the sister company's R&D, China hardware procurement and modeling support yet; it stays as backup and stays reachable for help while the team focuses on the front end. See [[defer-replacing-sister-company-rd-support]].
- **No free POCs.** Janus will not run free proofs of concept; a POC proceeds only where the client has a letter and is willing to pay, as Keppel has agreed to for phase one. See [[no-free-pocs]].
- **Pursue a white-label 70/30 partnership with Keppel rather than a vendor contract.** The target structure with Keppel is an unofficial joint venture in which Keppel fronts the platform as its own, keeps 70% of net profit and Janus takes 30% while absorbing feature build-out and support, with an outcome-based component still to be defined. Not fully settled. See [[keppel-white-label-partnership-70-30]].
- **No two-legal-team meeting on the DA.** The proposed meeting between the two legal teams on the DA circulated by Joyce Woo will not be held; the document is treated as a simple agree-or-not-agree decision by the counterparty. Not fully settled. See [[da-handled-without-joint-legal-meeting]].

## This week

- [ ] **Brief John on the China developer back-door access and propose a closure solution.** John's security review flagged the open access as potentially unacceptable, and the agreed framing is housekeeping with a permanent fix to follow. Owner: DXB office speaker (Fireflies label: jdg-cr02 DXB Office) (not certain).
- [ ] **Verify end-of-day closure of temporary developer access to AWS.** The whole housekeeping framing of the back-door finding rests on someone proving the access is closed each day; without verification the security answer to John is not credible. Owner: Henry (not certain).
- [ ] **Share the team structure paper with the CTO on Wednesday.** The team structure for the delivery organisation is still open and the CTO's input is being sought rather than a Janus-authored answer. Owner: DXB office speaker (Fireflies label: jdg-cr02 DXB Office) (not certain). Due Wed 29 Jul.
- [ ] **Confirm with Matthew who schedules interviews for the two shortlisted candidates.** Only two candidates are in the pipeline and interview scheduling has stalled with no named owner, so the hire slips while the delivery team structure is being designed around new roles. Owner: DXB office speaker (Fireflies label: jdg-cr02 DXB Office) (not certain).
- [ ] **Draft the Keppel combined-partnership proposal after the in-person meeting.** Keppel phase one is closed and paid and phase two is pending; the commercial shape has to be on paper before the second phase is scoped, and the profit definition is still unresolved. Owner: CEO-side speaker (Fireflies label: Euclid Wong) (not certain).
- **Meet the Morgan Stanley contact in London on 3 August.** The near-term value is introductions to Asian family clients rather than a direct deal. Owner: CEO-side speaker (Fireflies label: Euclid Wong).
- Meet the Keppel counterpart informally, over dinner and conversation, before anything is put in writing as an official proposal. Owner: CEO-side speaker (Fireflies label: Euclid Wong).
- Respond to Keppel's phase-two POC extension email once Sandy sends it, setting out how the second phase would be built jointly. Owner: DXB delivery team.
- Hold the status document back from John until he has returned his suggestions, while answering the specific worries he raised. Owner: DXB office speaker (Fireflies label: jdg-cr02 DXB Office).

## Longer horizon

- [ ] **Rebuild and migrate remaining Tencent Cloud assets into AWS.** The AWS environment is running but the modeling library, test environment, source control and image storage are still on Tencent Cloud, so the transition is incomplete and Janus remains dependent on the old platform. Owner: PJ (not certain). Due Tue 27 Oct.
- [ ] **Launch the mid-August Genesis 3 major version update.** Janus has taken over the Genesis 3 production environment, so the sister company only touches it for major updates and this release falls to the Dubai team, in a month when much of the team is on holiday. Owner: DXB delivery team (not certain). Due Sat 15 Aug.
- Consolidate every remaining workload off Tencent Cloud into AWS so Janus runs a single, auditable environment it fully controls. Horizon: quarter.
- Stand up an in-house AI model-building server that ingests a standard client pack and produces a building model within hours, aiming to disrupt conventional BIM modeling work. Horizon: quarter.
- Standardise client onboarding into one precise, repeatable intake package of documents, photographs and drawings so every engagement starts identically. Horizon: quarter.
- Hand Keppel delivery to the Singapore team and use that handover as the template for supporting the GP hub. Horizon: weeks.
- Reshape the Keppel working relationship into an embedded single team with shared channels such as Slack, rather than vendor-style escalation up and down. Horizon: weeks.
- Keep one stable core team in the Dubai office as the deployment gate, with documented logs proving what was deployed and in what state. Horizon: quarter.
- Get into the market first and raise capital afterwards to build the larger team, rather than hiring ahead of market entry. Horizon: year.

## Context

- **The AWS cutover is incomplete.** The BIM family library used for modeling, the test environment, the source code repository and image storage all still sit on Tencent Cloud, so a second AWS environment must be built and the assets brought over, raising AWS cost.
- Developer access from China was solved by opening a back door into the environment, which the security review treats as a potentially unacceptable exposure that still needs a proper solution.
- The BIM family library is what binds 3D models to Janus's own coding dictionary, the unique codes that tell the AI that an object is a room, a chair or a table; without it automated model recommendation does not work.
- **Keppel signed the phase-one POC closure requirement and agreed to pay for the POC.** The building manager has accepted phase one as complete and phase two now waits on an extension email from Sandy.
- Regional delivery teams are composed of a project manager, digital delivery and solution delivery consultants, while R&D, hardware procurement from China and the modeling team are currently supplied by the sister company rather than by Janus.
- The Dubai team has taken over the Genesis 3 production environment, so the sister company only intervenes for major updates; the next large version lands in mid-August, during the holiday period.
- Board-level relationships at Keppel can win a contract but will not drive a joint-venture-style partnership; the partnership has to be built with the operating team whose own numbers it improves, because the board layer is financial and will not push an idea that is not theirs.
- **Blocked: Interview scheduling for the two shortlisted candidates has stalled.** Nobody has confirmed who arranges the interviews, last week's reply to Matthew went unanswered, and Matthew is out of the country on a visa run rather than in the office.
- **Blocked: Speaker attribution for this meeting cannot be trusted.** Fireflies produced only two labels, the shared Dubai room account and 'Euclid Wong', for four participants, and the voice labelled Euclid Wong is the one making CEO-level commercial and partnership calls while addressing Rosa in the Dubai room, so decision and task ownership needs human confirmation before anything is assigned.

## Open questions

- How should profit be defined and split with Keppel when Keppel can argue the platform and the client relationship are theirs?
- Will the sister company's modeling team eventually be replaced, and by whom and where, once AI is doing the model production?
- What differentiated offering should Janus present to Morgan Stanley, given how different their requirements are from the current product?

## External / other-department follow-ups

- [ ] **Finalise the training program document list and detail pages.** The training structure was finalised across several meetings and the document list is the deliverable that makes the delivery roles usable by regional teams. Owner: [[emma-mccall|Emma McCall]].

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01KYHR4M24RJY7HD47V59DD1Z2).

## Related

- Project: [[aws-migration]] — first agenda item; security review plus incomplete Tencent Cloud cutover
- Project: [[genesis-3]] — production environment taken over by the Dubai team with a major update due mid-August
- Project: [[keppel-poc]] — phase one closure signed and paid; phase two extension pending
- Project: [[training-program]] — document list around 80% complete and delivery roles being finalised
- Vendor: [[aws]] — target cloud platform, cost increase accepted
- Vendor: [[tencent-cloud]] — legacy cloud being exited within three months
- Vendor: [[keppel]] — POC client and proposed 70/30 partnership counterparty
- Vendor: [[morgan-stanley]] — London meeting on 3 August, valued for introductions to Asian family clients
- Person: [[pj]] — designated single bridge for all transition communication and owner of the three-month migration plan
- Person: [[john]] — external reviewer who raised the AWS security questions
- Person: [[steve]] — building an AI server from the gaming side that would automate model generation
- Person: [[henry]] — floated to verify that developer access is closed at end of day
- Person: [[sandy]] — expected to send the Keppel phase-two POC extension email
- Person: [[matthew]] — recruiting contact for the two candidates, out of the country on a visa run
- Person: [[emma-mccall]] — finalising the training program document list
- Person: [[joyce-woo]] — sent the DA email that triggered the legal-meeting question

## Tool mentions

- [[aws]] — target cloud platform under security review and mid-migration
- [[tencent-cloud]] — legacy cloud still holding the modeling library, test environment, source repository and image storage
- [[slack]] — floated as the shared channel to make the Keppel relationship feel like one internal team
