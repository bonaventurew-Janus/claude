---
type: review-proposal
slug: people-graph-cleanup-2026-09-15
created: 2026-09-15
captured_by: bonaventure-wong
audience: department
sensitivity: dept
status: awaiting-owner-ruling
related: []
---
# People-graph cleanup proposal (2026-09-15)

**Scope:** 200 pages under `people/`. 157 are unfilled stubs.

**Why this blocks stub-fill.** The `/janus-brain` fire on 2026-09-15 was due to fill the 12
highest-evidence person stubs. Every one of the top 14 turned out to be either a
Fireflies name-garble twin, an email-handle artifact, or a meeting-room account.
Filling them would have written synthesised biographies into pages that should be
merged away or deleted. **Stub-fill was skipped this fire by design** — dedupe first.

**Why the existing tooling did not catch it.** `merge-people-exact.py` reports
`groups=0` and `people-intelligence-audit.py` reports `duplicate_groups=0`, because
both compare *exact* normalised titles/aliases. Every collision below is inexact
(`Steve Grey` vs `Steve Gray`, `Jona` vs `Jono Austin`), so the audit is structurally
blind to the dominant failure mode. See the run-issue filed alongside this file.

Tick `[x]` only the lines you approve. Nothing here has been applied.

## A. Pages that are not people at all

### A1. Google Meet room / resource accounts

- [ ] delete `people/dxb-wework-cr01.md` — "DXB Wework-8-CR01 (5) [Ideahub]" (room resource, 4 source refs)
- [ ] delete `people/dxb-wework-cr02-ideahub.md` — "DXB Wework-8-CR02 (5) [Ideahub]" (room resource, 4 source refs)
- [ ] delete `people/jdg-cr01.md` — "jdg-cr01@janusd.com" (room resource, 0 source refs)
- [ ] delete `people/jdg-cr02.md` — "jdg-cr02@janusd.com" (room resource, 4 source refs)
- [ ] delete `people/jdg-cr03.md` — "jdg-cr03@janusd.com" (room resource, 5 source refs)
- [ ] delete `people/michael-dxb-office.md` — "Michael" (room resource, 0 source refs)

### A2. Unresolved speaker labels (Fireflies never got a name)

- [ ] delete or rename `people/alex.md` — "Alex (Speaker 2)" (1 source refs)
- [ ] delete or rename `people/bitdeer-rep.md` — "Bitdeer commercial representative (Speaker 2)" (2 source refs)
- [ ] delete or rename `people/incoming-cto.md` — "Incoming Cto" (4 source refs)
- [ ] delete or rename `people/platform-partner.md` — "IoT/data-platform partner (Speaker 3)" (4 source refs)
- [ ] delete or rename `people/speaker-2-unknown.md` — "Speaker 2" (1 source refs)
- [ ] delete or rename `people/unknown-speaker-2.md` — "Speaker 2" (1 source refs)

_Preferred fix for A2: rename the speakers in Fireflies, then let
`speaker-reconcile-candidates.py` re-resolve the affected meetings._

### A3. Email-handle pages (the local-part became a person)

- [ ] merge `people/dhyeym-internal.md` ("dhyeym", 8 refs) into its real named page
- [ ] merge `people/henry-m.md` ("henrym@janusd.com", 0 refs) into its real named page
- [ ] merge `people/jonathan-z.md` ("jonathanz@janusd.com", 0 refs) into its real named page
- [ ] merge `people/matthew-l.md` ("matthewl", 0 refs) into its real named page
- [ ] merge `people/matthew-lai.md` ("matthewl@janusd.com", 4 refs) into its real named page
- [ ] merge `people/matthew-s.md` ("matthews@janusd.com", 0 refs) into its real named page
- [ ] merge `people/mike-l.md` ("mikel@janusd.com", 0 refs) into its real named page
- [ ] merge `people/myjwoo-gmail.md` ("myjwoo@gmail.com", 0 refs) into its real named page
- [ ] merge `people/spike-z.md` ("spikez@janusd.com", 0 refs) into its real named page
- [ ] merge `people/steve-g.md` ("steveg", 6 refs) into its real named page

## B. Name-garble clusters — pick one canonical page per real person

Ordered by evidence. `FILLED` = already has a written body; prefer it as the merge target.
Some clusters contain **two genuinely different people** (e.g. Steve Grey vs Steve
Monaghan; Matthew Lai vs Matt Castro Da Silva) — split them, do not collapse.

- [ ] **Andrew Soane** cluster (5 pages)
  - `andrew-soane` — "Andrew Soane", 94 refs **[FILLED]**
  - `andrey-timokhov` — "Andrey Timokhov", 10 refs
  - `andrew-hawkyard` — "Andrew Hawkyard", 4 refs **[FILLED]**
  - `andrew-mtr` — "Andrew Mtr", 0 refs
  - `andrew-pag` — "Andrew", 0 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Michael Bruck** cluster (8 pages)
  - `michael-bruck` — "Michael Bruck", 64 refs **[FILLED]**
  - `michael-bickford` — "Michael Bickford", 12 refs **[FILLED]**
  - `michael-long` — "Michael Long", 6 refs
  - `michael-bigfoot` — "Michael Bigfoot", 4 refs **[FILLED]**
  - `michael-redrey` — "Michael Redrey", 2 refs **[FILLED]**
  - `michael-riadi` — "Michael Riadi", 2 refs
  - `michael-riady` — "Michael Riady", 2 refs
  - `michael-dxb-office` — "Michael", 0 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Rosa Wu** cluster (4 pages)
  - `rosa-wu` — "Rosa Wu", 48 refs **[FILLED]**
  - `rose` — "Rose", 22 refs
  - `rosa` — "Rosa", 14 refs
  - `roser` — "Roser", 2 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Euclid Wong** cluster (2 pages)
  - `euclid-wong` — "Euclid Wong", 30 refs **[FILLED]**
  - `euclid` — "Euclid", 1 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Ann Greed** cluster (2 pages)
  - `ann-greed` — "Ann Greed", 28 refs **[FILLED]**
  - `ann` — "Ann", 1 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Guang** cluster (2 pages)
  - `guang` — "Guang", 28 refs
  - `guan` — "Guan", 10 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Jona** cluster (4 pages)
  - `jon-austin` — "Jona", 26 refs
  - `jono-austin` — "Jono Austin", 20 refs
  - `jonathan` — "Jonathan", 2 refs
  - `jonathan-z` — "jonathanz@janusd.com", 0 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Hamid** cluster (2 pages)
  - `hamid` — "Hamid", 22 refs **[FILLED]**
  - `hamis` — "Hamis", 2 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Emma** cluster (3 pages)
  - `emma` — "Emma", 15 refs
  - `emma-m` — "Emmam", 10 refs
  - `emma-mccall` — "Emma McCall", 4 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Li Deng** cluster (2 pages)
  - `li-deng` — "Li Deng", 14 refs
  - `li-dung` — "Li Dung", 10 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Richard Livingston** cluster (3 pages)
  - `richard-livingston` — "Richard Livingston", 14 refs **[FILLED]**
  - `richard-bloxham` — "Richard Bloxham", 2 refs
  - `richard-reuben` — "Richard Reuben", 0 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Steve Grey** cluster (6 pages)
  - `steve-grey` — "Steve Grey", 14 refs
  - `steve-gray` — "Steve Gray", 10 refs
  - `steve` — "Steve", 9 refs
  - `steve-g` — "steveg", 6 refs
  - `steve-monaghan` — "Steve Monaghan", 6 refs
  - `steve-monahan` — "Steve Monahan", 4 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **William** cluster (2 pages)
  - `william` — "William", 14 refs
  - `william-aitken` — "William Aitken", 10 refs **[FILLED]**
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Mariam Mahmood** cluster (2 pages)
  - `mariam-mahmood` — "Mariam Mahmood", 10 refs
  - `marcus` — "Marcus", 4 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Matthew** cluster (9 pages)
  - `matthew` — "Matthew", 9 refs
  - `matthew-lai` — "matthewl@janusd.com", 4 refs
  - `matthews` — "Matthews", 3 refs
  - `matilda` — "Matilda", 2 refs
  - `matt-castro-da-silva` — "Matt Castro Da Silva", 2 refs
  - `matt` — "Matt", 2 refs
  - `matthew-castro` — "Matthew Castro", 0 refs
  - `matthew-l` — "matthewl", 0 refs
  - `matthew-s` — "matthews@janusd.com", 0 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Christina Ong** cluster (5 pages)
  - `christina-ong` — "Christina Ong", 8 refs **[FILLED]**
  - `christophe-lai-wai` — "Christophe Lai Wai", 4 refs
  - `christos-vlachos` — "Christos Vlachos", 4 refs **[FILLED]**
  - `christian-ulbrich` — "Christian Ulbrich", 2 refs
  - `christian-jll` — "Christian Jll", 0 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **dhyeym** cluster (2 pages)
  - `dhyeym-internal` — "dhyeym", 8 refs
  - `dhyey-m` — "Dhyey Mehta", 0 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Eugene Goh** cluster (2 pages)
  - `eugene-goh` — "Eugene Goh", 8 refs
  - `eugene` — "Eugene", 1 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Jamie Rubin** cluster (2 pages)
  - `jamie-rubin` — "Jamie Rubin", 8 refs
  - `jamie-ruben` — "Jamie Ruben", 0 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Lee Dung** cluster (3 pages)
  - `lee-dung` — "Lee Dung", 8 refs
  - `lee-dunn` — "Lee Dunn", 2 refs
  - `lee-howe` — "Lee Howe", 2 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Simon Phillips** cluster (6 pages)
  - `simon-phillips-druul` — "Simon Phillips", 8 refs
  - `simon-ruben` — "Simon Ruben", 4 refs
  - `simon-rubin` — "Simon Rubin", 4 refs
  - `simar-ghassane` — "Simar Ghassane", 2 refs **[FILLED]**
  - `simon-tarskih` — "Simon Tarskih", 2 refs
  - `simon` — "Simon", 2 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **John Austin** cluster (2 pages)
  - `john-austin` — "John Austin", 6 refs
  - `john-cto` — "John Cto", 0 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Lihao** cluster (2 pages)
  - `lihao` — "Lihao", 6 refs
  - `li-hao` — "Li Hao", 2 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **jdg-cr03@janusd.com** cluster (3 pages)
  - `jdg-cr03` — "jdg-cr03@janusd.com", 5 refs
  - `jdg-cr02` — "jdg-cr02@janusd.com", 4 refs
  - `jdg-cr01` — "jdg-cr01@janusd.com", 0 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Lysander** cluster (3 pages)
  - `lysander` — "Lysander", 5 refs
  - `lysander-liu` — "Lysander Liu", 2 refs
  - `lysander-rosa` — "Lysander Rosa", 2 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Ahmed Tawazi** cluster (3 pages)
  - `ahmed-tawazi` — "Ahmed Tawazi", 4 refs
  - `ahmed` — "Ahmed", 1 refs
  - `ahmed-tewfik` — "Ahmed Tewfik", 0 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Alexander** cluster (4 pages)
  - `alexander` — "Alexander", 4 refs
  - `alex-laurent` — "Alex Laurent", 2 refs
  - `alex` — "Alex (Speaker 2)", 1 refs
  - `alexandra-micu` — "Alexandra Micu", 0 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Anicholson** cluster (2 pages)
  - `andy-nicholson` — "Anicholson", 4 refs **[FILLED]**
  - `anita-van-der-merwe` — "Anita van der Merwe", 0 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **DXB Wework-8-CR01 (5) [Ideahub]** cluster (2 pages)
  - `dxb-wework-cr01` — "DXB Wework-8-CR01 (5) [Ideahub]", 4 refs
  - `dxb-wework-cr02-ideahub` — "DXB Wework-8-CR02 (5) [Ideahub]", 4 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Shanley** cluster (2 pages)
  - `shanley` — "Shanley", 4 refs
  - `sharish` — "Sharish", 2 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Spike** cluster (2 pages)
  - `spike` — "Spike", 4 refs
  - `spike-z` — "spikez@janusd.com", 0 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Tom France** cluster (2 pages)
  - `tom-france` — "Tom France", 4 refs
  - `tom` — "Tom", 1 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Mikel** cluster (2 pages)
  - `mikel` — "Mikel", 3 refs
  - `mike-l` — "mikel@janusd.com", 0 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **David Brueckmann** cluster (2 pages)
  - `david-brueckmann` — "David Brueckmann", 2 refs
  - `david` — "David", 1 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Gwendolin Lee** cluster (3 pages)
  - `gwendolin-lee` — "Gwendolin Lee", 2 refs
  - `gwendolyn` — "Gwendolyn", 1 refs
  - `gwendolyn-citadel` — "Gwendolyn Citadel", 0 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Helen Lamb** cluster (2 pages)
  - `helen-lamb` — "Helen Lamb", 2 refs
  - `helen` — "Helen", 1 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Mohamed W Araji** cluster (2 pages)
  - `mohamed-araji` — "Mohamed W Araji", 2 refs
  - `mohammad-shahbaz-alam` — "Mohammad Shahbaz Alam", 2 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Peter Sawat** cluster (2 pages)
  - `peter-sawat` — "Peter Sawat", 2 refs
  - `peter` — "Peter", 1 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Roger Reuben** cluster (2 pages)
  - `roger-reuben` — "Roger Reuben", 2 refs
  - `roger` — "Roger", 1 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`
- [ ] **Victor Chu** cluster (2 pages)
  - `victor-chu` — "Victor Chu", 2 refs
  - `victor` — "Victor", 2 refs
  - canonical: `________`  · aliases to fold in: `________`  · separate people: `________`

## C. After the ruling

1. Record approved aliases in each canonical page's `aliases:` frontmatter.
2. Re-run `merge-people-exact.py --apply` — with aliases present the exact matcher
   will now resolve these clusters on its own.
3. Re-run `link-people-evidence.py --apply` and `backlink-sources-to-entities.py`.
4. Only then run the Phase 6.6 person stub-fill backfill.
## Addendum — 17:17 fire (2026-09-15)

The afternoon fire re-derived this proposal's conclusion independently before reading it,
which is a good sign the detection is reproducible: of the 12 highest-evidence person
stubs, the top 3 were meeting-room accounts (`jdg-cr02` ranked #1 on evidence) and the
next were garble twins. New evidence gathered this fire:

### New duplicate evidence (add to the merge proposal)

- [ ] **`j-woo` → `joyce-woo`** — `people/j-woo.md`'s sole source (2026-03-05 Singapore
      meeting) describes "a Singapore-based contact handling Janus's SG setup"; `joyce-woo`
      states verbatim "Owned the Singapore 'setup in a box' workstream at launch" and that
      she was engaged before her May 2026 full-time start. Same surname, geography,
      department and workstream. A third page, `people/myjwoo-gmail.md`, was already
      flagged as the same person via personal Gmail alias. Stub-fill was **held** on
      `j-woo` for this reason.
- [ ] **`jdg-cr02` has absorbed a real person's identity.** Its `aliases:` list contains
      `m meyer` / `m-meyer` alongside `fireflies notetaker`. So deleting the room account
      would also delete the only trace of "M Meyer", who appears in
      `2026-04-03-janus-pitch-m-meyer-real-estate-introductions` offering an introduction to Richard Bloxham (JLL).
      **Before deleting `jdg-cr02`, split "M Meyer" out to their own page.**
      This fire removed the `[[jdg-cr02]]` wikilinks from the newly filled
      `people/richard-bloxham.md` so the fill does not entrench the room-as-person error.

### Bad backlinks found (source lists contain false positives)

- [ ] `people/shanley.md` cites `2026-04-30-interview-for-the-role-of-cco-alastair`, but
      that meeting never mentions Shanley — it matched on the attendee slug
      `shanley-lucasash`, which resolves to `shanley@lucasash.com`, an email address, not
      a person. Substring matching on a first name is producing phantom evidence.
- [ ] `people/alexander.md` cites `hgtft-neurips2025`, an academic PDF whose reference
      list contains "Alexander Skabardonis", an unrelated traffic researcher.

Both inflate `source_count`, which is what the stub-fill queue ranks on — so phantom
evidence actively promotes the worst pages to the front of the fill queue.

### The same garbling affects `vendors/`, not just `people/`

- [ ] `vendors/equinox.md` and `vendors/equinix.md` both exist as low-confidence stubs and
      appear to be the same UK infrastructure fund (Hugh, founder/CEO). Recommend the
      dedupe pass be widened beyond `people/`.
- [ ] **One company has already minted FIVE garbled vendor pages.** The acquired Chinese
      company exists in `vendors/` as all of: `persegi.md`, `persegian.md`, `persegy.md`,
      `persige.md`, `persuke.md` — and **not one of them is the correct spelling.**
      The real name is **Persagy**, confirmed by two independent non-transcript sources:
      a Fireflies recording titled literally `Persagy .m4a`, and human-authored briefs
      (`briefs/janus-architect-subscription-structure.md`, the Janus handover docs) which
      spell it "Persagy" throughout.
      Suggested canonical: create `vendors/persagy.md`, merge the five variants into it,
      and rewrite their wikilinks. **Not applied — merges rewrite links and need your
      ruling.** The 17:17 fire normalised `persegi`/`persige` to `persagy` in the meeting
      digests it applied, so it did not mint a sixth variant.

      This is the clearest demonstration that the dedupe problem is **not people-specific**:
      one mis-transcribed proper noun becomes one new page per transcription variant, in
      whichever folder the parser routes it to.

### What this fire did fill

Nine person pages were filled — deliberately chosen to be disjoint from every cluster in
`review/people-identity/2026-09-11-people-identity-merge-proposal.md` and from every room
account listed above: `michael-long`, `ivan`, `ryan-tan`, `richard-bloxham`,
`mohammad-shahbaz-alam`, `rishipal-singh`, `salah-medhat`, `susie`, `hugh`.
Three self-skipped on encountering ambiguity (`j-woo`, `alexander`, `shanley`).
If you would rather hold *all* stub-fill until the merge is ruled on, these nine are
individually revertible — each carries `stub_filled_at: 2026-09-15`.

---

## 2026-09-20 update — still unactioned, and the problem has grown

This proposal has been open for 5 days with **0 of 68 items ticked**. Nothing in
it has been applied, and nothing will be: every action here needs an owner
ruling, and the fire cannot make identity-merge decisions on its own.

Meanwhile the graph kept growing from new meeting ingest:

| | 2026-09-15 | 2026-09-20 |
|---|---|---|
| `people/` pages | 200 | **247** |
| unfilled stubs | 157 | **174** |
| pages in a near-duplicate cluster | 75 | **120** |
| near-duplicate clusters | 29 | **45** |

**Roughly half the people graph is now duplicate identities.** Each new meeting
that mentions "Steve" adds evidence to whichever of `steve` / `steve-g` /
`steve-gray` / `steve-grey` / `steve-monaghan` / `steve-monahan` the transcript
happened to garble that day, so the split deepens on every fire rather than
converging.

### What the 2026-09-20 fire did instead

Stub-fill was **not** skipped this time. The fire filtered the 174 unfilled
stubs down to identities that are safe to write without pre-judging a merge —
excluding all 120 clustered pages, 36 ambiguous single-first-name pages, and 28
artifact-shaped pages — which left **34 genuinely fillable people**, only 6 of
them with more than 2 sources of evidence. Those 6 were filled. The other 168
remain blocked on this document.

That is the real shape of the backlog: the "174 person pages awaiting fill"
figure the pipeline reports is misleading. The actual fillable population is
~34, and the rest is cleanup work that needs a human ruling.

### New clusters found since 2026-09-15 (not in the lists above)

- [ ] rule on `joyce-woo` vs `j-woo` vs `myjwoo-gmail` — three pages for one person; `joyce-woo` holds ~100 source refs, the other two hold 2 each
- [ ] rule on `steve-monaghan` vs `steve-monahan` — spelling twins, distinct from the `steve-grey`/`steve-gray` pair
- [ ] rule on `andrew-hawkyard` vs `andrew-hockyard` — spelling twins
- [ ] rule on `li-deng` vs `li-dung` vs `lee-dung` — three transliteration variants
- [ ] rule on `guang` vs `guan` — investor; the `guang` page carries the funding-discussion evidence
- [ ] rule on `stanley` vs `stanley-wang` vs `shanley`
- [ ] rule on `ahmed-tawazi` vs `ahmed-tewfik` — these may be **two different people**; do not merge without checking

**Note on false positives in cluster detection:** `jdg-cr01` / `jdg-cr02` /
`jdg-cr03` are distinct meeting rooms, not variants of one entity — they cluster
only because the slugs differ by a digit. They belong in section A1 (delete as
room resources), not in a merge. Likewise `lysander` / `rosa` chain together
through a shared token and are unrelated people.

### The cheapest unblock

You do not have to rule on all 68 items. Ticking just section A1 (6 room
accounts) and A2 (6 speaker labels) removes 12 non-people from the graph and
costs nothing in lost knowledge — those pages hold no information a human would
miss. The name-merge sections are the ones that genuinely need your judgement.

### A3. Created against the parser's explicit instruction (2026-06-25 Keppel digest)

The parser marked these `needs_stub: false` — the BC-11 room account plus six
Keppel invitees who never spoke — and `apply-meeting-digests.py` created them
anyway (asked for 5 stubs, wrote 11).

- [ ] delete `people/bc-11-meeting-room.md` — a Keppel meeting room, not a person
- [ ] delete `people/grace-zhu.md` — silent invitee, no speech in transcript
- [ ] delete `people/hao-wang.md` — silent invitee
- [ ] delete `people/joey-ho.md` — silent invitee
- [ ] delete `people/raymond-koh.md` — silent invitee
- [ ] delete `people/sofia-fu.md` — silent invitee
- [ ] delete `people/sokwei-yuan.md` — silent invitee

**Why the automatic curator cannot reclaim these.** Each has exactly one inbound
wikilink, written into `sources/meetings/2026-06-25-keppel-partnership-introduction-outcome-model.md`
by the same applier run that created the page. `curate-generated-artifacts.py`
only archives generated pages with **zero** inbound links, so a page is
permanently protected by the link its creator wrote. That is the accumulation
mechanism behind this whole document — it is not a backlog that will drain on
its own.

Deleting these also requires removing the matching `[[...]]` from that meeting's
attendee list, or lint will report seven broken wikilinks.

**Also from this meeting:** `people/brian-keppel.md` is the same person as
`bryan.ong@keppel.com`. The parser flagged the merge rather than adding a third
spelling.

- [ ] merge `people/brian-keppel.md` into `people/bryan-ong.md` (or vice versa)
