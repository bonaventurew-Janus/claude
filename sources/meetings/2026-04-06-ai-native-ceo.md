---
type: source
source_type: meeting
title: AI Native - CEO
slug: 2026-04-06-ai-native-ceo
created: 2026-04-06
captured_by: bonaventure-wong
attendees: [michael-bruck, bonaventure-wong, dxb-wework-cr02-ideahub]
duration_min: 58
fireflies_id: 01KMZ6F2SWDTZWDQ1SXM5F6ZJK
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-27T08:17:22Z"
parser_version: 6
summary: "Michael Bruck walked Bonaventure (CEO) through the AI Office's first week of foundation work: a Claude-generated weekly status deck, the operating stack (Google + Anthropic core, with n8n for workflow automation and NeMo Guardrails / Nemo Claw for enterprise agents), and the two systems of record…"
topics: [ai-native-operations, linear-registry, notion-logging, claude-skills, slack-front-end, task-routing, xero-finance, town-hall-showcase]
decisions: [2026-04-06-asana-not-ai-tool-excluded-from-registry, 2026-04-06-hold-ai-office-help-on-xero-one-week, 2026-04-06-n8n-and-nemo-claw-for-automation-and-agents]
action_items_count: 0
confidence_overall: high
meeting_qa_blocked_count: 3
meeting_qa_at: 2026-11-07T08:32:10Z
meeting_qa_score: 0.8
meeting_qa_blocked_on: "other, topic_merge"
meeting_qa_version: 1
meeting_qa_status: awaiting-curator
people_review: pending
related: [ai-native, claude, anthropic, nemo-claw]
---

# AI Native - CEO

**Date:** 2026-04-06
**Attendees:** [[michael-bruck]], [[bonaventure-wong]], [[dxb-wework-cr02-ideahub]]
**Duration:** 58 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KMZ6F2SWDTZWDQ1SXM5F6ZJK)

---

## Summary
Michael Bruck walked Bonaventure (CEO) through the AI Office's first week of foundation work: a Claude-generated weekly status deck, the operating stack (Google + Anthropic core, with n8n for workflow automation and NeMo Guardrails / Nemo Claw for enterprise agents), and the two systems of record now in use — Linear (53 tools/issues tracked in an AI Registry, plus an AIP projects board) and a Notion operations notebook that logs every standup. He demonstrated the AI-native loop: daily standups are transcribed via Fireflies, a custom Claude skill pulls the transcript, updates Linear, and keeps a running Notion log in about five minutes. Bonaventure pushed the conversation toward the bigger goal: not just capturing transcripts but turning them into actionable, correctly-routed tasks distributed across departments (finance, marketing, C-suite) while respecting confidentiality boundaries, with Slack as the eventual single front-end that hides the underlying tool complexity. They agreed Michael and Jehad will keep being the guinea pigs, extend the methodology to the weekly CEO meeting, and run a town-hall mini-project to showcase AI-native capability to the wider org. On Xero/Airwallex: Bonaventure asked the AI Office to hold off helping the finance setup for one week while the structure is populated; Airwallex begins handling outbound payments this week. Michael also flagged Artefact, a finance-focused AI/ERP layer that sits on top of Xero, as worth a deeper look.

## Decisions

- [[asana-not-ai-tool-excluded-from-registry]] — Leave Asana outside the AI registry
- [[hold-ai-office-help-on-xero-one-week]] — Hold AI Office support for Xero/finance setup by one week
- [[n8n-and-nemo-claw-for-automation-and-agents]] — Adopt n8n for workflow automation and Nemo Claw for enterprise agents

## 🎯 This week

- @finance team Finish populating the Xero structure and bring Airwallex online for outbound payments this week. (raised by @bonaventure-wong)
- @michael-bruck Dig in much more on engineering capacity now that the foundations are in place.
- @michael-bruck Meet with the finance person again this afternoon (4:30) regarding the Xero setup.

## 🏔️ Long horizon

- Treat the AI-native loop (transcribe → update system of record → running log) as a reusable methodology/playbook to roll out department-by-department and eventually company-wide across 30–60 global offices. (owner: @michael-bruck; horizon: quarter)
- Make Slack the single go-to interface where people interact, with all the AI tooling (Claude, skills, agents) running under the hood via the Anthropic SDK so model/tool choice is automatic. (owner: @michael-bruck; horizon: quarter)
- Build a coordination layer across offices that distributes captured information to the right department/C-suite knowledge bases while enforcing confidentiality silos, turning records into actionable, auto-routed tasks. (owner: @michael-bruck; horizon: quarter)
- Design a CEO dashboard surface giving a global view across all offices' recorded and transcribed meetings. (owner: @michael-bruck)
- Move country offices toward having no back office, with finance and other functions coordinated centrally via AI rather than staffed per office. (owner: @bonaventure-wong; horizon: year)

## Findings

- The AI registry currently tracks 53 tools/issues; projects and tools are maintained as separate boards in Linear, with a parked backlog beyond the active sandbox and evaluation items. (stated by @michael-bruck)
- The standup-to-records loop (Fireflies transcript → Claude skill → Linear + Notion update) runs in about five minutes when triggered, and the team aims to automate the trigger. (stated by @michael-bruck)
- Jehad found a public repository of roughly 1,300 skills and curated suitable candidates; skills are shareable via a GitHub repo so Michael and Jehad work off the same versions. (stated by @michael-bruck)
- n8n is already ISO 42001 aligned per its own documentation, per Jehad's testing. (stated by @michael-bruck; confidence: medium)
- Lysander is independently using Claude Code with Minimax (which Michael dislikes and wants switched to Gemini) and n8n, and avoided asking the AI Office for a Gemini API key — surfacing an unmanaged tool/API-key governance gap. (stated by @michael-bruck; confidence: medium)
- Artefact is a finance-focused AI/ERP layer that runs on top of Xero (does not replace the accounting system), claims to auto-ingest invoices, payments and revenue data, and is ISO certified — an example of an ISV layer sitting between SaaS and users. (stated by @michael-bruck; confidence: medium)
- Xero has a rich, robust set of APIs, which Michael views as a strong basis for integration; SaaS platforms are effectively becoming the new integratable database layer. (stated by @michael-bruck)

## Open questions

- How should API keys and access (e.g. Gemini) be managed and governed when non-AI-Office staff adopt tools on their own? (raised by @bonaventure-wong)
- How do we route captured meeting information to the correct departments/C-suite as actionable tasks without over-sharing private information across boundaries? (raised by @bonaventure-wong)
- Should non-engineering departments be encouraged to adopt the daily standup methodology to capture their work? (raised by @michael-bruck)
- For non-technical users, do we hand-hold them on GitHub/skills or hide that complexity behind a simpler interface? (raised by @michael-bruck)
- What is the quality of Artefact's output, and which payment platforms (e.g. Airwallex) does it actually ingest from? (raised by @bonaventure-wong)

## Tool mentions

- [[linear]] — system of record for the AI registry and AIP projects board
- [[notion]] — operations notebook keeping a running log of standups and issues
- [[claude]] — core AI for skills, Cowork, deck generation and the standup loop
- [[fireflies]] — transcribes standups; skill pulls transcript to update records
- [[xero]] — finance/accounting system being set up; rich APIs for integration
- [[airwallex]] — starting outbound payments this week alongside Xero
- [[n8n]] — chosen for workflow/workload automation; reportedly ISO 42001 aligned
- [[nemo-claw]] — NVIDIA-hardened OpenClaw, selected for running enterprise agents
- [[asana]] — project management used by some teams; kept out of AI registry
- [[slack]] — envisioned single front-end interface for all AI tooling
- [[dify]] — evaluated development platform for building drag-and-drop solutions
- [[artefact]] — finance AI/ERP layer on top of Xero, flagged for a deeper dive
- [[github]] — repo storing shared context and skills
- [[antigravity]] — Google development environment / IDE configured for the team
- [[gemini]] — preferred model/CLI to standardize on over Minimax

## Topics

- ai-native-operations
- linear-registry
- notion-logging
- claude-skills
- slack-front-end
- task-routing
- xero-finance
- town-hall-showcase

## Related

- Person: [[jehad-altoutou]] — Michael's AI Office partner; ran today's standup, curated skills, tested n8n
- Person: [[lysander]] — non-attendee using Claude Code with Minimax and n8n; surfaced API-key governance gap
- Person: [[andrey-timokhov]] — Michael noted 'Andre' is independently keeping a run log of his projects
- Vendor: [[xero]] — finance system being set up; subject of AI augmentation discussion
- Vendor: [[airwallex]] — outbound payments going live this week
- Vendor: [[artefact]] — finance AI/ERP layer on Xero flagged for deeper evaluation
- Vendor: [[linear]] — primary system of record for AI registry and projects
- Vendor: [[notion]] — operations log of standups and issues
- Project: [[ai-registry]] — 53-tool registry tracked in Linear, the week's main work
- Project: [[town-hall-ai-showcase]] — agreed mini-project to showcase AI-native capability to the org
- Concept candidate: Ai Native Methodology — transcribe-to-records playbook to roll out across departments
- Concept candidate: Daily Standup — software-style standup methodology proposed for other groups

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KMZ6F2SWDTZWDQ1SXM5F6ZJK)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.8
- Rationale: Content is faithful to the transcript and well-organized (decisions, findings, long-horizon items, open questions, tool mentions all check out against the recording), so this clears the quality backlog. But the frontmatter `summary` field is truncated mid-word and needs a repair, one attendee is a WeWork conference-room device carried as a person, and the vault already has a duplicate Asana decision page plus a corrupted sibling of one of this meeting's own decision pages that both need human review.
- Transcript coverage: full
- Applied:
  - held people/dxb-wework-cr02-ideahub for review (identity unconfirmed)
  - repaired meeting summary from transcript-aware QA
- Recommended knowledge updates:
  - defer_review: people/dxb-wework-cr02-ideahub (0.9)
- Review required:
  - other: people/dxb-wework-cr02-ideahub.md - Conference-room/device resource stub carried under the people/ namespace and wikilinked as a meeting attendee across four meetings. Should be retyped out of type: person (e.g. into a resources/devices entity) or otherwise handled by a maintainer; this pass will not merge, delete, or retype it.
  - topic_merge: decisions/asana-stays-outside-ai-registry.md vs decisions/asana-not-ai-tool-excluded-from-registry.md - Duplicate decision pages for the same 2026-04-06 Asana-registry call. Needs a human decision on which slug is canonical and how to redirect/merge the other.
  - other: decisions/hold-ai-office-help-on-xero-one-week.md - Existing page's title and decision text contain an injected fragment '2026-06-09-finance-payroll-budget-control-cayman-treasury' (e.g. 'Hold AI Office support for Xero/2026-06-09-finance-payroll-budget-control-cayman-treasury setup by one week') that does not appear in this meeting's evidence and looks like cross-contamination from an unrelated finance-dated meeting slug during a prior enrichment pass. The current digest's version of this decision is clean; the vault page needs manual text cleanup.

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- jdg-cr02@janusd.com: Fireflies gives this name to more than one voice.
- jdg-cr02 DXB Office [second in-room voice]: not confirmed by the transcript (inferred surname 'voice' is never said in the transcript); candidates: `jdg-cr01`, `jdg-cr02`, `jdg-cr03`, `jdg-cr03-dxb-office`.
- c_1884sqi5fjfuch7fmoromctbid992@resource.calendar.google.com: not confirmed by the transcript (email c_1884sqi5fjfuch7fmoromctbid992@resource.calendar.google.com is on no person page); candidates: no matching page.
