---
type: source
source_type: meeting
title: AI Native - CEO
slug: 2026-06-16-ai-native-ceo
created: 2026-06-16
captured_by: bonaventure-wong
attendees: [bonaventure-wong, jehad-altoutou, unidentified-michael]
duration_min: 47
fireflies_id: 01KTJ8Q63X0R8RMY8EGDJMADK1
audience: department
departments: [ai-office, office-of-ceo]
dept_scope: [ai-office, office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-10-05T08:59:39Z"
parser_version: 5
summary: "Bonaventure and the AI Office pair reviewed the state of Prime Radiant and the company's AI-native operating model ahead of Bonaventure's return on 23 June and the training group's arrival on 29 June"
topics: [prime-radiant-architecture, cloud-migration, reit-commercialisation, dynamic-pricing-simulation, iso-process-documentation, leave-request-automation, ai-native-tooling, hiring]
decisions: [prime-radiant-vps-before-hyperscaler, stay-on-claude-cowork-no-gemini-harness, leave-request-handover-is-production-handover, no-design-polish-on-internal-decks]
action_items_count: 4
confidence_overall: medium
related: [2026-06-17-town-hall]
child_meetings: [2026-06-17-town-hall]
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [unidentified-michael]
merged_speaker_ids: [Jehad Altoutou]
people_binding_sha: ff00b70fb1f0522a
meeting_qa_version: 1
meeting_qa_blocked_on: topic_merge
meeting_qa_blocked_count: 3
meeting_qa_status: awaiting-curator
meeting_qa_at: 2026-10-05T09:08:47Z
meeting_qa_score: 0.84
digest_body_sha: 778299b3d6d93741
---

# AI Native - CEO

**Date:** 2026-06-16
**Attendees:** [[bonaventure-wong]], [[jehad-altoutou]], Unidentified speaker (unconfirmed: Michael)
**Duration:** 47 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KTJ8Q63X0R8RMY8EGDJMADK1)

---

## Summary

Bonaventure and the AI Office pair reviewed the state of Prime Radiant and the company's AI-native operating model ahead of Bonaventure's return on 23 June and the training group's arrival on 29 June. Bonaventure's Obsidian graph had filled with orphaned yellow image attachments; the advice was to run a lint and then decide whether to extract value from the images or flush them. The architecture thread ran from today's laptop-bound vaults (already around 150MB for one team) to a cloud service: start on a Hostinger virtual private server with headless Obsidian, move to AWS or Google Cloud later, add APIs as an integration layer, and design role-based access control plus a real front end beyond Claude Cowork; cross-department sharing is still unsolved, with Monday as a storage substrate and meeting-attendance-based linking as the two candidate approaches. Commercially, Bonaventure framed REITs as the wedge: tax erosion of margin, not compliance, is what asset managers actually fear, and the pitch is real-time data, dynamic outlet pricing and asset simulation sold as agents-as-a-service, with Singapore REIT, AI data centre and Bitcoin data centre POCs already in flight and Steve Monahan visiting next week with a correlating white paper. On process, a new part-time ISO lead will be given the input/output evaluation flowchart as a template and tested on documenting a process, with leave request as the easy first candidate. That same leave-request service is stuck: it works and HR confirmed it, but IT-Ops wants to test it independently and asked for an account in the AI Office system, and Bonaventure ruled that the GitHub handover is a finished product like an IKEA manual and that testing is IT-Ops' own problem. Bonaventure also still needs to complete the recruiting requisition form Mariam prepared before the job description can go live.

## Decisions

- [[prime-radiant-vps-before-hyperscaler]] — Host Prime Radiant on a VPS first, hyperscaler later
- [[stay-on-claude-cowork-no-gemini-harness]] — Stay on Claude Cowork; no Gemini harness for now
- [[leave-request-handover-is-production-handover]] — Treat the leave-request handover as a finished product handover
- [[no-design-polish-on-internal-decks]] — No design finishing on internally used decks

## Action items

- [ ] @AI Office (Jehad Altoutou / Michael) Send input/output evaluation flowchart template to Bonaventure for the ISO lead exercise (raised by @bonaventure-wong; owner confidence: low)
  - Why: Bonaventure wants to test the incoming part-time ISO lead with a real process-documentation exercise, and the AI Office evaluation flowchart is the only worked example of the input/output format the company wants to standardise on.
  - Definition of done: Flowchart template and evaluation process sent to Bonaventure, who forwards it to the ISO lead with the exercise brief.
  - Depends / related: Depends on the existing AI Office process-evaluation flowchart and on Bonaventure forwarding it. Related to the ISO process documentation programme and to the leave-request process proposed as the first worked example.
  - Owner reasoning: Direct delegation from Bonaventure to the person on the other end of the call, repeated as the closing line of the meeting. Ownership sits with the AI Office pair, but the Fireflies label 'Jehad Altoutou' covers two voices sharing one laptop in the same room, so the individual owner cannot be verified from the transcript.
  - Parent task hint: ISO process documentation and standardisation programme
  - Related existing tasks: ISO process documentation standardisation
  - Dedupe search terms: ISO, flowchart template, process evaluation, input output, ISO lead
  - Evidence: Bonaventure Wong: If you can just prepare that part for me and I'll drew you know what that flowchart you've built for the evaluation.
- [ ] @bonaventure-wong Run a lint on the Prime Radiant vault to resolve orphaned image attachments
  - Why: Bonaventure's Prime Radiant graph is dominated by orphaned image attachments that connect to nothing, adding noise and possibly hiding unextracted content.
  - Definition of done: Lint run, output reviewed, and orphan attachments linked, described or removed.
  - Depends / related: Depends on Prime Radiant lint tooling and on deciding whether image contents are worth extracting. Related to the wider Prime Radiant architecture work.
  - Owner reasoning: The vault is Bonaventure's own and the instruction was given directly to him as its operator; he asked how to do it and was told to issue the lint command at the prompt.
  - Parent task hint: Prime Radiant knowledge base maintenance
  - Related existing tasks: Prime Radiant vault hygiene
  - Dedupe search terms: lint, orphaned attachments, Prime Radiant, Obsidian graph, image attachments
  - Evidence: Jehad Altoutou: You'll probably need to tell your system to run a lint.
- [ ] @bonaventure-wong Complete the recruiting requisition form so the JD can go live
  - Why: The requisition form is the approval gate in the new HR recruiting workflow; the job description stays unpublished until Bonaventure completes it.
  - Definition of done: Requisition form submitted and approved and the JD published.
  - Depends / related: Depends on Mariam Mahmood's HR process and the AI Office-built form. Related to the ISO lead and full-stack engineer hires.
  - Owner reasoning: Explicit direction to Bonaventure that the form requires his completion, and the form was shared with him live during the call.
  - Parent task hint: Recruitment approval workflow rollout
  - Related existing tasks: Recruiting requisition workflow, ISO lead hire, full-stack engineer hire
  - Dedupe search terms: recruiting requisition, JD approval, Mariam Mahmood, job description, hiring form
  - Evidence: Jehad Altoutou: So this needs to be filled by you.
- [ ] @andrey-timokhov Bring up the leave-request production server from the janusd.com GitHub handover (owner confidence: medium)
  - Why: The leave-request automation is built, HR-tested and handed over on GitHub but still only runs on the AI Office development server, so staff cannot use it and it cannot be documented as a live ISO process.
  - Definition of done: Leave-request and forms service running on the IT-Ops production instance and reachable by staff.
  - Depends / related: Depends on the janusd.com GitHub handover repo, Euclid Wong, and resolving IT-Ops' request for a test account. Related to the ISO process documentation pilot, which wants leave request as its first worked example.
  - Owner reasoning: Named in the transcript as the person who needs to follow the instructions and bring up the server; the surname is not spoken, but 'Andre' is the IT-Ops engineer already in the handover thread alongside Euclid. Bonaventure confirmed the installation sits on IT-Ops' side.
  - Parent task hint: Leave request automation production rollout
  - Related existing tasks: Leave request automation deployment
  - Dedupe search terms: leave request, production server, Hostinger, janusd.com GitHub, IT-Ops handover
  - Evidence: Jehad Altoutou: All that Andre has to do is follow the instructions, bring up the server.

## 🎯 This week

- @AI Office (Jehad Altoutou / Michael) Resolve the deadlock with IT-Ops over independent testing of the leave-request service, either by granting a test account or by confirming the GitHub handover is the full deliverable.
- @AI Office (Jehad Altoutou / Michael) Make the iterative data-preparation work with Lysander and Rosa the main project of the week, resuming the session paused last week while they reorganise their source data.
- @team Use tomorrow's town hall to ask every team to identify and write down their own processes, inputs and activities as the starting point for ISO documentation.
- @bonaventure-wong Meet Steve Monahan while he is in town next week and press the case for running his white-paper model against the REIT portfolio as a trial.
- @AI Office (Jehad Altoutou / Michael) Get the Janus-branded deck-generation skill installed for Bonaventure, who never received it even though Andrew is already producing decks with it.

## 🏔️ Long horizon

- Move Prime Radiant from laptop-bound single-user vaults to a cloud service with its own APIs, an integration layer between departmental instances, role-based access control, and a designed front end rather than Claude Cowork as the only interface. (horizon: quarter)
- Lead commercialisation of agents-as-a-service through the REIT and real-estate domain, selling real-time asset data, dynamic pricing and scenario simulation rather than compliance tooling. (owner: @bonaventure-wong; horizon: quarter)
- Build a simulation product that dynamically prices individual mall outlets and car-park capacity by retail category from real-time data, and feeds back into how retail space is designed and laid out. (owner: @bonaventure-wong; horizon: quarter)
- Recruit a full-stack engineer for the Prime Radiant front end, sourcing through the AI Office's existing network and a LinkedIn job post. (horizon: weeks)
- Stand up a company-wide ISO-compliant process documentation standard, with the incoming ISO lead spending a week or two onsite teaching every team how to build and document their processes. (owner: @bonaventure-wong; horizon: quarter)
- Operate a continual-learning loop in which external deep research, client work and meeting output are fed back into Prime Radiant so the knowledge base compounds and becomes a client-retention moat.
- Execute the current POC slate: AI data centre, Bitcoin data centre, and the Singapore twenty-year-old REIT engineering POC, with the training group arriving 29 June. (owner: @bonaventure-wong; horizon: weeks)

## Findings

- What REIT and asset-manager buyers actually fear is tax incrementally eating their margin, not compliance, which they treat as a cost of doing business; governments raise revenue off asset value, so a few basis points is billions, and the gap between competitors with real-time data and incumbents reporting quarterly is the opening Janus Digital sells into. (stated by @bonaventure-wong)
- Bonaventure's consolidation thesis: AI does not replace people, people with AI replace people without, and at portfolio scale asset managers with AI will acquire asset managers and portfolios without it, because the data gap lets them price undermanaged assets down. (stated by @bonaventure-wong)
- Engineering sequencing principle carried over from chip design: version one optimises only for working functionality, version two does a cost spin, version three a performance spin, and the cost reduction usually delivers the speed-up as well. (confidence: medium)
- Bonaventure's Prime Radiant graph is dominated by orphaned image attachments appearing as yellow nodes with almost no connections, many likely pulled from online blogs, meaning a large slice of ingested content is unindexed and contributes nothing to retrieval. (stated by @bonaventure-wong)
- Each person's Prime Radiant vault has a materially different structure, with Andrew's differing from Bonaventure's and from the AI Office's, which is the core reason cross-department federation has no obvious answer yet. (confidence: medium)
- The AI Office vault alone has crossed roughly 150MB of markdown; storage cost is not the constraint on scaling Prime Radiant across departments, the hosting and access architecture is. (confidence: medium)
- The leave-request automation is built, running on the AI Office Hostinger development server, and confirmed working by HR, but IT-Ops will not accept the AI Office's sign-off and asked for an account in the AI Office system to test it themselves, so the deployment is stalled on trust and test environments rather than on the software.
- Process maturity across departments is uneven: HR already has policy documented and is considered quite far along, while Finance's invoice approval flow has unresolved edge cases around prepaid versus postpaid, invoice sequencing and budget fit. (confidence: medium)
- Gemini has no direct access to Prime Radiant; the working loop is to run deep research in Gemini, save the output as markdown into the inbox, and let the scheduled ingestion pull it into the knowledge base.
- The HR recruiting requisition form was built in-house in a couple of hours, which both participants read as evidence that the make-versus-buy pendulum has swung back toward building, against incumbent suites such as Oracle and SAP. (confidence: medium)

## Open questions

- How should Prime Radiant instances be federated across departments: using Monday as a shared storage substrate, or linking entries by meeting participation so the same data lives in each participant's vault? (raised by @bonaventure-wong)
- How will data sovereignty, privacy and role-based access control be guaranteed once Prime Radiant moves off laptops into a hosted environment? (raised by @bonaventure-wong)
- What should the Prime Radiant front end be once it is a cloud service, given that most staff should not depend on Claude Cowork?
- What documentation format should teams use to capture their processes for ISO: written step-by-step text, flowcharts and boxes, or an Excel table of policies, processes, inputs and activities? (raised by @bonaventure-wong)
- Who is the second voice merged under the Fireflies speaker label 'Jehad Altoutou' in this recording, and should the label be split?

## Blockers

- The leave-request automation cannot be promoted to production because IT-Ops will not accept the AI Office's testing sign-off and has asked for an account in the AI Office system to run its own tests, which the AI Office has not agreed to. (blocks: [[leave-request-automation]]; owner: @andrey-timokhov)
- The job description cannot be published until Bonaventure completes and approves the recruiting requisition form, which is the designed approval gate in the new HR workflow. (owner: @bonaventure-wong)
- The ISO process-documentation rollout cannot start because teams have not been told how to document a process and there is no dedicated person driving the articulation; Bonaventure cannot carry it himself. (blocks: [[iso-process-standardisation]]; owner: @bonaventure-wong)

## Tool mentions

- [[obsidian]] — the Prime Radiant vault surface; graph view exposed the orphan attachment problem and headless Obsidian is proposed for the server build
- [[claude-code]] — Claude Cowork is the current Prime Radiant interface, now run as multiple parallel threads instead of one chat
- [[gemini]] — used as a deep-research tool whose markdown output is fed back into Prime Radiant, and as a Gem host for the Janus deck skill
- [[google-antigravity]] — considered and set aside for now as the route to give Gemini access to Prime Radiant
- [[hostinger]] — current development server for the forms service and the proposed first host for a cloud Prime Radiant
- [[aws]] — named with Google Cloud as the later destination once a VPS is outgrown
- [[monday-com]] — proposed as a shared storage substrate for cross-department knowledge sharing
- [[slack]] — floated as one piece of the future Prime Radiant front end, and its switch-on gates an HR request flow
- [[github]] — the janusd.com GitHub repository holds the leave-request handover instructions for IT-Ops
- [[linkedin]] — channel for posting the full-stack engineer role alongside network outreach

## Topics

- prime-radiant-architecture
- cloud-migration
- reit-commercialisation
- dynamic-pricing-simulation
- iso-process-documentation
- leave-request-automation
- ai-native-tooling
- hiring

## Related

- Project: [[prime-radiant]] — primary subject: graph hygiene, cloud migration, federation, front end and continual learning
- Project: [[reit-commercialisation]] — REIT positioning, dynamic pricing and asset simulation discussed as the lead commercial vertical
- Project: [[iso-process-standardisation]] — new ISO lead, documentation format and company-wide process capture
- Project: [[leave-request-automation]] — handover to IT-Ops stalled; proposed as the first ISO-documented process
- Person: [[mariam-mahmood]] — built the HR requisition process, confirmed the leave-request service works, sent the form to Bonaventure
- Person: [[andrey-timokhov]] — IT-Ops engineer who must bring up the production server and who requested independent testing
- Person: [[euclid-wong]] — IT-Ops counterpart in the leave-request handover thread
- Person: [[ann-greed]] — 2026-06-09-finance counterpart on the invoice approve/reject process and its unresolved edge cases
- Person: [[andrew-soane]] — already using the Janus deck skill; owns the CRM vendor comparison deck he will present to Bonaventure
- Person: [[emma-mccall]] — training group arriving 29 June, the week Bonaventure is preparing for
- Person: [[lysander-liu]] — data-preparation sessions for Prime Radiant ingestion; the transcript renders the pair as 'Lysander Rosa'
- Person: [[rosa-wu]] — data-preparation sessions for Prime Radiant ingestion; the transcript renders the pair as 'Lysander Rosa'
- Person: [[john-austin]] — external, referred to as Jono; proposed as help on the cloud service structure, with an offer pending from Bonaventure
- Person: [[steve-monahan]] — external, visiting next week with a white paper that correlates with the REIT thesis; Bonaventure wants him to run a REIT trial
- Concept candidate: Continual Learning — framed as the mechanism that makes the knowledge base compound and the network effect that retains clients

## Related meetings

- dedicated-follow-up: [[2026-06-17-town-hall]] — the AI Office proposed using the next day's town hall to ask every team to document their processes

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Jehad Altoutou: Fireflies gives this name to more than one voice; currently `jehad-altoutou`. Fireflies label matches the page; Fireflies gives this name to more than one speaker id, so statements on those voices are unattributed.
- Michael: could be more than one person; candidates: `michael-bickford`, `michael-bidford`, `michael-bigfoot`, `michael-bruck`, `michael-dxb-office`, `michael-long`, `michael-ray-gray`, `michael-redrey`, `michael-riadi`, `michael-riady`, `michael-riyadi`, `michael-yadi`. Inferred surname 'bruck' is never said in the transcript.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KTJ8Q63X0R8RMY8EGDJMADK1)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.84
- Rationale: The parser_version 5 repair is a solid upgrade from the v3 note and spot-checks clean against the 831-line raw transcript: every decision, action item, finding and tool mention I traced back to its evidence_quote matches what was actually said, noise rejection (Opus 4.8 housekeeping, pre-IPO banter, desk/seating chatter, travel logistics, the timezone-miss aside) is correctly kept out of first-class pages, and the two merged-speaker defects called out for this review were both already handled correctly by the repair itself. The remaining work is not inside this note but in the wider vault: this meeting's own wikilinks point straight into two silently-forked project pages (British vs American spelling, one empty stub and one fully developed) and the new merged-speaker open question duplicates two earlier unresolved questions about the same recurring Jehad/Michael laptop-sharing problem. None of that is safe for me to resolve unilaterally, so it is routed to review_required rather than page_actions.
- Transcript coverage: full
- Review required:
  - topic_merge: projects/reit-commercialisation.md + projects/reit-commercialization.md - Spelling-variant duplicate (see duplicate_checks). The empty British-spelled stub is the one this meeting's own frontmatter and Related section point to, while all the real work lives under the American spelling. Needs a curator to pick the canonical slug and merge/redirect rather than leave two parallel project pages for the same initiative.
  - topic_merge: projects/iso-process-standardisation.md + projects/iso-process-standardization.md - Spelling-variant duplicate (see duplicate_checks), same pattern as the REIT pair and created on the same date by the same meeting. The ISO project area also has several other overlapping stub/active pages (iso-process-mapping, iso-implementation, iso-automation, iso-certification, iso-compliance, iso-programme, iso-workflow) that would benefit from a single wider consolidation pass, not just this one pair.
  - topic_merge: questions/who-is-the-second-voice-merged-under-the-fireflies-speaker-label-jehad-a.md + questions/who-actually-spoke-the-dubai-side-contributions-in-this-recording-jehad.md + questions/which-of-the-two-voices-sharing-the-jehad-altoutou-fireflies-label-said.md - Same recurring, still-unresolved speaker-merge problem has now produced three separate open-question pages across three meetings (2026-06-08 x2, 2026-06-16) instead of one tracked issue accumulating evidence. None of the three have moved past 'pending evidence-backed resolution.' Recommend a curator pick one canonical question page, fold the other two in as additional evidence/sources, and close the duplicates.
