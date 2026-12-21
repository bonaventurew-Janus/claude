---
type: project
title: Iso Implementation
slug: iso-implementation
created: 2026-04-27
updated: 2026-09-30
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-04-27-ceo-ai-native-iso-strategy, sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md, sources/meetings/2026-06-09-call-with-christophe-wai-bonaventure-wong.md, sources/meetings/2026-05-04-townhall.md]
related: [2026-04-27-ceo-ai-native-iso-strategy, 2026-06-09-call-with-christophe-wai-bonaventure-wong, 2026-05-04-townhall]
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-09-30
stub_fill_body_sha: 030e5bf0f417d93d
---

# Iso Implementation

## Goal

Give Janus a documented, machine-readable set of its business processes as the substrate for an AI-native operating model — implementing ISO 9004 plus layered security and privacy standards. Each process is meant to be authored as a text/markdown spec that can be rendered to a flowchart or PDF on demand, rather than living only in a diagramming tool. As of 2026-04-27, [[bonaventure-wong]] named this the company's current top priority, department by department, with [[simon-tarskih]] engaged as external ISO facilitator.

## Key decisions

- iso-implementation-is-top-priority — ISO implementation is the current top priority, department by department; each department head pulls together its own process documentation ahead of the toolkit being fixed.
- processes-as-text-specs — Process specs are authored as text and rendered to visuals only on demand; Figma was rejected as the source of truth because it has no text representation and is token-expensive to read/write via MCP.
- department-heads-own-their-own-rfqs — Department heads own their own ISO documentation and RFQs; the AI Office supplies technical requirements, not finished deliverables.
- rfq-minimum-three-comparable-quotes — All procurement, including any tooling bought to run the ISO effort, requires a minimum of three comparable quotes against one written brief, per ISO 9004.

## Status

- As of 2026-04-27, active. [[bonaventure-wong]] and [[michael-bruck]] set ISO 9004 (plus layered security/privacy standards) as the framework and named [[simon-tarskih]] as external facilitator; Bonaventure was to meet Simon on 2026-04-28 to agree the exact standard set and review Simon's own process-tracking tool, which could remove the need to procure a separate one. The process-repository toolkit was left open between [[notion]] (multi-page, linkable, reads/writes well with Claude, but cannot render graphics) and rejecting [[figma]] as source of truth.
- The vault contains a much larger, later family of ISO project stubs — [[iso-programme]], iso-certification, [[iso-process-mapping]], [[iso-compliance]], [[iso-process-standardization]], [[iso-workflow]] — tracking how this initiative evolved from May through August 2026 (hiring a Head of ISO & Compliance, a 2026-07-15 decision to scope the mandate as internal process/agent-embedding rather than investor-driven certification, a Prime Radiant ISO skill). This page's own listed source stops at the 2026-04-27 kickoff; see those pages for the later trajectory, and treat this page as the origin point of that thread rather than its full history.

## Open questions

- Which toolkit will host the process specs — Notion, Simon's own tracking tool, or something else — pending the outcome of the 2026-04-28 Bonaventure/Simon meeting.
- How ISO should document a process step that is deliberately handled outside its natural system (e.g. expense approval happening in Slack rather than in Airwallex).

## Related projects

- [[iso-automation]] — same-day sibling project (from the parallel 2026-04-27 marketing sync) framed as the "repository of truth" / file-naming-convention side of this same ISO push; the two may be one initiative described from two angles rather than genuinely separate projects — flagged for curator review rather than merged here.
- [[iso-programme]], iso-certification, [[iso-process-mapping]], [[iso-compliance]] — later stub pages continuing this same ISO effort after April 2026.
- [[crm-selection]] — the first RFQ run under the new department-heads-own-their-own-RFQs / three-comparable-quotes procurement rule set here.

## Sources

(Auto-populated by `backlink-sources-to-entities.py`.)
- [[sources/meetings/2026-04-27-ceo-ai-native-iso-strategy|2026-04-27-ceo-ai-native-iso-strategy]] — `sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md`

---

_Stub created from meeting [[2026-04-27-ceo-ai-native-iso-strategy]] on 2026-04-27._
_Mention context:_ named as the company's current top priority and the main subject of the meeting
