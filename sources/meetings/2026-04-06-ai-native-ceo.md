---
type: source
source_type: meeting
title: AI Native Office CEO Review
slug: 2026-04-06-ai-native-ceo
created: 2026-04-06
captured_by: bonaventure-wong
attendees: [michael-bruck, bonaventure-wong, dxb-wework-cr02-ideahub]
duration_min: 58
fireflies_id: 01KMZ6F2SWDTZWDQ1SXM5F6ZJK
audience: department
departments: [ai-office, office-of-ceo]
dept_scope: [ai-office, office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-26T13:21:00Z"
parser_version: 5
summary: "Michael Bruck gave Bonaventure Wong the AI Office's first-week review from the Dubai room, walking through a Claude-generated weekly status deck and the foundations now in place: Antigravity, a Janus GitHub org, Claude Code and Gemini CLI configured, Google Workspace set up, and an internal skills l"
topics: [ai-native-operations, ai-registry, standup-automation, claude-skills, slack-front-end, cross-department-task-routing, xero-finance-setup, api-key-governance, town-hall-showcase]
decisions: [asana-stays-outside-ai-registry, n8n-and-nemo-claw-for-automation-and-agents, pilot-ai-native-loop-in-ai-office-before-rollout, slack-as-single-front-end-for-ai-tooling]
action_items_count: 5
confidence_overall: high
original_title: AI Native - CEO
related: [2026-04-06-all-hands]
---

# AI Native Office CEO Review

**Date:** 2026-04-06
**Attendees:** [[michael-bruck]], [[bonaventure-wong]], [[dxb-wework-cr02-ideahub]]
**Duration:** 58 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KMZ6F2SWDTZWDQ1SXM5F6ZJK)

---

## Summary

Michael Bruck gave Bonaventure Wong the AI Office's first-week review from the Dubai room, walking through a Claude-generated weekly status deck and the foundations now in place: Antigravity, a Janus GitHub org, Claude Code and Gemini CLI configured, Google Workspace set up, and an internal skills library. Two systems of record are live - Linear, holding an AI Registry of 53 tools staged as approved, sandbox, evaluating, monitoring and parked backlog, plus a separate AIP board for bespoke projects such as Deel and Xero - and a Notion operations notebook that keeps a narrative running log. Michael demonstrated the AI-native loop end to end: a Claude skill pulls the morning standup transcript from Fireflies, updates Linear issues and statuses, and appends to Notion in about five minutes, though the trigger is still manual. Bonaventure pushed past the demo to the real target - not storing transcripts but converting them into correctly routed, actionable tasks across finance, marketing and the C-suite of 30 to 60 global offices while respecting confidentiality silos, with Slack as the single front end that hides Claude, skills and model choice under the hood. Concrete calls: Asana stays outside the AI registry because it is not an AI tool; the AI Office holds off helping the finance lead with Xero for one week while she finishes populating the structure and Airwallex goes live for outbound payments; Michael and Jehad stay the guinea pigs and extend the methodology to the weekly CEO meeting before any wider rollout. Open threads: API key and model governance after Lysander Liu was found self-serving Claude Code with Minimax and n8n, whether non-engineering departments should adopt standups, how much GitHub and skills complexity to expose to non-technical staff, and the real output quality of Artefact, a finance AI/ERP layer that sits on top of Xero.

## Decisions

- [[asana-stays-outside-ai-registry]] — Keep Asana outside the AI registry
- Hold AI Office support on the Xero rollout for one week
- [[n8n-and-nemo-claw-for-automation-and-agents]] — Adopt n8n for workload automation and NeMo Claw for enterprise agents
- [[pilot-ai-native-loop-in-ai-office-before-rollout]] — Pilot the AI-native meeting loop internally before any wider rollout
- [[slack-as-single-front-end-for-ai-tooling]] — Make Slack the single front end for AI tooling

## Action items

- [ ] @michael-bruck Apply the standup transcript-to-records skill loop to the weekly CEO meeting (owner confidence: medium)
  - Why: The CEO's transcripts currently produce no downstream artefact. Running the existing standup skill against the Monday CEO weekly is stage two of the agreed pilot and puts the output in front of the person who has to judge it.
  - Definition of done: One CEO weekly transcript processed end to end: Linear issues updated and a dated Notion operations-notebook entry produced and reviewed by Bonaventure Wong.
  - Depends / related: Depends on Fireflies capturing the CEO weekly, the existing standup Claude skill, the Linear AIP board, the Notion operations notebook and Bonaventure Wong's participation. Stage two of the AI-native meeting loop rollout agreed in this meeting.
  - Owner reasoning: First-person commitment from the room presenter, who built the skill and proposed extending it to the CEO weekly as stage two of the pilot. Confidence is medium only because the Dubai room account carries both Michael's and Jehad's audio, though the surrounding narrative is clearly Michael's.
  - Parent task hint: AI-native meeting loop rollout
  - Related existing tasks: AI-native standup loop, AI registry skill suite
  - Dedupe search terms: weekly CEO meeting, standup skill, Fireflies transcript, Notion operations notebook, Linear
  - Evidence: jdg-cr02 DXB Office: maybe the Monday morning meetings that we just had with you, we could do something similar.
- [ ] @michael-bruck Automate the post-standup trigger for the Linear and Notion update loop (owner confidence: medium)
  - Why: The transcribe-to-records loop currently needs a technical operator to prompt it. That manual hand-holding is the stated blocker to rolling the methodology out beyond the two-person AI Office.
  - Definition of done: A standup completes and Linear is updated, a Notion log entry is written and a Slack confirmation is posted with no human prompt, with a human review checkpoint retained.
  - Depends / related: Depends on Fireflies transcript availability, the existing standup Claude skill, n8n or an equivalent scheduler, and Slack integration. Related to the wider Slack-as-front-end direction agreed in this meeting.
  - Owner reasoning: Michael named this as the missing piece and framed it as work the AI Office must do; no other owner was named. Medium because the room account conflates Michael and Jehad and the build may land on Jehad in practice.
  - Parent task hint: AI-native meeting loop rollout
  - Related existing tasks: AI-native standup loop, n8n workflow automation
  - Dedupe search terms: automate standup trigger, n8n, Slack notification, Linear update, Notion log
  - Evidence: jdg-cr02 DXB Office: We need to provide some automation where this thing gets automatically woken up and it goes to the tasks on its own.
- [ ] @michael-bruck Sit down with Lysander Liu and move him from Minimax to Gemini with a managed API key (owner confidence: medium)
  - Why: Lysander adopted Minimax to avoid requesting a Gemini API key from the AI Office. Unmanaged models and unmanaged credentials are precisely the governance gap the CEO asked to close in this meeting.
  - Definition of done: Lysander is on Gemini with an AI-Office-issued key and his tool and n8n usage are recorded in the AI registry.
  - Depends / related: Depends on Lysander Liu's availability, Gemini API key provisioning and the AI registry entry process. Related to the open question on API key and model governance raised by Bonaventure Wong.
  - Owner reasoning: First-person commitment from the room presenter, 'I can switch him to Gemini' and 'we're going to sync up with him', endorsed by Bonaventure. Medium because the room account conflates Michael and Jehad.
  - Parent task hint: AI registry onboarding
  - Related existing tasks: AI registry, API key governance
  - Dedupe search terms: Lysander Liu, Gemini API key, Minimax, n8n, shadow AI
  - Evidence: jdg-cr02 DXB Office: He didn't want note to come to us and ask for API key for Gemini.
- [ ] @michael-bruck Run a deeper evaluation of Artefact and confirm its ingestion sources with the vendor (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Artefact is a candidate intelligence layer between Xero and the finance team, claiming automatic ingestion of invoices, payment activity and revenue data. If it performs, Janus buys rather than builds the finance agent layer.
  - Definition of done: The Artefact registry entry records a verified output-quality assessment plus a vendor-confirmed list of supported billing and payment platforms, explicitly stating whether Airwallex is covered.
  - Depends / related: Depends on an Artefact vendor response, the Xero setup completing and the Airwallex outbound payments go-live. Gated by the one-week hold on AI Office engagement with finance agreed in this meeting.
  - Owner reasoning: Michael introduced Artefact and said the deep dive had not been done; Bonaventure pushed the quality-of-output question, and the vendor confirmation item is already written into Michael's own Claude-generated evaluation. Medium because no explicit assignment sentence was spoken.
  - Parent task hint: Finance AI augmentation
  - Related existing tasks: AI registry evaluation, Xero finance setup
  - Dedupe search terms: Artefact, Xero, Airwallex, finance ERP layer, vendor evaluation
  - Evidence: jdg-cr02 DXB Office: it works with Xero, it doesn't replace your accounting system but it handles a lot of the traditional things that finance will do
- [ ] @michael-bruck Add the town hall AI showcase mini-project to the AIP board in Linear (raised by @bonaventure-wong)
  - Why: The town hall showcase is the agreed vehicle for changing behaviour across the wider organisation, where most people still treat AI as a search engine. Tracking it on AIP keeps it inside the AI Office's own methodology.
  - Definition of done: A town hall AI showcase project exists on the Linear AIP board with scope, owner and the demonstration content it will produce.
  - Depends / related: Depends on town hall scheduling, Jehad Altoutou, a working standup-to-records loop and the Linear AIP board.
  - Owner reasoning: Bonaventure endorsed the town hall mini-project as worth doing and Michael closed the meeting with an explicit first-person commitment to add it to the AIP board.
  - Related existing tasks: AIP projects board
  - Dedupe search terms: town hall, AIP board, AI showcase, Linear
  - Evidence: Bonaventure Wong: I think that mini project on, on the town hall and then see how. Where that goes is a good, good one to do

## 🎯 This week

- @finance lead (referred to only as 'she' in the transcript) Finish populating the Xero structure and bring Airwallex online for outbound payments, with revenue booking and tax being worked through in the same window. (raised by @bonaventure-wong)
- @michael-bruck Hold off on AI Office engagement with the finance lead on Xero augmentation and wait for Bonaventure's explicit go-ahead before starting. (raised by @bonaventure-wong)
- @michael-bruck Keep the 16:30 session with the finance lead the same afternoon, but treat it as early given she is still setting up Xero.
- @michael-bruck Shift from foundation work to engineering capacity now that the tooling, registry and systems of record are in place.

## 🏔️ Long horizon

- Treat the AI-native loop of transcribe, update the system of record and keep a narrative log as a reusable methodology or playbook, applied department by department rather than as a single tool deployment. (owner: @michael-bruck; horizon: quarter)
- Build a coordination layer across 30 to 60 global offices that pushes captured meeting content into the right departmental and C-suite knowledge bases as actionable tasks while enforcing confidentiality boundaries between departments. (owner: @michael-bruck; horizon: quarter)
- Design a CEO dashboard surface giving a single global view across every office's recorded and transcribed meetings; not yet architected or defined. (owner: @michael-bruck)
- Move country offices toward having no back office at all, with finance and other functions coordinated centrally through AI rather than staffed per office. (owner: @bonaventure-wong; horizon: year)
- Reach a state where each person opens Slack and sees what they must do that day without anyone speaking to them, freeing staff across time zones for high-value tasks that still need defining per group or pod. (owner: @bonaventure-wong; horizon: quarter)
- Refine the internal methodology far enough that it could eventually be offered externally as a product, which raises the bar on auditability and a single source of truth. (owner: @bonaventure-wong)

## Findings

- The AI registry holds 53 tools tracked through staged states in Linear - approved and in production, sandbox, evaluating, monitoring, and a parked backlog - with tools and bespoke projects deliberately kept on separate boards (AI Registry versus AIP). Registry entries carry full evaluation context and a comment thread, not just a task title. (stated by @michael-bruck)
- The standup-to-records loop - Fireflies transcript, Claude skill, Linear issue updates, Notion running log - completes in roughly five minutes once triggered, but the trigger is still manual and requires a technical operator. (stated by @michael-bruck)
- Notion is used as a second surface alongside Linear because Linear's UI does not show what changed. The narrative log is where the team catches items the automation marked in progress when they were actually done, or mis-categorised, and corrects them at the daily standup. (stated by @michael-bruck)
- Lysander Liu independently adopted Claude Code with Minimax and n8n, and chose Minimax specifically so he would not have to ask the AI Office for a Gemini API key, surfacing an unmanaged model and credential governance gap. He is not a coder. (stated by @michael-bruck; confidence: medium)
- A new ISV layer is emerging between SaaS platforms and end users, with Artefact as a worked example sitting on top of Xero, meaning Janus may not need to build its own agents for many functions. (stated by @michael-bruck; confidence: medium)
- Xero exposes a rich and robust set of APIs, which Michael sees as a strong integration basis. Bonaventure generalised the point that SaaS platforms have become the new integratable database layer, making data reachability itself an evaluation criterion. (stated by @bonaventure-wong)
- n8n is already aligned to ISO 42001 according to its own documentation, confirmed by Jehad Altoutou's testing. (stated by @michael-bruck; confidence: medium)
- ISO certification functions as a gate for enterprise vendor onboarding, since multinationals will not let an uncertified vendor near them, which is why AI vendors such as Artefact are certifying. (stated by @bonaventure-wong)
- Skills are stored in a shared GitHub repository for context and skills so Michael and Jehad work off identical versions; Jehad drove the morning standup from his own laptop using the same skills. Jehad surveyed a public repository of roughly 1,300 skills and curated the candidates suitable for Janus. (stated by @michael-bruck)
- Tool sprawl is already a live risk: with 53 registry tools and the number expected to grow, no department can realistically use them to their full capability, so people will default to whatever is convenient on the day. (stated by @bonaventure-wong)
- The Claude surface chain of artifacts, then projects, then Cowork is judged too complex for most staff, and Cowork in particular is not trivial, which is the practical argument for hiding the stack behind Slack. (stated by @michael-bruck)
- Andrey Timokhov is independently keeping a run log of all his projects, the same narrative-log pattern the AI Office arrived at through Notion, suggesting the practice emerges naturally among organised operators. (stated by @michael-bruck; confidence: medium)

## Open questions

- How should AI model access and API keys be provisioned and governed for staff outside the AI Office who adopt tools on their own initiative? (raised by @bonaventure-wong)
- How should information captured in one meeting be routed to the correct departments and C-suite members as actionable tasks without leaking private or out-of-boundary content? (raised by @bonaventure-wong)
- Should non-engineering departments be encouraged or required to adopt the daily standup, given that the capture step is what makes the whole loop work? (raised by @michael-bruck)
- For non-technical users, should the AI Office hand-hold people through GitHub and skills, or hide that complexity entirely behind a simpler interface, and is the AI Office therefore a consultancy or a platform team? (raised by @michael-bruck)
- What is Artefact's actual quality of output, and which billing and payment platforms does it ingest from, specifically does it support Airwallex? (raised by @bonaventure-wong)
- How do we stop auto-generated actions from multiplying to the point where they bog people down rather than freeing them? (raised by @bonaventure-wong)
- Who actually said which lines attributed to the Dubai room account, given that it carries both Michael Bruck's and a second in-room speaker's audio? (raised by @bonaventure-wong)

## Blockers

- The transcribe-to-records loop still needs a technical operator to trigger it and hand-hold it, which Michael named as the missing piece preventing rollout beyond the two-person AI Office. The transcript renders Jehad as 'Jeff' in this passage. (blocks: [[ai-native-meeting-loop-rollout]]; owner: @michael-bruck)
- AI Office work on AI augmentation of Xero is gated until the finance lead has finished setting up the ledger structure and Bonaventure gives the explicit go-ahead. (blocks: [[finance-ai-augmentation]]; owner: @bonaventure-wong)

## Tool mentions

- [[linear]] — system of record for the AI registry and the AIP projects board
- [[notion]] — operations notebook holding the narrative running log of standups and issues
- [[claude]] — core AI for skills, projects, deck generation and the standup loop
- [[claude-cowork]] — where skills are run to update the registry and evaluate tools; judged non-trivial for general staff
- [[fireflies]] — transcribes standups; the skill pulls the transcript to update records
- [[xero]] — accounting system mid-setup, praised for a rich robust API surface
- [[airwallex]] — going live this week for outbound payments
- [[n8n]] — selected for workload and workflow automation, reportedly ISO 42001 aligned
- [[nemo-claw]] — NVIDIA-hardened OpenClaw selected for running enterprise agents, moved to evaluation
- [[asana]] — project management in use by some teams, ruled out of the AI registry as not an AI tool
- [[slack]] — agreed single front-end interface for all AI tooling
- [[dify]] — evaluated as a drag-and-drop development platform to build on top of
- [[artefact]] — finance AI/ERP layer running on top of Xero, flagged for a deeper dive
- [[github]] — repository holding shared context and skills so both operators run identical versions
- [[antigravity]] — Google development environment configured as part of the foundation work
- [[gemini]] — preferred model and CLI to standardise on, including moving Lysander off Minimax
- [[minimax]] — model Lysander adopted independently to avoid requesting an API key; to be replaced
- [[deel]] — HR managed platform slated for standardisation and API evaluation as an AIP project
- [[anthropic-agent-sdk]] — the published SDK that makes a Slack front end over Claude Code and Cowork feasible

## Topics

- ai-native-operations
- ai-registry
- standup-automation
- claude-skills
- slack-front-end
- cross-department-task-routing
- xero-finance-setup
- api-key-governance
- town-hall-showcase

## Related

- Person: [[jehad-altoutou]] — AI Office partner; ran the morning standup from his own laptop, curated the skills library and tested n8n for ISO 42001 alignment
- Person: [[lysander-liu]] — non-attendee using Claude Code with Minimax and n8n; surfaced the API key governance gap
- Person: [[andrey-timokhov]] — non-attendee independently keeping a run log of his projects, mirroring the Notion narrative-log pattern
- Project: [[ai-registry]] — 53-tool registry in Linear; the main output of the week under review
- Project: [[aip-projects-board]] — Linear board for bespoke projects such as the Deel and Xero integrations
- Project: [[town-hall-ai-showcase]] — agreed mini-project to demonstrate AI-native capability to the wider organisation
- Project: [[xero-finance-setup]] — finance system rollout that gates AI Office engagement by one week
- Vendor: [[linear]] — primary system of record for tools and projects
- Vendor: [[notion]] — narrative operations log; the surface where automation errors get caught
- Vendor: [[xero]] — discussed at length for API quality and as the base layer under Artefact
- Vendor: [[airwallex]] — outbound payments going live this week; ingestion coverage question for Artefact
- Vendor: [[artefact]] — finance AI/ERP layer flagged for deeper evaluation
- Vendor: [[n8n]] — selected automation platform, reportedly ISO 42001 aligned
- Vendor: [[nemo-claw]] — selected enterprise agent runtime over vanilla OpenClaw
- Vendor: [[deel]] — HR managed platform to be standardised on, with API evaluation as an AIP item
- Concept candidate: Ai Native Meeting Loop — the transcribe, update system of record and narrative log methodology demonstrated in the meeting
- Concept candidate: Iso 42001 — certification standard shaping both vendor selection and Janus's own posture

## Related meetings

- related: [[2026-04-06-all-hands]] — Michael explained the day's standup records had not been processed because the team went straight from the standup to the all-hands; both speakers then refer back to that meeting's transcript as a candidate for the same loop

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KMZ6F2SWDTZWDQ1SXM5F6ZJK)
