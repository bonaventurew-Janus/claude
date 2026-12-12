# CLAUDE.md - Bonaventure Wong (`people/bonaventure-wong/` inside the office-of-ceo vault)

> **Status:** Per-person rulebook v0.3 (single-vault model). Scaffolded 2026-06-04 by `/janus-brain`.

This repo is shared with the office-of-ceo department. Anything committed outside `people/bonaventure-wong/private/` is visible to teammates after push. Private material belongs in `people/bonaventure-wong/private/`; that folder and `.review-queue.md` are gitignored.

The enrichment pass classifies every source as `dept`, `self`, or `confidential`. `self`, `confidential`, and low-confidence items are routed to `private/` and logged for review.

## Purpose

This file scopes Bonaventure Wong's subtree inside the department Prime Radiant:

`people/bonaventure-wong/`

The vault root holds shared department knowledge:

```text
decisions/
projects/
processes/
vendors/
concepts/
people/
```

Your subtree holds source material and personal operating context:

```text
people/bonaventure-wong/
  .config.yaml
  CLAUDE.md
  self.md
  sources/
    obsidian/
    laptop/
  meetings/
  private/
  .review-queue.md
```

## Operating Rules

- Treat `people/bonaventure-wong/sources/` and `sources/meetings/` as department-visible once pushed.
- Keep credentials, salary, HR, legal, health, family, personal 2026-06-09-finance-payroll-budget-control-cayman-treasury, journals, 1:1 manager notes, and uncertain sensitivity items in `private/`.
- Do not move private items back into shared folders unless Bonaventure Wong explicitly confirms they are safe for department visibility.
- Use the shared root folders for durable department knowledge extracted from sources: decisions, projects, processes, vendors, concepts, and top-level people stubs.
- Prefer linking to sources over copying long passages.
- Keep filenames lowercase kebab-case.

## Source Rules

### Obsidian Sources

Other local Obsidian vault notes are copied into:

`people/bonaventure-wong/sources/obsidian/<source-vault>/`

They keep their original body and receive Prime Radiant frontmatter. Enrichment may revise sensitivity and add links.

### Fireflies Meetings

Fireflies meeting digests live in:

`sources/meetings/`

Raw transcripts remain in Fireflies. Meeting notes link back to the Fireflies transcript URL and contain the parsed digest: Summary, Decisions, Action items, This week, Long horizon, Findings, Open questions, Blockers, Tool mentions, Topics, and Related.

Action items render using `task_tracker: none` from `.config.yaml`.

### Laptop Sources

Extracted laptop files live in:

`people/bonaventure-wong/sources/laptop/`

The walker and extractor should avoid hidden folders, system folders, cloud-sync roots, dependency folders, build artifacts, secrets, and anything explicitly excluded. When in doubt, narrow scope before extraction.

## Frontmatter

Source pages should carry:

```yaml
---
type: source
source_type: obsidian | laptop | fireflies
title: Human-readable title
slug: kebab-case-slug
created: YYYY-MM-DD
captured_by: bonaventure-wong
audience: department
sensitivity: dept | self | confidential
sensitivity_confidence: 0.0
---
```

Root wiki pages should carry:

```yaml
---
type: vendor | concept | process | project | decision | lesson | question | pulse | brief | person | client | department
title: Human-readable title
slug: kebab-case-slug
created: YYYY-MM-DD
updated: YYYY-MM-DD
departments: [office-of-ceo]
status: active | resolved | dormant | archived | superseded
owner: bonaventure-wong
confidence: high | medium | low | rumor
sources: []
related: []
audience: department
captured_by: bonaventure-wong
---
```

Use only locked department slugs from `config/departments.yaml`. Do not invent a new department inside a page; file a question for the programme owner instead.

## Privacy Gate

Before commit and push:

1. Confirm `people/bonaventure-wong/private/` is ignored by git.
2. Confirm `people/bonaventure-wong/.review-queue.md` is ignored by git.
3. Run lint/report generation.
4. Do not push if the diagnostic report contains blocker issues.

Manual check:

```bash
git -C ~/janus/prime-radiant status --short --ignored people/bonaventure-wong/private people/bonaventure-wong/.review-queue.md
```

## Daily Use

- `/janus-brain sync` pulls recent Obsidian and Fireflies content, enriches new files, routes sensitivity, lints, and pushes when clear.
- `/janus-brain status` reports vault health, recent sync state, and review queue size.
- `/janus-brain exclude <pattern>` adds a local privacy filter for future laptop walks.

## Style

Write tersely. Date claims when timing matters. Cite source slugs for load-bearing claims. Prefer small durable pages over large mixed notes. Use Obsidian wikilinks for related pages and plain slugs in YAML lists.
