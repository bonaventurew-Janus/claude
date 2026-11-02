# Meeting page schema and annotation grammar

Verified empirically against all 114 enriched meeting pages in `sources/meetings/` on
2026-08-18. Identify a meeting page by this structure, not by its filename.

## Frontmatter

Present on every page: `type: source`, `source_type: meeting`, `title`, `slug`, `created`,
`captured_by`, `audience`, `attendees`, `duration_min`, `fireflies_id`, `sensitivity`,
`task_tracker`.

Present on most: `departments`, `dept_scope`, `topics`, `summary`, `decisions`,
`action_items_count`, `confidence_overall`, `parsed_at`, `parser_version`.

Fields worth using:

- **`slug`** — the stable identity of the meeting. This is what goes in the board's
  `source` column and in the ledger.
- **`created`** — the meeting date, for chronological ordering.
- **`attendees`** — who was in the room, in one of three inconsistent formats. A weak routing
  hint at best; read the attendee caveats below before relying on it.
- **`summary`** — a one-paragraph synthesis, often the fastest read for whether a meeting
  is board-relevant at all.
- **`decisions`** — list of decision slugs the meeting produced. Each resolves to
  `decisions/<slug>.md` if you need the full record.
- **`sensitivity`** — currently `dept` on all 114 shared pages, because confidential
  material is routed to gitignored `people/*/private/`. Still check it; anything other
  than `dept` is a skip.
- **`confidence_overall`** — `high` / `medium` / `low`, or occasionally a float (0.9, 0.91,
  0.92). Treat `low` as a reason to prefer flagging over writing.

Fields that look useful and are not:

- **`departments` and `dept_scope` cannot be used for routing.** 109 of 114 pages are
  tagged `office-of-ceo`, because this is the CEO's own vault and every meeting he attends
  gets his department. They carry almost no routing signal. Use `references/routing.md`
  instead.
- **`task_tracker`** is `none` on all pages — a janus-brain field indicating no tracker was
  wired at ingest time. It does not mean the meeting has no board content.

## Sections

H2 headings, with observed frequency out of 114:

| Section | Count | What it is good for |
|---|---|---|
| `## Summary` | 114 | Narrative synthesis. **Completion evidence usually hides here**, in prose, rather than in any list. |
| `## Transcript` | 113 | A stub pointing at Fireflies. No content — do not bother reading it. |
| `## Topics` | 113 | Topic slugs, mirroring frontmatter. |
| `## Related` | 113 | Typed wikilinks: `- Project: [[slug]] — why`, `- Person:`, `- Vendor:`. Good for mapping a candidate onto an existing project page. |
| `## Findings` | 112 | Facts established. Occasionally status evidence. |
| `## 🏔️ Long horizon` | 108 | **Prime objective source.** Multi-week/quarter commitments, already annotated with owner and horizon. |
| `## Open questions` | 108 | Unresolved. Rarely board-worthy; occasionally a blocker in disguise. |
| `## Tool mentions` | 102 | Vendors discussed. Not board content. |
| `## Action items` | 102 | **Mostly task-level — this is the section that drowned v1.** Read it for context, resist writing from it. |
| `## 🎯 This week` | 99 | Near-term actions. Task-level by definition. |
| `## Decisions` | 92 | **Prime objective source.** Decisions frequently create or close objectives. |
| `## Blockers` | 86 | **Prime blocker source.** Already structured with the annotations below. |

A handful of older pages use variant headings — `## Decisions / positions reached`,
`## Open questions / Blockers`, `## People / entities mentioned`,
`## 🎯 This week / near-term action items`, `## Decisions / Direction`. Match headings by
prefix, not exact string.

## Annotation grammar

Bullets carry trailing parenthesised annotations. All are optional. Counts from a full parse
of 117 pages (`sources/meetings/` plus `_archive/merged-meetings/`), 3,286 bullets:
`stated by` 603, `raised by` 521, `owner` 476, `horizon` 305, `confidence` 224, `due` 110,
`blocks` 68.

**Two forms, and confusing them loses data.** `blocks`, `owner`, `horizon`, `confidence` and
`due` use a colon — `(owner: @ann-greed)`. `stated by` and `raised by` use a bare space —
`(stated by @joyce-woo)`; there is no colon form of either anywhere in the corpus.

Several pairs can share one paren group, separated by `;` —
`(blocks: [[wework-singapore-office]]; owner: @bonaventure-wong)` and
`(stated by @bonaventure-wong; confidence: medium)`. Split on `;` before parsing each pair;
a regex that matches one pair swallows every later pair into the first pair's value.

**Blockers** — `- <prose> (blocks: [[<project-slug>]]; owner: @<person-slug>)`

```
- CorpPass setup (owed by Gwendolyn/Citadel) is outstanding and is required before the
  Singapore bank account can be opened. (blocks: [[singapore-bank-account]]; owner: @joyce-woo)
```

`blocks:` is the most valuable annotation in the corpus. It names the project-level thing
being held up — and **that project is usually the real objective**, not the blocker prose.
In the example above the board objective is "Bank account open and operational" on the
Singapore board; the blocker text is "CorpPass setup outstanding with Citadel" and
`waiting_on` is whoever holds it.

`owner:` here means *who owns resolving the blocker*, which maps to `waiting_on`, not to
the objective's `owner`.

**Long horizon** — `- <prose> (owner: @<slug>; horizon: quarter|year)`

```
- Build a reusable 'setup in a box' template so the Singapore entity setup can be
  duplicated across every new market. (owner: @bonaventure-wong; horizon: quarter)
```

**Action items** — `- [ ] @<owner-slug> <text> (raised by @<slug>) (due: YYYY-MM-DD)`

**Findings** — `- <prose> (stated by @<slug>; confidence: high|medium|low)`

**Decisions** — `- [[<decision-slug>]] — <one-line summary>`

**This week** — `- @<slug> <text> (raised by @<slug>)`

## Attendee caveats

`attendees` is **not** in one consistent format across the corpus — three forms appear, and
code that assumes one silently drops the others:

- vault slugs — `[bonaventure-wong, euclid-wong, ann-greed]` (older pages)
- email local parts — `[anng, bonaventurew, euclidw]` (mid-period pages; these map directly
  onto the Monday user emails in the config, which makes them the most useful form)
- display names — `[Ann Greed, Bonaventure Wong, Jehad Altoutou]` (newest pages), sometimes
  with role descriptions instead of names: `in-house recruiter`, `HR candidate (prospective)`,
  and occasionally a wrong title such as `Jehad (CEO)`

Never take a role description in this field as a fact about someone's job. Because the format
varies, treat attendees as a weak routing hint and lean on the meeting title instead
(`references/routing.md`).

Name aliases matter too: Jon Austin appears as `Jon`, `John`, `John Austin`, `jono`, and
`jona@janusd.com`. Resolve to the canonical slug in the config before setting an owner.

`attendees` also contains placeholder identities that are not people at all:
`jdg-cr01`, `jdg-cr02`, `jdg-cr03`, `dxb-wework-cr01`,
`dxb-wework-cr02-ideahub`, `patrimium-boardroom` (meeting-room accounts) and
`speaker-2-unknown`, `unknown-speaker-2` (untagged Fireflies speakers). Ignore these for
routing and never treat them as owners. `scan_meetings.py` filters the slug-form ones into
`attendees_excluded`, but cannot catch them in display-name form.

The corpus also contains duplicate person slugs for the same human — `euclid` / `euclid-wong`,
`joyce` / `joyce-woo`, `ann` / `ann-greed`, `steve-gray` / `steve-grey`,
`lee-dung` / `li-deng` / `li-dung`, `michael-bruck` / `michael-bickford` / `michael-bigfoot`.
Resolve to the canonical slug used in the config's `head` fields before setting an owner.
`log/system/2026-06-16-lint.md` lists known duplicate pairs.

## Hollow pages

11 of the 114 pages are scaffolding with no content — their sections read literally
`(populated by meeting parser)` and the frontmatter carries `transcript_status: empty` with a
`skipped_reason` such as "Transcript not available in Fireflies". These are meetings that were
scheduled and recorded but never got a usable transcript.

`scan_meetings.py` strips the placeholder text and reports `has_primary_content: false` for
them. Skip these — reasoning over empty scaffolding invents content. Count them in the run
summary as skipped-for-no-content, distinct from skipped-as-task-level, because a rising
count means the ingest pipeline is degrading and that is worth the CEO knowing.

## If the vault is behind Fireflies

The vault only holds meetings that janus-brain has ingested. If `scan_meetings.py` finds
nothing new but Fireflies has recent meetings, the vault is stale, not the calendar empty —
say so in the run summary rather than reporting "no new meetings", which reads as "nothing
happened". Do not silently fall back to reading raw transcripts as a substitute for the
enriched pages; that is the behaviour this skill's source rules exist to prevent. Flag it
and let the CEO decide whether to run the ingest first.
