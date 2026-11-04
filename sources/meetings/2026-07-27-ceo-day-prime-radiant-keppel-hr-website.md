---
type: source
source_type: meeting
title: "CEO Day: Prime Radiant, Keppel, HR and Website"
slug: 2026-07-27-ceo-day-prime-radiant-keppel-hr-website
created: 2026-07-27
captured_by: bonaventure-wong
attendees: [bonaventure-wong, speaker-1, speaker-5, speaker-3]
duration_min: 240
fireflies_id: 01KYHM0MTN1PS9H0RC1NX6W67R
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:18:09Z"
parser_version: 6
summary: "A four-hour rolling recording of Bonaventure Wong's working day, covering four back-to-back sessions"
topics: [prime-radiant-rollout, monday-com-automation, keppel-poc, hr-operations, uk-entity-setup, website-launch, cloud-migration, partnership-economics]
decisions: [monday-boards-by-department-not-person, prime-radiant-canonical-store-of-reasoning, slack-as-inter-department-agent-bus, no-free-pocs, keppel-commercial-joint-venture-70-30, singapore-roundtable-september, no-low-cost-outsourcing-of-modelling, linkedin-pilot-hiring-package, website-publish-at-seventy-percent, steve-kramer-start-september-singapore, hr-exit-end-of-month-with-notice-in-lieu]
action_items_count: 14
confidence_overall: medium
original_title: "Jul 27, 03:05 PM"
related: [2026-07-24-it-team-meeting, 2026-07-27-town-hall, prime-radiant, keppel]
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [speaker-1, speaker-5, speaker-3]
people_binding_sha: 145f727a1d1c2466
meeting_qa_score: 0.62
meeting_qa_status: awaiting-curator
meeting_qa_version: 1
meeting_qa_blocked_on: "ambiguous_source, other, person_merge, privacy"
meeting_qa_blocked_count: 5
meeting_qa_at: 2026-10-05T09:08:47Z
digest_body_sha: bbe60235de45a5dd
---

# CEO Day: Prime Radiant, Keppel, HR and Website

**Date:** 2026-07-27
**Attendees:** [[bonaventure-wong]], Speaker 1 (unconfirmed: Michael), Speaker 5 (unconfirmed: Andrew), Speaker 3 (unconfirmed: Mariam)
**Duration:** 240 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KYHM0MTN1PS9H0RC1NX6W67R)

---

## Summary

A four-hour rolling recording of Bonaventure Wong's working day, covering four back-to-back sessions. With Michael he reviewed the first live run of the Prime Radiant to Monday.com standup pipeline: agenda items were stale or wrongly attributed, tasks are being generated from the Fireflies summary rather than the raw transcript, and the confidentiality setting is so high that no meeting content reaches Monday or is debuggable by Michael. They agreed to restructure Monday boards from per-person 1:1s to departments, to organise tasks week-by-week with rolling due dates, to keep the Prime Radiant (not the CRM or Monday) as the store of reasoning, and to run the system across everyone for a week with a Thursday review; Slack with Prime Radiant bots is the intended inter-department bus, gated on a cloud build that is itself gated on a pending hire. With the delivery/PM lead he covered Keppel: Phase 1 POC formally accepted and chargeable ('no free POCs'), Phase 2 to be handed to the Singapore team, and a proposed commercial (non-legal) 70/30 joint venture where the platform is 'yours, powered by us'; a security issue was raised where a back door was opened on AWS for China-based developers and parts of the stack still sit on Tencent Cloud. The HR session covered Matthew's onboarding handover, 100+ CVs for Head of Marketing and Growth, the approved $8,926 six-month LinkedIn pilot, Singlife undercutting AIA on Singapore health cover by roughly SGD 7,500, a TMF Group payroll proposal spanning UK HMRC and Singapore CPF, and an org-chart rewrite; the same block contains a termination conversation naming Mariam. Andrew walked the new website, headline changed to 'Real Asset Intelligence', agreeing to publish at ~70% and iterate, add a 'journey of the data' illustration, and lock the Singapore roundtable for the third week of September rather than deferring it to the November FinTech Festival. The final hour is personal and domestic chatter with the recorder left running.

## Decisions

- [[monday-boards-by-department-not-person]] — Monday boards restructured by department, not per person
- [[prime-radiant-canonical-store-of-reasoning]] — Prime Radiant, not CRM or Monday, holds the reasoning (confidence: medium)
- [[slack-as-inter-department-agent-bus]] — Slack becomes the inter-department agent bus (confidence: medium)
- [[no-free-pocs]] — No free proofs of concept
- [[keppel-commercial-joint-venture-70-30]] — Keppel engaged as a 70/30 commercial partnership, not a vendor (confidence: medium)
- [[singapore-roundtable-september]] — Singapore roundtable stays in September
- [[no-low-cost-outsourcing-of-modelling]] — No low-cost outsourcing of modelling and delivery capability
- [[linkedin-pilot-hiring-package]] — LinkedIn six-month pilot package approved for hiring (confidence: medium)
- [[website-publish-at-seventy-percent]] — Publish the website at ~70% and iterate (confidence: medium)
- [[steve-kramer-start-september-singapore]] — Steve Kramer starts in September, based with the client (confidence: medium)
- [[hr-exit-end-of-month-with-notice-in-lieu]] — HR team member exited with pay in lieu of notice (confidence: medium)

## Action items

- [ ] @bonaventure-wong Prompt Claude to convert Monday 1:1 boards into department boards (raised by an unconfirmed speaker)
  - Why: Per-person 1:1 boards fragment departmental work and make cross-department views harder to read. The CEO asked for department-level boards instead.
  - Definition of done: Every Monday board is named and grouped by department; multi-person departments share one board; no board is named after an individual 1:1.
  - Depends / related: Depends on Monday board privacy settings, Claude Monday access and Michael for the prompt wording. Related to the Prime Radiant to Monday standup pipeline.
  - Owner reasoning: Direct delegation from Michael to Bonaventure, and structurally necessary: board privacy was locked down so that only Bonaventure can see and edit all boards, which Michael states explicitly in the same exchange.
  - Parent task hint: Prime Radiant to Monday.com rollout
  - Related existing tasks: Monday commentary skill, Prime Radiant to Monday standup pipeline
  - Dedupe search terms: monday board, department board, 1:1 board, board privacy
  - Evidence: Speaker 1 [09:54]: So you need to issue a prompt to Claude saying Change it from 101.
- [ ] @bonaventure-wong Rewrite the standup skill to schedule tasks week by week with rolling due dates (raised by an unconfirmed speaker; owner confidence: medium)
  - Why: Tasks inherit the date of the meeting that created them, so re-discussed items keep stale due dates and the weekly brief cannot separate last week's discussion from this week's work.
  - Definition of done: Running the skill produces week-grouped items; new tasks default to the current week and re-discussed tasks have due dates advanced.
  - Depends / related: Depends on the Monday commentary skill file, Michael and a first week of live pipeline data. Related to the daily/weekly brief.
  - Owner reasoning: Michael told Bonaventure the skill can simply be prompted to change format and that he owns his own skill file; Bonaventure had already articulated the week-by-week shape he wants, but no explicit first-person commitment was made.
  - Parent task hint: Prime Radiant to Monday.com rollout
  - Related existing tasks: Monday commentary skill, daily/weekly brief
  - Dedupe search terms: standup skill, due date rollover, week by week, monday commentary skill
  - Evidence: Speaker 2 [15:34]: The default is this week.
- [ ] @bonaventure-wong Remove mis-attributed agenda items from the CEO Monday board (raised by an unconfirmed speaker; owner confidence: medium)
  - Why: The first live pipeline run routed items from other people's meetings onto the CEO board, which erodes trust in the board and shows the routing is too permissive.
  - Definition of done: Both items removed from the CEO board and the mis-routing cause recorded for the pipeline fix.
  - Depends / related: Depends on Prime Radiant meeting ingestion routing and Michael. Related to the Prime Radiant to Monday standup pipeline.
  - Owner reasoning: Bonaventure owns the board and said 'take that off' during the review; Michael identified the items. Neither stated explicitly who would execute the deletion.
  - Parent task hint: Prime Radiant to Monday.com rollout
  - Related existing tasks: Prime Radiant to Monday standup pipeline
  - Dedupe search terms: singapore data sovereignty, intercompany accounting, mis-routed board item
  - Evidence: Speaker 1 [05:06]: Okay, so does the intercompany and the Singapore data software don't belong here.
- [ ] (speaker unconfirmed) Set up and train Joyce Woo on Claude and Prime Radiant for the Keppel account (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Joyce is the sole point of contact for Keppel, the reference client, and her meetings are currently not captured at all. Some in-person meetings were never recorded.
  - Definition of done: Joyce has Claude, Obsidian and Prime Radiant running with nightly ingestion, has completed one guided session, and one Keppel meeting has flowed end to end into Monday.
  - Depends / related: Depends on Joyce's availability in Singapore, Claude provisioning, the confidentiality filtering decision, and Emma McCall for the training course.
  - Owner reasoning: Michael raised it as a priority, described the exact install/configure/train sequence and said 'I need to go to Singapore' to do it, but no date or firm commitment was given and Bonaventure pushed back that it is behaviour rather than training.
  - Parent task hint: Prime Radiant department rollout
  - Related existing tasks: Prime Radiant department rollout, Keppel account management
  - Dedupe search terms: joyce woo, prime radiant onboarding, keppel point of contact, claude account
  - Evidence: Speaker 1 [38:57]: So at a bare minimum she's got to start recording on her phone every meeting.
- [ ] @Delivery/PM lead (unresolved speaker) with IT support Close the AWS back-door access opened for China-based developers (raised by @bonaventure-wong; owner confidence: low)
  - Why: A temporary access route was opened on AWS for China-based developers and is an unacceptable security exposure from the AWS partner's point of view. The CEO wants documented logs that survive an audit.
  - Definition of done: Route closed, a named owner runs a daily end-of-day check, and the change is recorded in the audit log.
  - Depends / related: Depends on John (AWS), IT Ops and the China-based development team's working arrangements. Related to the AWS migration.
  - Owner reasoning: The speaker who raised it said 'we need to build a solution for that' but the transcript uses generic Speaker labels and the only name attached to the daily-close duty is garbled ('Henry'). Owner must be confirmed before this becomes an assignable Monday item.
  - Parent task hint: AWS environment hardening
  - Related existing tasks: AWS migration, security and audit posture
  - Dedupe search terms: aws back door, china developers access, security housekeeping, audit log
  - Evidence: Speaker 2 [77:00]: So if someone has somebody Henry has to make sure at the end of the day it's close.
- [ ] @bonaventure-wong Draft the Keppel Phase 2 partnership proposal after an informal meeting
  - Why: Keppel accepted Phase 1 and the extension is pending. Without a defined commercial model the delivery team cannot answer Keppel's likely claim that the platform value is theirs.
  - Definition of done: A written Phase 2 proposal covering profit split, target clients, outcome basis and disclosure boundaries, issued after the informal meeting.
  - Depends / related: Depends on the informal meeting with the Keppel lead, Sammy's extension email, a legal view on competitor disclosure, and the Singapore team handover.
  - Owner reasoning: First-person commitment by Bonaventure, who also stated that a formal proposal ahead of the informal conversation would be premature and that he needs to see the buildings first.
  - Parent task hint: Keppel engagement
  - Related existing tasks: Keppel POC, Keppel phase 2 extension
  - Dedupe search terms: keppel proposal, phase 2 poc, 70/30 profit split, commercial joint venture
  - Evidence: Speaker 2 [97:22]: I think first I need to meet him and then we have a chit chat.
- [ ] (speaker unconfirmed) Update the org chart and split out a Singapore entity sheet (raised by @bonaventure-wong; owner confidence: low)
  - Why: Staff are asking HR for the org chart and the current version is out of date against the roles now being hired, including Head of Commercial Singapore.
  - Definition of done: Updated org chart sent to the CEO with the agreed role changes plus a separate, templatable Singapore entity tab.
  - Depends / related: Depends on CEO sign-off, the CTO hire deciding on Head of Infrastructure, and a handover to Matthew if the HR owner departs.
  - Owner reasoning: First-person commitment by the HR speaker, but the speaker identity is inferred from content rather than a labelled name, and the same session contains that person's exit conversation, so the task may need to transfer to Matthew or Theresa Wong.
  - Parent task hint: HR operating documentation
  - Related existing tasks: UK entity setup, Singapore entity setup
  - Dedupe search terms: org chart, singapore entity, head of commercial, chief platform officer
  - Evidence: Speaker 3 [124:33]: Because I For myself I'm working because people are asking me the OR charts so I need.
- [ ] (speaker unconfirmed) Obtain Singlife contract terms for Singapore health insurance and put forward for approval (owner confidence: low)
  - Why: Singlife quotes roughly SGD 4,000 company cash outlay against AIA's SGD 11,500 for comparable cover and will write a two-person employer policy, so there is a material saving available.
  - Definition of done: Signed-off Singlife terms, conditions and payment schedule submitted to the CEO with the AIA comparison attached.
  - Depends / related: Depends on Singlife, Joyce Woo's existing upgraded MediSave cover and CEO approval. Related to Singapore entity setup.
  - Owner reasoning: First-person commitment by the HR speaker, whose identity is inferred from content rather than a speaker label; the same session contains that person's exit, so the task may need reassignment.
  - Parent task hint: Singapore entity setup
  - Related existing tasks: Singapore entity setup, employee benefits
  - Dedupe search terms: singlife, aia, singapore health insurance, medisave
  - Evidence: Speaker 3 [119:50]: So we're seeing where AIA is charging US company cash outlay is 11,000 Singaporean dollars.
- [ ] (speaker unconfirmed) Add a scoring rubric for the AI Software Engineer role (owner confidence: low)
  - Why: A rubric exists for Head of Marketing and Growth but not for the technical role, so the two candidates received cannot be scored consistently and interviews will not be comparable.
  - Definition of done: A scoring rubric for AI Software Engineer is live in the recruitment application system and used to score at least one candidate.
  - Depends / related: Depends on Jehad Altoutou for the HR system and hiring manager input on technical criteria.
  - Owner reasoning: Raised by the HR speaker as outstanding work on the recruitment application system; identity inferred from content, and ownership may transfer with the exit.
  - Parent task hint: Recruitment system build
  - Related existing tasks: recruitment application system, AI Software Engineer vacancy
  - Dedupe search terms: rubric score, ai software engineer, recruitment application, candidate scoring
  - Evidence: Speaker 3 [121:45]: Just the Rubik score we need to.
- [ ] (speaker unconfirmed) A/B test the white versus yellow logo treatment on the website hero (raised by @bonaventure-wong)
  - Why: The CEO's objection is that the hero reads as all white and loses the brand yellow; the counter-argument is that black type will not work over the glass effect, so the trade-off needs to be seen.
  - Definition of done: Two hero variants produced, reviewed with the CEO, one selected for the published site.
  - Depends / related: Depends on the Janus brand guidelines, the glass-effect hero treatment and CEO review.
  - Owner reasoning: First-person commitment by Andrew in direct response to Bonaventure's objection that the first impression is too white and does not show the brand yellow.
  - Parent task hint: Website rebuild
  - Related existing tasks: website rebuild
  - Dedupe search terms: logo white yellow, hero A/B, glass effect, janus brand yellow
  - Evidence: Speaker 2 [141:50]: You know, it's not showing the yellow.
- [ ] (speaker unconfirmed) Add a journey-of-the-data illustration to the website (raised by @bonaventure-wong)
  - Why: Investors and FAQ audiences consistently mistake Janus for a SaaS platform; the missing artefact is a picture of how data flows from a building upward. The current deck is too wordy to carry it.
  - Definition of done: A data-journey illustration live under the institutional section of the site and reused in the sales deck.
  - Depends / related: Depends on the CEO for the narrative, Steve Kramer for demo visuals and Joyce Woo's deck.
  - Owner reasoning: Andrew restated the commitment back to Bonaventure as his own next step and said he would capture that part of the conversation.
  - Parent task hint: Website rebuild
  - Related existing tasks: website rebuild, sales deck
  - Dedupe search terms: journey of the data, data flow illustration, financial institutions section, sales deck
  - Evidence: Speaker 2 [158:38]: I want a more like illustrated from how a data from a building and how it goes up
- [ ] (speaker unconfirmed) Fix website navigation and align the careers page with the approved design (raised by an unconfirmed speaker)
  - Why: The careers page was built against an earlier design and is visually inconsistent; it is the landing point for the newly purchased LinkedIn job postings and will carry candidate traffic.
  - Definition of done: No hamburger bar on desktop and the careers page matches the approved design system, verified on desktop and mobile.
  - Depends / related: Depends on Jehad Altoutou for the code changes and the original design reference. Related to the LinkedIn job postings.
  - Owner reasoning: Andrew is walking his own site build and identified both defects; Bonaventure independently queried why the careers page looks different.
  - Parent task hint: Website rebuild
  - Related existing tasks: website rebuild, LinkedIn job postings
  - Dedupe search terms: hamburger bar, careers page, design system, mobile nav
  - Evidence: Speaker 5 [148:20]: Because we were working on the original design that draw gave us and jab went off and did that
- [ ] (speaker unconfirmed) Lock the third week of September for the Singapore roundtable (raised by @bonaventure-wong)
  - Why: The event has been pushed back twice internally, which is a credibility risk. The CEO wants it held before the pipeline of roughly twelve target clients is approached, with Keppel as the reference case.
  - Definition of done: Confirmed date in the third week of September with no clash against known market events, and the invitation list started.
  - Depends / related: Depends on Joyce Woo's Temasek and CapitaLand meetings, the Keppel reference case, Andrew's Singapore trip and CEO travel.
  - Owner reasoning: Andrew proposed the specific week and owns the event plan; Bonaventure accepted and added the conflict check as the condition.
  - Parent task hint: Singapore roundtable
  - Related existing tasks: Singapore roundtable, Singapore go-to-market
  - Dedupe search terms: singapore roundtable, september event, fintech festival, invitation list
  - Evidence: Speaker 2 [170:18]: Just make sure there's no conflict or something.
- [ ] @andrey-timokhov Provision Peter, incoming legal counsel, with the legal account and Drive storage (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Peter is joining as legal counsel while the NDA cycle with Keppel's legal team is already running, so he needs access immediately. Google Drive is judged sufficient for now.
  - Definition of done: Peter can log into the legal account, has Drive storage, and has confirmed whether further tooling is required.
  - Depends / related: Depends on the CEO sending the password, the existing legal email account and Peter's start date.
  - Owner reasoning: Bonaventure addressed the instruction to 'Andre' and said he had emailed the team with Peter copied; the roster maps Andre to Andrey Timokhov in IT Ops, but the transcript uses a generic speaker label for the recipient.
  - Parent task hint: New joiner IT provisioning
  - Related existing tasks: new joiner IT provisioning
  - Dedupe search terms: peter legal counsel, legal email account, google drive provisioning, onboarding access
  - Evidence: Speaker 2 [211:53]: Andre I sent you guys email cc'd to Peter and he's coming on as illegal.

## 🎯 This week

- Team: Run the Prime Radiant to Monday pipeline across everyone's system for the week and review the results together on Thursday, once there are more data points. (speaker unconfirmed)
- @bonaventure-wong Travel to London next week and meet the Morgan Stanley contact on 3 August about building their complete AI stack and opening doors to family-office clients in Asia and Europe.
- HR, Andrew and Matthew: Hold the online shortlist review tomorrow with Andrew and Matthew for the Head of Marketing and Growth role, focusing on hands-on candidates rather than desk-based ones. (speaker unconfirmed)
- @joyce-woo Meet Temasek this week and follow with CapitaLand, building the invitation list for the September Singapore roundtable through the REIT sensor angle. (raised by @bonaventure-wong)
- Andrew: Push the website to a publishable state by the end of the week, replacing the hero image, filling copy gaps and tidying typography. (speaker unconfirmed)
- Keppel (Sammy): Await Keppel's email extending the POC into Phase 2 and prepare the reply setting out how the second phase is built jointly.

## 🏔️ Long horizon

- Move the Prime Radiant off individual laptops into a cloud-hosted system, which is the critical path for Slack bots, dashboards and any rollout beyond the current handful of users; it is gated on a pending hire with possible help from John on AWS. (horizon: quarter; speaker unconfirmed)
- Put Prime Radiant agents into the production Slack workspace so departments and their vaults communicate through visible agent participation rather than invisible background jobs. (horizon: quarter; speaker unconfirmed)
- Build the continuous organisational knowledge system into a robust, scalable product that captures tacit distributed knowledge, on the basis that this is the genuinely AI-native capability and is saleable to other companies, starting with the Morgan Stanley private equity stack request. (horizon: year; speaker unconfirmed)
- Reposition Janus from a real-estate and financial-institution story to an AI technology company whose first platform happens to be the building, adding asset operators, BIM and certification as distinct lines and extending the addressable set to e-commerce and insurance. (owner: @bonaventure-wong; horizon: quarter)
- Use low-cost BIM modelling as a funnel: sign clients onto BIM at a low ticket price, make them Janus-enabled on the platform, and convert a meaningful share into full platform customers. (horizon: quarter; speaker unconfirmed)
- Replace company-wide town halls with C-suite 1:1s supported by an automated daily brief, as the operating rhythm for a company growing past the point where a town hall works. (owner: @bonaventure-wong; horizon: year)
- Introduce internal certification for the tools and methods the company uses, with Emma building the training course even though the underlying system is still a moving target. (owner: @emma-mccall; horizon: quarter)
- Stand up the UK entity in parallel with Singapore, covering the employee handbook, GDPR and Data Protection Act 2018 compliance, right-to-work processing, insurance and HMRC obligations. (horizon: quarter)

## Findings

- The automation that populates Monday.com is building tasks from the Fireflies-generated meeting summary rather than reprocessing the raw transcript, which is why the breakdown is materially worse than when the same work was prompted by hand. (speaker unconfirmed)
- The Prime Radiant's confidentiality setting is turned so high that every meeting is classified confidential, so nothing passes through to Monday for Michael and neither he nor Jehad can debug the pipeline. (speaker unconfirmed)
- Differences between frontier LLMs are narrowing to the point of near-irrelevance for this use case; the differentiating power sits in the continuous learning system layered on top, which can run on any model. (speaker unconfirmed)
- The Prime Radiant loop worked on Fireflies, Claude and Linear alone before Obsidian was added; Obsidian contributed knowledge and understanding rather than the core transcript-to-task mechanism. (speaker unconfirmed; confidence: medium)
- Prime Radiant adoption is uneven: Andrew is furthest ahead and was the first, Emma is spinning up, the PM group is on it, the admins are not, and Ann has Claude for budget work but no vault of her own. (speaker unconfirmed; confidence: medium)
- Keppel has formally accepted the Phase 1 proof of concept and agreed to pay for it; the second phase extension is expected by email and would hand over to the Singapore team with support from behind. (confidence: medium)
- Part of the platform stack still sits on Tencent Cloud - the BIM fabric/family library used for modelling, the test environment, the source code repository and image storage - even though the AWS environment is live, and a temporary access route was opened for the China-based developers. (confidence: medium)
- Singlife quotes a company cash outlay of around SGD 4,000 for the Singapore health cover against AIA's SGD 11,500 for a comparable plan, and is willing to write the policy for a two-person employer. (speaker unconfirmed; confidence: medium)
- TMF Group, based in Dubai, has proposed a single payroll solution covering UK national insurance, pension auto-enrolment and HMRC alongside Singapore CPF obligations and IR8A filing, for a one-time fee plus ongoing charges. (speaker unconfirmed; confidence: medium)
- Recruitment volume is highly asymmetric: over 100 CVs were received for Head of Marketing and Growth, while only two candidates have come through for the technical role, and one of those is held up on a visa. (speaker unconfirmed; confidence: medium)
- The UAE does not permit virtual phone numbers for companies; a number must be registered in person with a fingerprint, so the website cannot carry a UAE contact number. (stated by @bonaventure-wong)
- Investors and prospects consistently read Janus as a SaaS platform, which Bonaventure attributes to the absence of an artefact showing how the data actually moves from a building through the system. (stated by @bonaventure-wong; confidence: medium)
- The Accor group tried to roughly double the rate on the long-stay team rooms; pushback on the grounds that five of roughly 500 rooms are occupied by year-long guests held the increase at 31 August and secured a commitment from the sales director to look at reducing the price. (confidence: medium)

## Open questions

- How should confidentiality be tiered in the Prime Radiant so that knowledge reaches the people and systems that need it without exposing genuinely sensitive material? (speaker unconfirmed)
- Who or what adjudicates conflicting information between departmental Prime Radiant vaults, and does the company need a dedicated data-quality owner? (raised by @bonaventure-wong)
- Where is the boundary between the CRM as an interaction log and the Prime Radiant as the store of understanding, once a prospect converts into a delivery project? (speaker unconfirmed)
- How should the Keppel profit split be defined so that Keppel cannot reasonably claim the platform value as its own contribution?
- Should the Janus client platform be delivered as a downloadable application rather than as a web app? (raised by @bonaventure-wong)
- Should the modelling team currently supplied by the sister company be replaced once AI output quality has been verified?

## Blockers

- Prime Radiant meeting notes are all classified confidential, so no meeting content reaches Monday for Michael and the pipeline cannot be debugged from outside Bonaventure's machine. (blocks: [[prime-radiant]]; owner: @bonaventure-wong)
- Board privacy was set so that each Monday board is visible only to its owner, so Michael and Jehad cannot see or change the other departments' boards and must hand prompts to Bonaventure instead. (blocks: [[monday-com]]; owner: @bonaventure-wong)
- A cross-department item on the CEO board is explicitly blocked and was identified as the same block that broke the Linear sync. (speaker unconfirmed)
- The Slack agent rollout cannot progress beyond a prototype because the bot runs on Michael's laptop and needs the cloud version of the Prime Radiant, which in turn waits on the pending hire. (blocks: [[prime-radiant]]; speaker unconfirmed)
- Joyce cannot feed Keppel knowledge into the Prime Radiant because she has no Claude account and no nightly ingestion job on her machine. (blocks: [[joyce-woo]]; speaker unconfirmed)
- Getting transcripts out is still the blocker on the Prime Radiant root pipeline. (blocks: [[prime-radiant]]; speaker unconfirmed)
- Singapore customer acquisition is slow because there is no commercial hire in place; Bonaventure is interviewing for Head of Commercial Singapore. (owner: @bonaventure-wong)
- Nobody in the meeting could say who is arranging the interviews for the two technical candidates, one of whom is held up obtaining a visa.

## Tool mentions

- [[monday-com]] — task system of record being restructured from 1:1 to department boards and fed by the standup skill
- [[fireflies]] — meeting capture source feeding the Prime Radiant and Monday pipeline
- [[claude]] — the glue between transcripts and Monday, and the per-person assistant being rolled out
- [[obsidian]] — the vault layer of the Prime Radiant, holding frontmatter tags, confidence levels and selective context loading
- [[slack]] — proposed communication bus between departmental vaults, with a Prime Radiant bot prototype running on Michael's laptop
- [[linear]] — engineering task tracker already wired into the same loop and read as part of the knowledge base
- [[aws]] — live production environment with a temporary access route opened for China-based developers
- [[tencent-cloud]] — still hosts the BIM family library, test environment, source repository and image storage
- [[linkedin]] — six-month recruitment pilot package approved at $8,926 covering one licence, four job postings and a Life page
- [[singlife]] — emerged as the competitive Singapore health insurance option against AIA
- [[aia]] — previously preferred Singapore health insurer, now roughly three times Singlife's company cash outlay
- [[tmf-group]] — Dubai-based payroll provider proposing a single package covering UK HMRC and Singapore CPF and IR8A
- [[chatgpt]] — kept for Andrew because of image generation, with Codex offering a chat plus cowork split mirroring Claude
- [[github]] — hosts the Prime Radiant version, visible only to three people, raised in the confidentiality discussion
- [[remarkable]] — current destination for Bonaventure's briefing output, which does not yet read Monday

## Topics

- prime-radiant-rollout
- monday-com-automation
- keppel-poc
- hr-operations
- uk-entity-setup
- website-launch
- cloud-migration
- partnership-economics

## Related

- Project: [[prime-radiant]] — primary subject of the first hour and the spine of the rollout discussion
- Project: [[janus-website-rebuild]] — walked page by page with Andrew for roughly 25 minutes
- Project: [[uk-entity-setup]] — HR handbook, right to work, GDPR, HMRC and insurance work reported in progress
- Project: [[singapore-entity-setup]] — org chart, health insurance and commercial hire all scoped to the Singapore entity
- Vendor: [[keppel]] — Phase 1 POC accepted and paid; proposed 70/30 commercial partnership discussed at length
- Vendor: [[morgan-stanley]] — private equity arm asked Janus to help build their complete AI stack; meeting set for 3 August in London
- Vendor: [[temasek]] — meeting with Joyce this week as part of the Singapore roundtable pipeline
- Vendor: [[capitaland]] — named alongside Temasek as a target for the September roundtable
- Vendor: [[tmf-group]] — sole payroll proposal covering UK and Singapore obligations
- Vendor: [[accor]] — sales director met over a proposed doubling of long-stay team room rates
- Person: [[joyce-woo]] — sole point of contact for Keppel; needs Claude and Prime Radiant and is meeting Temasek this week
- Person: [[jehad-altoutou]] — co-built the Prime Radiant and the website front end; working with HR on the recruitment system
- Person: [[emma-mccall]] — building the training course and finalising the training programme details
- Person: [[euclid-wong]] — named for inclusion on the website leadership page
- Person: [[rosa-wu]] — considered and excluded from the website leadership page for now; pushing to acquire customers faster
- Person: [[theresa-wong]] — the HR head Bonaventure said he would bring in on the exit compliance question
- Person: [[andrey-timokhov]] — asked to provision Peter, the incoming legal counsel
- Person: [[ann-greed]] — has Claude for budget work but no Prime Radiant vault of her own
- Person: [[steve-kramer]] — incoming hire for the front-end onboarding portal and BIM demo work, starting September in Singapore
- Person: [[matthew]] — new recruitment hire based in the UK, receiving the HR handover and joining the shortlist review
- Person: [[peter]] — incoming legal counsel requiring account provisioning
- Person: [[john]] — AWS-side contact whose security view was cited on the open access route and who may help with the cloud build
- Person: [[sammy]] — expected to send the Keppel Phase 2 POC extension email
- Concept candidate: Tacit Knowledge Capture — framed by Michael as the genuinely AI-native capability and the real value of the system

## Related meetings

- related: [[2026-07-24-it-team-meeting]] — Michael opened a meeting note in Obsidian from the previous Friday's discussion with the IT team about access and action items
- related: [[2026-07-27-town-hall]] — Andrew referenced notes he took during the town hall the same morning where the BIM offering was presented

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Speaker 1 (Michael): could be more than one person; candidates: `michael-bickford`, `michael-bidford`, `michael-bigfoot`, `michael-bruck`, `michael-dxb-office`, `michael-long`, `michael-ray-gray`, `michael-redrey`, `michael-riadi`, `michael-riady`, `michael-riyadi`, `michael-yadi`. Inferred surname 'bruck' is never said in the transcript.
- Speaker 5 (Andrew): could be more than one person; candidates: `andrew-endura`, `andrew-hawkyard`, `andrew-hockyard`, `andrew-mtr`, `andrew-pag`, `andrew-soane`. Inferred surname 'soane' is never said in the transcript.
- Speaker 3 (Mariam): could be more than one person; candidates: `mariam-mahmood`. Inferred surname 'mahmood' is never said in the transcript.
- Unattributed until confirmed: 12 in action items, 4 in blockers, 8 in decisions, 8 in findings, 4 in long horizon, 2 in open questions, 4 in this week

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KYHM0MTN1PS9H0RC1NX6W67R)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.62
- Rationale: Transcript coverage and evidence-quote accuracy are strong (spot-checked ~10 quotes verbatim against the raw 7,357-line transcript, including the termination scene and the 'no free POCs' / 70,30 / Real Asset Intelligence lines). The parser over-produced first-class decision pages relative to the quality bar (11, several of them single-person staffing/scheduling calls or unpapered working positions rather than durable closed choices), created a fresh person stub (sammy.md) that duplicates an existing, better-sourced page (sammy-keppel.md), and left the pre-existing mariam-mahmood.md person page un-enriched with the one fact from this meeting that most needs to be on it (her exit), despite already listing this meeting as a source. Speaker attribution for the HR/exit thread (Speaker 3) is better supported than the parser's own 'low' self-rating suggests (transcript explicitly names 'Mariam' at 134:23 right after the termination, and the existing mariam-mahmood.md profile matches her HR role precisely), but the delivery/PM thread (Speaker 4, AWS back door) remains genuinely unresolved and should stay unassigned.
- Transcript coverage: full
- Applied:
  - linked decisions/monday-boards-by-department-not-person.md to sources/meetings/2026-07-27-ceo-day-prime-radiant-keppel-hr-website.md
  - linked vendors/keppel.md to sources/meetings/2026-07-27-ceo-day-prime-radiant-keppel-hr-website.md
  - held people/mariam-mahmood for review (identity unconfirmed)
  - linked people/sammy-keppel.md to sources/meetings/2026-07-27-ceo-day-prime-radiant-keppel-hr-website.md
- Recommended knowledge updates:
  - enrich_existing: decisions/monday-boards-by-department-not-person (0.9)
  - archive_noise: decisions/steve-kramer-start-september-singapore (0.65)
  - enrich_existing: vendors/keppel (0.85)
  - enrich_existing: people/mariam-mahmood (0.75)
  - enrich_existing: people/sammy-keppel (0.8)
  - archive_noise: people/sammy (0.7)
  - link_only: vendors/linkedin (0.7)
- Rejected noise:
  - other: No company content; correctly excluded by the parser and should stay out of the vault entirely, including out of any future re-parse.
  - action: Object of the task is unrecoverable from the transcript; correctly rejected by the parser, no definition of done is possible.
  - decision: Single-person staffing/deployment timing, not a durable company-level choice; see archive_noise action above.
- Review required:
  - privacy: sources/meetings/2026-07-27-ceo-day-prime-radiant-keppel-hr-website.md (action items section) and decisions/hr-exit-end-of-month-with-notice-in-lieu.md - The decision page itself correctly anonymises the subject as 'a named HR team member.' However, three unrelated action items in the same meeting note (org chart update, Singlife insurance quote, AI Software Engineer rubric) are assigned by name to @mariam-mahmood with owner_reasoning text that explicitly flags 'the same session contains that person's exit conversation.' Even though the identification is better supported than the parser's own low-confidence rating (see transcript_coverage.missed_high_value_items), a human/HR pass should confirm it is acceptable for her name to be linked to the termination inference in three routine task descriptions rather than confined to the decision page, and should reassign or reconfirm those three tasks given she is exiting.
  - ambiguous_source: action item: Close the AWS back-door access opened for China-based developers - Owner is unresolved in the digest itself (assignee_raw 'Delivery/PM lead (unresolved speaker) with IT support', owner_confidence low, garbled 'Henry' as the daily-close-check name). This is a live security exposure per the meeting; recommend it get an explicit named owner from IT Ops before being tracked as a real Monday item, rather than being asserted to any current roster slug.
  - other: decisions/keppel-commercial-joint-venture-70-30.md - Confirm this is being treated internally as a working position, not an external commitment: the split is explicitly 'not yet papered' per its own rationale, and the very next action item in the same meeting is to hold an informal meeting with the Keppel lead before any formal proposal is drafted. The decision page's status is 'resolved' with high confidence, which could read as more final than the CEO's own framing in the room.
  - person_merge: people/peter.md, people/peter-lawyer.md, people/peter-legal-counsel.md, people/peter-sawaqed.md, people/peter-sawat.md, people/peter-swire.md - Six partial-name 'Peter' stubs exist vault-wide; this meeting's incoming-legal-counsel Peter most plausibly matches peter-legal-counsel.md (which already sources this meeting) but the meeting note wikilinks to the separate peter.md. Needs a human/high-confidence pass to consolidate; out of safe-merge territory for this QA pass.
  - person_merge: people/theresa.md and people/theresa-wong.md - theresa.md is a low-confidence stub (single source, 2026-07-21) that duplicates the well-developed theresa-wong.md, which this meeting correctly uses as the HR-exit decision owner. Likely mergeable but not verified here.
