# Writing to the boards

All IDs come from `processes/monday-coo-office-config.json`. Verify that file against the
live workspace before the first write of a run — see the drift check at the end.

## Column contract

Every board in the system shares the same column IDs, because all boards were duplicated
from one configured master. One payload shape works everywhere.

| Column ID | Type | Notes |
|---|---|---|
| `obj_status` | status | **Not `status`** — that ID is burned. See below. |
| `owner` | people | Defaults to the board's head. |
| `target_date` | date | Omit rather than invent. An invented date creates a false "past due". |
| `blocker` | long_text | One sentence. Empty unless At risk or Blocked. |
| `waiting_on` | people | Who holds the unblock. Empty unless blocked. |
| `last_updated` | last_updated | **Never write.** Monday maintains it. |
| `source` | text | The meeting slug. This is also the idempotency key. |

`status` was created and deleted during the workspace build, and Monday permanently
reserves deleted column IDs. Writing to `status` fails. Always `obj_status`.

## Status labels

| Label | ID | Meaning |
|---|---|---|
| Not started | 5 | Committed but no work yet |
| On track | 7 | Moving, will make the date |
| At risk | 0 | Will miss the date, but nobody is blocking it |
| Blocked | 2 | A named human is holding it up |
| Done | 1 | Closed. The only `is_done` label. |

Write by label text; filter by ID. `At risk` and `Blocked` are genuinely different — do not
collapse them. Blocked means there is a person to chase, which is what makes the CEO's
"Waiting on me" view work.

## Groups

**Department boards:** `topics` ("Objectives") — write here. `group_mm6bh6fm`
("Board conventions") — never write here.

**Country boards:** `topics` (Entity & Legal), plus Finance & Banking, Office & IT, People,
Go-to-market — group IDs in the config. Same conventions group, same rule.

There is no "Done" group anywhere, by design. Completion is `obj_status: Done`, in place.
Do not create a Done group — the board conventions say status drives everything and nothing
moves between groups, and the dashboards count on that.

## Reconcile before you create

Read the target board's existing objectives first, then match candidates on **meaning**:

- "Bank account open and operational" ≡ "Open Singapore bank account" — same objective.
- "CTO in seat" ≡ "Hire a CTO" — same objective.

Precedence: **complete an existing objective > update an existing objective > create a new
one.** Near-duplicates are the main way these boards degrade, and they degrade quietly —
two rows that each look reasonable, describing one thing, so the open count is wrong.

Before creating, also check whether the candidate is really a *status change* on something
already there. Most meeting content about an in-flight objective is.

## Creating

```
create_item(
  boardId: <board_id>,
  groupId: "topics",              // or the country workstream group
  name: "<objective as a state, not an activity>",
  columnValues: {
    "obj_status": {"label": "Not started"},
    "owner": {"personsAndTeams": [{"id": <head_monday_user_id>, "kind": "person"}]},
    "target_date": {"date": "YYYY-MM-DD"},   // omit if unknown
    "source": "<meeting-slug>"
  }
)
```

Phrase the name as a condition that is true or not yet true: "Bank account open and
operational", not "Open the bank account". The CEO reads a column of these and wants each
to answer yes or no on sight.

## Updating

```
change_multiple_column_values(
  board_id: <board_id>,
  item_id: <item_id>,
  column_values: {
    "obj_status": {"label": "Blocked"},
    "blocker": {"text": "Waiting on the Citadel board resolution before Joyce can sign."},
    "waiting_on": {"personsAndTeams": [{"id": 105722431, "kind": "person"}]},
    "source": "<latest-meeting-slug>"
  }
)
```

`source` is overwritten with the most recent meeting that touched the objective — the item
update history preserves the earlier ones, so nothing is lost.

When an objective stops being blocked, clear `blocker` and `waiting_on` in the same call as
the status change. A stale blocker on an On-track objective is worse than no blocker,
because it puts the item on the CEO's blocker view under false pretences.

## The item update

Every create and every material change gets one `create_update` — a single line of context
plus the source, so any row can be traced back without opening the vault:

```
create_update(
  itemId: <item_id>,
  body: "<what changed and why, one sentence>. Source: <meeting-slug> (<YYYY-MM-DD>)."
)
```

Body takes HTML, not markdown. Keep it to one sentence: the boards are scanned, not read.
Do not restate the objective name — the reader can see it.

## Completing

```
change_multiple_column_values(... {"obj_status": {"label": "Done"}, "source": "<slug>"})
```

Then an update saying what evidenced completion. Clear `blocker` and `waiting_on` if set.
Never delete, never archive — the CEO asked for obsolete items to be flagged for his
decision rather than removed.

## Never write to these

| ID | What |
|---|---|
| `12756939` | CEO Roll-up dashboard — aggregates automatically |
| `12756940` | Euclid's combined view — aggregates automatically |
| `5102452383` | Country Template — content propagates to every future country board |

## Drift check

Before the first write of a run, read the live boards and compare against the config:
board IDs and names, the eight column IDs per board, group IDs per board, and the five
status labels with their IDs. On any mismatch: stop, write no data, and report the specific
difference in the run summary under "config drift".

The failure this prevents is silent and expensive — a renamed or re-created column means
writes land nowhere visible, or land in the wrong field, and the boards look maintained
while being wrong. A skipped run is recoverable; a run that wrote confidently into a drifted
schema is not.
