# Presentations

Built HTML decks live in this folder **as-is** — `guard-binaries.py` never
converts, archives, or rewrites anything under `presentations/` (it is a
protected deliverable tree, like `output/` and `_share/`).

Conventions:

- **HTML decks** (reveal.js, impress.js, remark, or hand-rolled `.html`
  slide decks) belong here byte-identical. Standalone decks found elsewhere
  in the vault are relocated here automatically during `/janus-brain
  heal|sync`, never converted to markdown.
- **Document-format presentations** (`.pptx`, `.ppt`, `.key`, …) found
  outside protected trees are still converted to markdown notes under
  `sources/` (or stubbed when no local extractor exists), with the original
  archived to the gitignored `.originals/` — that is the fallback for
  non-HTML presentations.
- Built multi-page HTML **sites** are never moved here (or anywhere): the
  guard detects them and leaves them untouched where they live.

## Relocation index

Lines below are appended by guard-binaries when it relocates a deck here.
- 2026-09-23 — `inbox\charts-v3-build\src\janus-competitor-charts.html` → `janus-competitor-charts.html`
