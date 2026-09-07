---
type: decision
title: Reset the Monday.com management setup and rebuild it on objective-based department boards
slug: reset-monday-management-to-objective-boards
created: 2026-08-18
updated: 2026-08-18
departments: [office-of-ceo]
status: resolved
owner: bonaventure-wong
decided_by: bonaventure-wong
sources: []
related: [monday-coo-office, meeting-task-intelligence-for-monday, monday-com, singapore-entity-setup, company-in-a-box]
audience: department
captured_by: claude
confidence: high
---
# Reset the Monday.com management setup and rebuild it on objective-based department boards

## Decision

Delete the per-person 1-1 board system in the `Management 1-1s` workspace
entirely and rebuild the CEO's management surface as objective-based department
boards in a new `COO Office` workspace, with a replicable country template.
Executed 2026-08-18. Structure is documented in [[monday-coo-office]].

## Why

The v1 setup failed for three reasons, all named by [[bonaventure-wong]]:

1. **Too detailed.** Task-level checklists — with subitems, Priority, Type,
   Raised on and Last discussed columns — where the CEO needs objectives with a
   yes/no answer.
2. **Organised per person, not per department.** Nine boards named after
   individuals, so departmental state was invisible and a person changing role
   invalidated a board.
3. **No real-time update.** The maintaining skill ran manually. The delay
   between a meeting and the board reflecting it was the single largest failure.

## What changed

- **Departments, not people.** Ten department boards replace nine person boards.
  Where a head runs more than one department, objectives stay on the department
  boards and a per-person dashboard reads across them — Euclid Wong (IT & Ops +
  PJ Office) is the live case.
- **Objectives, not tasks.** Seven columns replace ten-plus; subitems are gone.
  See [[monday-coo-office]] for the schema and what was deliberately left out.
- **Blockers made queryable.** A `Waiting on` people column was added beyond the
  originally proposed six, because blockers the CEO can personally clear are the
  highest-value item on the dashboard and free text cannot be filtered reliably.
- **Country template.** A 23-objective "Setup in a Box" mold, derived from
  [[2026-06-04-singapore-setup-in-a-box]] and the Company Setup weekly deck,
  spawns a board per market. [[singapore-entity-setup]] is the first instance —
  the long-horizon "reusable setup in a box" item from that June meeting is now
  built. Realises [[company-in-a-box]] on the execution surface.
- **View-only by design.** Boards are written by agents and read by humans.

## Evidence

The three failure modes and the four design principles were stated directly by
the CEO when commissioning the rebuild, referencing a 2026-08-17 conversation
with Michael Bruck. No transcript was ingested for that conversation, so the
agreement is recorded here on the CEO's own account of it rather than attributed
to specific speakers in the room.

## When

2026-08-17 agreed with [[michael-bruck]] · executed 2026-08-18 · decided by [[bonaventure-wong]]

## Implications

- 160 items across nine boards were deleted. Monday trash retains them ~30 days;
  the recovery window closes approximately 2026-09-17.
- The management skill must be rebuilt against the new schema and must run on a
  schedule, not on demand. Until it is rebuilt, the boards hold only the
  Singapore skeleton and the per-board conventions records.
- The owning group is [[bonaventure-wong]], [[michael-bruck]] and
  [[jehad-altoutou]]. Finance (Ann Greed), tech (Andrey Timokhov) and HR
  (Theresa Wong) were considered and excluded from the owning group; Ann is
  expected to join when the budget layer lands.
- Legal, BD & Partnerships and ISO were considered as boards and deferred — no
  head is in seat and on Monday yet, so their objectives sit on Office of CEO
  and Training & Certification respectively.

## Sources

- No meeting source. Recorded from the CEO's direct instruction on 2026-08-18.
