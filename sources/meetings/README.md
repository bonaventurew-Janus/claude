# sources/meetings/

Wikilink hub for meeting notes. Each entry is a tiny stub that embeds (`![[…]]`) the canonical meeting note living under `people/<slug>/meetings/<date>-<slug>.md`.

The stubs are written automatically by `apply-meeting-digests.py` whenever a per-person meeting note is created. Opening a stub in Obsidian renders the full meeting inline, so the dept can browse meetings without navigating per-person subtrees. Stubs carry `type: meeting-link` frontmatter pointing at the canonical note.

Do not edit stubs manually — edit the per-person meeting note instead. The applier is idempotent: re-runs skip existing stubs.

Part of the canonical vault-root `sources/` schema standardized 2026-05-22.
