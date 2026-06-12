---
type: source
source_type: meeting
title: AI Native - CEO
slug: 2026-05-18-ai-native-ceo
created: 2026-05-18
captured_by: bonaventure-wong
attendees: [michael-bruck, bonaventure-wong, jehad-altoutou, joyce-woo, jdg-cr01-notetaker]
duration_min: 60
fireflies_id: 01KRA6FQZ2WEX5WJ3EX1W3E3G8
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-06-04T13:46:13Z"
parser_version: 3
summary: "Weekly AI-native review where the AI Office team (Michael Bruck, Jehad Altoutou) walked Bonaventure Wong and Singapore's Joyce Woo through progress on the Prime Radiant knowledge platform"
topics: [prime-radiant, knowledge-base, singapore-launch, website-redesign, iso-programme, slack-bots, standups, department-onboarding]
decisions: [2026-05-18-github-synced-knowledge-base, 2026-05-18-redesign-janus-website, 2026-05-18-deprecate-notion, 2026-05-18-prioritize-departments-over-individuals, 2026-05-18-singapore-as-department-function]
action_items_count: 3
confidence_overall: medium
---

# AI Native - CEO

**Date:** 2026-05-18
**Attendees:** [[michael-bruck]], [[bonaventure-wong]], [[jehad-altoutou]], [[joyce-woo]], [[jdg-cr01-notetaker]]
**Duration:** 60 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KRA6FQZ2WEX5WJ3EX1W3E3G8)

---

## Summary

Weekly AI-native review where the AI Office team (Michael Bruck, Jehad Altoutou) walked Bonaventure Wong and Singapore's Joyce Woo through progress on the Prime Radiant knowledge platform. Four priority tracks were reported: the core platform is solidified (moved from Google Shared Drive to GitHub-synced Obsidian/markdown because Claude Cowork couldn't use Drive's streaming storage); Marketing is ready to onboard Andrew via bulk import to support the Singapore launch; Project Management completed a discovery meeting (Lysander, Spike, Rosa) revealing a large-spreadsheet-and-Google-Docs system of record; and the ISO programme is nearly done as a skill, pending Simon's confirmation. The team decided to redesign the Janus website (static HTML to TypeScript/React via Claude Code) rather than just add a landing page, and to deprecate Notion since meeting capture now flows into the Prime Radiant. Bonaventure pushed for one centralized global department knowledge base that local offices (e.g. Singapore) access and feed back into, treating market application as a UI layer. Key unresolved items: how to interconnect separate department knowledge bases (Obsidian chokes on multiple GitHub repos), how Slack bot notifications should carry sender context to avoid bot sprawl, and whether daily standups are valuable beyond the AI Office.

## Decisions

- [[2026-05-18-github-synced-knowledge-base]] — Sync knowledge base via GitHub instead of Google Shared Drive
- [[2026-05-18-redesign-janus-website]] — Redesign the website (HTML to TypeScript/React) rather than just add a landing page
- [[2026-05-18-deprecate-notion]] — Stop using Notion
- [[2026-05-18-prioritize-departments-over-individuals]] — Focus on department-level knowledge bases before individual ones
- [[2026-05-18-singapore-as-department-function]] — Treat the Singapore office as a department-level function

## Action items

- [ ] @michael-bruck Install the Prime Radiant stack on Andrew's Mac and initialize his knowledge base via a bulk import of his Fireflies meetings and markdown documents. (due: 2026-05-19)
- [ ] @joyce-woo Wait for Simon's confirmation on the ISO processes already sent, then release the ISO skill to everyone (refining first if modifications are required).
- [ ] @michael-bruck Set up a separate session to show Joyce the Prime Radiant and onboard her with a department-level knowledge base in the current batch.

## 🎯 This week

- @michael-bruck Focus on bringing Andrew/Marketing live to support the Singapore launch, including the website rebuild and connecting Mailchimp, legal campaign, and privacy compliance.
- @michael-bruck Gather Project Management team feedback on the discovery deck and aim to get them live on the knowledge base next week.
- @team Continue working with Simon to finalize and ship the ISO programme skill. (raised by @michael-bruck)

## 🏔️ Long horizon

- Build a single centralized global department knowledge base that local offices access and feed back into, with market-specific application handled as a UI/interface layer. (owner: @bonaventure-wong; horizon: quarter)
- Solve interconnection between separate department knowledge bases (a global knowledge graph / connective tissue), deferred until departmental instances have run for a few weeks. (owner: @michael-bruck; horizon: weeks)
- Collapse the proliferation of per-function Slack bots (HR, finance, etc.) into a single per-person assistant bot, modeled on a lightweight nano-claw / openclaw front end. (owner: @michael-bruck)
- Redesign approval workflows so routine approvals (e.g. payments below a threshold, holiday requests) are delegated to direct managers or automated rather than escalating to the CEO. (owner: @bonaventure-wong)

## Findings

- Claude Cowork cannot run a shared-folder setup on Google Shared Drive because Drive streams files on demand while Cowork expects all files present locally; this delayed onboarding Andrew. (stated by @michael-bruck)
- Obsidian can only handle one GitHub repo at a time; connecting multiple repos to the same Obsidian system causes it to choke, blocking knowledge-base interconnection. (stated by @michael-bruck)
- Claude Code can redesign the website far better than expected, converting static HTML to TypeScript/React; Andrew was notably surprised by its capability. (stated by @michael-bruck; confidence: medium)
- The Project Management team's system of record is a very large spreadsheet plus many documents in Google Docs, structurally very different from Marketing. (stated by @michael-bruck)
- A recurring difficulty is getting people to remember to record meetings; the AI Office captures everything but adoption elsewhere is inconsistent. (stated by @bonaventure-wong)
- Janus operates verbally with many meetings rather than via Slack/email/memos, so meeting transcripts are the primary signal source rather than written channels. (stated by @michael-bruck; confidence: medium)

## Open questions

- How should Slack bot notifications carry sender/context (e.g. which department) so users know what a message is about before deciding to act on it? (raised by @bonaventure-wong)
- How should the team architect interconnection and hierarchy between department, global, and individual knowledge bases without duplication? (raised by @michael-bruck)
- Are daily standups valuable for departments beyond the AI Office, or are they redundant once meetings, calendars, and recordings are already captured? (raised by @bonaventure-wong)
- What should the internal platform/system be named to replace the inconsistent mix of names (Prime Radiant, Janus Prime Radiant, know-me)? (raised by @michael-bruck)

## Blockers

- ISO programme rollout is waiting on Simon's confirmation of the submitted processes before the skill can be released to everyone. (blocks: [[iso]]; owner: @simon-tarskih)
- Knowledge-base interconnection work is paused due to Obsidian's single-repo limitation and duplication concerns. (blocks: [[prime-radiant]]; owner: @michael-bruck)

## Tool mentions

- [[claude-cowork]] — primary interface used to chat with and operate the Prime Radiant knowledge base
- [[obsidian]] — database management front end for the markdown knowledge base
- [[github]] — chosen sync/version-control backend for the knowledge base
- [[google-shared-drive]] — rejected storage option because it streams files on demand
- [[linear]] — tracks the AI registry of approved, evaluated, and deprecated tools
- [[monday-com]] — project tracking tool connected to the system
- [[fireflies]] — meeting recording/transcript source feeding the knowledge base
- [[notion]] — being deprecated as redundant once meetings feed the Prime Radiant
- [[mailchimp]] — to be linked to the new website for the Singapore campaign
- [[nano-claw]] — lightweight openclaw-style Slack front end being evaluated to consolidate bots
- [[slack]] — front end for AI agents/bots that risks notification sprawl

## Topics

- prime-radiant
- knowledge-base
- singapore-launch
- website-redesign
- iso-programme
- slack-bots
- standups
- department-onboarding

## Related

- Concept: [[prime-radiant]] — the knowledge platform that is the central subject of the meeting
- Project: [[singapore-launch]] — marketing and website work being prioritized this week
- Project: [[website-redesign]] — decision to rebuild the site in TypeScript/React via Claude Code
- Project: [[iso-programme]] — near-complete ISO skill pending Simon's confirmation
- Person: [[andrew-soane]] — Marketing lead being onboarded to his Prime Radiant; owns internal branding/naming
- Person: [[simon-tarskih]] — owner of ISO process confirmation blocking the skill release
- Person: [[euclid-wong]] — joined last week's Singapore campaign planning meeting
- Person: [[lysander]] — Project Management discovery meeting participant; needed the meeting room
- Person: [[spike]] — Project Management discovery meeting participant
- Person: [[rosa]] — Project Management discovery meeting participant
- Vendor: [[airwallex]] — cited as an example of approval-loop sprawl in finance

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KRA6FQZ2WEX5WJ3EX1W3E3G8)
