---
type: vendor
title: Hermes
slug: hermes
created: 2026-06-11
updated: 2026-09-28
status: active
confidence: low
sources: [2026-06-11-meeting-discussion-with-jon, 2026-06-11-meeting-discussion-with-jon-ngcvvp, 2026-06-11-ai-native-stack-intro-jono-austin, sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp.md]
related: [2026-06-11-meeting-discussion-with-jon-ngcvvp]
audience: department
captured_by: bonaventure-wong
departments: [office-of-ceo]
stub_filled_at: 2026-09-28
stub_fill_body_sha: f69111c834a7d55c
---

# Hermes

## Use cases

- Under evaluation by the AI Office as a provider-agnostic agent abstraction layer, sitting above the Claude Agent SDK so Janus's agents are not locked into Anthropic's own harness. [[jono-austin]] recommended it (rating it more enterprise-grade than Open Claw) and is already running his own Hermes experiments; Michael Bruck committed to trying it and logged the evaluation on the AI Office tracker.

## Status

- As of 2026-06-11, evaluation in progress, not yet adopted. Open question is whether Hermes can front the Prime Radiant vault via the Claude Agent SDK, what guardrails it provides, and how it compares against the [[nanobot]] prototype.

## Notes

- Hermes's commercial model (hosted customers on top of a free/open core) is cited by Jono Austin as following the same playbook as temporal, used as proof that commercial open source is a viable business model.
- No pricing, contract, or formal go/no-go decision recorded yet.

## Sources

(Auto-populated by `backlink-sources-to-entities.py` — leave the list and frontmatter `sources:` to that script.)
- [[sources/meetings/2026-06-11-meeting-discussion-with-jon|2026-06-11-meeting-discussion-with-jon]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon.md`
- [[sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp|2026-06-11-meeting-discussion-with-jon-ngcvvp]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp.md`
- [[sources/meetings/2026-06-11-ai-native-stack-intro-jono-austin|2026-06-11-ai-native-stack-intro-jono-austin]] — `sources/meetings/2026-06-11-ai-native-stack-intro-jono-austin.md`

---

_Stub created from meeting [[2026-06-11-meeting-discussion-with-jon]] on 2026-06-11._
_Mention context:_ agent framework Jono recommended and Michael committed to evaluate
