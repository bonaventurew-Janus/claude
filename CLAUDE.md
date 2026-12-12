# CLAUDE.md — Janus Prime Radiant (Office of CEO) — Schema & Workflows

> **Status:** v1.4 — 2026-06-01. This document is the load-bearing rulebook for the Office of CEO Prime Radiant. It tells you (the LLM) how to file things, what frontmatter to use, how to handle each source type, and when to run maintenance. It is expected to evolve — when rules feel wrong in practice, propose edits to this file rather than silently deviating.
>
> *v1.4 changes (2026-06-01):* Promoted from the AI Office's mature v0.13 dept rulebook (~510 lines). Brings every new dept enrollment in line with the four-graph framing, three-layer architecture, per-source ingest rules, attribution discipline, brief shape, and lint cadence the AIO instance evolved over April–May 2026. AIO-specific names genericized via `Office of CEO` / `office-of-ceo` / `Bonaventure Wong` / `bonaventure-wong` placeholders substituted at bootstrap time.

---

## 1. Purpose

This is the **Office of CEO's institutional knowledge base** — the compounding record of decisions, lessons, vendor intelligence, and strategic synthesis for the Janus Office of CEO department.

**Curation.** Bonaventure Wong (`bonaventure-wong`) is the primary curator. Other teammates in the department contribute directly or indirectly: skills like `/janus-brain` deposit per-person captures under `people/<slug>/` that surface upward into dept-shared structures, and direct human contribution is expected to grow as conventions stabilise.

**Audience.** Office of CEO operators day-to-day; adjacent departments who reference Office of CEO outputs; selected outward surfaces (Slack threads, Notion shareouts, briefs) when a decision warrants it.

It serves three coexisting purposes:

1. **Work reference / lookup** — fast retrieval of vendor details, processes, decisions, and project context for anyone working in or around Office of CEO.
2. **Domain intelligence** — durable, compounding synthesis of the landscape relevant to Office of CEO (tools, vendors, competitors, signals), complementing whichever system of record holds the structured data.
3. **Strategic synthesis** — briefs and pulse entries that connect external signals to Office of CEO bets (see §6 brief shape), feeding planning conversations within the department and surfacing outward when the implication warrants it.

Beyond its role as the Office of CEO institutional KB, this vault is one instance of the **Janus Prime Radiant** pattern in a Janus-wide rollout. The AI Office instance is the lead vault; Marketing, HR, Finance, IT/Ops, Office-of-CEO, Engineering, Training, and ISO are queued or live. The program-level effort is tracked in `janus-prime-radiant-build` and points toward a long-term **Janus digital knowledge twin** — federated, leadership-visible institutional memory across departments. Cross-instance linkage is the `entities/departments/` entity type (see §4).

The vault is **the synthesis layer**. Linear, Notion, Fireflies, Slack, and Monday remain authoritative for their respective domains. The vault holds the *narrative* and *cross-cutting analysis* across them.

### Naming — Janus Prime Radiant

The vault system has a name: **Janus Prime Radiant** (after Hari Seldon's living psychohistory instrument in Asimov's Foundation series — the canonical artifact that holds all the equations of long-arc planning and updates as institutional knowledge accumulates).

Per-domain instances are facets / views of one Prime Radiant rather than separate systems:

- **Janus Prime Radiant · AI Office** (lead vault, the source of this rulebook)
- **Janus Prime Radiant · Marketing**
- **Janus Prime Radiant · HR**, **· Finance**, **· IT/Ops**, **· Office-of-CEO**, **· Engineering**, **· Training**, **· ISO** (live or queued)

This naming signals the gravity of the system (this isn't a tracker; it's the institutional record that makes long-arc thinking possible) and gives every department head a familiar handle.

### Domain generalisability

This schema is portable across departments. What stays constant: kebab-case file naming, frontmatter discipline, low/high-stakes ingest split, slug-form `wikilinks`, the inbox-as-intake flow, the lint cadence, the per-source-type ingest rules, the brief-shape guidance in §6.

What's per-domain: the entity vocabulary and the system-of-record map (see end of §1). Each domain vault ships its own `CLAUDE.md` derived from this template with placeholders substituted at bootstrap time.

### Architecture — three-layer model

The Prime Radiant pattern decomposes any domain instance into three layers. The model is portable across departments; every dept instance maps onto it.

1. **Signals layer — raw inputs.** Everything the instance is exposed to: Fireflies transcripts, Slack threads, system-of-record exports (Linear, Notion, Monday, CRM), inbound web messages, emails, articles, news, competitor intel, industry analyst pieces. The discipline is *throw the net wide* — AI handles volume; under-collecting is the failure mode, not over-collecting. Each signal type has its own ingest rule (§5.1). The metaphor: signals are the *sensors* the instance uses to perceive its environment; an instance is only as smart as its sensor array is dense.

2. **Infrastructure layer — durable reference.** Domain-specific framing documents that don't change often but provide the lens through which signals become outputs: company mission, multi-year strategy, country plans (`countries:` frontmatter), departmental Ideal Customer Profile and Personas (Marketing), tool evaluation criteria (AIO), policy frameworks, approved vendor categories, the `departments:` vocabulary. Without this layer, signals produce noise; with it, signals produce relevance. New instances may need their infrastructure layer made explicit — Marketing's outputs depend on the ICP, Personas, and country plans being documented; HR's depend on the policy framework; Finance's depend on the chart of accounts and entity structure.

3. **Outputs layer — synthesis.** What the instance produces back to the world: briefs (the aha-shape; see §6), plans, positioning documents, campaign briefs (Marketing), white papers, reporting decks, decision records. Outputs are how the instance *thinks out loud* — the brief is the canonical Outputs artefact because it explicitly connects external signals to internal bets. Federation between instances primarily happens at the Outputs ↔ Signals boundary: the Marketing brief on a regulatory shift becomes a Signal in the AIO instance when AI tooling is implicated; the AIO decision on a CRM evaluation becomes a Signal in the Marketing instance.

**Build sequence for a new instance.** Identify the Signals (which sources?), curate the Infrastructure (which strategic anchors?), then let Outputs emerge. Outputs cannot be designed top-down without the Infrastructure layer. The first deliverable when standing up a new domain instance is the Infrastructure inventory; the second is the sensor array; the synthesis follows.

**Cross-instance federation.** Each Prime Radiant instance is its own vault (separate GitHub repo, separate `CLAUDE.md` derived from this template). The `entities/departments/` pages are the lightweight federation layer — every instance has a stub for every department, describing that department from the instance's vantage point and pointing at the canonical Prime Radiant for that department where one exists. Heavier federation mechanisms (shared backend, programmatic cross-vault references, the future CEO-tier read-only brain) are deferred until the multi-instance pattern is proven.

### Substrate — GitHub-backed Git repos

Every Prime Radiant instance lives in **its own private GitHub repo** (under `Janus-com` for production departments; under `Janusd-io` for sandbox / AI Office dev work), cloned to **`~/janus/prime-radiant/`** on each contributor's machine as their single Obsidian vault. The naming is `janus-prime-radiant-<dept-slug>` — this one is `janus-prime-radiant-office-of-ceo`. Multiple teammates push to the same dept repo; per-person genuinely private items live in `people/<slug>/private/` which is gitignored and never leaves the laptop.

Why the substrate matters for this rulebook:

- **Reads see real files.** A git clone materialises every file on local disk — no streaming-mount placeholder layer between the agent and the bytes. Cowork (and any other agent) sees the same vault Obsidian sees, with no first-walk warmup quirks.
- **Permissions are GitHub-shaped.** Contributor access flows through GitHub Teams rather than Google Workspace identity. A contributor on `janusd.com` can pull a repo owned by `Janus-com` or `Janusd-io` without the cross-Workspace failure modes that killed the Drive-era substrate.
- **Git semantics align with content discipline.** Atomic commits, append-only log, immutable `sources/`, dated decision slugs — much of the rulebook already encodes "this is git in spirit." Now it's git in fact, which means commit history is the real audit trail.
- **Sibling-clone layout enables federation.** Every contributor's `~/janus/prime-radiant/` is the single vault; cross-instance references resolve via the `entities/departments/` federation layer described above.

The Obsidian Git community plugin handles continuous sync (auto-pull every 5 min, auto-commit + push every 5 min) while the vault is open. For machines that aren't always running Obsidian, `/janus-brain` ships a twice-daily auto-sync (12:00 + 17:00 local time on each employee's machine via launchd / Windows Task Scheduler) to catch up on Fireflies / Obsidian / laptop content. See §5's framing on `git pull` / `git commit` / `git push` cadence inside every workflow.

### System-of-record map

Each department's vault references its authoritative systems of record, but does not duplicate them. The vault holds the *narrative*; the systems below hold the *structured data*.

**Office of CEO systems of record (fill in on enrollment):**

- *(curator: replace this placeholder block with the Office of CEO-specific SoR list — e.g. for Marketing: Notion + HubSpot + Canva; for HR: BambooHR + Notion; for Finance: NetSuite + Airwallex; for AI Office: Linear AIR/AIP + Notion Operations Notebook + Monday Automations + Fireflies + Slack)*
- *Example illustrative entries (replace):*
  - **Linear** — issue / project tracker, authoritative for the issues it holds
  - **Notion** — long-form documents, journals, structured page databases
  - **Monday** — execution / action-item tracking, project boards
  - **Fireflies** — raw meeting transcripts; authoritative for what was said
  - **Slack** — real-time discussion; vault only ingests bookmarked threads

When a system above drifts ahead of how the vault references it, this map needs review. The same set of locked department slugs (see §4) is shared across every instance so cross-instance references resolve cleanly.

---

## 2. Top-level structure (canonical 13 dirs)

```
CLAUDE.md          → this file
index.md           → generated front page of the index, rebuilt at every sync (the full index is in index/)
log.md             → append-only chronological activity log (optional)
README.md          → repo-level orientation (curator audience)
CHANGELOG.md       → template-version + dept-level structural changes
TEMPLATE-VERSION   → bootstrapped-from version pinning

decisions/         → atomic decision records (what / options / why / when / owner).
                     `<YYYY-MM-DD>-<slug>.md` per substantive decision (RFCs, meeting outcomes).
projects/          → durable hub pages for active/recent dept projects. Hubs link out;
                     they do NOT duplicate decisions/lessons/vendor pages.
vendors/           → external vendors / tools / services the dept uses or evaluates.
concepts/          → frameworks, methodologies, technical primitives (RAG, MCP, etc.)
processes/         → repeatable workflows with owners & triggers; runbooks.
people/            → top-level `<slug>.md` person stubs + per-employee subtrees.
                     People stubs cover internal teammates AND significant external
                     contacts (analysts, founders, partners, clients' key contacts).
  <slug>/          → per-employee subtree (scaffolded by /janus-brain on enrollment)
    .config.yaml   → task_tracker, fireflies_horizon, primary_dept
    CLAUDE.md      → per-person rulebook
    self.md        → self-page (auto-maintained by /janus-brain)
    sources/       → per-person raw captures (laptop, obsidian, articles)
    meetings/      → per-person Fireflies digests (standup-schema)
    private/       → GITIGNORED — sensitivity = self | confidential routed here
    .review-queue.md → low-confidence classifications awaiting review (gitignored)
lessons/           → emergent retros: what didn't work and why. `<YYYY-MM-DD>-<slug>.md`.
pulse/             → dated running log of industry / Janus-relevant developments.
questions/         → open threads, things being investigated without answers yet.
                     ALSO used as the escalation channel for high-stakes ingest
                     ambiguity (see §5.1).
briefs/            → synthesis output: state-of-X, comparisons, quarterly recaps.
                     The aha-shape (see §6) — not neutral industry summaries.
entities/          → SUB-CATEGORISED — `clients/` and `departments/` ONLY at this level.
                     People go in `people/` at the vault root; vendors in `vendors/`.
  clients/         → client entity pages (when applicable to the department)
  departments/     → Janus departments as entities. Federation layer between instances
                     — see §1 Cross-instance federation. Entity slugs match the values
                     used in `departments:` frontmatter (so [[marketing]] resolves to
                     entities/departments/marketing.md). All 9 dept slugs in the locked
                     vocabulary should have a stub.
inbox/             → INTAKE QUEUE. Curator (or scheduled jobs) drop sources here.
                     LLM auto-ingests anything that lands here, files into sources/
                     and updates dept pages. Original moves to inbox/.processed/
                     after successful ingest.
sources/           → dept-shared immutable raw inputs. LLM reads, never modifies after filing.
  articles/        → clipped web articles, blog posts, research papers (Web Clipper
                     markdown, Arxiv PDFs). PDFs stored as both `<slug>.pdf` and
                     `<slug>.md` extracted twin (see §5.1).
  meetings/        → wikilink stubs auto-emitted by /janus-brain's applier; each
                     embeds the canonical per-person meeting digest via ![[…]] for
                     dept-wide browsability. Per-person canonical digests live at
                     sources/meetings/.
  linear/          → manually-pasted Linear exports (no auto-ingest from this dir)
  notion/          → manually-pasted Notion exports (no auto-ingest)
  monday/          → manually-pasted Monday exports (no auto-ingest)
  misc/            → non-article binaries that don't deserve their own subfolder:
                     slides, supplementary attachments, standalone screenshots.

assets/            → (optional) binary / near-binary artefacts that vault pages reference.
                     One subfolder per content class (e.g. `assets/branding/` for logos).
```

### Deprecated paths (do not write here)

The following pre-2026-05-22 paths are deprecated. The linter warns on writes here; the appliers never use them.

| Deprecated path | Use instead |
| --- | --- |
| `entities/internal/<slug>.md` | `people/<slug>.md` |
| `entities/external/<slug>.md` | `people/<slug>.md` |
| `entities/vendors/<slug>.md`  | `vendors/<slug>.md` |

### Filing rules

- **Folders answer "what kind of thing is this?"** Tags answer "who cares about it?"
- A page belongs in exactly one folder. If unclear, prefer the more atomic folder (e.g., file a one-off decision in `decisions/`, not in the project hub).
- `projects/` pages are **hubs**: scope, status, narrative. They link to decisions, lessons, vendor entities — they do not duplicate them.
- `briefs/` is for synthesis you've decided is worth preserving. A query result that earns its keep gets filed here.
- `pulse/` is the timeline; `briefs/` is the atemporal current view. Pulse entries feed briefs.
- A `question` becomes a `brief` once enough is known. Move the file; update the index.

---

## 3. Naming conventions

- **All filenames are kebab-case**, lowercase, no spaces, no underscores.
- ASCII only. Strip diacritics. Replace `&` with `and`.
- Prefer short slugs. Disambiguate by adding context, not by lengthening: `cursor-ide.md` not `cursor-the-ide-by-anysphere.md`.

### Per-folder naming

| Folder | Pattern | Example |
|---|---|---|
| `vendors/` | `<vendor-slug>.md` | `linear.md`, `cursor-ide.md` |
| `entities/clients/` | `<client-slug>.md` | `acme-corp.md` |
| `people/` | `<firstname-lastname>.md` for top-level stubs; subtree at `<firstname-lastname>/` | `andrej-karpathy.md`, `bonaventure-wong/` |
| `entities/departments/` | `<dept-slug>.md` (matches `departments:` frontmatter values) | `marketing.md`, `it-ops.md` |
| `concepts/` | `<concept-slug>.md` | `retrieval-augmented-generation.md` |
| `processes/` | `<process-slug>.md` | `vendor-onboarding.md` |
| `projects/` | `<project-slug>.md` | `q3-rebrand.md` |
| `decisions/` | `YYYY-MM-DD-<slug>.md` | `2026-04-15-adopt-linear.md` |
| `lessons/` | `YYYY-MM-DD-<slug>.md` | `2026-03-02-fireflies-summaries-too-shallow.md` |
| `questions/` | `<question-slug>.md` | `do-we-need-a-vector-store.md` |
| `pulse/` | `YYYY-MM-DD-<slug>.md` | `2026-05-01-anthropic-skills-ga.md` |
| `briefs/` | `<topic>.md` (canonical) or `<topic>-YYYY-qN.md` (snapshot) | `agent-frameworks-2026-q2.md` |
| `sources/articles/` | `<source-slug>.md` | `karpathy-llm-wiki.md` |
| `sources/meetings/` | `YYYY-MM-DD-<meeting-slug>.md` | `2026-04-22-vendor-eval-cursor.md` |
| `sources/linear/` | `<team>-<id>.md` | `aio-142.md` |
| `sources/notion/` | `<page-slug>.md` or `<workspace>-<page-slug>.md` | `ops-notebook-q2-okrs.md` |
| `sources/monday/` | `<board>-<id>.md` | `ops-3492.md` |

### Disambiguation

If two candidates collide on slug:
- Add the most distinguishing qualifier: `cursor-ide.md` vs `cursor-cli.md`.
- Never use numeric suffixes (`cursor-2.md`). They tell you nothing.

---

## 4. Frontmatter schema

Every page (except `index.md`, `log.md`, raw per-person `sources/*` captures, and this file) has YAML frontmatter.

```yaml
---
type: vendor | concept | process | project | decision | lesson | question | pulse | brief | person | client | department
title: Human-readable title
slug: kebab-case-slug-matching-filename
created: YYYY-MM-DD
updated: YYYY-MM-DD
audience: department | personal | org | ceo-only   # default: department
departments: [office-of-ceo, ai-office, it-ops, office-of-ceo, hr, 2026-06-09-finance-payroll-budget-control-cayman-treasury, marketing, engineering, training, iso, pm]
countries: [sg, gb, us]   # ISO 3166-1 alpha-2 codes; expandable as Janus expands
status: active | resolved | dormant | archived | superseded
owner: bonaventure-wong   # for project / decision / question; entity slug, not bare first name
decided_by: bonaventure-wong   # for decision pages — who made the call
captured_by: bonaventure-wong   # provenance — whose contribution / ingest produced this page
confidence: high | medium | low | rumor   # for vendor / pulse / brief
sensitivity: dept | self | confidential   # for source pages (set by Phase 5 enrichment)
sources: [karpathy-llm-wiki, 2026-04-22-vendor-eval-cursor]   # source slugs
related: [linear, q3-rebrand]   # other vault page slugs — PLAIN slugs, never wikilink syntax
---
```

### Field rules

- `type`, `title`, `slug`, `created`, `updated` are **required on every page**.
- `audience` defaults to `department` for dept-shared content; `personal` for per-person subtree pages; `org` or `ceo-only` for restricted-distribution synthesis.
- `departments` is required for any page tied to operational work. Omit for universal `concept` pages with no organizational locus.
- `countries` is required for pages with geographic specificity. Omit when truly geo-agnostic.
- `status` is required for `project`, `decision`, `question`, `lesson`. Optional elsewhere.
- `owner` is required for `project`, `decision`, `question`. Use the entity slug, not the bare first name — this makes the field a clean entity edge.
- `decided_by` is required for `decision` pages. The entity slug of whoever made the call. Distinct from `owner` (who carries the decision forward).
- `captured_by` is optional but encouraged. The entity slug of whoever's contribution or ingest pass produced the page. Useful provenance when a page comes from a personal-vault import or a meeting transcript pass (`captured_by: claude` for fully-automated ingest).
- `confidence` is required for `vendor`, `pulse`, `brief`.
- `sensitivity` is set on per-person source pages by the Phase 5 enrichment subagent. `self` and `confidential` items are routed to `people/<slug>/private/` by the Phase 6 applier.
- `sources` lists the slugs (not paths) of items that informed the page. Update when new sources reinforce or contradict the page.
- `related` lists vault page slugs (any folder) for explicit cross-linking. **Plain slugs only in YAML** — no `wikilink` syntax (brackets break the parser). Use Obsidian-style `wikilinks` in the body too — both are useful.

### Department vocabulary (locked)

`ai-office`, `it-ops`, `office-of-ceo`, `hr`, `2026-06-09-finance-payroll-budget-control-cayman-treasury`, `marketing`, `engineering`, `training`, `iso`, `pm`.

Do not invent new departments without proposing an addition first (file as a `questions/` page; the programme owner — Michael Bruck — approves changes).

**The `departments:` frontmatter values match `entities/departments/` slugs.** A page with `departments: [marketing, ai-office]` is asserting it's relevant to those two departments; the same slugs are the filenames of the entity pages. This means `[[marketing]]` resolves cleanly to the entity page, and the frontmatter tag and the entity link share the same vocabulary. When new departments are added to the locked list, also create the corresponding `entities/departments/<slug>.md` page in the same change.

### Country vocabulary (expandable)

ISO 3166-1 alpha-2 codes. Lowercase. Currently in scope: `sg` (Singapore — opened 2026 W19), `gb` (UK — opened 2026 W20). Add others as Janus opens new offices.

### Frontmatter as multi-graph encoding

The frontmatter fields collectively encode this vault as a **four-graph structure** over its pages. This isn't decorative — it's the same four-dimensional decomposition the agent-memory community converged on in mid-May 2026. Making the framing explicit here buys cross-domain legibility and lets downstream tooling (schema linters, query helpers, federation cross-references) target this four-axis vocabulary as first-class operations.

| Edge type | Frontmatter encoding | Body encoding | Example query it answers |
|---|---|---|---|
| **Entity** | `departments`, `owner`, `decided_by`, `captured_by`; `related` when the target is a person / department / vendor / client | `person` / `department` / `vendor` wikilinks | "Every decision Bonaventure Wong has touched." |
| **Semantic** | `related` when the target is a concept / brief / project | `concept` wikilinks; `## Adjacent concepts` sections; `## Related` footers | "What do we know about <topic>?" |
| **Temporal** | `created`, `updated`; date-prefixed slugs for `decision` / `lesson` / `pulse` | Dated body claims ("As of 2026-05-13, …") | "What changed between April and May?" |
| **Causal** | `sources` (precedent pages); chains of decision / lesson links via `related` | `## Why` / `## Evidence` sections; explicit "supersedes" prose; decision-record templates | "Why did we reject <vendor>?" |

The four dimensions are **orthogonal** — a single page contributes to multiple graphs simultaneously. A decision page has temporal edges (date prefix, `created`, `updated`), entity edges (`decided_by`, body wikilinks), semantic edges (`related` to other relevant decisions), and causal edges (`sources:` pointing at the meeting / brief / signal where the call originated).

**Practical guidance for LLM-side curation.** When updating a page, ask which edges the new content adds or strengthens, not just "what content goes in the body." If a decision is being filed, make sure `decided_by`, `sources` (causal predecessor), and `related` (semantic and entity neighbours) are all populated — content alone without edges produces orphan pages even when the prose is good. When ingesting a meeting transcript, the edges to spend effort on are causal (which decisions did this meeting produce) and entity (who was in the room).

---

## 5. Workflows

There are four operations: **Ingest**, **Query**, **Lint**, and **Index**. The index is rebuilt automatically at every sync (§5.4); nobody edits it.

### Git-awareness across every workflow

Every workflow below runs against a git working tree (see §1 "Substrate"). The standing rule:

- **Begin every operation with `git pull` (or its Obsidian Git plugin equivalent).** Ensures the working tree is current before any read or write. Stale local state is the most common cause of merge conflicts and stale-claim regressions.
- **End every write-producing operation with `git add . && git commit -m "<concise message>" && git push`.** Ingest, lint, and "filed-back" queries all produce writes; query that only reads doesn't. Commit message convention: same shape as the log entry header — e.g. `ingest | 2026-05-13-strategy-meeting | meeting`, `lint | 2026-05-13`, `schema-update | CLAUDE.md v1.4`. The git log becomes a per-operation index that complements the narrative log.
- **One logical change per commit.** Batch ingests are one commit; multi-file lint fixes that share a theme are one commit; unrelated edits that happen to be in the same session are separate commits.
- **Don't `git reset` or rewrite history.** The git log is part of the audit trail — superseded decisions, dead-end migrations, and lint-fix passes all stay on the record.

The Obsidian Git plugin executes pull/commit/push automatically while the vault is open. The twice-daily auto-sync (12:00 + 17:00 local) is a catch-up safety net. If running operations by hand or via a different surface (raw shell, Claude Code), do them explicitly.

### 5.1 Ingest

**Trigger:** anything appearing in `inbox/`. Curator drops sources there manually (clipped articles, PDFs, URL files, transcripts), or scheduled jobs deposit candidates there. The `/janus-brain` skill also writes per-person captures directly into `people/<slug>/sources/` and `sources/meetings/`.

#### The flow

1. **Detect** the new file in `inbox/`. Identify type from extension/content (article markdown, PDF, transcript, Linear export, Notion export, Slack thread, Monday task).
2. **Normalize and file the source.** Move it to the appropriate `sources/<subfolder>/` with the correct kebab-case name per §3. Download embedded images locally where applicable.
3. **Read it fully.**
4. **Identify vault impact.** Which entities, concepts, decisions, projects, briefs are referenced or affected.
5. **Update the vault directly** for low-stakes updates (see below).
6. **Escalate high-stakes actions** to a `questions/` page rather than acting unilaterally (see below).
7. **Move the original** from `inbox/` to `inbox/.processed/<YYYY-MM>/` for audit. Never delete.
8. **Append one entry to `log.md`** detailing what happened.
9. **No index edit.** The next sync puts a new, renamed or deleted page into the index (§5.4); link the page to its subjects in `related:` so it is filed under them.
10. **Increment the ingest counter** (counted off `log.md`; lint trigger fires at 10).

#### Low-stakes vs. high-stakes (the trust line)

**Low-stakes — write directly:**
- Updating an existing entity/concept/project page with new factual content from the source.
- Adding a new `pulse/` entry (always atomic, always reversible).
- Adding source slugs to a page's `sources:` frontmatter.
- Adding `wikilinks` between existing pages.
- Creating a new source file in `sources/` or under `people/<slug>/sources/`.

**High-stakes — file a `questions/` page for Bonaventure Wong's review before acting:**
- Creating a new entity page (vendor, person, client) — name collision risk, duplication risk.
- Creating a new concept page when a similarly-named one might exist.
- Merging, renaming, or deleting any existing page.
- Removing or contradicting an existing claim that's load-bearing on another page.
- Anything where confidence is `low` or `rumor` and the change is durable.

The escalation page is named `questions/ingest-YYYY-MM-DD-HHMM-<slug>.md` with the proposed action, the reasoning, and the alternative interpretations. Curator resolves these in batches.

#### Logging format

```
## [YYYY-MM-DD HH:MM] ingest | <source slug> | <source type>
- filed source: sources/<subfolder>/<slug>.md
- updated: <list of vault pages modified>
- created: <list of vault pages created>
- escalated: <list of questions/ pages created, if any>
- notes: <one line>
```

**Batch ingests** are permitted when many sources arrive together as a clear unit of work. Use one log entry with header `## [YYYY-MM-DD HH:MM] batch-ingest | <description> | N items`.

#### Per-source ingest rules

**Articles (`sources/articles/`)** — clipped web articles, blog posts, and research papers (including Arxiv PDFs).
- *Going-forward intake:* Obsidian Web Clipper writes markdown directly to `inbox/`. iOS share sheet for mobile.
- Treat as high-signal (curator selected it).
- Likely outputs: 1 brief or pulse update, 1-3 concept updates, 0-2 vendor updates, 0-1 new question.
- Always download embedded images locally.

*PDFs and research papers* — same pipeline, different ingest detail:
- PDF lands in `inbox/<paper-name>.pdf`.
- Read the PDF natively (chunked for long ones).
- Write a cleaned markdown version to `sources/articles/<paper-slug>.md` with frontmatter (title, authors, Arxiv ID if applicable, abstract, sections preserved as fidelity allows).
- Move the original PDF to `sources/articles/<paper-slug>.pdf` so the binary stays alongside its markdown twin. Markdown is the indexable layer; PDF is the source of truth for figures, tables, equations.

**Meetings (per-person `meetings/`, dept-shared stubs in `sources/meetings/`)** — Fireflies transcripts.
- **Use the raw transcript only.** Ignore Fireflies' own summary (low signal, often misses nuance).
- **Skip recurring 1:1s and team standups by default.** The `/standup` skill handles standups separately.
- **Manual override:** if curator flags a transcript as `force-ingest`, process it normally.
- Likely outputs: 1-3 decisions, 0-2 lessons, vendor entity updates if vendors discussed, project hub updates.
- Extract action items as candidates for the dept's task tracker — flag them in the log entry, do not create tickets from the vault ingest.
- **Attribution discipline — Fireflies speaker labels are NOT a reliable source of who-said-what.** Two systematic failure modes mean a Fireflies transcript's `**Person Name**` prefix should be treated as a hint, not a fact:
  - **Shared-mic / shared-account artefact.** When multiple people are physically on one side of a Google Meets call (typical: multiple teammates sharing a microphone in a meeting room), Fireflies attributes every utterance to whichever named user is logged into the calling account.
  - **Untagged-speaker artefact.** Live (in-person) recordings rely on participants being tagged in the transcript post-meeting via Fireflies' UI. Many attendees never do this — the result is "Speaker 1 / Speaker 2 / Unknown Speaker" labels with no reliable mapping back to a real person.
- **Rule for ingest:** when filing a meeting source and creating downstream decision / lesson / project / brief pages from it, **do not attribute a claim, quote, decision, or opinion to a named person unless attribution is confirmed by at least one of**:
  - The user (curator or another teammate) explicitly stating who said something during the ingest conversation.
  - A non-Fireflies corroborating source (Slack thread, Notion log, calendar entry, email).
  - A `decided_by:` / `captured_by:` frontmatter field already populated in a pre-existing source.
  - Internal consistency: the substance of the claim could only have come from a specific named role — and even then, hedge.
- **When attribution can't be confirmed:**
  - In the decision / lesson / brief body, attribute to a group ("Office of CEO leadership", "the team", "the participants") or to a meeting ("the 2026-05-18 call") rather than to a named person.
  - In frontmatter, leave `decided_by:` blank or set to the meeting slug rather than guess at an individual.
  - Inline, prefer "as raised in the meeting" / "the group concluded" / "[unattributed in transcript]" over a confident `**Name**` echo.
- **What this does NOT mean:** the vault shouldn't strip attribution wholesale. When the user confirms ("yes, X said that") or a Slack / Notion log records the same point with named provenance, attribution is captured normally — including the entity edge in frontmatter. The rule is about *confidence threshold*, not about avoiding attribution.
- **Logging:** when an ingest deliberately suppresses an attribution because the transcript is the only source, note it in the `log.md` entry — `notes: attribution to <name> in transcript not confirmed; recorded as group decision`.

**Linear (`sources/linear/`)** — primarily issues with substantive resolution narrative; selectively project tickets.
- Filter: closed in the last N days AND has a resolution comment OR is labelled architecture/decision/post-mortem.
- Likely outputs: vendor entity updates, decision records (when resolution explains the *why*), project hub updates.
- Skip routine bug fixes and process tickets unless they reveal a lesson.

**Notion (`sources/notion/`)** — long-form documents and structured page databases.
- Filter: pages updated in the last N days in scoped workspaces (the dept's primary workspace, project pages tied to active dept work).
- Likely outputs: decision records, project hub updates, occasional process page updates.
- Notion's structured pages (databases) often map to entity pages — extract carefully.

**Slack (`sources/slack/`)** — bookmarked threads only.
- Treat as high-signal (someone bookmarked it).
- Pull whole-thread context, not just the bookmarked message.
- Likely outputs: decisions (Slack is where many real decisions actually happen), pulse entries (industry news shared in channels), entity updates.

**Monday (`sources/monday/`)** — execution surface for tasks, projects, action tracking.
- Filter: completed tasks with substantive notes; tasks on research-flagged boards.
- Likely outputs: project hub updates, lesson records when a task uncovers a runbook gap, occasional decision records.

### 5.2 Query

Trigger: someone asks a question against the vault.

1. **Search first:** `python3 ~/.claude/skills/janus-brain/scripts/vault-search.py "your words"` ranks every page with a snippet (`--type decision|question|meeting|…`, `--since YYYY-MM-DD`). Search again with other wordings and names. For a full answer that shows what changed over time, use `/janus-brain ask "your question"`.
2. Read the pages the results point to, and the pages they link through `related:` and `sources:`. For a broad question ("what do we know about …"), browse the subject or business area from `index.md`.
3. If the question spans the vault, pull all relevant entities/concepts/briefs. Use grep on frontmatter (`grep -l "departments:.*office-of-ceo"`, `grep -l "countries:.*sg"`, etc.) for tag-based slicing.
4. Synthesize the answer. Cite vault page slugs where claims come from.
5. **Offer to file the answer back as a brief or update.** If accepted, write it directly (low-stakes) or escalate (high-stakes) per §5.1.
6. Append to `log.md`:
   ```
   ## [YYYY-MM-DD HH:MM] query | <one-line question>
   - pages read: <count>
   - filed back: yes/no (target)
   ```

### 5.3 Lint

**Trigger: automatic suggestion after 10 ingests since last lint, or on-demand any time.**

Track ingest count by counting `^## \[.*\] ingest` lines in `log.md` after the most recent `lint` line. When the count hits 10, surface a lint suggestion at the start of the next session.

Lint pass checks:
1. **Contradictions** — pages that disagree on facts. Flag pairs.
2. **Stale claims** — pages whose `updated` field is older than the most recent source about that topic. Flag for refresh.
3. **Orphan pages** — pages with no `related` references and no inbound `wikilinks`. Decide: keep, link, or archive.
4. **Missing pages** — concepts/entities/people mentioned across multiple pages but lacking their own page. Propose creation (as `questions/` escalations).
5. **Broken references** — `related:` slugs and `wikilinks` that point to non-existent files.
6. **Frontmatter compliance** — pages missing required fields per type.
7. **Question aging** — questions older than 30 days that have accumulated 3+ supporting sources are candidates for promotion to brief.
8. **Unresolved escalations** — `questions/ingest-*.md` pages older than 14 days waiting on the curator.
9. **Deprecated paths** — any writes to `entities/internal/`, `entities/external/`, `entities/vendors/`. Warn-only.

Output a lint report to a single page named `pulse/YYYY-MM-DD-lint.md` (lint reports live in pulse — they're dated observations about the vault) with sections per check above and proposed remediation for each finding.

### 5.4 Index (generated)

<!-- janus-brain:index-section -->
The index is rebuilt by janus-brain from the pages at every sync, on the department's writer machine. New, renamed, merged and deleted pages appear in it (or leave it) by themselves. Nobody edits it by hand.

- **`index.md`**, the front page: how to ask and search, the business areas with their counts, every page type, the pages not yet linked to any subject, and what changed in the last 14 days. The only hand-edited part is the curator's block between `<!-- curator -->` and `<!-- /curator -->`.
- **`index/areas/`**: one page per business area (products, clients, operations, people, vendors and tools, …) listing its subjects.
- **`index/topics/`**: one page per active subject (project, vendor, client, concept, process, department, country) with everything linked to it, newest first, and its decisions as a dated timeline that marks the newest one.
- **`index/types/`**: every page of each type (decisions, questions, meetings, lessons, …), newest first, split by month when large.
- **`index/unfiled/`**: pages linked to no subject yet, with suggested subjects; linking them files them.

**How a new page gets into the index.** Write the page with its frontmatter (`type`, `title`, `summary`, dates, `status`) and link it to its subjects in `related:` (for example `related: [assessify, hostinger]`). At the next sync it is listed under each of those subjects, in its area and in its type list, and shows under "Changed in the last 14 days". Which area a project or concept belongs to is set in `config/index-areas.md`: move its line to move it. Stubs, superseded pages and private or confidential pages are left out.

**Finding things.** Search first (`python3 ~/.claude/skills/janus-brain/scripts/vault-search.py`, or `/janus-brain ask`), then browse from `index.md`. Record what you changed in your own `log/<you>.md`, never in `index.md`.
<!-- /janus-brain:index-section -->

---

## 6. Tone and style for LLM-written pages

- **Terse and concrete.** Prose over bullets unless the content is genuinely a list.
- **Date claims.** "As of 2026-05-06, …". Anything that could go stale gets a date.
- **Cite sources.** Reference source slugs in `sources:` frontmatter and inline where load-bearing: "Per `karpathy-llm-wiki`, …".
- **Cross-link liberally.** Use `wikilinks` for any vault entity, concept, project, decision mentioned. Cross-references are half the value of the vault.
- **Use slug form for `wikilinks`.** Always link to the kebab-case slug (`llm-wiki`), optionally with a display alias (`llm-wiki`) when capitalisation matters in prose. Never use the title form alone (`llm-wiki`) — it relies on Obsidian's title-matching heuristics and is harder to grep.
- **In `related:` frontmatter, use plain slugs.** Never `wikilink` syntax inside the YAML list — the brackets break the parser. Correct: `related: [fireflies, llm-wiki, standup]`. Incorrect: `related: [[fireflies]], llm-wiki`.
- **Hedge appropriately.** Use `confidence` frontmatter and inline hedges ("likely", "reportedly", "unconfirmed") for vendor/pulse claims.
- **Don't paraphrase to fill space.** A 3-sentence vendor page is fine if 3 sentences is what's known.
- **Never quote sources at length.** Summarize. Brief direct quotes (under 15 words) only when wording matters.

### Briefs are the strategic-aha shape, not the industry-summary shape

A brief is *not* a neutral synthesis of external sources. It's the answer to **"so what — why does this aggregated signal matter to Office of CEO's bets?"** Industry analysis is the supporting evidence; the strategic implication is the headline.

**Required brief structure:**

1. **Title** — name the strategic angle, not the industry topic. Compare:
   - Weak (industry-shape): "The post-RAG agent data stack"
   - Strong (aha-shape): "Post-RAG agent data stack — why compilation-stage knowledge is the LLM Wiki bet"
2. **Opening paragraph (the lede)** — state the strategic implication for Office of CEO in 2–4 sentences. This is what shows up as the page's "summary" in dashboards and indexes, so it has to land the so-what without supporting paragraphs.
3. **"Why this matters to Office of CEO" section** — expand the implication. What bet does this signal support, challenge, or motivate? What changes operationally as a result? Cross-link to the relevant project / decision pages.
4. **Industry analysis** — the synthesis of external sources, framed as evidence backing the implication. Use the standard "what changed", "what to watch for", "open questions" structure.
5. **Cross-references** — to sibling briefs (a brief rarely stands alone — it usually pairs with another aha), to the projects / decisions it informs, and to the source slugs in `sources:`.

**Domain generalisability of the brief shape:**

The AIO vault's briefs surface ahas behind *AI Office bets* (e.g., the Janus Prime Radiant strategic direction). A Marketing vault's briefs surface ahas behind *brand / positioning / messaging bets*. An HR vault's briefs surface ahas behind *talent / culture bets*. A Finance vault's briefs surface ahas behind *capital / treasury / multi-entity bets*. The shape is the same; only the entity vocabulary and the bets being supported differ.

This is what makes the vault *compounding*: each brief connects external signals to Office of CEO's specific bets, so the body of briefs over time documents the evolving strategy — not just "what's happening in the world" but "what's happening, and what we're choosing to do about it."

A neutral industry summary belongs in `concepts/` or `pulse/` instead. A brief earns the name only if it lands a strategic implication.

---

## 7. Privacy

The dept vault is push-shared with the whole Office of CEO department. Anything checked in is visible to every teammate.

Anything classified `self` or `confidential` (or `dept` with sensitivity confidence < 0.7) **must** live in `people/<slug>/private/` (gitignored) — NEVER at the vault root and NEVER in `people/<slug>/sources/` or `sources/meetings/`. The `/janus-brain` Phase 6 applier routes these automatically based on the enrichment subagent's classification.

If you author a file by hand that should stay private, name it `*.confidential.md` (matched by `.gitignore`) or place it under `people/<your-slug>/private/`.

The `.review-queue.md` per person captures low-confidence routing decisions for human triage; it is also gitignored.

---

## 8. Reference

- `/janus-brain` skill — `~/.claude/skills/janus-brain/SKILL.md`
- REWRITE-SPEC.md (2026-05-14) — single-vault architecture spec, in the `janus-brain-bootstrap` repo
- Per-person CLAUDE.md template — `~/.claude/skills/janus-brain/templates/personal-claude-md.md`
- Department vocabulary + roster — `~/.claude/skills/janus-brain/config/departments.yaml`
- Programme owner: Michael Bruck (Head of AI Office)
- This dept's curator: Bonaventure Wong (`bonaventure-wong`)

---

## 9. Things this document does not yet cover

- Publishing to Notion / team sharing surfaces beyond the vault itself.
- Schema for `pulse/` filtering — what counts as vault-worthy industry news vs. noise.
- The exact mechanics of cross-dept federation once the CEO-tier brain ships.
- Multi-tenant client work (currently `entities/clients/` is one folder; revisit if scope grows).

When these become live questions, propose edits to this file.
