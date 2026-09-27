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
