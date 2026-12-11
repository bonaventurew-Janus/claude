---
type: question
title: "Which parallel-capture duplicate meeting pages should be merged?"
slug: which-parallel-capture-duplicate-meeting-pages-should-be-merged
created: 2026-09-22
updated: 2026-11-26
status: open
audience: department
departments: [office-of-ceo]
sensitivity: dept
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: []
related: [vault-maintenance-review]
---

# Which parallel-capture duplicate meeting pages should be merged?

Fireflies sometimes records one call twice (two `fireflies_id`s, slightly
different start times and durations). The dedupe in `fetch-fireflies.py`
picks a keeper by start-time/duration proximity **without checking the
keeper actually has sentences**, so both twins can end up published as
separate pages.

**These were NOT auto-merged.** Merging or deleting published meeting pages
is a human call — an earlier automated rewrite collapsed two different
people into one label across four townhall pages that were already pushed.
Confirm each pair below, then merge by hand (keep the richer page, add the
loser's `fireflies_id` to the keeper's `alt_ids:`, archive the loser).

## High-confidence duplicate pairs

| Date | Page A (min / size) | Page B (min / size) | Note |
|---|---|---|---|
| 2026-08-14 | `recruitment-commercial-ceo-marketing-hires-xe7qy5d0` (53 / 23.1k) | `recruitment-commercial-ceo-marketing-hires` (57 / 20.8k) | `-xe7qy5d0` hash suffix = slug-collision twin |
| 2026-06-16 | `p-to-j-transition-ceo-weekly-meeting` (43 / 14.6k) | `p-to-j-transition-ceo-weekly` (44 / 9.0k) | near-identical duration |
| 2026-09-09 | `pag-singapore-poc-next-steps` (63 / 17.4k) | `pag-singapore-poc-process-next-steps` (38 / 12.0k) | |
| 2026-06-04 | `catch-up-am` (0 / 7.4k) | `catch-up` (77 / 9.6k) | A has duration 0 — suspect capture |
| 2026-06-12 | `druul-proposals-reit-bd` (33 / 7.8k) | `druul-proposals` (13 / 4.8k) | |
| 2026-03-25 | `rhc-janus` (31 / 7.4k) | `rhc` (38 / 6.6k) | |
| 2026-08-24 | `townhall-keppel-buy-in-uk-pipeline-hiring` (65 / 24.6k) | `townhall-keppel-uk-pipeline-recruitment` (54 / 20.0k) | same townhall, two captures |
| 2026-08-17 | `townhall-uk-investor-tour-singapore-keppel` (97 / 17.6k) | `townhall-uk-investor-trip-hiring-update` (133 / 26.2k) | same townhall |
| 2026-08-31 | `company-townhall-apac-uk-pipeline-hiring` (72 / 19.8k) | `townhall-singapore-pipeline-global-hiring` (83 / 26.1k) | same townhall |

## Root cause / permanent fix

`fetch-fireflies.py` should, before quarantining a twin:

1. require the designated keeper to have **non-empty sentences**;
2. never collapse two different titles sharing a start time
   (2026-09-22 "CTO update" was quarantined as a duplicate of "Finance");
3. record the loser's id in the keeper's `alt_ids:` instead of discarding it,
   so coverage tests key on `(date, meeting_link) + alt_ids` rather than a
   single `fireflies_id`.

Point 3 also needs `meeting_link:` written into meeting frontmatter — today
**no** meeting page carries it, so the `(date, meeting_link)` half of the
coverage key is inert and every dedupe check silently falls back to id-only.

## Related

- [[vault-maintenance-review]]
## Update 2026-09-23 — root cause fixed, and nothing is missing

**The bug is fixed.** `fetch-fireflies.py` read the Fireflies `duration` field
(reported in **minutes**) against thresholds written in **seconds**, so the
`dur_gap <= 120` guard meant "within 120 minutes" — true for almost any pair.
Signal 1 collapsed to "two meetings starting within 300s are the same meeting",
regardless of length or title. That is why `CTO update` was quarantined as a
duplicate of `Finance` on 2026-09-22: different calls, same 06:00 start. The
self-tests missed it because their fixtures were written in seconds.

Three fixes landed: duration converts to seconds; keeper selection ranks on
sentence count before duration (an empty capture can no longer evict a
transcript); and Signal 1 now requires compatible titles.

**No meeting is missing from the vault.** All 10 ids that had neither their own
page nor a keeper page were audited: 6 are genuinely transcript-less at source
(0–3 sentences, verified by direct fetch) and 4 are the same call as an
already-published page, confirmed by start-time gap ≤ 600s and transcript
cosine 0.931–0.959 — `2026-07-13` P-to-J weekly, `2026-07-27` Townhall,
`2026-07-31` Joyce update, `2026-08-26` Bonaventure/Andrew. Evidence:
`.state/fireflies-orphan-verdicts.json`.

The 4–5 already-published duplicate **pairs** listed above are unaffected by
the fix and still need the human merge described in this page.

## Answer

Triage 2026-11-26: no vault evidence found; needs a human review and merge decision on the already-published duplicate meeting pairs listed on this page.
