---
name: coo-boards
description: >-
  Populate and maintain the CEO's objective-level department boards in the COO Office
  workspace on Monday.com from enriched meeting pages in the Janus Prime Radiant vault.
  Extracts department- and country-level objectives, status changes, and blockers from
  meeting records, routes each to the owning department board, and writes a run summary.
  Use this skill whenever the user mentions the COO Office boards, department boards,
  objective boards, the CEO roll-up, board review prep, "update the boards", "what's
  blocked", seeding or backfilling the boards from meetings, or the scheduled daily
  board run — and also whenever a scheduled or automated run asks for the COO boards to
  be brought up to date. Use it for board-level objectives; use meeting-task-intelligence
  -for-monday instead when the user wants task-level action items tracked.
created: 2026-09-20
---

# COO boards — objective maintenance from meeting records

This skill is the **only writer** to the department and country boards in the COO Office
workspace. Boards are view-only for humans; everything on them arrives through here.

Read `references/routing.md` before deciding which board an objective belongs to, and
`references/board-writes.md` before the first write of a run. Read
`references/extraction.md` when parsing a meeting page section you have not handled
before. The vault's own rulebook (`AGENTS.md` at the vault root) governs anything you
write back into the vault.

## Why this skill exists, and what killed its predecessor

The previous version drowned. It captured task-level detail — checklists, sub-deliverables,
process chatter — so a board review meant scrolling past forty rows to find the two that
mattered. It also had to be run by hand, so the boards were reliably a week stale.

Both failures point the same way: **the value of these boards is what they leave out.**
A department board that holds twelve objectives the CEO would actually raise is worth
more than one holding eighty accurate rows. When you are unsure whether something belongs,
leaving it out and naming it in the run summary is the better error — the CEO can ask for
it, and that costs one line. The reverse error costs the board's usefulness.

## Run sequence

1. **Verify the config against the live workspace.** Load
   `processes/monday-coo-office-config.json` from the vault, then read the live boards and
   compare board IDs, group IDs, column IDs and status labels. Any mismatch is drift —
   stop, report it, and do not write. A stale config writing to the wrong column is worse
   than a skipped run.
2. **Find unprocessed meetings.** Run `scripts/scan_meetings.py` (see below). It returns
   the meeting pages newer than the last run that are not already in the ledger, with
   their structured sections parsed out.
3. **Extract board-worthy material** from each meeting — objectives, status changes,
   blockers. Apply the abstraction filter to every candidate.
4. **Route** each surviving candidate to a board (`references/routing.md`).
5. **Reconcile against what the board already holds.** Read the board's existing
   objectives first. Update in preference to creating; a near-duplicate objective is the
   most common way these boards degrade.
6. **Write** (`references/board-writes.md`), then post a one-line item update giving the
   context and the source meeting.
7. **Write the run summary**, append it to the ledger, and commit the vault changes.

Process meetings **chronologically**. A later meeting frequently supersedes an earlier
one — "we're waiting on the bank" then "bank account opened" — and out-of-order
processing leaves the stale claim standing.

## The abstraction filter

The test the CEO gave: *would I raise this in a board review, or is it the department's
internal work?* "Bank account open — yes or no" belongs. The KYC steps do not.

An objective is a **durable state of the world** that several people move over several
weeks, and that is either true or not yet true. A task is one person's next action.

Useful signals, in rough order of reliability:

- **Does it name a document, email, call, or meeting as the deliverable?** Then it is a
  task. "Send the contract back to Joyce", "email Gwendolyn at Citadel", "create brand
  guidelines" — all tasks, however important.
- **Could one person finish it inside a week?** Then it is a task.
- **Does the meeting page annotate it `blocks: [[some-project-slug]]`?** That annotation
  points at the project-level thing the item is holding up — and *that* project is
  usually the real objective, not the item itself. This is the single most useful signal
  in the corpus; see `references/extraction.md`.
- **Does a `projects/` page already exist in the vault for it?** Vault project pages are
  objective-shaped by construction. A candidate that maps onto one is almost always a
  genuine objective.
- **Would it still be phrased the same way in three months?** Objectives are stable;
  tasks evaporate.

Worked pairs from this vault's own records:

| Rejected — task or process detail | Accepted — the objective behind it |
|---|---|
| "Fill in the WeWork contract terms and send back to Joyce for co-signature" | Physical office secured *(existing Singapore objective — update, don't create)* |
| "Email Gwendolyn at Citadel to confirm Joyce is onboard so Citadel can prepare the board resolution" | Local signing authority granted *(existing Singapore objective)* |
| "Find out the WeWork credit bundle pricing and compare against Dubai" | *nothing — pure task* |
| "Update the tracker to relabel mislabeled items" | *nothing — process chatter* |
| "Coordinate with Euclid and Andrey to get leave-request automation live on production" | Leave-request automation live in production *(AI Office / IT & Ops)* |
| "Introduce Christophe to Michael Bruck for a scope refinement call" | *nothing — task* |
| "Create firm brand/logo guidelines (dimensions, colours)" | Brand identity and message house adopted *(Marketing)* |

**Board budget.** A department board should stay inside a screenful — treat **twelve open
objectives** as the point where the bar rises rather than the board grows. If a board is at
budget and a new candidate arrives, either it displaces something (because that something
has quietly become task-level or stale) or it waits and goes in the run summary. Never let
a board grow past a screenful just because every individual addition looked defensible.

The budget applies to **department** boards. Country boards are a fixed 23-objective
checklist from the template, and that is deliberate — a market launch has a known shape, so
the country boards get *updated* rather than grown. Adding a new objective to a country
board should be rare and market-specific (Singapore's 30% local-shareholding requirement for
the government vendor list is a fair example); if the addition would apply to every market,
it belongs in the Country Template instead, which is a change to propose rather than make.

## What to extract

**Objectives** — new department- or country-level commitments. Phrase them as a state, not
an activity: "Bank account open and operational", not "Open the bank account". Draw them
mainly from a meeting's `## Decisions` and `## 🏔️ Long horizon` sections and from the
`## Summary` narrative.

**Status changes** — an existing objective progressed, completed, or slipped. Completion
evidence is the most valuable and the most often buried in `## Summary` prose rather than
stated in a list. When an objective completes, set Status to **Done** — do not move it to
another group, and never delete it.

**Blockers** — the highest-value catch, and the reason the CEO reads these boards. The
`## Blockers` section is already structured for this. For each blocker: what it is waiting
on goes in `blocker`, and who holds the unblock goes in `waiting_on`. **When the CEO
himself holds the unblock, set `waiting_on` to him** — that populates his "Waiting on me"
view, which is the single thing he said matters most. Interdependencies between
departments count: if Finance is waiting on IT, that is a blocker on the Finance objective
naming IT.

## Ownership

`owner` defaults to the **head of the board** the objective lands on — see the config's
`head` field per board. Where that head has no Monday account the config records
`monday_user_id: null` — write the item with `owner` omitted rather than substituting
someone else, and name the gap in the run summary. As of 2026-08-20 this affects
Engineering & Platform (Jon Austin). Set it to the CEO only when he explicitly takes something on
himself; he is the reader of these boards, not their default owner.

Attribution deserves care here. The vault's rulebook (`AGENTS.md` §5.1) warns that
Fireflies speaker labels are unreliable — shared microphones and untagged in-person
speakers routinely misattribute. Owner is a routing decision about *which department owns
the outcome*, so derive it from the board, not from who spoke. Where a meeting genuinely
establishes that a specific named person committed to something, and that is the reason
you are setting a non-default owner, say so in the item update so the claim is traceable.

## Sources and privacy

Enriched meeting pages in the vault are primary: `sources/meetings/*.md`, plus
`_archive/merged-meetings/` and any `sources/meetings/`. Their `## Summary`, `## Decisions`,
`## Blockers` and `## 🏔️ Long horizon` sections are already synthesised and are what you
should reason over.

Reach for the Fireflies transcript only to resolve a specific ambiguity a summary leaves
open — never as the primary read. Transcripts are long, noisy, and their speaker labels
are untrustworthy.

**The one documented exception — seeding across a vault gap.** The vault is only as current
as the last `/janus-brain` ingest, and that runs on a laptop. If a seed or backfill window
extends past the newest enriched page, read Fireflies *summaries* (not transcripts) for the
uncovered stretch, and say so in the run summary naming the exact date range. This is a
seeding affordance only: a routine scheduled run reads the vault and stops at whatever the
vault holds, because a daily run silently substituting a weaker source is how provenance
rots. Applied once, for the 18 Jul – 18 Aug 2026 gap, during the 2026-08-20 seed.

Fireflies also emits recordings that carry no summary at all — typically 11–12 minute
entries where processing never ran. Skip them and count them in the run summary; do not
fall through to the transcript to rescue one. On the seed window that was 16 of 53
otherwise-valid meetings, including the four 30–31 July budget sessions.

Use the calendar only to cross-check who a meeting was actually with when the attendee list
looks wrong or contains unresolved placeholder identities (the corpus contains entries like
`jdg-cr01`, `speaker-2-unknown`, `dxb-wework-cr01` — meeting-room accounts and untagged
speakers, not people).

**Skip anything confidential that does not concern the boards.** In practice the vault's
own routing has already done most of this work: `sensitivity: self` and `confidential`
material lives in gitignored `people/*/private/` and is not in the shared corpus at all.
Still check `sensitivity:` on each page — if it is anything other than `dept`, skip the
page and note the skip without repeating its content.

## Never do these

- **Never write to the CEO Roll-up (`12756939`) or Euclid's combined view (`12756940`).**
  They aggregate from the boards automatically. Writing to them would double-count.
- **Never write to the Country Template (`5102452383`).** It is the mold for future
  markets; content in it propagates into every country board ever created from it.
- **Never delete an item.** If an objective looks obsolete, leave it and flag it in the
  run summary for the CEO to decide.
- **Never touch the conventions item** on any board, or its group. It deliberately carries
  no Status so it counts as neither open nor closed.
- **Never write the `last_updated` column.** Monday maintains it.
- **Never manage board membership or invitations.** The CEO handles those himself.
- **Never ask a question mid-run.** In routine and scheduled operation, ambiguity means
  skip and flag. A run that stalls waiting for an answer is a run that silently did nothing.

## Idempotency

Reruns must be safe. Two mechanisms, deliberately redundant:

1. **The ledger** — `state/processed.json` records every meeting slug already handled and
   what came of it, including meetings that yielded nothing (otherwise they get
   reconsidered forever).
2. **The `source` column** — every item written carries the meeting slug that produced it.
   If the ledger is ever lost or you are working on a fresh machine, the set of processed
   meetings can be rebuilt by reading `source` across all boards. Do that rather than
   reprocessing from scratch.

Before creating anything, read the target board's existing objectives and match on meaning,
not string equality. "Bank account open and operational" and "Open Singapore bank account"
are the same objective.

## Modes

**Preview mode (the default until the CEO says otherwise).** Do all the reading, routing
and reconciliation, then show the proposed changes as a table — board, action
(create/update/complete), objective, owner, target date, blocker — and stop. Write nothing
until he approves. State clearly that nothing has been written.

**Direct-write mode.** Only once he has approved several clean preview runs. Same logic,
writes applied, run summary produced.

The mode lives in `state/config.local.json` as `{"mode": "preview"}`. Read it at the start
of every run; if the file is missing, assume preview. A scheduled run must never flip its
own mode.

## Run summary

Every run produces one, whether or not anything changed, and it goes to two places.

**1. The durable record** — append to `processes/coo-boards-runs.md` in the vault, newest
first, and commit it. This is the greppable history.

**2. A Monday notification to the CEO** — `create_notification` to user `105722431`,
targeting the Office of CEO board (`5102452124`, `target_type: "Project"`). Keep it to the
three things he would act on: how many boards changed, new blockers, and what is waiting on
him. He reads the bell; he will not go looking for a file.

```
coo-boards <YYYY-MM-DD>: <N> boards updated, <N> new blockers, <N> waiting on you.
<the waiting-on-you objectives, one per line, board in brackets>
Full summary: processes/coo-boards-runs.md
```

Send the notification even on a quiet run, but keep it to one line then — a silent day and a
failed run must not look the same from the outside. If nothing at all changed, say so
explicitly rather than sending nothing.

The vault entry uses this shape:

```
## [YYYY-MM-DD HH:MM] coo-boards | <N> meetings | <mode>
- meetings processed: <slugs, or "none new">
- Finance: +1 objective, 1 status change
- Singapore: 2 status changes, 1 new blocker
- (one line per board that changed; omit boards with no change)
- new blockers: <objective — waiting on whom>
- waiting on you: <objectives where waiting_on is the CEO>
- skipped as task-level: <count> (<one-line flavour of what they were>)
- flagged for your call: <possibly-obsolete objectives, ambiguous routing, drift>
- config drift: none | <detail>
```

The "waiting on you" and "flagged for your call" lines are the two the CEO actually reads.
Put them in even when empty, so their absence is informative rather than ambiguous.

## Bundled resources

- `scripts/scan_meetings.py` — finds unprocessed meeting pages and parses their structured
  sections into JSON. Deterministic work that would otherwise be redone by hand every run.
  Run `python3 scripts/scan_meetings.py --help` for options; `--since YYYY-MM-DD` for
  seeding, `--dry-run` to list without touching the ledger.
- `references/extraction.md` — the meeting-page schema and annotation grammar, verified
  against the whole corpus. Read this before parsing.
- `references/routing.md` — meeting-to-board routing, including the recurring-meeting table
  and why the vault's `departments:` frontmatter cannot be used for routing.
- `references/board-writes.md` — exact Monday payloads, status labels, and the reconcile
  procedure.
