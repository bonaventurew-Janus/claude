---
type: project
title: Group Ai Tooling Policy
slug: group-ai-tooling-policy
created: 2025-12-11
updated: 2026-09-26
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout, 2025-12-11-singapore-offsite-entity-investors-ai-policy, 2026-01-05-group-ai-tooling-policy-keppel-transition, sources/meetings/2026-01-05-group-ai-tooling-policy-keppel-transition.md, 2026-05-25-townhall-singapore-launch-ai-tooling, 2026-11-09-ai-native-ceo-decision-layer-value-metrics, sources/meetings/2026-05-25-townhall-singapore-launch-ai-tooling.md]
related: [2026-01-05-group-ai-tooling-policy-keppel-transition, 2026-05-25-townhall-singapore-launch-ai-tooling]
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-09-26
stub_fill_body_sha: 15cd2cafb4c01c06
---

# Group AI Tooling Policy

## Goal

Keep AI tool adoption across Janus centrally governed by the AI Office rather than left to ad hoc, department-by-department choices — controlling cost, avoiding vendor lock-in, and keeping a single record of what is approved, what is rejected, and why.

## Status

As of 2026-06-17, active. The framework was set at the 2025-12-11 Singapore offsite: reject any AI tool that will not export its own audio/transcripts (Granola rejected on this basis), approve DingTalk narrowly for Beijing Chinese-language recordings only (since Fireflies transcribes Chinese poorly), defer CRM adoption despite AI Office pressure to pick one, and run an "AI before headcount" hiring principle — exhaust AI capability before adding people, and hire for openness to AI. By the 2026-06-17 company townhall this had hardened into process: new AI tool proposals must now be routed through the AI Office evaluation hub rather than adopted independently; Prime Radiant was confirmed as the company knowledge system over NotebookLM; and a system-of-record split was agreed where Monday.com holds tasks while Prime Radiant holds decisions and rationale. Left unresolved at the townhall: whether staff may use corporate AI tools and agents for personal purposes.

## Key decisions

- reject-closed-ai-tools-that-block-audio-export — reject AI tools that lock in data; require exportable audio and transcripts.
- dingtalk-approved-only-for-beijing-chinese-recordings — DingTalk approved narrowly for Beijing Chinese-language recording only.
- [[defer-crm-selection]] — defer CRM adoption despite pressure from the AI Office.
- ai-before-headcount-hiring-principle — exhaust AI before adding headcount, and hire for openness to AI.
- ai-tool-proposals-through-ai-office-evaluation — route new AI tool proposals through the AI Office evaluation hub.
- prime-radiant-as-knowledge-system-over-notebooklm — keep company knowledge in Prime Radiant rather than adopting NotebookLM.
- prime-radiant-and-monday-system-of-record-split — Prime Radiant holds knowledge and decisions, Monday.com holds tasks.

## Open questions

- May employees use corporate AI tools and agents for personal purposes, and where exactly is the boundary drawn? (raised at the 2025-12-11 offsite, still open as of the 2026-06-17 townhall)
- Which CRM should Janus adopt group-wide, and at what point does the certification and ecosystem-partner funnel justify onboarding it?
- How do separate departmental Prime Radiant instances synchronise with each other, beyond the current manual markdown-over-Slack workaround?

## Related projects

- [[prime-radiant]] — the company knowledge system this policy designates as the canonical home for decisions and rationale, discussed at length in both source meetings.

## Sources

- [[sources/meetings/2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout|2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout]] — `sources/meetings/2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout.md`
- [[sources/meetings/2025-12-11-singapore-offsite-entity-investors-ai-policy|2025-12-11-singapore-offsite-entity-investors-ai-policy]] — `sources/meetings/2025-12-11-singapore-offsite-entity-investors-ai-policy.md`
- [[sources/meetings/2026-01-05-group-ai-tooling-policy-keppel-transition|2026-01-05-group-ai-tooling-policy-keppel-transition]] — `sources/meetings/2026-01-05-group-ai-tooling-policy-keppel-transition.md`
- [[sources/meetings/2026-05-25-townhall-singapore-launch-ai-tooling|2026-05-25-townhall-singapore-launch-ai-tooling]] — `sources/meetings/2026-05-25-townhall-singapore-launch-ai-tooling.md`
- [[sources/meetings/2026-11-09-ai-native-ceo-decision-layer-value-metrics|2026-11-09-ai-native-ceo-decision-layer-value-metrics]] — `sources/meetings/2026-11-09-ai-native-ceo-decision-layer-value-metrics.md`
