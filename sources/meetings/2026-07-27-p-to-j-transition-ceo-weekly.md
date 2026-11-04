---
type: source
source_type: meeting
title: P to J Transition CEO Weekly
slug: 2026-07-27-p-to-j-transition-ceo-weekly
created: 2026-07-27
captured_by: bonaventure-wong
attendees: [euclid-wong, bonaventure-wong, rosa-wu, jdg-cr02]
duration_min: 33
fireflies_id: 01KYHR4M24RJY7HD47V59DD1Z2
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:18:10Z"
parser_version: 6
summary: "Weekly Persagy-to-Janus transition review between the Dubai office and the CEO side, covering infrastructure, delivery org design, and the Keppel commercial model"
topics: [aws-migration, tencent-cloud-exit, cloud-security, keppel-partnership, poc-commercials, bim-ai-modeling, delivery-org-structure, morgan-stanley]
decisions: [aws-developer-backdoor-treated-as-housekeeping, tencent-cloud-assets-consolidate-into-aws, single-communication-channel-through-pj, third-party-construction-and-hardware-out-of-janus-scope, no-outsourcing-of-modeling-work, defer-replacing-sister-company-rd-support, no-free-pocs, keppel-white-label-partnership-70-30, da-handled-without-joint-legal-meeting]
action_items_count: 8
confidence_overall: medium
original_title: P to J Transition CEO weekly meeting
people_review: clear
speaker_resolution: labelled
people_binding_sha: 3b812a654f4e248d
digest_body_sha: dcba35cb92affcee
related: [p-to-j-transition, persagy, keppel]
---

# P to J Transition CEO Weekly

**Date:** 2026-07-27
**Attendees:** [[euclid-wong]], [[bonaventure-wong]], [[rosa-wu]], [[jdg-cr02]]
**Duration:** 33 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KYHR4M24RJY7HD47V59DD1Z2)

---

## Summary

Weekly Persagy-to-Janus transition review between the Dubai office and the CEO side, covering infrastructure, delivery org design, and the Keppel commercial model. On AWS, the security review from John surfaced a back door opened so China-based developers could reach the environment; the call was to treat it as housekeeping with verified end-of-day closure rather than an architectural failure, and to route every cross-party communication through PJ so Janus retains the knowledge trail. The AWS cutover is incomplete: the BIM family library, the test environment, the source code repository and image storage are still on Tencent Cloud and must be rebuilt in AWS within roughly three months, which will raise AWS spend. On delivery structure, third-party construction, hardware and accessory suppliers were placed outside Janus scope (the client sources them; Janus publishes compatibility requirements and audits), outsourcing of modeling work was rejected outright in favour of AI plus a digital delivery engineer who checks the output, and the sister company's R&D, procurement and modeling support stays in place as backup until AI quality proves out. Keppel signed the phase-one POC closure and agreed to pay, and the target commercial shape is a non-legal joint venture where Keppel fronts the platform and takes 70% of net profit with Janus at 30% and absorbing feature build-out; how profit and business origination are actually defined was left unresolved. Remaining items: a Morgan Stanley meeting in London on 3 August, a company-structure paper going to the CTO on Wednesday, stalled candidate interviews while Matthew is out of the country on a visa run, and a DA that the CEO side refused to escalate into a two-legal-team meeting.

## Decisions

- [[aws-developer-backdoor-treated-as-housekeeping]] — Handle the China developer back door as verified housekeeping, not an architecture change
- [[tencent-cloud-assets-consolidate-into-aws]] — Rebuild remaining Tencent Cloud assets inside AWS within three months
- [[single-communication-channel-through-pj]] — Route all cross-party infrastructure communication through PJ
- [[third-party-construction-and-hardware-out-of-janus-scope]] — Client sources construction and hardware suppliers; Janus sets compatibility and audits (confidence: medium)
- [[no-outsourcing-of-modeling-work]] — No offshore outsourcing of modeling; AI builds, a local engineer verifies
- [[defer-replacing-sister-company-rd-support]] — Keep sister-company R&D, procurement and modeling as backup for now
- [[no-free-pocs]] — No free POCs
- [[keppel-white-label-partnership-70-30]] — Pursue a white-label 70/30 partnership with Keppel rather than a vendor contract (confidence: medium)
- [[da-handled-without-joint-legal-meeting]] — No two-legal-team meeting on the DA (confidence: medium)

## Action items

- [ ] @DXB office speaker (Fireflies label: jdg-cr02 DXB Office) Brief John on the China developer back-door access and propose a closure solution (owner confidence: low)
  - Why: John's AWS security review flagged that a back door was opened so China-based developers could reach the environment. Janus agreed to treat it as housekeeping and to build a permanent solution.
  - Definition of done: John briefed on how and why the access exists, with a written Janus closure plan in his hands.
  - Depends / related: Depends on John (external reviewer), the AWS environment owners, and PJ as the single communication bridge.
  - Owner reasoning: First-person commitment from the Dubai-side speaker, but that speaker is a shared conference-room account so the individual cannot be named with confidence.
  - Parent task hint: AWS security review remediation
  - Related existing tasks: AWS security review remediation
  - Dedupe search terms: back door, AWS security review, John, China developers, access closure
  - Evidence: jdg-cr02 DXB Office: That is something I need to tell John to about. We need to build a solution for that.
- [ ] @Henry Verify end-of-day closure of temporary developer access to AWS (owner confidence: low)
  - Why: Janus agreed to treat the open developer back door as housekeeping. That only holds if closure is verified daily.
  - Definition of done: A recorded daily verification that developer access into AWS is closed at end of day.
  - Depends / related: Depends on AWS access administration and the China-based development team; feeds John's security review response.
  - Owner reasoning: Named tentatively by the CEO-side speaker with 'maybe Henry has to make sure'; Henry is not on the roster and did not accept the task in the meeting.
  - Parent task hint: AWS security review remediation
  - Related existing tasks: AWS security review remediation
  - Dedupe search terms: Henry, access closure, AWS, end of day check, back door
  - Evidence: Euclid Wong: Maybe Henry has to make sure. At the end of the day, is it closed?
- [ ] @PJ Rebuild and migrate remaining Tencent Cloud assets into AWS (due: 2026-10-27; owner confidence: medium)
  - Why: AWS is live but the BIM family library, test environment, source repository and image storage remain on Tencent Cloud, leaving the transition unfinished and Janus dependent on the old cloud. The CEO side accepted the resulting AWS cost increase.
  - Definition of done: All four asset classes running in AWS; Tencent Cloud no longer needed for modeling, test, source control or images.
  - Depends / related: Depends on PJ's three-month plan, sister-company access to Tencent Cloud, and approved AWS spend increase.
  - Owner reasoning: The CEO-side speaker pointed to PJ's own three-month plan and told the Janus teams to support him with whatever he needs; PJ is external to the roster so no slug is assigned. The due date is the end of the three-month window stated in the meeting.
  - Parent task hint: Tencent Cloud to AWS migration
  - Related existing tasks: Tencent Cloud to AWS migration
  - Dedupe search terms: Tencent Cloud, AWS migration, BIM family library, source code repository, image storage
  - Evidence: jdg-cr02 DXB Office: This may cause the rise of the cost in aws.
- [ ] @DXB delivery team Launch the mid-August Genesis 3 major version update (due: 2026-08-15; owner confidence: low)
  - Why: The Dubai team has taken over the Genesis 3 production environment; the sister company only intervenes for major updates, and a large new version lands in mid-August during holiday season.
  - Definition of done: New Genesis 3 version launched in production with confirmation from the Dubai team.
  - Depends / related: Depends on the sister company's release package and on holiday coverage in August.
  - Owner reasoning: Reported as a team obligation by the Dubai-side speaker with no individual named; the Dubai office now owns the Genesis 3 production environment. Due date is the stated mid-August window.
  - Parent task hint: Genesis 3 production handover
  - Related existing tasks: Genesis 3 production handover
  - Dedupe search terms: Genesis 3, production environment, version launch, mid August release
  - Evidence: jdg-cr02 DXB Office: Taking over the Genesis 3 production environment.
- [ ] @emma-mccall Finalise the training program document list and detail pages
  - Why: The training structure was settled over several meetings; the document list is the artefact regional delivery teams will actually use, and it is roughly 80% complete.
  - Definition of done: Training document list and site finalised and reviewed with no outstanding detail items.
  - Depends / related: Depends on the delivery role definitions and on the ruling that third-party construction and hardware suppliers sit outside Janus scope.
  - Owner reasoning: Emma is named explicitly as the person working on the details and reviewing the material; she is the training lead on the roster.
  - Parent task hint: Training program build-out
  - Related existing tasks: Training program build-out
  - Dedupe search terms: training document list, Emma McCall, training program, delivery roles
  - Evidence: jdg-cr02 DXB Office: Yeah, Maybe 80% finished.
- [ ] @DXB office speaker (Fireflies label: jdg-cr02 DXB Office) Share the team structure paper with the CTO on Wednesday (due: 2026-07-29; owner confidence: low)
  - Why: The delivery team structure is unresolved and Janus wants the CTO to propose the structure rather than review a finished answer.
  - Definition of done: Paper delivered to the CTO on Wednesday and his suggestions received.
  - Depends / related: Depends on CTO availability; feeds the delivery team structure design.
  - Owner reasoning: First-person commitment from the Dubai-side speaker, who is recorded only as a shared room account.
  - Parent task hint: Delivery team structure design
  - Related existing tasks: Delivery team structure design
  - Dedupe search terms: CTO, structure paper, delivery team structure, Wednesday review
  - Evidence: jdg-cr02 DXB Office: But like you said we just like him to give us the structure or the suggestions.
- [ ] @DXB office speaker (Fireflies label: jdg-cr02 DXB Office) Confirm with Matthew who schedules interviews for the two shortlisted candidates (owner confidence: low)
  - Why: Two candidates are waiting, a reply to Matthew went unanswered last week, and nobody has confirmed who arranges the interviews; Matthew is out of the country obtaining a visa.
  - Definition of done: Named owner for interview scheduling and interviews booked for both candidates.
  - Depends / related: Depends on Matthew in recruiting and on his return from the visa run.
  - Owner reasoning: Raised by the Dubai-side speaker, who said he still needs to check with Matthew and then that he needs to tell him about the visa situation; the individual behind the room account is unresolved.
  - Parent task hint: Dubai delivery hiring
  - Related existing tasks: Dubai delivery hiring
  - Dedupe search terms: Matthew, candidate interviews, hiring pipeline, interview scheduling
  - Evidence: jdg-cr02 DXB Office: I haven't checked with Matthew about hiring because now we only have two candidates and waiting for more.
- [ ] @CEO-side speaker (Fireflies label: Euclid Wong) Draft the Keppel combined-partnership proposal after the in-person meeting (owner confidence: low)
  - Why: Phase one of the Keppel POC is signed and paid and phase two is pending. The target structure is an unofficial joint venture where Keppel fronts the platform at 70% of net and Janus takes 30% while funding feature build-out.
  - Definition of done: Written proposal covering target clients, split, outcome-based mechanics and Janus-funded support.
  - Depends / related: Depends on an informal meeting with the Keppel counterpart first, on Sandy's phase-two extension email, and on agreeing how profit and origination are defined.
  - Owner reasoning: Clear first-person commitment from the CEO-side speaker, but the Fireflies label for that voice is contested, so no roster slug is asserted.
  - Parent task hint: Keppel partnership
  - Related existing tasks: Keppel partnership, Keppel POC phase two
  - Dedupe search terms: Keppel, partnership proposal, 70/30 split, outcome based, joint venture
  - Evidence: Euclid Wong: I think first I need to meet him and then we have chitchat proposal is to official without having that dinner and everything.

## 🎯 This week

- CEO-side speaker (Fireflies label: Euclid Wong): Meet the Morgan Stanley contact in London on 3 August; the near-term value is introductions to Asian family clients rather than a direct deal.
- CEO-side speaker (Fireflies label: Euclid Wong): Meet the Keppel counterpart informally, over dinner and conversation, before anything is put in writing as an official proposal.
- DXB delivery team: Respond to Keppel's phase-two POC extension email once Sandy sends it, setting out how the second phase would be built jointly.
- DXB office speaker (Fireflies label: jdg-cr02 DXB Office): Hold the status document back from John until he has returned his suggestions, while answering the specific worries he raised.

## 🏔️ Long horizon

- Consolidate every remaining workload off Tencent Cloud into AWS so Janus runs a single, auditable environment it fully controls. (horizon: quarter)
- Stand up an in-house AI model-building server that ingests a standard client pack and produces a building model within hours, aiming to disrupt conventional BIM modeling work. (horizon: quarter)
- Standardise client onboarding into one precise, repeatable intake package of documents, photographs and drawings so every engagement starts identically. (horizon: quarter)
- Hand Keppel delivery to the Singapore team and use that handover as the template for supporting the GP hub. (horizon: weeks)
- Reshape the Keppel working relationship into an embedded single team with shared channels such as Slack, rather than vendor-style escalation up and down. (horizon: weeks)
- Keep one stable core team in the Dubai office as the deployment gate, with documented logs proving what was deployed and in what state. (horizon: quarter)
- Get into the market first and raise capital afterwards to build the larger team, rather than hiring ahead of market entry. (horizon: year)

## Findings

- The AWS cutover is incomplete: the BIM family library used for modeling, the test environment, the source code repository and image storage all still sit on Tencent Cloud, so a second AWS environment must be built and the assets brought over, raising AWS cost.
- Developer access from China was solved by opening a back door into the environment, which the security review treats as a potentially unacceptable exposure that still needs a proper solution.
- The BIM family library is what binds 3D models to Janus's own coding dictionary, the unique codes that tell the AI that an object is a room, a chair or a table; without it automated model recommendation does not work.
- Keppel signed the phase-one POC closure requirement and agreed to pay for the POC; the building manager has accepted phase one as complete and phase two now waits on an extension email from Sandy.
- Regional delivery teams are composed of a project manager, digital delivery and solution delivery consultants, while R&D, hardware procurement from China and the modeling team are currently supplied by the sister company rather than by Janus.
- The Dubai team has taken over the Genesis 3 production environment, so the sister company only intervenes for major updates; the next large version lands in mid-August, during the holiday period.
- Board-level relationships at Keppel can win a contract but will not drive a joint-venture-style partnership; the partnership has to be built with the operating team whose own numbers it improves, because the board layer is financial and will not push an idea that is not theirs.

## Open questions

- How should profit be defined and split with Keppel when Keppel can argue the platform and the client relationship are theirs?
- Will the sister company's modeling team eventually be replaced, and by whom and where, once AI is doing the model production?
- What differentiated offering should Janus present to Morgan Stanley, given how different their requirements are from the current product?

## Blockers

- Interview scheduling for the two shortlisted candidates has stalled: nobody has confirmed who arranges the interviews, last week's reply to Matthew went unanswered, and Matthew is out of the country on a visa run rather than in the office.
- Speaker attribution for this meeting cannot be trusted: Fireflies produced only two labels, the shared Dubai room account and 'Euclid Wong', for four participants, and the voice labelled Euclid Wong is the one making CEO-level commercial and partnership calls while addressing Rosa in the Dubai room, so decision and task ownership needs human confirmation before anything is assigned.

## Tool mentions

- [[aws]] — target cloud platform under security review and mid-migration
- [[tencent-cloud]] — legacy cloud still holding the modeling library, test environment, source repository and image storage
- [[slack]] — floated as the shared channel to make the Keppel relationship feel like one internal team

## Topics

- aws-migration
- tencent-cloud-exit
- cloud-security
- keppel-partnership
- poc-commercials
- bim-ai-modeling
- delivery-org-structure
- morgan-stanley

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

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KYHR4M24RJY7HD47V59DD1Z2)
