---
type: project
title: Bim Modelling Automation
slug: bim-modelling-automation
created: 2026-09-14
updated: 2026-09-26
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-09-14-ceo-roundtable, 2026-10-28-certification-programme-ceo-check-in, 2026-10-20-cto-update]
related: []
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-09-26
stub_fill_body_sha: a500f2092dc49874
---

# Bim Modelling Automation

## Goal

Remove Janus's dependence on third-party BIM modelling — named as the single biggest delivery bottleneck — by making AI-driven, in-house BIM modelling Steve Gray's sole focus, so building-model production stops gating POC and client delivery speed.

## Key decisions

- [[bim-as-sole-engineering-priority]] — Steve works on BIM and nothing else until file-format handling is solved; all other platform work is deferred (2026-09-14, same-day companion meeting to this project's own source).

## Status

- As of 2026-09-14, at the CEO roundtable, Bonaventure told Steve Gray (the newest senior technical hire) to set aside the broader client-data question and focus solely on building a BIM model with AI from PJ-supplied files, describing in-house BIM as the single biggest delivery bottleneck because Janus has no in-house modellers and depends entirely on third parties. Supporting tasks assigned in the same meeting: Rosa Wu to share the client data-collection questionnaires with Steve and to walk him through a prior worked-example project (name garbled in the transcript as "wixos", unconfirmed) together with Euclid Wong; Michael Bruck to supply tooling and run model-selection/token-cost testing across vendors for the BIM generation stages.

## Open questions

- What is the actual name of the prior worked-example project Rosa Wu and Euclid Wong are to walk Steve through — recorded only as the garbled "wixos" in the transcript? (raised 2026-09-14, unresolved)
- Can AI-driven in-house BIM modelling actually match the quality/turnaround of the third-party process it is meant to replace? — untested as of this meeting.

## Related projects

- [[bim-model-server]] — Steve Gray's earlier (July 2026) in-house BIM engine build; very likely the technical basis this automation push extends. See notes.
- [[prime-radiant]] — named in the same roundtable as the knowledge/context layer underneath the stack that this BIM work also feeds.
- [[singapore-market-entry]] — the POC pipeline this bottleneck is blocking, per the same meeting's blockers list.

## Sources

- [[sources/meetings/2026-09-14-ceo-roundtable|2026-09-14-ceo-roundtable]] — `sources/meetings/2026-09-14-ceo-roundtable.md`
- [[sources/meetings/2026-10-28-certification-programme-ceo-check-in|2026-10-28-certification-programme-ceo-check-in]] — `sources/meetings/2026-10-28-certification-programme-ceo-check-in.md`
- [[sources/meetings/2026-10-20-cto-update|2026-10-20-cto-update]] — `sources/meetings/2026-10-20-cto-update.md`
