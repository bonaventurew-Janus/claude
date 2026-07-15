---
type: source
source_type: meeting
title: ISO Discussion
slug: 2026-05-19-iso-discussion
created: 2026-05-19
captured_by: bonaventure-wong
attendees: [simon-tarskih, bonaventure-wong, fireflies-notetaker]
duration_min: 30
fireflies_id: 01KRGCB060KKXXDD2W6CVARA78
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-06-04T13:35:20Z"
parser_version: 3
summary: "Bonaventure and Simon reviewed progress on the ISO AI management system, where Simon has now defined 41 processes and met with Michael and Jihad, who found the material hard to grasp"
topics: [iso-management-system, ai-management-system, process-documentation, source-and-input, skills, slack-as-source, departments, onboarding]
decisions: [2026-05-19-source-first-iso-rollout, 2026-05-19-pilot-source-approach-with-rosa, 2026-05-19-standardize-input-output-capsule]
action_items_count: 3
confidence_overall: high
migrated_from: people/bonaventure-wong/meetings/2026-05-19-iso-discussion.md
canonicalized_at: "2026-07-15T11:16:10Z"
---

# ISO Discussion

**Date:** 2026-05-19
**Attendees:** [[simon-tarskih]], [[bonaventure-wong]], [[fireflies-notetaker]]
**Duration:** 30 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KRGCB060KKXXDD2W6CVARA78)

---

## Summary

Bonaventure and Simon reviewed progress on the ISO AI management system, where Simon has now defined 41 processes and met with Michael and Jihad, who found the material hard to grasp. Bonaventure argued the team is stuck at the first two gates (source and input) and that documentation should go department-by-department, since each department thinks differently. They agreed to change approach: rather than building general skills via Jihad or pushing through Michael's technical team, they will go back to basics and start with defining sources first (e.g. Slack as a rich, metadata-bearing source), then input, then activity, then output, standardizing the input/output 'capsule' as a skill. Simon will start with a communication-channels-and-sources document/table and pilot the source-first approach with Rosa (PJ Rosen), who is fresh and learns faster than Michael and Jihad. Simon will prepare and send that information to Bonaventure today, with a possible review tomorrow and a broader meeting on Friday to align everyone's vision.

## Decisions

- [[2026-05-19-source-first-iso-rollout]] — Start ISO process documentation with 'source' first, gate by gate
- [[2026-05-19-pilot-source-approach-with-rosa]] — Pilot the source-first approach with Rosa instead of Michael/Jihad
- [[2026-05-19-standardize-input-output-capsule]] — Standardize source/input/output as the protected 'capsule' skill

## Action items

- [ ] @simon-tarskih Build a sources/communication-channels table (columns: department or position, and sources) defining internal and external sources, and send it to Bonaventure today. (due: 2026-05-19)
- [ ] @simon-tarskih Work with Rosa this week on the source-first approach, drilling her down on identifying where sources come from. (raised by @bonaventure-wong)
- [ ] @simon-tarskih Create a process description standard and document two to three of his own processes, adjusting Jihad's and his own processes.

## 🎯 This week

- @simon-tarskih Hold a meeting (targeting Friday) with Michael and Jihad to align on how to document processes and reach a shared vision.
- @bonaventure-wong Review Simon's sources material, possibly tomorrow, and work on the ISO processes with Michael's team next week when back.

## 🏔️ Long horizon

- Build process documentation department-by-department with departmental, owner-specific skills rather than one general set, since each department (engineering/AI-native, finance/precise, marketing/in-between) thinks differently. (owner: @bonaventure-wong; horizon: weeks)
- Get every department through stage one (source) and then progress everyone gate by gate until the full AI management system is built, with weekly pushdown pressure to deliver. (owner: @bonaventure-wong; horizon: quarter)
- Lock down the process/management system before the trainer (PJ Rosen) comes on and before hiring more people, building Enterprise Institutional Products with fail-safe basics like naming conventions for when AI is unavailable. (owner: @bonaventure-wong; horizon: quarter)

## Findings

- Simon has defined 41 processes (likely a few more to come), built with AI and manually checked, which form the starting baseline for the management system. (stated by @simon-tarskih)
- Michael and Jihad find the current process material hard to understand, while Rosa grasped it better in a prior small meeting. (stated by @simon-tarskih)
- Slack is a rich source because pulling a shared URL yields metadata (requester/user identity, time, date, AI summary) far beyond what email provides, enabling authorization-aware AI automation. (stated by @bonaventure-wong)
- The team's existing processes document only the happy path; the exception/failure handling (what to do when something goes wrong) is undocumented and is more important than the pass-through steps. (stated by @bonaventure-wong)
- Existing process docs (including Rosa's) lack the ISO standard's source and input layers; they capture activity but not where data comes from or how it is used. (stated by @bonaventure-wong; confidence: medium)

## Open questions

- Is all the relevant evaluation data coming only from Slack, or from other sources too? (raised by @bonaventure-wong)
- Can the AI summary attached to documents in a Slack channel be used to enrich the input for a process? (raised by @bonaventure-wong)
- Does the team have the skills from Jihad to create flow charts that are adaptable across every department? (raised by @bonaventure-wong)

## Blockers

- Everything routing through Simon for approval makes him a bottleneck, preventing departments from progressing on their own. (blocks: [[iso]]; owner: @simon-tarskih)
- The team is stuck at the first two gates (source and input); until people understand source, they cannot advance to later process stages. (blocks: [[iso]]; owner: @bonaventure-wong)

## Tool mentions

- [[slack]] — proposed as the standard rich source whose metadata (user identity, time, date, AI summary) feeds process input
- [[airwallex]] — cited as a finance source to extract richer information from, beyond single-line expense data

## Topics

- iso-management-system
- ai-management-system
- process-documentation
- source-and-input
- skills
- slack-as-source
- departments
- onboarding

## Related

- Concept: [[ai-management-system]] — primary subject of the meeting; ISO-style AI management system being built
- Concept: [[source-input-activity-output]] — the layered process model agreed on as the documentation approach
- Vendor: [[slack]] — proposed standardized source for process inputs
- Vendor: [[airwallex]] — named as a finance data source to enrich
- Person: [[pj-rosen]] — Rosa, the trainer chosen as the pilot for the source-first approach
- Person: [[michael-bruck]] — technical lead who met with Simon and found the material hard to understand
- Person: [[jehad-altoutou]] — AI-native builder discussed for creating cross-department flow charts and skills
- Department: [[engineering]] — cited as the most AI-native/different department
- Department: [[finance]] — cited as the more precise department
- Department: [[marketing]] — cited as in between engineering and finance

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KRGCB060KKXXDD2W6CVARA78)
