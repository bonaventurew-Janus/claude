---
type: review
slug: people-identity-fragmentation-2026-09-27
title: People identity fragmentation — human merge required
created: 2026-09-27
audience: department
dept_scope: [office-of-ceo]
sensitivity: dept
raised_by: janus-brain sync (Phase 6.6 people stub-fill)
---

# People identity fragmentation — human merge required

The 2026-09-27 people-profile slice filled 10 person pages from source evidence.
Four of those fills surfaced **the same real person spread across multiple pages**.
`merge-people-exact.py` will not touch these: the titles are not exact matches, and
a wrong identity merge is worse than a temporary duplicate. A human needs to decide.

Each item below names the page to keep, the pages to fold in, and the evidence.

## 1. The incoming CTO is stored five times

- Candidate canonical: `[[john-austin]]`
- Duplicates: `[[jono-austin]]`, `[[jon-austin]]`, `[[incoming-cto]]`, `[[john-cto]]`
- Evidence: the `incoming-cto` and `john-cto` fills independently resolved to the same
  person — Janus Digital's newly started CTO, based in Australia. The three
  `*-austin` pages are first-name spelling variants of one another.
- Why it matters: this is an executive hire. Five fragments means no page shows the
  full picture of what he owns, and the P-to-J transition work that depends on him
  (Rosa Wu's AWS/infrastructure alignment) links to whichever fragment happened to
  be mentioned.
- Action: confirm the correct spelling of his name, keep one page, alias the rest.

## 2. Sunshine Vundisa is stored twice

- Candidate canonical: `[[sunshine-v]]`
- Duplicate: `[[sunshinev-janusd-com]]` (an email-derived slug)
- Evidence: three shared townhall attendee lines carry `sunshinev@janusd.com` and
  `[[sunshine-v]]` together, so they are the same Executive Assistant in the
  Executive Office.
- Action: this one is close to unambiguous — fold the email-slug page into
  `sunshine-v` and keep the email as an alias.

## 3. "Peter" the legal counsel may be an existing page

- Filled page: `[[peter-legal-counsel]]` — external Malaysia-based legal counsel
  engaged directly by Bonaventure Wong on the Keppel/KPMG NDAs, the Keppel Urban
  Solutions commercial contract, and the Singapore launch.
- Possible duplicate: `[[peter-sawat]]`
- Evidence: surname never stated in the sources. NOT merged — the match is a guess.
- Action: confirm whether these are the same Peter before merging either way.

## 4. Spike Zhao's identity is unresolved at source

- Filled page: `[[spike-zhao]]` — internal modelling/digitalization engineer on the
  Platform Delivery Team; owns the Revit plugin family-library standard and the BIM
  build.
- Possible variants: `spike`, `spike-z`, and a "Zhang Xin" reference.
- Evidence: the source meeting's own QA pass already flagged this identity as
  unresolved, so the ambiguity is upstream in the transcript, not introduced here.
- Action: resolving this likely requires renaming the speaker in Fireflies for the
  source meetings, then re-running sync.

## Related

- [[vault-maintenance-review]]

---

## Second slice — added by the 2026-09-27 17:00 sync

The afternoon people slice filled 12 more person pages and surfaced five further
identity collisions. Same rule as above: `merge-people-exact.py` will not touch
these because the titles are not exact matches. A human decides.

### 1. `matthew-castro` → fold into `matt-castro-da-silva`
Both source meetings give the full name "Matthew Castro Da Silva". Same person:
a talent-acquisition hire sourcing referrals. `matt-castro-da-silva.md` is the
fuller page — keep it.

### 2. `gong` → probably `guan` / `guang`
`gong.md` is a real Singapore REIT-board investor. The vault already carries
`guan.md` and `guang.md`, and the 2026-09-26 catch-up page is titled
"Guan Ong Singapore Investment Catch-up" — so `gong` is very likely an ASR
rendering of **Guan Ong**, and `guang` may be a third rendering of the same man.
Three pages, probably one person. Needs a human who knows him to confirm before
merging; do not merge blind.

### 3. `peter-swire` vs `peter`
`peter-swire.md` (carrying `identity_confidence: low`) is a Malaysia-based
external legal counsel advising on BVI-vs-UAE incorporation. `peter.md` is a
Mubadala oil-and-gas lawyer being courted as part-time legal counsel. Plausibly
the same person, but neither page's own sources establish the link. Left unmerged.

### 4. `shanley` — second appearance unconfirmed
`shanley.md` is an external tech recruiter engaged by Michael Bruck (2026-02-18).
An attendee slug `shanley-lucasash` appears on the 2026-04-30 CCO interview with
zero descriptive content. Same person? Probably, but the second source says
nothing about her. Left unmerged.

### 5. `michael-dxb-office` is a phantom — retire it
The 2026-06-11 reparse proved from the transcript that the Fireflies speaker
`jdg-cr02 DXB Office` on that call **is Michael Bruck** (Jono greets him by name;
the Intel / Vacuum Labs / Dubai biography matches). The earlier v3 parse invented
a separate person page for the room account. That page should be retired into
`michael-bruck.md`.

## Roster / transcription corrections found the same day

These are data bugs, not merges — each is a one-line fix:

- Meeting frontmatter attendee slug `rosa-wong` should be `rosa-wu` (roster and
  email both resolve to Rosa Wu; the note body already uses `rosa-wu`).
- Attendee "Michael Brooke" on the 2026-09-11 call is a mis-transcription of
  **Michael Bruck** and duplicates the existing entry.
- `steve-gray` has a `@janusd.com` address but is absent from
  `config/departments.yaml`.
- `sunshine-v` (`sunshinev@janusd.com`) has no roster match and never speaks in
  any meeting it is listed on — confirm whether this is a person or a device
  account before any page is enriched.

## Not people — meeting-room and device accounts

The Fireflies room devices have leaked into `people/` as pseudo-person pages:
`jdg-cr01`, `jdg-cr02`, `jdg-cr03`, `jdg-cr03-dxb-office`, `dxb-wework-cr01`,
`dxb-wework-cr02-ideahub`, `bc-11-meeting-room`, `patrimium-boardroom`.
This sync excluded all of them from person-profile enrichment, but they are still
pages. They should be deleted or moved out of `people/`, and the applier should
stop creating them. See the matching `run-issues.jsonl` entry for the underlying
capture fault: every meeting held in those rooms is transcribed with all speech
attributed to the room account, so nothing in it can be owned.

### 6. `emmanuel-ignite-selection` → fold into `emmanuel-ignite`
Found during the post-run lint. `people/emmanuel-ignite-selection.md` is an empty stub
(`sources: []`, `title: emmanuel-ignite-selection` — the slug used as a title).
`people/emmanuel-ignite.md` is the same recruiter, titled "Emmanuel (Ignite Selection)",
now filled from three sources. `merge-people-exact.py` will not match them because one
title is a slug and the other is a human name. Keep `emmanuel-ignite`.
