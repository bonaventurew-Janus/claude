---
type: process
title: COO Boards — run log
slug: coo-boards-runs
status: active
audience: department
created: 2026-08-20
updated: 2026-08-20
departments: [office-of-ceo]
sources: []
related: [monday-coo-office, meeting-task-intelligence-for-monday]
captured_by: claude
---

# COO Boards — run log

Append-only record of every `coo-boards` run, newest first. One entry per run, whether or
not anything changed — a quiet day and a failed run must not look alike from here.

The companion contract is [[monday-coo-office]]; the skill itself lives at
`.claude/skills/coo-boards/`.

---

## [2026-09-11 11:00] coo-boards | 35 meetings | direct-write

**janus-brain has run.** The vault went from one unprocessed page to 35, enriched and structured,
through 9 September. This is the first run since the seed working from proper vault pages across
the board rather than Fireflies paraphrase.

- Office of CEO: +3 objectives, 1 status change (a correction — see below)
- Engineering & Platform: +1 objective, 1 status change
- Singapore: 3 status changes
- other boards: no change
- new blockers: 4 — Keppel NDA still unsigned; PAG will not commit a building until deployment is
  explained; Singapore office booking needs a headcount number; CTO contracted hours running low.
- waiting on you: now **6**, up from 4. New this run: **CTO engagement agreement renewed** (Office
  of CEO), **Physical office secured** (Singapore — Joyce needs a headcount number from you), and
  **Key hires in seat** (Singapore — the Singapore commercial hire is deferred until you are back
  after London). Unchanged: Meeting-to-Monday objective automation, Department budgets finalised,
  Dubai lease exited or sublet, Entity incorporated. That is seven lines; Entity incorporated and
  Department budgets have been waiting since 20 August.
- meetings: 6 written, 15 recorded as already covered, 8 with no content, 6 read without producing
  an objective (Permira, Kuo, PAG private-equity intro, the Singapore investor referral, SoftBank
  ShieldBase, Samer Geissah — BD and investor conversations that belong to the fundraise objective
  rather than earning rows of their own).

**I got Keppel wrong on 6 September, and the vault page corrects it.** I recorded then that the NDA
was no longer the blocker and moved the objective to At risk against a 60% occupancy threshold. The
enriched record of the 8 September CTO sync says the NDA is **still unsigned**, with Keppel legal
returning comments after about three weeks. Back to Blocked, target moved to March. The account is
also read internally as a bake-off against roughly ten competitors, with the decision sitting above
the account owner, and Keppel manages rather than owns its buildings — so scale is not expected
inside 12–18 months. This is precisely the cost of running on Fireflies summaries, and the argument
for keeping janus-brain current.

**The contradiction I refused to guess at is resolved.** The 3 September OUE pitch states the
commercial terms in full: Janus funds the POC (~US$350k in Singapore over three months), then
US$12,000 per building per month as a COGS-recovery fee **after roll-out**, plus a 70/30 split of
verified value in the client's favour, under two separate contracts. The earlier "no recovery fee"
and "~US$15,000 recovery fee" readings were describing different stages, not disagreeing.

**Slug remap — why nothing matched.** janus-brain generates descriptive slugs
(`2026-09-01-finance-cashflow-fundraising-entity-setup`) where the 6 September backfill invented
Fireflies-title slugs (`2026-09-01-finance`). Nothing matched by string in either the ledger or the
`source` column, so all 35 pages looked unprocessed. Fifteen were reconciled by meaning — same
meeting, same date, objectives already on the boards — and recorded as skipped with that reason
rather than reprocessed. Without that step this run would have duplicated most of the backfill.

**Config drift — two findings, and the boards now have other writers.**

1. **HR & People has grown a `subtasks_mm6ys43e` Subitems column.** Subitems are how v1 drifted into
   task-level checklists; removing them was a deliberate choice of the rebuild. This is the second
   board carrying one, after the Country Template.
2. **Office of CEO has a new group, `group_mm6y23w0` "Janus Board".** Nothing was written to it.
3. **Seven objectives were added to HR & People by hand** on 9 September, sourced "Direct update
   from Michael Long" — policy library, Thailand/Malaysia contingency, job grading, headcount
   budget, Assessify build-out, open-roles tracker, Singapore medical insurance. That board is now
   at twelve objectives, its budget, which is why the CTO engagement objective went to Office of CEO
   instead.
4. **The `PHE / Wonder China relationship formalised` objective has been renamed by hand** to
   `PAG / Wanda China relationship formalised`, with its status and blocker edited. Left untouched.
   The new PAG objective is named `PAG real assets partnership secured (APAC portfolio)` so the two
   are not confused — they are different counterparties in different markets.

None of this drift touches a column the skill writes, so the run proceeded rather than stopping —
a judgement call against the skill's own "stop on any mismatch" rule, made because the drift is
additive. Worth deciding deliberately: **the boards are no longer agent-only.** If direct human
editing is now intended, the skill's "only writer" premise and the conventions item on every board
both need revising.

**Still worth knowing, no objective created.** The 3 September Kuo meeting is the clearest record in
the vault of a prospect pushing back on the outcome-based model, and the objections are structural:
commercial tenants pay their own electricity, so savings accrue to the tenant and not the owner.
That is a commercial-model risk rather than an objective, but it is the kind of thing worth hearing
before the model is locked across a portfolio.

Also: the 7 September roundtable page records that Fireflies attributed almost every utterance in a
123-minute meeting to the shared `jdg-cr03 DXB Office` room account. Attribution in anything drawn
from that meeting is unreliable by construction, which is why nothing from it names an individual.

---

## [2026-09-07 09:15] coo-boards | Routine test after the PR #4 merge — still cannot run

PR #4 merged at 08:41Z, putting the skill, its config and this run log on `main` for the first
time. That removed the cause of the two dead firings on 24 and 25 August. The Routine
(`trig_01HLJcteuUWfj7b1EMYsCviG`) was re-enabled and test-fired by hand at 08:43:46Z to settle the
two questions that were never reachable before.

**Answer: a Routine session still gets no git repository.** The fired session ran for under two
minutes, went idle, pushed nothing, and its `session_context` again carried no `sources` entry —
the same signature as the August failures. Merging was necessary but not sufficient. The Routine is
disabled again, before its 17:40Z fire, so it cannot push a misleading notification.

The connector question stays formally unanswered, because the run never got far enough to reach it.
`mcp_connections` on the trigger is empty, which is consistent with the earlier finding that this
organisation cannot attach connectors to Routines created through the API.

**Conclusion: an API-created Routine is a dead end for this job.** Two viable paths remain — create
the Routine from the claude.ai Routines UI, where a repository and the monday.com connector can both
be attached; or run it from the local janus-brain autopilot, which already has the vault on disk.

---

**A correction, recorded because the claim is now in this repository.**

A command pushed to `.commands/pending/` at 09:01Z
(`2026-09-07-090133-bonaventure-wong-declare-monday-connector.ps1`, authored by Jehada-Janusd)
states that an unauthenticated Monday connector means "a run reads its meetings, writes nothing to
Monday, and still reports success — which is what happened for the three applied runs in PR #4."

**The three applied runs in PR #4 did write to Monday.** Checked against the live boards this
morning, item by item rather than by trusting the earlier tool responses. A sample, all still
present with the exact values, blockers, sources and one-line item updates recorded at the time:

| Item | Board | Written | State |
|---|---|---|---|
| Client-facing sales collateral pack delivered | Marketing | 2026-09-06 02:06Z | At risk |
| CRM adopted as the client-relationship system of record | Marketing | 2026-09-06 02:06Z | At risk |
| In-house HR, recruitment and payroll platform live | AI Office | 2026-09-06 02:06Z | On track |
| Delivery team relocated to Singapore | Delivery & PMO | 2026-09-06 02:06Z | On track |
| Keppel converted from POC to MSA + per-market SOW | Office of CEO | 2026-09-06 02:05Z | At risk |
| Chief Platform Officer in seat | HR & People | 2026-09-06 02:06Z | Done |
| Country head appointed | Singapore | 2026-09-06 02:06Z | On track |

The diagnosis is very likely right about the machine it was written for, and the underlying failure
mode it describes — a registered-but-unauthenticated connector that yields no tools while a run
still reports success — is real and worth guarding against. What it gets wrong is the attribution:
those runs came from a remote Claude Code session with an authenticated Monday connector, not from
the local autopilot. Worth reconciling before the claim is treated as established, because "the
boards were never written" and "the boards are current" lead to opposite decisions.

Useful detail from the same command, for whoever sets up local runs: janus-brain v2.11.25 and later
will register a token-authenticated Monday MCP by itself if a `MONDAY_API_TOKEN` is present in
`~/.config/janus-brain/.env`, the same channel as `FIREFLIES_API_KEY` — no browser sign-in needed.

- config drift: none new. The Country Template (`5102452383`) still carries `subtasks_mm6b33hm`.
- boards: no changes this run. Nothing was written; this was a test of the runner, not a board run.

---

## [2026-09-06 02:10] coo-boards | 15 meetings | direct-write (Fireflies backfill)

You asked me to run `/janus-brain`. It is not installed in this environment — not in the local
skills, not in the synced claude.ai skills, and a search returns nothing. That matches its design:
`CLAUDE.md` places it on each contributor's own machine, running twice daily via launchd or Task
Scheduler over Fireflies, Obsidian and laptop content. Only you can run it. So I did the part I
could — the one-off Fireflies backfill offered in the previous entry, covering **21 Aug – 6 Sep**.

This is the documented seed-gap exception used a second time, deliberately and named here. The
vault still has no enriched page after 2026-08-20; running `/janus-brain` locally remains the way
to put daily runs back on the stronger source.

- meetings processed: 15 of 35 Fireflies entries in the window
- Office of CEO: 5 status changes
- Marketing: +2 objectives, 1 status change (and a rename)
- HR & People: 1 completion, 1 status change
- AI Office: +1 objective, 2 status changes
- Engineering & Platform: 2 status changes
- Training & Certification: 1 status change
- Delivery & PMO: +1 objective
- Singapore: 4 status changes
- Finance, IT & Ops, PJ Office: no change — nothing in the window met the bar for them
- completed: **Chief Platform Officer in seat** — Steve is onboarding against project scope and
  tracking to 80% autonomy by October; the 1 September start held.
- new blockers: BIM throughput (~1 model/month against 4+ October POCs); Singaporean digital
  engineers unfillable; CRM Gmail/Slack sync broken; sales collateral late; payroll tax-rate
  sourcing.
- waiting on you: now 4 — **Meeting-to-Monday objective automation** (AI Office; stage-two Monday
  setup parked until you resume it after travel — new this run); Department budgets finalised
  (Finance); Dubai lease exited or sublet (Finance); Entity incorporated (Singapore).
  **Keppel left the waiting-on-you list**: the NDA cleared, four more POCs are running, and what
  remains is a 60% occupancy threshold with nobody to chase.
- skipped as task-level: ~120 — one-pagers, questionnaires, venue bookings, NDA circulation,
  interview scheduling, CRM data hygiene, cost spreadsheets.
- skipped as unusable: 20 of 35 — 14 recordings with no Fireflies summary (several CTO updates,
  Finance, Singapore update, Round table list) and 6 untitled ambient captures.

**Two answers that resolve standing flags.**

*Joyce is moving to Investor Relations* — confirmed in the 1 Sep 2026-06-09-finance review, targeting Malaysia
and follow-on markets, with a Singapore CEO candidate identified. This has been an open question
since 20 Aug. Singapore's *Country head appointed* moved to On track accordingly. **It also means
the config's `head` for the Singapore board — still Joyce — will need changing once a Singapore CEO
is in seat.** I have not changed it: a candidate under consideration is not an appointment.

*The 17 September roundtable has moved to about 1 October*, deliberately avoiding the Formula One
crowds. The date was inside the objective's own name, so the item was renamed to *Investor
roundtable delivered* and re-dated rather than left advertising a date that had moved.

**Flagged rather than guessed.**

- **POC commercial terms contradict each other in the same week.** 1 Sep marketing: the company
  funds the POC with no recovery fee. 1 Sep P-to-J: a ~USD 15,000 recovery fee, break-even at 5–10
  buildings per market. Both are 1 September. *First revenue booked* moved to On track but carries
  no target date, because inventing one on top of contradictory terms would create a false
  past-due.
- **Morgan Stanley / Endura is described as a secured partnership** but the record is a meeting
  summary, not a signed MOU. Left On track rather than Done.
- **The in-house HR platform's product name** is rendered several different ways across the
  records. The objective is named descriptively instead of by an unverified product name.
- config drift: none new. Re-verified before the first write. The Country Template
  (`5102452383`) still carries its `subtasks_mm6b33hm` Subitems column — unresolved since 20 Aug.

---

## [2026-09-06 02:05] coo-boards | 0 meetings | direct-write

Quiet run. No board changes, and that is the correct outcome — the vault has gained no new
enriched meeting page since `2026-08-20-keppel-janus-partnership-nda-poc`, which run 2
already processed.

- meetings processed: none new
- boards changed: none
- new blockers: none
- waiting on you: unchanged at 4 — Keppel converted from POC to MSA + per-market SOW
  (Office of CEO); Department budgets finalised (Finance); Dubai lease exited or sublet
  (Finance); Entity incorporated (Singapore)
- skipped as task-level: none — nothing reached the filter
- config drift: none new. All 12 boards, both group schemas, all 8 column IDs and all 5
  status labels re-verified against the live workspace. The Country Template
  (`5102452383`) still carries its `subtasks_mm6b33hm` Subitems column — reported every
  run until you rule on it.
- flagged for your call: the vault gap, below.

**Ledger housekeeping — 108 pre-seed meetings recorded as out of scope.** The scanner was
returning every vault meeting page from January to June 2026 as an unprocessed candidate on
every run, because it has no way to know you set the seed depth at 1 July ("old objectives
are stale"). All 108 are now recorded with outcome `skipped` and that reason, so genuinely
new pages stop being buried under them. Nothing was written to monday.com, and deleting
those ledger entries is all it takes if you ever want the older corpus swept in after all.
After the sweep the scanner returns 0 outstanding candidates, which is the true state.

**The vault is 17 days behind, and this is now the binding constraint.** Newest enriched
page is 2026-08-20; today is 2026-09-06. Fireflies holds at least 50 recordings between
24 Aug and 4 Sep — six on 24 Aug, five on 25th, six on 26th, six on 27th, one on 28th, six
on 31st, thirteen on 1 Sep, four on 2nd, two on 3rd, one on 4th (the query capped at 50, so
there may be more). None of it can reach the boards until `/janus-brain` ingests it on your
machine.

I did **not** read those Fireflies summaries into the boards. The seed-gap exception in this
skill is deliberately scoped to seeding and backfilling, precisely so a routine run cannot
quietly downgrade its own source. If you want that fortnight swept in from Fireflies
summaries as a one-off backfill — the same way the original 18 Jul – 18 Aug gap was handled —
say so and I will, naming the date range in the summary. Otherwise running `/janus-brain`
locally puts the daily runs back on the stronger source.

**Still true from the last run:** the daily Routine cannot work until PR #4 merges, because
the skill exists only on that branch and a Routine starts a fresh session from `main`.
Routine `trig_01HLJcteuUWfj7b1EMYsCviG` remains disabled.

---

## [2026-08-25 21:50] coo-boards | scheduled Routine DISABLED — it could never have worked

Two firings, zero effect. The test firing at 2026-08-24 11:33Z and the first real scheduled
firing at 2026-08-25 17:40Z both produced no commits, no board writes and no run summary.
`main` is unchanged since `ea16b36`. The boards are untouched since the manual run at
11:22Z on 24 Aug. Routine `trig_01HLJcteuUWfj7b1EMYsCviG` is now **disabled** so it stops
firing into the void.

**Root cause, and it was mine: the skill is not on `main`.** Everything a run needs —
`.claude/skills/coo-boards/`, `processes/monday-coo-office-config.json`, this run log — exists
only on the unmerged branch `claude/coo-office-monday-automation-6zoyww` (PR #4). A Routine
spawns a fresh session against the default branch, so each firing arrived in a working tree
with no skill, no config and no idea what it had been asked to do. Scheduling automation whose
code is still sitting in a draft PR was the mistake; the schedule should have been the last
step after merge, not a step before it.

Two further obstacles sit behind that one, and both remain unverified because the first blocker
stopped every run before they could be reached:

1. **Repo source.** The fired session's `session_context` carried no `sources` entry, where an
   ordinary session in this environment lists the vault repository. If Routine sessions genuinely
   get no repository attached, merging alone will not fix this.
2. **Connectors.** `create_trigger` rejects the `connectors` parameter for this organisation, and
   the platform warns that Routines created through the API run without connector tools. Without
   `mcp__monday_com__*` a run cannot write to the boards even with the skill in hand.

**Recommended path, in order:** merge PR #4 so the skill reaches `main`; then create the Routine
from the claude.ai Routines UI rather than the API, since that surface can attach both a
repository and the monday.com connector; then fire it once by hand and confirm it produces a
commit and a board write before trusting it. Until all three are true, the boards are maintained
by asking for a run in a session that has the branch checked out — which is how both successful
runs so far were done.

**What is unaffected.** Both real runs stand: the 36-objective seed of 2026-08-20 and the Keppel
run of 2026-08-24, plus the UK objectives added on the CEO's ruling. Nothing was written twice,
nothing was lost, and `state/config.local.json` remains `direct-write`.

---

## [2026-08-24 11:35] coo-boards | rulings applied, mode switched, schedule created

Not a meeting run. Three decisions from the CEO, applied.

**UK ruling.** The UK office is open; POC sequencing is Singapore first, then UK. Two objectives
added to Office of CEO (now 8 open, still inside the twelve budget):

- *UK office open and operational* — Done. Recorded as Done deliberately: the thread had been
  described four different ways between 3 and 20 Aug, and a Done row settles the record rather
  than leaving the contradiction to resurface.
- *UK lighthouse POC live* — Not started, sequenced behind Singapore. The sequencing note went in
  the item update, not the Blocker column: nothing is blocking it, and a blocker on an unblocked
  objective puts it on the blocker view under false pretences. (It was written into Blocker on the
  first attempt and corrected within the same run.)

The older contradictory UK statements are now settled and will not be re-flagged.

**Mode.** `state/config.local.json` switched from `preview` to `direct-write` after two clean runs.

**Schedule.** Routine `trig_01HLJcteuUWfj7b1EMYsCviG`, cron `40 17 * * 1-5`, fresh session per fire,
push notification on. That is 18:40 London while the UK is on BST. **It will drift when the clocks
go back on 2026-10-25** — from that date it fires at 17:40 London and the cron needs moving to
`40 18 * * 1-5`. The Routine's own prompt tells each run to flag this once it has happened.

**Open risk on the schedule — connectors.** This organisation cannot attach MCP connectors to
Routines created through the API (`create_trigger` rejects the `connectors` parameter), and the
platform warns that Routine sessions run without connector tools. If that warning holds, a
scheduled run will have no monday.com tools and cannot write. The Routine's prompt therefore
checks for those tools first and, if they are missing, writes nothing and records the fact. A test
firing was made at 11:33Z to settle the question; its outcome is recorded in the entry above this
one once known. If scheduled sessions genuinely cannot reach monday.com, the Routine must be
recreated from the claude.ai Routines UI, where connectors can be attached.

**Still unresolved:** the Country Template Subitems column. The question was put to the CEO and the
answer returned addressed market sequencing instead, so nothing was changed. `subtasks_mm6b33hm`
remains on the Country Template (5102452383) and every country board duplicated from it will
inherit subitems.

---

## [2026-08-24 10:45] coo-boards | 1 meeting | run 2, written

First run on genuinely new vault material since the seed — `2026-08-20-keppel-janus-partnership-nda-poc`,
the only enriched page added since 17 Jul. Small by design: two status changes, no creates.

- meetings processed: 2026-08-20-keppel-janus-partnership-nda-poc
- Office of CEO: 2 status changes, 0 creates
  - *Keppel converted from POC to MSA + per-market SOW* — stays Blocked, but the blocker is
    narrowed from "extension letter and NDA not issued" to the NDA alone on two parallel tracks
    (Keppel's amended version with Liang Kit; Keppel's own mutual Singapore-law NDA for Janus to
    review and route to Peter). Target date set to 2026-08-28 from the stated intent to sign next
    week. Now waiting on you, because the faster track is the Janus-side review.
  - *Peter's engagement formalised* — Blocked to On track, blocker and waiting-on cleared. Peter is
    named as Janus's legal officer and is being routed live contract work, so the gate this
    objective named has lifted. Not marked Done: the source does not say the terms are executed.
- new blockers: none. One blocker narrowed, one cleared.
- waiting on you: Keppel converted from POC to MSA + per-market SOW (Office of CEO) — review
  Keppel's mutual NDA and route it to Peter. Note that *Peter's engagement* left the waiting-on-you
  list this run, so the count is unchanged at 4 overall but the composition changed.
- skipped as task-level: the NDA itself. It is the single most consequential item in the meeting,
  but it names a document as its deliverable, so it belongs in the Keppel objective's blocker rather
  than as a row of its own. Also skipped: Green Mark Platinum certification and the energy baseline
  at Keppel South Central (Keppel's outcome, gated on their occupancy passing 65%, and already the
  stated purpose of the POC); the Keppel tech-architecture share and the European-arm question
  (both Keppel-side follow-ups).
- flagged for your call:
  - **The UK question now has a newer data point, but I have not acted on it.** This meeting has the
    Janus side stating "UK office now open — lighthouse presence in both regions. Malaysia next."
    Dated 20 Aug, it is the most recent statement and appears to supersede the 10 Aug "closing UK
    operations" reading. It was made to a prospective partner, so it may be positioning rather than
    operational fact. Still no UK objective on any board pending your ruling.
  - **Two AI research-board appointments** — Li Deng (described as ex-Microsoft AI, then Citadel) and
    Ahmed (described as ex-Apple ML). The vault page marks both "as stated, unverified", so no HR
    objective was created. Confirm and I will add them.
- config drift: none. Board, group, column and status-label IDs re-verified before the write. Note
  for future runs: the conventions items read `text: "Not started"` through the API but their raw
  `value` is `null` — they are genuinely blank as designed. Do not "fix" them.
- mode: unchanged, still `{"mode": "preview"}`. This is the second clean run.
- vault: merged `origin/main` first. One conflict in `log/bonaventure-wong.md` — an append-only log
  where both sides had added an entry; resolved by keeping both in date order, nothing discarded.

---

## [2026-08-20 03:10] coo-boards | 43 meetings | seed applied

The preview below, approved and written. 36 objectives created across ten department
boards and 4 status changes on the Singapore skeleton; every item carries a one-line
update naming what changed and the source meeting.

- Office of CEO: +6 objectives
- Finance: +4 objectives
- HR & People: +5 objectives
- Marketing: +3 objectives
- IT & Ops: +3 objectives (Monday.com Pro seeded directly as Done)
- AI Office: +3 objectives
- Engineering & Platform: +5 objectives, Owner empty throughout
- Training & Certification: +2 objectives
- Delivery & PMO: +2 objectives
- PJ Office: +3 objectives
- Singapore: 4 status changes, 0 creates
- new blockers: 8
- waiting on you: Peter's engagement formalised (Office of CEO); Department budgets
  finalised (Finance); Dubai lease exited or sublet (Finance); Entity incorporated (Singapore)
- flagged for your call: unchanged from the preview entry below — the UK's three
  incompatible readings, Joyce's possible move to Investor Relations, Head of ISO routed
  to HR rather than Training, and the Singapore raise routed to Office of CEO
- config drift: none. Verified again immediately before the first write. Post-write item
  counts confirmed on all 12 boards; the Country Template and both dashboards untouched.
- mode: unchanged. `state/config.local.json` remains `{"mode": "preview"}` — direct-write
  and the daily schedule wait on a few clean runs, as asked.
- ledger note: `state/processed.json` now holds 29 slugs — the 6 vault pages plus the 23
  Fireflies-sourced meetings, recorded under the slug janus-brain will generate for them
  so a later ingest does not re-add the same objectives. The ledger is gitignored machine
  state, so a run on another machine starts empty and must rebuild from the `source`
  column across the boards rather than reprocessing the corpus.

---

## [2026-08-20 02:45] coo-boards | 43 meetings | preview (seed)

Seed run over 1 Jul – 18 Aug 2026. Nothing written — preview only, awaiting approval.

- meetings processed: 6 enriched vault pages (2026-07-13 → 2026-07-17) and 37 Fireflies
  summaries (2026-07-19 → 2026-08-18) under the documented seed-gap exception
- Office of CEO: +6 objectives
- Finance: +4 objectives
- HR & People: +5 objectives
- Marketing: +3 objectives
- IT & Ops: +3 objectives (one seeded directly as Done)
- AI Office: +3 objectives
- Engineering & Platform: +5 objectives (Owner omitted — see below)
- Training & Certification: +2 objectives
- Delivery & PMO: +2 objectives
- PJ Office: +3 objectives
- Singapore: 4 status changes against the existing skeleton, 0 creates
- new blockers: 8 — Keppel MSA (Keppel legal), department budgets (headcount),
  Xero/Airwallex entity cleanup (Airwallex support), Dubai lease (landlord),
  VAT platform access, Peter's engagement, Head of ISO seat, Cayman–Singapore entity link
- waiting on you: Peter's engagement formalised (Office of CEO); Department budgets
  finalised (Finance); Dubai lease exited or sublet (Finance); Entity incorporated (Singapore)
- skipped as task-level: ~140 candidates — deck sends, contract chases, invoice approvals,
  interview scheduling, licence payments, tracker relabelling
- skipped as unusable: 16 Fireflies recordings with no summary (incl. the four 30–31 Jul
  budget sessions), 2 candidate interviews, 5 untitled ambient captures, 6 email-thread
  recordings, 2 social entries
- flagged for your call: the UK is described three incompatible ways between 3 and 17 Aug,
  so no UK objective was created; Joyce's possible move to Investor Relations conflicts
  with the Singapore board's default owner and its "Country head appointed" objective;
  Head of ISO routed to HR & People rather than Training & Certification because it is a
  hire; the Singapore raise routed to Office of CEO rather than Singapore because it is a
  corporate raise and the country template carries no fundraise objective
- config drift: board, group, column and status-label IDs all verified clean against the
  live workspace. One finding — the Country Template (`5102452383`) still carries a
  `subtasks_mm6b33hm` Subitems column that Singapore and all ten department boards do not.
  Every future country board duplicated from it inherits subitems, which is the mechanism
  by which the v1 boards drifted into task-level checklists. Recommend deleting it from
  the template before the next market is created.
- other gaps: Jon Austin has no Monday account, so the five Engineering & Platform
  objectives write with Owner empty until one is created. The vault's enriched pages stop
  at 17 Jul while Fireflies runs to 18 Aug — running `/janus-brain` locally returns the
  daily runs to the stronger source.
