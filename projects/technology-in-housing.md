---
type: project
title: Technology In Housing
slug: technology-in-housing
created: 2026-07-28
updated: 2026-11-04
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-08-11-cto-update-assurance-narrative-keppel-priority, 2026-07-28-cto-update-tech-in-housing-keppel-rollout]
related: []
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-11-04
stub_fill_body_sha: 9d5b1d7d647b07aa
---

# Technology In Housing

## Goal

Separate Janus's engineering and platform delivery from its offshore development partner and bring ownership of infrastructure, platform and model in-house (onshoring), without disrupting the pace of client rollout, adding headcount, or increasing development cost during the transition.

## Key decisions

- [[no-on-prem-or-single-tenant-offering]] — Janus drops single-tenant and on-premise deployment as an offering; the underlying driver (Keppel's Urban Solutions CEO) turned out to be data sovereignty, not infrastructure ownership, so the platform stays multi-tenant with the model held centrally.
- [[phased-separation-from-offshore-dev-partner]] — Janus is already legally and financially disconnected from the offshore partner; ownership migrates now, with development staying offshore short-term behind a [[pj-group]] clean room for audit readiness.
- [[tech-org-layering-infrastructure-platform-model]] — The technology org is structured in three layers: infrastructure (owned by [[jon-austin]]), platform (incoming [[steve-grey]]), then model and apps.
- [[hold-headcount-flat-during-in-housing]] — Headcount and development cost are held flat through the transition until the end-state team shape is defined.
- [[resequence-in-housing-plan-into-increments]] — [[rosa-wu]]'s six-phase transition plan is re-sequenced into smaller increments, shortening delivery cycles from four-to-six weeks toward roughly two weeks.

## Status

As of 2026-08-11, the programme has closed phase one of basic engineering remediation — the initial hygiene backlog was cleared and the large risk items closed in the prior week. Jon Austin owes two deliverables to Bonaventure Wong: a multi-geography infrastructure roadmap and a tidied engineering in-housing/onshoring roadmap, which he described as still "pretty rough". Bonaventure also redirected CTO resources away from a proposed website overhaul and onto Keppel delivery and platform decoupling on this date, reinforcing in-housing as the priority workstream.

As of 2026-07-28, Jon assessed the existing Singapore production environment (built to the offshore partner's specifications) as underutilised, and committed to executing roughly USD 5,000/month of infrastructure cost optimization by 2026-08-07. He also committed to an in-housing options paper (aggressive vs. tempered scenarios), a data sovereignty study for market-by-market guidance, and a written position on distributed vs. in-house team topology including ISO 27001 implications. Whether the in-house team sits in the UAE, Thailand, or is distributed remained unresolved at that point.

## Open questions

- When should the full transition away from the offshore development partner be phased through, and what headcount does that require?
- Should the in-house engineering team be based in the UAE, in Thailand, or be distributed?
- What is the target edge deployment architecture for the platform?

Blockers noted in the source meetings:
- Work could not yet be taken over from the offshore partner because the receiving Janus organisation was not yet built out to accept it (as of 2026-07-28).
- [[rosa-wu]]'s transition plan was stalled pending four leadership decisions: endorse the plan, approve budget, confirm collaboration with the offshore team, and approve an overseas GitHub repository and code migration.

## Related projects

- [[keppel-poc]] / [[keppel-singapore-poc]] — the Keppel Singapore proof of concept is the commercial driver behind the data-sovereignty and multi-tenancy decisions above, and competes for the same engineering resources as the in-housing programme.
- [[marketing-website-rebuild]] — explicitly deprioritised on 2026-08-11 so CTO resources go to Keppel delivery and in-housing/decoupling instead.

## Sources

- [[sources/meetings/2026-08-11-cto-update-assurance-narrative-keppel-priority|2026-08-11-cto-update-assurance-narrative-keppel-priority]] — `sources/meetings/2026-08-11-cto-update-assurance-narrative-keppel-priority.md`
- [[sources/meetings/2026-07-28-cto-update-tech-in-housing-keppel-rollout|2026-07-28-cto-update-tech-in-housing-keppel-rollout]] — `sources/meetings/2026-07-28-cto-update-tech-in-housing-keppel-rollout.md`
