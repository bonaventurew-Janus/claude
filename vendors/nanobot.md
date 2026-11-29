---
type: vendor
title: Nanobot
slug: nanobot
created: 2026-06-11
updated: 2026-09-28
status: active
confidence: low
sources: [2026-06-11-meeting-discussion-with-jon, 2026-06-11-meeting-discussion-with-jon-ngcvvp, sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp.md]
related: [2026-06-11-meeting-discussion-with-jon-ngcvvp]
audience: department
captured_by: bonaventure-wong
departments: [office-of-ceo]
stub_filled_at: 2026-09-28
stub_fill_body_sha: 39d8510cfd709353
---

# Nanobot

## Use cases

- A containerized agent (from ex-Wix engineers, per source tool-mentions) being prototyped by the AI Office as a guarded Slack front end to Janus's institutional-memory system. It runs in Docker with limited access and routes requests per group, so non-technical staff can query the memory system through Slack without a write path that could corrupt the vault. Adopted as the safer alternative after Open Claw was assessed and rejected as too dangerous for non-technical users.

## Status

- As of 2026-06-11, active prototype, not yet in production. [[michael-bruck]] is running the Docker prototype himself; current task is hardening it so at least one non-technical user outside the AI Office can reach it via Slack with no vault-corrupting write path.

## Notes

- Linked to the hermes agent-abstraction evaluation — its outcome may affect Nanobot's role in the stack.
- No pricing or commercial terms evidenced — appears to be a self-hosted/open tool used purely internally.

## Sources

(Auto-populated by `backlink-sources-to-entities.py` — leave the list and frontmatter `sources:` to that script.)
- [[sources/meetings/2026-06-11-meeting-discussion-with-jon|2026-06-11-meeting-discussion-with-jon]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon.md`
- [[sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp|2026-06-11-meeting-discussion-with-jon-ngcvvp]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp.md`

---

_Stub created from meeting [[2026-06-11-meeting-discussion-with-jon]] on 2026-06-11._
_Mention context:_ containerized agent being prototyped as the guarded Slack front end
