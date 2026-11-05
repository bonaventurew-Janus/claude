---
type: decision
title: Take the Persagy source code and rebuild it in-house instead of deploying supplied binaries
slug: rebuild-persagy-platform-from-source-under-janusd
created: 2026-11-04
updated: 2026-11-04
departments: [office-of-ceo]
status: resolved
owner: jon-austin
decided_by: jon-austin
sources: [2026-11-04-cto-update-persagy-source-handover-engineering-budget]
related: [persagy, github]
audience: department
captured_by: bonaventure-wong
confidence: high
---

# Take the Persagy source code and rebuild it in-house instead of deploying supplied binaries

## Decision

Code ownership moves into the janusd.com entity and the platform is compiled from source in GitHub and pushed to the environment, replacing the compiled Docker images Persagy has supplied until now.

## Why

Accepting binaries from a trusted third party leaves nothing auditable, because the source that produced the executable is never visible. Reproducing the build in-house makes the handover defensible to any outsider, and it is the precondition for a janusd.com engineer being able to ship a fix through the same pipeline. Bonaventure accepted that some of what Persagy supplied has to be taken as given because of its size, and will describe the change externally as a clean decoupling rather than a gap. The cost is low: no GitHub Enterprise purchase, and Henry already knows the Persagy-side DevOps.

## Evidence

> Jon Austin: Okay, so phase one is to move code ownership into janusd.com entity.

## When

2026-11-04 · meeting [[2026-11-04-cto-update-persagy-source-handover-engineering-budget]] · decided by [[jon-austin]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-11-04-cto-update-persagy-source-handover-engineering-budget|2026-11-04-cto-update-persagy-source-handover-engineering-budget]] — `sources/meetings/2026-11-04-cto-update-persagy-source-handover-engineering-budget.md`
