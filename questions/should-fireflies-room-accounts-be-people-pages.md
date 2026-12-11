---
type: question
title: Should Fireflies room accounts be people pages?
slug: should-fireflies-room-accounts-be-people-pages
created: 2026-09-16
updated: 2026-11-26
audience: department
captured_by: bonaventure-wong
status: open
confidence: high
departments: [office-of-ceo]
related: [jdg-cr01, jdg-cr02, jdg-cr03, 2026-04-27-it-ops-status-review]
sources: [sources/meetings/2026-04-27-it-ops-status-review.md]
---

# Should Fireflies room accounts be people pages?

## The question

Five vault pages represent Dubai **conference-room resource accounts**, not
humans, but are typed `type: person`:
`[[jdg-cr01]]`, `[[jdg-cr02]]`, `[[jdg-cr03]]`, `jdg-cr03-dxb-office`, and a
stray `concepts/jdg-cr02-janusd`.

Should they be retyped, archived, or left as-is?

## Why it matters

Fireflies attributes every voice in the Dubai room to the single room account.
On the 2026-08-17 townhall that was **1,478 of roughly 1,500 utterances**.
Consequences observed in this vault:

- `jdg-cr02` now carries **82 evidence links** — more than any real employee —
  and was ranked first in the stub-fill queue, which would have written a
  fabricated person profile for a meeting room.
- Decisions and action items risk inheriting a non-person owner.
- `jdg-cr02` has absorbed the aliases `m meyer` and `fireflies notetaker`, so a
  real contact's identity may already be merged into a room.

## Options

1. **Retype** the four `people/` pages to `concept` (or a new
   `resource-account` type) so they leave the people graph. Wikilinks keep
   resolving.
2. **Archive** them under `_archive/` and rewrite inbound wikilinks.
3. **Leave as-is** and rely on parsers setting `needs_stub: false` (this stops
   *new* pollution but does not clean up the existing 82 links).

## Root cause (fix regardless of the option chosen)

Set the Fireflies speaker vocabulary for the DXB rooms so attendees are
diarized individually. Until then, speaker attribution for any Dubai-room
meeting is unreliable, and every meeting parser flags it as an open question.

## Status

Excluded from the 2026-09-16 stub-fill slice pending this ruling. No pages were
retyped, merged or deleted. Local operational detail in
`review/identity-room-accounts-2026-09-16.md`.

## Answer

Partial (2026-11-26): Room accounts currently exist as low-confidence type: person stubs (e.g. jdg-cr02, aliased to the Dubai room), and the 2026-10-19 decision stops recording on room accounts so they stop being attributed as speakers. No curator decision on whether they should remain people pages or move to another type is recorded.

Evidence: [[jdg-cr02]], [[stop-recording-meetings-on-the-room-account]]

