---
type: source
source_type: meeting
title: ISO Implentation
slug: 2026-05-08-iso-implentation
created: 2026-05-08
captured_by: bonaventure-wong
attendees: [bonaventure-wong, euclid-wong, michael-bruck, simon-tarskih, jehad-altoutou, rosa-wu]
duration_min: 63
fireflies_id: 01KR2HWCXJWYJSVVQB3E4FCMHY
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
sensitivity_reason: "ISO implementation working session covering process encoding, document control, and AI-tool evaluation — operational, no personal salary or private data."
task_tracker: none
parsed_at: "2026-06-04T13:46:09Z"
parser_version: 3
summary: "An ISO-implementation working session reviewing how the AI Operations department is encoding its processes (task development, AI tool evaluation) into a structured, ISO-aligned system built on Obsidian vaults plus Claude Code, with Mermaid diagrams and a fixed process template (source/inputs/activit"
topics: [iso-implementation, document-control, obsidian-vaults, markdown-first, ai-tool-evaluation, version-naming, process-templates, claude-code]
decisions: [2026-05-08-shared-drive-interim-storage, 2026-05-08-avoid-word-powerpoint-formats]
action_items_count: 0
confidence_overall: medium
migrated_from: people/bonaventure-wong/meetings/2026-05-08-iso-implentation.md
canonicalized_at: "2026-07-15T11:16:10Z"
---

# ISO Implentation

**Date:** 2026-05-08
**Attendees:** [[bonaventure-wong]], [[euclid-wong]], [[michael-bruck]], [[simon-tarskih]], [[jehad-altoutou]], [[rosa-wu]]
**Duration:** 63 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KR2HWCXJWYJSVVQB3E4FCMHY)

---

## Summary

An ISO-implementation working session reviewing how the AI Operations department is encoding its processes (task development, AI tool evaluation) into a structured, ISO-aligned system built on Obsidian vaults plus Claude Code, with Mermaid diagrams and a fixed process template (source/inputs/activities/controls/outputs/receivers). The group converged on the principle that everything must decompose into text/markdown so AI can read it, agreeing that proprietary formats like Word and PowerPoint are too token-expensive and slow and should be avoided. A repeating template of ~20 standard process documents (per Simon's ISO requirements) was demonstrated, with a plan to later convert it into a reusable skill each department can adapt. Much of the meeting was spent on an unresolved document-control debate: how to classify documents as Automated (A), Manual (M), or External (E); where to place version numbers in file names without breaking software that matches exact file/folder names; and how to surface the latest version when files are both an AI knowledge base and human-facing records. The team agreed to use a shared Google Drive for the department in the interim while access controls and security are still open questions. No final convention was locked; the group agreed to keep iterating and pick a single agreed format.

## Decisions

- [[2026-05-08-shared-drive-interim-storage]] — Use a shared Google Drive for the department in the interim
- [[2026-05-08-avoid-word-powerpoint-formats]] — Move away from Word/PowerPoint generation toward text formats

## 🎯 This week

- @team Agree on a single document-control convention covering Automated/Manual/External classification and where version numbers sit in file names.

## 🏔️ Long horizon

- Build out a company-wide 'Janus brain' where every individual/department has an Obsidian vault that rolls up into a higher-level system you can see everything through.
- Convert the ISO process-document template into a reusable skill that each department can adapt to its own needs, after sign-off from Simon. (owner: @rosa-wu; horizon: weeks)
- Replace Notion (found inefficient) with a markdown-based process, and eventually build a near-real-time board for management, batched on a nightly timer. (horizon: quarter)
- Scale the system to manage many client offices (up to ~50) as a chargeable service.

## Findings

- Generating PowerPoint/Word via Claude is inefficient and costly: it spins up a Python script, burns tokens on the proprietary format, and verifies by screenshotting and nudging pixels. (confidence: medium)
- Obsidian's only real limitation is that the free version is personal/single-user; the paid package is assumed for shared use, and a pure-text vault stays small (well under terabytes) even as knowledge grows. (confidence: medium)
- Claude Code can operate directly on the same files/directory as Obsidian (not as an app integration), so both tools share one set of markdown files. (confidence: medium)
- Everything must have a textual equivalent for the AI: Mermaid for diagrams, Marp/markdown for presentations, LaTeX for sophisticated documents, XML/HTML for others; video does not yet work and images are limited. (confidence: medium)
- ISO/company policy requires retaining versioned documents (e.g. v1, v2), which conflicts with software that matches exact file/folder names, so version placement in names is a real design problem. (confidence: medium)
- The team's existing convention keeps the version inside the document (owner, last update, version metadata) rather than in the file name. (confidence: medium)

## Open questions

- How should documents be classified between Automated (A), Manual (M), and External (E), especially when both AI and a human touched a document?
- Where should the version number sit in a file/naming convention so it doesn't break software that matches exact file names?
- When files act as both an AI knowledge base and human-facing records, how do we ensure the latest/current version is surfaced?
- Where will the text/markdown files actually be stored (local directory, Google Drive, shared drive) and who has access to what?
- Should date format follow British convention (day-month) given internal usage?

## Tool mentions

- [[obsidian]] — core memory/vault layer for the department brain, used since day one
- [[claude-code]] — reads/writes the vault files and appends knowledge into Obsidian
- [[mermaid]] — text language to describe diagrams/charts the AI can generate
- [[notion]] — used as a log but found inefficient; to be replaced with markdown process
- [[monday-com]] — task tracker output target in the orchestration pipeline
- [[linear]] — output target for tool evaluation / AI register tasks
- [[fireflies]] — meeting transcript source feeding the analyze phase of the pipeline
- [[draw-io]] — drawing tool Simon recommended; saves as XML and knows Mermaid
- [[marp]] — markdown for presentations, being evaluated as a text presentation format
- [[github]] — version control referenced for tracking document versions without name-based versioning
- [[pinecone]] — mentioned as having pivoted toward this kind of knowledge system

## Topics

- iso-implementation
- document-control
- obsidian-vaults
- markdown-first
- ai-tool-evaluation
- version-naming
- process-templates
- claude-code

## Related

- Concept: [[iso-implementation]] — primary subject of the meeting
- Concept: [[document-control-convention]] — main unresolved debate (A/M/E classification, versioning, naming)
- Concept: [[janus-brain]] — vision of company-wide rolled-up Obsidian vaults discussed at length
- Vendor: [[obsidian]] — core vault/memory layer, discussed materially
- Vendor: [[claude-code]] — reads/writes the vault; central to workflow
- Person: [[simon-tarskih]] — ISO programme facilitator whose 20-document requirements drive the template; sign-off pending
- Person: [[rosa-wu]] — presented the ISO process and AI-brain work; not yet on roster

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KR2HWCXJWYJSVVQB3E4FCMHY)
