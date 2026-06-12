# Template Changelog

Version history for the Janus-com Prime Radiant department template.


## v1.4.0 — 2026-06-01 — Promote AIO CLAUDE.md to canonical dept template

Replace the lean v1.3-era CLAUDE.md (~4KB) with a genericized version of the AI Office's mature v0.13 rulebook (~30KB / 505 lines). Every new dept enrollment now inherits the full operating manual: four-graph framing, three-layer architecture, per-source ingest rules (articles / meetings / Linear / Notion / Slack / Monday), attribution discipline for Fireflies transcripts, brief-shape guidance, lint cadence, and the canonical 13-dir layout.

AIO-specific names are replaced with `Office of CEO` / `office-of-ceo` / `Bonaventure Wong` / `bonaventure-wong` placeholders that `bootstrap-dept-vault.sh` substitutes at enrollment time. The system-of-record map is a fill-on-enrollment placeholder block — each dept records its own SoR list (e.g. Marketing: Notion + HubSpot + Canva; HR: BambooHR + Notion; Finance: NetSuite + Airwallex; AI Office: Linear AIR/AIP + Notion + Monday + Fireflies + Slack).

`TEMPLATE-VERSION` bumped to `1.4.0`. AIO is the lead vault and is NOT auto-aligned to this generic template (its own CLAUDE.md is strictly richer with AIO-specific content).

## v1.3.0 — 2026-05-22 — Standardize vault-root `sources/` subfolders

Standardize vault-root `sources/` with 6 canonical subfolders (`articles/`, `meetings/`, `misc/`, `linear/`, `monday/`, `notion/`) for consistent cross-vault browsing per 2026-05-22 design. Each subfolder ships with a `README.md` documenting what belongs there.

- `articles/` — saved articles / blog posts / research material
- `meetings/` — wikilink stubs auto-emitted by `apply-meeting-digests.py`, each embedding a per-person meeting note via `![[…]]`
- `misc/` — uncategorized dept-shared sources
- `linear/` — Linear-exported content (manual paste; no auto-ingest)
- `monday/` — Monday-exported content (manual paste; no auto-ingest)
- `notion/` — Notion-exported content (manual paste; janus-brain's Notion ingest was removed 2026-05-20)

`TEMPLATE-VERSION` bumped to `1.3.0`. The per-person `people/<slug>/sources/` (with `obsidian/`, `notion/`, `laptop/` subdirs) is unchanged.
## v1.2 — 2026-05-22 — Restore canonical 13-dir layout

Restore `lessons/`, `pulse/`, `questions/`, `briefs/`, `entities/clients/`, `entities/departments/`, `inbox/`, `sources/` as canonical top-level dirs per 2026-05-22 design clarification. `entities/internal/`, `entities/external/`, and `entities/vendors/` remain deprecated; use `people/<slug>.md` and `vendors/<slug>.md` respectively.

Walk-back from over-pruning in v1.0.0 / v1.1. The canonical layout is now 13 top-level dirs:

| Dir | Purpose |
| --- | --- |
| `decisions/` | One file per substantive decision |
| `projects/` | Active/recent projects |
| `vendors/` | External vendors / tools / services |
| `concepts/` | Methodology / framework / pattern pages |
| `processes/` | Repeatable workflows with owners & triggers |
| `people/` | Top-level `<slug>.md` person stubs + per-person `<slug>/` subtrees |
| `lessons/` | Lessons learned / retrospective notes |
| `pulse/` | Periodic check-ins / status pulses / market signals |
| `questions/` | Open questions / unresolved items / ingest escalations |
| `briefs/` | Short briefing documents (one-pagers, talking points) |
| `entities/` | Sub-categorised — `clients/` and `departments/` ONLY |
| `inbox/` | Unfiled content awaiting triage / curator review |
| `sources/` | Dept-shared raw sources (vs `people/<slug>/sources/` per-person) |

Each restored dir ships with a `README.md` describing its purpose. `TEMPLATE-VERSION` bumped from `1.1` to `1.2`. CLAUDE.md §2 rewritten to describe the canonical 13 dirs + the 3 deprecated paths.
