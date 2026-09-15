---
type: review-proposal
slug: people-graph-cleanup-2026-09-15
created: 2026-09-15
captured_by: bonaventure-wong
audience: department
sensitivity: dept
status: awaiting-owner-ruling
related: [vault-maintenance-review]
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

## Review status
This page is awaiting stronger evidence or a human answer before it can be linked to a more specific page.
Review ticket: `review/orphans/review-queue-people-graph-cleanup-2026-09-15.md`

Answer is required:
