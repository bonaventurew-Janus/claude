---
type: question
title: "Which garbled person pages are the same person?"
slug: which-garbled-person-pages-are-the-same-person
created: 2026-09-23
updated: 2026-11-26
status: open
audience: department
departments: [office-of-ceo]
sensitivity: dept
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: []
related: [vault-maintenance-review, should-fireflies-room-accounts-be-people-pages]
---

# Which garbled person pages are the same person?

Fireflies transcribes the same colleague's name differently from one
recording to the next, so one person accumulates several `people/` pages.
Exact identity matching cannot see this — no two spellings are ever equal —
which is why the audit reported `duplicate_groups=0` on a vault that
visibly holds both `steve-gray` and `steve-grey`.

`people-intelligence-audit.py` now also compares names token-by-token, so
it finds **19 probable same-person pairs** and
**77 bare-first-name ambiguities**. Every page named below is
**excluded from automatic stub-fill** until the identity is resolved —
enriching both twins would publish the split into the shared vault.

**Nothing here was merged automatically.** Merging published person pages
is a human call: an earlier automated rewrite collapsed a meeting chair
into an unrelated namesake across four townhall pages that were already
pushed.

## Probable duplicates — confirm, then merge

Keep the left-hand page (more source evidence). Merge with:
`python3 scripts/merge-people-exact.py --vault <vault> --apply --merge <dup>=<canonical>`

| Keep | Merge in | Evidence | Why |
| --- | --- | --- | --- |
| `hamad` | `hamid` | 81 vs 39 | near-identical spelling (edit distance 1) |
| `steve-gray` | `steve-grey` | 67 vs 42 | same name with 'gray' vs 'grey' in one position |
| `jon-austin` | `john-austin` | 50 vs 37 | same name with 'john' vs 'jon' in one position |
| `jon-austin` | `jono-austin` | 50 vs 44 | same name with 'jon' vs 'jono' in one position |
| `william-aitken` | `william-aikens` | 40 vs 3 | same name with 'aikens' vs 'aitken' in one position |
| `hamid` | `hamis` | 39 vs 3 | near-identical spelling (edit distance 1) |
| `li-deng` | `li-dung` | 33 vs 27 | same name with 'deng' vs 'dung' in one position |
| `michael-riady` | `michael-riadi` | 24 vs 3 | same name with 'riadi' vs 'riady' in one position |
| `lee-dung` | `lee-dunn` | 21 vs 3 | same name with 'dung' vs 'dunn' in one position |
| `jamie-rubin` | `jamie-ruben` | 18 vs 3 | same name with 'ruben' vs 'rubin' in one position |
| `alpen` | `alpan` | 15 vs 6 | near-identical spelling (edit distance 1) |
| `simon-rubin` | `simon-ruben` | 15 vs 6 | same name with 'ruben' vs 'rubin' in one position |
| `andrew-hawkyard` | `andrew-hockyard` | 12 vs 3 | same name with 'hawkyard' vs 'hockyard' in one position |
| `steve-monaghan` | `steve-monahan` | 12 vs 12 | same name with 'monaghan' vs 'monahan' in one position |
| `shanley` | `stanley` | 6 vs 3 | near-identical spelling (edit distance 1) |
| `roger` | `roser` | 3 vs 3 | near-identical spelling (edit distance 1) |
| `sunshine-v` | `sunshinev-janusd-com` | 69 vs 12 | email local-part matches the other page's name |
| `jon-austin` | `jon-a` | 50 vs 24 | email local-part matches the other page's name |
| `matthew-lai` | `matthew-l` | 26 vs 15 | email local-part matches the other page's name |

## Bare first names — decide who they are, do not merge

A page called `steve` may be **any** Steve in the vault. These need the
right person assigned, not a merge. Listed by evidence weight; the
full set of 77 pairs is in `.state/people-intelligence-audit.json`.

| Bare page | Could be | Evidence |
| --- | --- | --- |
| `euclid` | `euclid-wong` (304) | |
| `rosa` | `rosa-wu` (280) | |
| `theresa` | `theresa-wong` (163) | |
| `ann` | `ann-greed` (153) | |
| `emma` | `emma-mccall` (101), `emma-m` (26) | |
| `simon` | `simon-tarskih` (79), `simon-rubin` (15), `simon-phillips-druul` (12), `simon-ruben` (6) | |
| `lysander` | `lysander-liu` (74), `lysander-rosa` (3) | |
| `steve` | `steve-gray` (67), `steve-grey` (42), `steve-monaghan` (12), `steve-monahan` (12), `steve-g` (9) | |
| `guan` | `guang` (57) | |
| `henry` | `henry-m` (51) | |
| `spike` | `spike-z` (51) | |
| `matt` | `matthew` (45), `matthew-s` (31), `matthew-lai` (26), `matthew-l` (15), `matt-castro-da-silva` (13) | |
| `jono` | `jono-austin` (44) | |
| `william` | `william-aitken` (40), `william-aikens` (3), `william-higgins` (3) | |
| `john` | `john-austin` (37), `john-cto` (9) | |
| `matthew` | `matthew-s` (31), `matthew-lai` (26), `matthew-l` (15), `matthews` (9), `matthew-castro` (3) | |
| `brian` | `brian-keppel` (24) | |
| `stanley` | `stanley-wang` (23) | |
| `peter` | `peter-sawat` (18), `peter-legal-counsel` (6), `peter-lawyer` (3), `peter-sawaqed` (3) | |
| `victor` | `victor-chu` (18), `victor-phg` (3), `victor-wanda` (3) | |
| `tom` | `tom-france` (17) | |
| `sue-lynn` | `sue-lynn-koo` (16) | |
| `wong-liang` | `wong-liang-kit` (15) | |
| `ahmed` | `ahmed-tawazi` (12), `ahmed-tewfik` (8) | |
| `eugene` | `eugene-goh` (12) | |

## Room accounts are not people

7 conference-room / calendar-resource accounts were being held
as person pages. They are now classified as generic and excluded from
stub-fill, but the existing pages still need de-linking before archiving
(see [[should-fireflies-room-accounts-be-people-pages]]):

- `bc-11-meeting-room` — BC-11 (12 pax) (3 refs)
- `dxb-wework-cr01` — DXB Wework-8-CR01 (5) [Ideahub] (16 refs)
- `dxb-wework-cr02-ideahub` — DXB Wework-8-CR02 (5) [Ideahub] (12 refs)
- `jdg-cr01` — jdg-cr01@janusd.com (42 refs)
- `jdg-cr02` — jdg-cr02@janusd.com (88 refs)
- `jdg-cr03-dxb-office` — jdg-cr03 DXB Office (jdg-cr03@janusd.com) (30 refs)
- `jdg-cr03` — jdg-cr03@janusd.com (22 refs)

## Evidence

- `.state/people-intelligence-audit.json` — full pair list with reasons
- Audit run 2026-09-23T08:19:11Z: 280 person pages,
  117 fillable stubs after gating
  (was 205 before duplicate gating), 38 ambiguous, 10 generic/room.

## Answer

Triage 2026-11-26: no vault evidence found; needs human confirmation of each probable same-person pair before the merge script is run.
