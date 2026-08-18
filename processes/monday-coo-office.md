---
type: process
title: COO Office objective boards on Monday.com
slug: monday-coo-office
created: 2026-08-18
updated: 2026-08-18
status: active
audience: department
departments: [office-of-ceo]
owner: bonaventure-wong
captured_by: claude
sources: [2026-06-04-singapore-setup-in-a-box, company-setup-weekly-deck-pptx]
related: [reset-monday-management-to-objective-boards, meeting-task-intelligence-for-monday, singapore-entity-setup, company-in-a-box, monday-com]
---

# COO Office objective boards on Monday.com

The CEO's management surface on [[monday-com]]. One board per department holding
**objectives**, not tasks. Agents write it from meeting records; humans read it
in 1-1s and on the dashboards. Rebuilt from scratch on 2026-08-18 after the
per-person 1-1 boards were reset — see [[reset-monday-management-to-objective-boards]].

Machine-readable IDs live alongside this page in
`processes/monday-coo-office-config.json`. The rebuilt management skill embeds
that file; this page is the prose contract for humans. **When the structure
changes, both files change in the same commit.**

## The four design principles

1. **Objective-based, not task-based.** Every item is an objective with a yes/no
   answer — "Is the bank account open?" Key results, actions and task detail stay
   with the owning department in its own system. [[meeting-task-intelligence-for-monday]]
   governs what becomes a task; this process governs what becomes an objective.
   They are different bars, and the objective bar is higher.
2. **Departments, not people.** One board per department. Where one person heads
   more than one department, their objectives still sit on the department boards
   and a per-person dashboard reads across them. Euclid Wong is the live case
   (IT & Ops + PJ Office).
3. **View-only.** Humans do not edit these boards. Everything is designed for
   programmatic writes.
4. **Replicable country template.** Each new market gets a copy of the country
   template — top-heading objectives only. Singapore is the first instance;
   the mold is built to survive 20+ country copies.

## Schema — seven columns, and why not more

| Column | ID | Type | Purpose |
|---|---|---|---|
| Name | `name` | name | The objective, phrased for a yes/no answer |
| Status | `obj_status` | status | Not started · On track · At risk · Blocked · Done |
| Owner | `owner` | people | The one person accountable |
| Target date | `target_date` | date | Past due = date passed and Status not Done |
| Blocker | `blocker` | long text | One sentence on what it is waiting on |
| Waiting on | `waiting_on` | people | Who holds the unblock |
| Last updated | `last_updated` | last_updated | Maintained by Monday; never written by the agent |
| Source | `source` | text | Meeting slug or Fireflies ID behind the objective |

`At risk` and `Blocked` are deliberately distinct: at risk means the date will
be missed, blocked means a named human is holding it up. Only `Blocked` and
`At risk` carry a `blocker` and a `waiting_on`.

**Waiting on** is the one column added beyond the original six. It exists
because the highest-value thing on the CEO dashboard is *blockers he can
personally clear*, and answering that from free text is a substring search that
breaks silently. With a people column it is one filter.

**Deliberately absent**, all of which existed on the v1 per-person boards:
Priority, Type, Raised on, Last discussed, Notes, and subitems. Subitems in
particular are how v1 drifted from objectives into task-level checklists. Cross-board
dependency columns are also absent — interdependencies are named in the Blocker
text until there are real objectives worth linking.

Every board shares the same column IDs and group IDs, because all boards were
duplicated from one configured master. One payload shape writes to any board.

## Groups

Department boards have two: `topics` ("Objectives") and `group_mm6bh6fm`
("Board conventions"). Status drives everything — nothing is ever moved between
groups. Country boards have five workstream groups plus conventions.

The conventions item on each board carries **no Status**, so it counts as
neither open nor closed in any filter, chart or count.

## Where each surface lives

- **Per-head morning view** — a filtered board view (`Morning view — open
  objectives`) on each department board, sorted by target date ascending so
  overdue floats to the top. Plus `Blockers & risks`. These are board views
  rather than dashboards because Monday's API cannot filter dashboard widgets
  but does filter board views correctly.
- **Euclid's combined roll-up** — dashboard `12756940`, spanning IT & Ops and
  PJ Office. The mechanism for any future multi-department head.
- **CEO roll-up** — dashboard `12756939`, spanning all ten department boards
  plus Singapore. Open vs closed per department and progress-to-Done are
  complete as built; the blockers / waiting-on-me / past-due listviews need
  their filter set once in the UI (see `known_api_limits` in the config).
- **My Work** — Monday's built-in surface already gives every head their own
  objectives across boards, because Owner is a people column. Nothing to build.

## Privacy

Every board is `board_kind: private`, created private from birth. That matters:
the earlier learning was that a board owner must join the workspace before
board-type changes become available, so creating private up front avoids the
trap entirely.

- Board owners: Bonaventure Wong, Michael Bruck, Jehad Altoutou (the owning group).
- Department heads join as **subscribers**, not owners.
- Access per board = owning group + that department's head.
- The workspace itself is `open`, not `closed` — closed workspaces are an
  Enterprise feature and this account is Pro. Board-level privacy is the real
  boundary; the workspace name being visible is the residual exposure.

**View-only is a convention, not a permission.** Monday cannot make a board
read-only for a subscriber who has edit rights. The conventions item states the
rule and the enforcement is that only agents write.

## Runbook — adding a new country

1. Duplicate the country template (`5102452383`) with items into workspace `7366997`.
2. Rename the board to the country; rewrite its description.
3. Add the country head as a board subscriber.
4. Add the new board to the CEO roll-up dashboard.
5. Set owners and target dates on the 23 objectives.
6. Append the board to `country_boards` in the config JSON, same commit.

Duplication preserves column IDs, group IDs, status labels and colours, the 23
objectives, the conventions item, private board kind, and owners. The template
is a plain private board used as a mold, not a Monday "board template" object —
the API cannot create account-level templates, so there is no template ID.

## Runbook — adding a new department

Duplicate any department board (structure and the conventions item come with it),
rename, rewrite the description, add the head as subscriber, add to the CEO
roll-up, and append to `department_boards` in the config. Do **not** build a new
board from scratch — column and group IDs would diverge and the skill's single
payload shape would break.

## Open items

- **Jon Austin has no Monday account**, so Engineering & Platform has no head
  subscriber. Add him and set `monday_user_id` in the config when the account exists.
- **Euclid is not yet a subscriber on his own dashboard** (`12756940`) — add him
  so it appears in his sidebar.
- **Nine orphaned "Subitems of CEO 1:1 Meetings" boards** survive in Main
  workspace; the API refuses to delete orphaned system subitem boards. Harmless,
  but needs a manual pass in the UI to be tidy.
- **Writes authenticate as Bonaventure Wong.** A dedicated service user would
  make the audit trail honest about which changes were agent-made.
- **Legal, BD & Partnerships, and ISO** have no boards of their own. Their
  objectives sit on Office of CEO (Legal, BD, Partnerships) and Training &
  Certification (ISO) until a head is in seat and on Monday.

## Not built, deliberately

Objective content beyond the Singapore skeleton; the budget layer (deferred
until Steve on the CFO side and John are onboard); KPI alerts and proactive
suggestions. The last two belong to the skill rebuild, which must run on a
schedule — the manual-run delay was the single biggest failure of v1.
