---
type: source
source_type: laptop
title: README
slug: readme
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.95
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\README.md'
original_size: 10479
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Canonical README for janus-brain-bootstrap — public repo doc by convention; no credentials or secrets present."
---
> **Related:** [[janus-brain]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# README

_Extracted from `Documents/janus-brain-bootstrap/README.md` on 2026-06-05._

# janus-brain-bootstrap

Installer + source for the **`/janus-brain`** Claude Code skill — the single-vault Prime Radiant onboarding pipeline for Janus employees.

## v2.0 quickstart (autopilot)

```bash
# 1. one-time install
~/Documents/janus-brain-bootstrap/install.sh

# 2. in Claude Desktop (Code or Cowork tab):
/janus-brain
```

That's it. The skill runs Phases 0 → 2 + commits + pushes in ~5 minutes, then writes an enrollment queue to `<vault>/.state/enrollment-queue.jsonl`. The rest of your laptop / Obsidian / Fireflies content fills in gradually over the next 7–14 days via the twice-daily auto-sync (12:00 + 17:00 LOCAL).

- Pre-consent config: `~/.config/janus-brain/autopilot.yaml` (auto-created on first run).
- Monitor drain: `python3 ~/.claude/skills/janus-brain/scripts/queue-status.py --vault ~/janus/prime-radiant`
- Flip back to v1.4 interactive behavior: set `autopilot: false` in the config.

See `SKILL.md` AUTOPILOT MODE for the full list of suppressed prompts and per-mode token budgets.

---

> **2026-05-14 architecture rewrite.** This skill now follows the **single-vault model** described in [`REWRITE-SPEC.md`](REWRITE-SPEC.md). One GitHub repo per department; every employee in that dept clones it as their single Obsidian vault and contributes to it. The earlier two-vault model (private personal repo + sibling dept repo + federation) has been retired. See also [HANDOVER.md §15](HANDOVER.md).

---

## 60-second mental model

- **Substrate:** Git on GitHub under the `Janusd-io` org.
- **One repo per department:** `Janusd-io/janus-prime-radiant-<dept>` (e.g. `…-ai-office`, `…-marketing`, `…-iso`).
- **Every employee in the dept clones that repo once** to `~/janus/prime-radiant/` on macOS or `%USERPROFILE%\janus\prime-radiant\` on Windows — that's their Obsidian vault.
- **Per-person content** lives inside the shared vault at `people/<person-slug>/` with subfolders `sources/`, `meetings/`, `private/`.
- **Dept-shared content** (decisions, projects, processes, vendors, concepts, top-level people-stubs) lives at the vault root.
- **`private/` and `.review-queue.md` are gitignored** — they never reach GitHub. The Phase 5 enrichment subagent classifies each source as `dept` | `self` | `confidential`; private items are routed there automatically.
- **Sync** runs continuously via the Obsidian Git community plugin (auto-pull + auto-commit-and-push every 5 min). No cron.

```text
~/janus/prime-radiant/                          ← single clone of dept repo
├── decisions/                                  ← dept-shared
├── projects/
├── processes/
├── vendors/
├── concepts/
├── people/
│   ├── <other-teammates>.md                   ← stubs for non-vault-owner people
│   └── <your-slug>/
│       ├── .config.yaml                       ← task_tracker, primary_dept, …
│       ├── CLAUDE.md                          ← per-person rulebook
│       ├── self.md
│       ├── sources/                           ← dept-visible
│       ├── meetings/                          ← dept-visible (notes + sibling transcripts)
│       ├── private/                           ← gitignored
│       └── .review-queue.md                   ← gitignored; low-confidence items
└── .gitignore                                  ← from templates/dept-gitignore
```

## What `/janus-brain` does

| Phase | Action |
| --- | --- |
| **0. Pre-flight** | Tools, MCP connectors, vault-root path hygiene |
| **1. Identity + task tracker** | Detect git user, look up in `departments.yaml`, ask which task tracker (Linear / Monday / Asana / Notion tasks / none / other) |
| **2. Bootstrap + scaffold** | `bootstrap-dept-vault.sh` clones (or creates an empty private repo and builds the bundled scaffold) the dept repo as the single vault; `scaffold-person-subtree.sh` creates `people/<slug>/` |
| **3. Source pulls** | Other local Obsidian vaults → `people/<slug>/sources/obsidian/<vault-name>/`; Fireflies meetings → `people/<slug>/meetings/` (note links to Fireflies for transcript) |
| **3.5. Meeting parser** | One subagent per meeting, parallel. Produces standup-schema digest (Summary · Decisions · Action items · 🎯 This week · 🏔️ Long horizon · Findings · Open questions · Blockers · Tool mentions · Topics · Related). Action items rendered per the user's `task_tracker`. Raw transcripts stay in Fireflies; meeting notes link back to Fireflies. |
| **4. Laptop walk** | Manifest of in-scope files |
| **4.5. Content extraction** | pdftotext / pandoc / pandas / tesseract → markdown |
| **5. Enrichment + sensitivity** | Parallel subagents enrich + classify each source as `dept` / `self` / `confidential` (with confidence) |
| **6. Apply + route** | Decisions / projects / concepts to vault root; sensitive items moved to `people/<slug>/private/`; low-confidence logged to `.review-queue.md` |
| **7. Lint + report** | Vault health check, last-run reports, blocker gate |
| **7.5. Evolution loop** | Finds answerable open questions, orphan pages, weak sources, empty stubs, and decision link gaps |
| **8. Commit + push** | `git add && commit && push` from the single vault to the dept repo. **No federation.** |

## Multi-agent architecture

`/janus-brain` runs as a bounded multi-agent system:

`orchestrator → specialist agents → JSON manifests → deterministic appliers → lint/health gate → commit/push`

Specialist contracts live in `skills/janus-brain/agents/`. Each background
fire writes durable history to `.state/agent-ledger.jsonl`, so catch-up after a
sleeping/offline laptop is based on vault state, not chat memory.

## Action item formatting

The user's task tracker (asked in Phase 1, stored in `people/<slug>/.config.yaml`) drives how action items render:

| Tracker | Output |
| --- | --- |
| `linear` | `- [ ] @assignee text (due: X) — file in Linear AIP` |
| `monday` | `- [ ] @assignee text (due: X) — Monday` |
| `asana` / `notion` / `none` / `other` | `- [ ] @assignee text (due: X)` (plain checkbox; native syntax for Asana/Notion is a v2 TODO) |

## Sensitivity routing

Every source that lands in the vault carries `sensitivity` and `sensitivity_confidence` in frontmatter. The applier moves anything classified `self` or `confidential` — or `dept` below 0.7 confidence — to `people/<slug>/private/`. Items below 0.7 confidence are also appended to `people/<slug>/.review-queue.md` so the user can confirm or promote them.

## Install

The installer checks the local toolchain first. On macOS it installs Homebrew if needed, then `python@3.12`, `gh`, and `pandoc`. On Windows it uses `winget` for Git, GitHub CLI, Python 3.12, Pandoc, and Tesseract where available. Both installers install and verify `pandas`/`openpyxl` for spreadsheet extraction. If GitHub CLI is not signed in, the installer starts `gh auth login --web`; choose GitHub.com, HTTPS, and browser login.

macOS:
```bash
gh repo clone Janusd-io/janus-brain-bootstrap ~/Documents/janus-brain-bootstrap
~/Documents/janus-brain-bootstrap/install.sh
# Restart Claude Desktop
# Type /janus-brain in the Code or Cowork tab
```

Windows PowerShell:
```powershell
gh repo clone Janusd-io/janus-brain-bootstrap "$env:USERPROFILE\Documents\janus-brain-bootstrap"
& "$env:USERPROFILE\Documents\janus-brain-bootstrap\install.ps1"
# Restart Claude Desktop
# Type /janus-brain in the Code or Cowork tab
```

Verify: macOS `./install.sh --check`; Windows `.\install.ps1 -Check`. Uninstall keeps the vault.

## Subcommands

| Command | Purpose |
| --- | --- |
| `/janus-brain` | First-run autopilot (all 8 phases) |
| `/janus-brain sync` | Pull yesterday's Obsidian + Fireflies, re-enrich new laptop files, push |
| `/janus-brain status` | Health check (vault size, last sync, review-queue length) |
| `/janus-brain exclude <pattern>` | Add a pattern to the privacy filter |
| `/janus-brain reset` | Wipe local state metadata (keeps the vault) |

## Repository layout

```text
janus-brain-bootstrap/
├── README.md                        ← this file
├── ENROLLMENT.md                    ← step-by-step user-facing flow
├── REWRITE-SPEC.md                  ← 2026-05-14 architecture spec (authoritative)
├── HANDOVER.md                      ← programme context, including the rewrite
├── install.sh                       ← installer / --check / --uninstall / --install-auto-sync
└── skills/janus-brain/
    ├── SKILL.md                     ← orchestration (read by Claude Desktop)
    ├── config/departments.yaml      ← locked dept vocab + person roster
    ├── prompts/
    │   ├── meeting-parser-subagent.md
    │   └── enrichment-subagent.md
    ├── scripts/
    │   ├── bootstrap-dept-vault.sh        ← clone or create + locally scaffold the dept repo
    │   ├── scaffold-person-subtree.sh     ← create people/<slug>/ subtree (new)
    │   ├── apply-meeting-digests.py       ← deterministic applier (transcript-sibling files)
    │   ├── fetch-fireflies.py
    │   ├── walk-and-filter.py
    │   ├── extract-content.py / .sh
    │   ├── lint-vault.py / .sh
    │   └── headless-sync.sh + auto-sync.sh fallback + plist template
    └── templates/
        ├── personal-claude-md.md          ← lands as people/<slug>/CLAUDE.md
        ├── personal-self-page.md          ← lands as people/<slug>/self.md
        ├── meeting-source.md
        ├── dept-gitignore                 ← new; keeps people/*/private/ out of git
        └── decision.md / lesson.md / pulse.md / entity-*.md
```

## What was deleted in the 2026-05-14 rewrite

- `scripts/bootstrap-personal-vault.sh`
- `scripts/federate-to-department.sh` / `.py`
- `scripts/refresh-from-aio.sh`
- `scripts/write-sync-config.sh`
- All references to `~/.config/janus-brain/sync.conf`
- The `Janusd-io/janus-prime-radiant-personal-<slug>` repo family (existing instances should be archived)
- Federation-related subcommands (`/janus-brain federate`)

## Owner / contact

Jehad Altoutou — AI Operations Engineer · jehada@janusd.io. Programme owner: Michael Bruck.
