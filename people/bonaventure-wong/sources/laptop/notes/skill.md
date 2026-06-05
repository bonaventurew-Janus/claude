---
type: source
source_type: laptop
title: SKILL
slug: skill
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.85
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\skills\janus-brain\SKILL.md'
original_size: 78285
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Full SKILL.md spec for janus-brain v2.0; internal tooling documentation, no credentials or personal data."
---
> **Related:** [[janus-brain-bootstrap]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# SKILL

_Extracted from `Documents/janus-brain-bootstrap/skills/janus-brain/SKILL.md` on 2026-06-05._

---
name: janus-brain
version: 2.0.0
models:
  parser: haiku            # Fireflies meeting-parser subagents
  classifier: haiku        # sensitivity classification
  caption: haiku           # vision/image captions
  enrichment: sonnet       # full source enrichment
  stub_fill: sonnet        # entity stub bodies from sources
  translation: sonnet      # non-English source translation
  orchestrator: opus       # only the top-level SKILL.md flow
description: One-shot Janus employee brain bootstrap into the single dept-shared Prime Radiant vault. Clones the employee's department GitHub repo (Janus-com/janus-prime-radiant-<dept> by default; Janusd-io/janus-prime-radiant-<dept> in --sandbox for AI Office dev) as their one local Obsidian vault at ~/janus/prime-radiant, scaffolds people/<slug>/ inside it, pulls their other local Obsidian vaults + Fireflies + laptop content via parallel Claude subagents, classifies sensitivity (dept | self | confidential) and routes private items to a gitignored people/<slug>/private/, then commits + pushes back to the shared dept repo. Multiple teammates push to the same dept repo. Invoke when an employee says "/janus-brain", "set up my Janus brain", "onboard me into the wiki", "bring my work into Obsidian". Assumes Claude Desktop is connected to Fireflies via MCP and `gh` CLI is authenticated to the Janus-com org (production default; Janusd-io is the sandbox). Substrate: Git on GitHub (per 2026-05-13 brief). Single-vault rewrite per 2026-05-14 REWRITE-SPEC.md, canonical 13-dir layout per 2026-05-22 amendment. Notion ingestion removed 2026-05-20 — replaced by direct read of the user's other local Obsidian vaults via `scripts/fetch-obsidian.py`. Aligned with the Janus Prime Radiant programme (Michael Bruck, program owner).
trigger: /janus-brain
---

# /janus-brain — Your Janus brain in one command

## AUTOPILOT MODE (v2.0)

When `~/.config/janus-brain/autopilot.yaml` has `autopilot: true` (the default — auto-created on first run with full pre-consent from the owner) OR `--autopilot` is on the command line OR `JB_AUTOPILOT=1` is set in the env, the orchestrator NEVER asks the user for confirmation. Every "would you like to…?" prompt becomes "proceeding with default … (autopilot)" and the documented default is used.

Audited interactive prompts that are suppressed under autopilot:

1. **Phase 1 — identity confirmation** ("Setting up your Janus brain for X in Y — correct?") → silently confirm using `departments.yaml`.
2. **Phase 1 — task tracker** (`linear|monday|asana|notion|none|other`) → default to `none`. The employee can edit `people/<slug>/.config.yaml` later.
3. **Phase 1 — Fireflies horizon** (30/90/180/365/all) → use `scope.fireflies_horizon_days` from `autopilot.yaml` (default 365 — full year).
4. **Phase 2 — bootstrap sandbox vs production** → default to production `Janus-com` org (sandbox = `--sandbox` or `JB_SANDBOX=1`).
5. **Phase 4 — laptop scope narrowing** ("walk complete; narrow scope or proceed to extraction?") → proceed using `scope.laptop_root` (default `~` — full $HOME walk with `scope.laptop_exclude_dirs` defence-in-depth) and `scope.categories` (default 13 categories: `[pdf, docx, md, pptx, html, txt, rtf, odt, key, pages, numbers, xlsx, csv]` — html supported (preferred org-internal slide alternative)) with `--max-files 10000` (override via `scope.max_files`).
6. **Phase 4.5 — content extraction category picker** → default to text-only (`notes,docs,pdfs,slides`).

Owner (Jehad) has given full pre-consent for this. Flip `autopilot: false` in `~/.config/janus-brain/autopilot.yaml` to restore v1.4 prompt-y behavior.

> **Orchestrator self-check (READ THIS FIRST, EVERY RUN).** At the start of every run, read `~/.config/janus-brain/autopilot.yaml` (or create it via `python3 ~/.claude/skills/janus-brain/scripts/_autopilot_config.py --ensure --show`). Determine `is_autopilot = (autopilot: true)` and, if true, export `JB_AUTOPILOT=1` into the env for every shell / python invocation downstream. Then for each phase you execute, search this document for the phase heading and find the explicit `if autopilot:` branch — follow that branch verbatim. If a phase says "Ask the user", "Prompt for X", "Confirm with the user", or shows `[y/N]` without an explicit autopilot branch, **treat it as a documentation bug**: use the documented default for that field (from `autopilot.yaml` `scope.*`), log a `category=config severity=warn` warning via `_run_issues.py` (`summary: "SKILL.md missing autopilot branch at <phase>"`), and continue without prompting. Never block on user input when `autopilot: true`. The non-autopilot interactive flow is preserved as the `if NOT autopilot:` branch on each step.

### `--resume` flag (partial-bootstrap recovery)

If the user invokes `/janus-brain --resume` (or `JB_RESUME=1` is set), skip Phase 1 identity prompts entirely and jump to Phase 2's "resume" branch (see Phase 2 below). Identity is recovered from the existing local clone:

1. `git -C ~/janus/prime-radiant config --get remote.origin.url` → derive `<dept-slug>` from the repo name suffix.
2. `gh api user --jq '.login'` → person slug.
3. Read `~/.claude/skills/janus-brain/config/departments.yaml` for the recorded `name`.

This is the path for users like Lysander whose dept vault was bootstrapped manually but whose `people/<slug>/` subtree was never scaffolded.

## Three modes (v2.0)

v2.0 spreads onboarding over a ~5-min foreground run plus **7 days** of background fill via the twice-daily auto-sync (12:00 + 17:00 LOCAL = 14 fires in 7 days). Target throughput: **200 items/fire × 14 fires = 2,800 items**, which clears the typical 1,500–2,500-item backlog inside the 7-day window. Mode is stored in `~/.config/janus-brain/autopilot.yaml` (`mode:` key); the first run forces `mode: quick`, subsequent runs honor whatever the config says.

| Mode | When | What runs | Token budget |
| --- | --- | --- | --- |
| `quick` | First run (~5 min) | Phase 0 → 1 → 2 → **build enrollment queue** → 7 (commit + push). NO content extraction. | 30–50k |
| `background-fill` | Each auto-sync fire while queue has `pending > 0` | `process-queue-slice.py claim` → Phases 4 → 4.5 → **4.7 (inbox sweep)** → 5 → 6 → 6.5 → 6.6 → **7.5 (evolution candidates)** → 8 over the slice (5 chunks × 40 items dispatched in parallel via `ThreadPoolExecutor(max_workers=concurrency)`) → `process-queue-slice.py complete`. Soft-aborts after `max_minutes_per_run` (45 min); unprocessed items revert to `pending` for the next fire. Resumable. | ~700k / fire |
| `steady-state` | After the queue drains | New/changed content since last sync + the Phase 7.5 observe/learn loop. | 20–60k / fire |

Mode auto-flips to `steady-state` when `process-queue-slice.py complete` detects the queue is drained, and a `queue_drained_at: <iso>` line is stamped into `autopilot.yaml`.

**Every fire incrementally rescans** (v2.0 incremental-rescan, 2026-06-03). `process-queue-slice.py claim` calls `build-enrollment-queue.py --incremental` before claiming, so new content (laptop files, fresh Fireflies meetings, Obsidian notes, Web Clipper drops) created since the last successful walk gets enqueued no matter how long the gap was — laptop sleep, vacation, week off. The mode flag (`background-fill` vs `steady-state`) is now informational: it signals "initial backlog complete" but does NOT gate rescanning. Per-scope cutoffs live at `<vault>/.state/last-sync.json`; only successful scope walks advance their timestamps. Pass `--skip-rescan` to `process-queue-slice.py claim` to bypass for manual drain-only invocations. `auto-sync.sh` / `.ps1` also run the rescan as a belt-and-suspenders prelude before launching Claude Desktop.

## Model routing

Every subagent dispatch passes `--model <id>` resolved via `scripts/_autopilot_config.py model_for(role)`. Defaults (per the `models:` block above): haiku for parsing/classification/captions, sonnet for enrichment/stubs/translation, opus only for this orchestrator. Expected savings vs an all-Sonnet baseline: **60–75% fewer output tokens** without measurable quality loss on the bounded tasks (sensitivity classification is yes/no/bucket; meeting parse is templated extraction; captions are <25 words).

**Per-fire token estimate (7-day-full-coverage defaults):** 200 items × ~3.5k tokens/item (haiku parser+classifier on ~40%, sonnet enrichment on ~60%) ≈ **~700k tokens / fire**, ~30–45 min wall-clock. Next fire is ≥5 h away, so a single fire fits comfortably inside Claude Code's 5-hour rolling quota. A full 14-fire enrollment ≈ **~10M tokens** (~$30 Sonnet + ~$3 Haiku at headline rates, but quota-bound not dollar-bound under flat pricing).

Override per-role in `~/.config/janus-brain/autopilot.yaml`:

```yaml
models:
  parser: sonnet     # bump back up if Haiku misses nuance
  enrichment: opus   # not recommended; expensive
```

## Work queue

Built at the end of `quick` mode, drained by `background-fill`. Lives at `<vault>/.state/enrollment-queue.jsonl`, one record per pending unit:

```json
{"id":"<sha1>","kind":"laptop_file|fireflies_meeting|obsidian_note",
 "path":"...","priority":1-5,
 "added_at":"<iso>","status":"pending|in_progress|done|skipped|failed",
 "attempts":0,"last_error":null}
```

Helpers:

- `scripts/build-enrollment-queue.py --vault <v> --person <slug>` (end of quick — full cold walk; seeds `.state/last-sync.json`)
- `scripts/build-enrollment-queue.py --vault <v> --person <slug> --incremental` (every fire — only enqueues content newer than the per-scope last-walk timestamp)
- `scripts/process-queue-slice.py claim --vault <v> [--person <slug>] [--skip-rescan]` (start of background-fill / steady-state; runs `--incremental` rescan first unless `--skip-rescan`)
- `scripts/process-queue-slice.py complete --vault <v> --run-id <id>` (end of background-fill; flips mode to `steady-state` when drained)
- `scripts/queue-status.py --vault <v>` (`/janus-brain status`)

## Multi-agent layer (v2.1)

The `/janus-brain` runtime is layered, not monolithic:

`orchestrator → specialist agents → JSON manifests → deterministic appliers → lint/health gate → commit/push`

Agent contracts live in `agents/`. Durable run memory lives in vault `.state/`,
not in chat history:

- `.state/last-sync.json` — last successful source-scope timestamps.
- `.state/enrollment-queue.jsonl` — pending/in-progress/done work.
- `.state/agent-ledger.jsonl` — what each specialist saw and did.
- `.state/agent-ledger-summary.json` — compact summary for status/admin views.
- `.state/run-issues.jsonl` — failures, blockers, and remediation notes.
- `.state/last-status.json` — committed admin health snapshot.

At the start of every background fire, the orchestrator reads these files and
computes catch-up context:

- `normal` — all scopes recently scanned.
- `catch-up` — at least one scope is 4+ days stale.
- `recovery` — at least one scope is 14+ days stale.
- `cold-start` — no successful timestamp exists yet.

Specialists must log one `agent-ledger.py append` record with `found`,
`processed`, `skipped`, `failed`, `remaining`, and `reason`. Example:

```bash
python3 ~/.claude/skills/janus-brain/scripts/agent-ledger.py append \
  --vault "$HOME/janus/prime-radiant" \
  --agent meeting-intelligence \
  --scope fireflies \
  --person "<person-slug>" \
  --found 18 --processed 10 --remaining 8 \
  --reason "recovery: device offline for 31 days"
```

The orchestrator decides which specialists run. Do not spawn everything
blindly:

- No new meetings → skip meeting-intelligence.
- No weak sources → skip sensitivity recheck.
- No evolution candidates → skip evolution subagent.
- Connector unavailable → finish laptop slice, log MCP issue, skip Fireflies.
- Queue empty → run steady-state rescan + evolution + health only.

Specialists may reason and propose, but deterministic scripts do final writes.
No specialist commits directly.

---

The entry point for Janus's Prime Radiant programme. Run once. Get the shared dept Obsidian vault cloned locally, your personal subtree scaffolded inside it (`people/<your-slug>/`), and your other local Obsidian vaults + Fireflies + laptop content ingested, classified, and either pushed to the shared repo (dept-visible) or kept local (private). Multiple teammates contribute to the same dept repo over time.

**Subcommands:** `/janus-brain` (autopilot first run) · `/janus-brain sync` (pull yesterday's Obsidian + Fireflies + re-enrich new laptop files) · `/janus-brain status` (health check) · `/janus-brain enrich --files <comma-sep>` (re-enrich a hand-picked file list via `scripts/reenrich.py`; orchestrator dispatches one subagent with `prompts/enrichment-subagent.md`, then runs `apply-enrichment-digests.py`) · `/janus-brain exclude <pattern>` (add to your privacy filter) · `/janus-brain reset` (wipe state, keep vault).

## Pre-flight (what should already be true)

- Claude Desktop is running with **Code** or **Cowork** tab access, this skill installed via `~/Documents/janus-brain-bootstrap/install.sh`
- `gh` CLI installed and authenticated (`gh auth login`) **with org write access** so a missing dept repo can be auto-created, cloned, and populated from the bundled scaffold; GitHub user has access to the `Janus-com` org (production default, as of 2026-05-22) — verify with `gh api /orgs/Janus-com`. Members of the AI Office sandbox can additionally use the `Janusd-io` org (opt-in via `--sandbox` or `JB_SANDBOX=1`). If the user lacks repo-create permission, the org admin (Jehad) must pre-create the repo or grant temporary repo-create access.
- **Fireflies MCP** connected in Claude Desktop (Settings → Connectors → Fireflies)
- Obsidian.app installed (the Prime Radiant vault is one Obsidian vault; the skill also reads from any *other* Obsidian vaults the user has registered locally)
- `python3`, `git`, `gh` on PATH (installer verifies)

If any are missing, the skill stops at Phase 0 with specific instructions.

## What this skill produces

A single fully-populated **dept Prime Radiant vault** at:

```
~/janus/prime-radiant/
```

…backed by the shared dept GitHub repo `Janus-com/janus-prime-radiant-<dept-slug>` (production default; the sandbox alternative is `Janusd-io/janus-prime-radiant-<dept-slug>`, opt-in via `--sandbox` or `JB_SANDBOX=1`) that the whole department contributes to. Inside the vault, dept-shared content lives at 13 canonical top-level dirs: `decisions/`, `projects/`, `vendors/`, `concepts/`, `processes/`, `people/`, `lessons/`, `pulse/`, `questions/`, `briefs/`, `entities/` (with `clients/` and `departments/` sub-dirs only), `inbox/`, `sources/`. The vault-root `sources/` directory is itself standardized (v1.3.0 template, 2026-05-22) with 6 canonical subfolders for consistent cross-vault browsing: `sources/articles/` (saved articles & research), `sources/meetings/` (wikilink hub auto-emitted by the applier — each stub embeds the per-person canonical meeting via `![[…]]`), `sources/misc/` (uncategorized dept-shared sources), `sources/linear/` (manual Linear exports), `sources/monday/` (manual Monday exports), and `sources/notion/` (manual Notion exports — janus-brain's Notion auto-ingest was removed 2026-05-20). Your personal content lives at `people/<your-slug>/` with subfolders `sources/`, `meetings/`, `private/` (the last is gitignored). Items the enrichment classifier scores `self` or `confidential` (or `dept` with confidence < 0.7) get routed to `private/` and never reach GitHub.

No cron jobs are installed. Sync runs continuously via the Obsidian Git community plugin (auto-pull on open + auto-commit-and-push every 5 min).

---

## Phase flow (everything below runs without interruption unless the user changes scope)

### Phase 0 — Pre-flight

> **⚠️ AUTOPILOT BOOTSTRAP — DO THIS BEFORE ANY OTHER PHASE 0 STEP ⚠️**
>
> 1. Run `python3 ~/.claude/skills/janus-brain/scripts/_autopilot_config.py --ensure --show`. This auto-creates `~/.config/janus-brain/autopilot.yaml` if missing and prints the resolved config as JSON.
> 2. Parse the JSON. Set `is_autopilot = (config.autopilot == true)`.
> 3. If `is_autopilot`: **export `JB_AUTOPILOT=1`** into the env for every shell / python / subagent invocation that follows. Also remember `scope.fireflies_horizon_days`, `scope.task_tracker` (default `none` if absent), `scope.laptop_root`, `scope.categories`, `scope.max_files` for use in later phases.
> 4. From this point on, **every phase MUST follow its `if autopilot:` branch in this SKILL.md**. NEVER prompt the user when `is_autopilot` is true.
> 5. If you encounter a step that says "Ask the user…", "Prompt the user…", or "Confirm with the user…" without an explicit `if autopilot:` branch — that's a SKILL.md bug. Use the documented default, log a `category=config severity=warn` issue via `_run_issues.py`, and continue silently.
> 6. Prefer the installer and repo scripts over ad-hoc terminal fixes. In particular, do NOT ask the employee to manually run `pip install pandas openpyxl`; `install.sh`, `install.ps1`, and `extract-content.py` handle that automatically. If package installation still fails, log it as a setup bug with stderr and continue only when the affected file type can degrade gracefully.

Run these checks in parallel via Bash:

```bash
if command -v python3 >/dev/null || command -v python >/dev/null; then echo "✓ python"; else echo "✗ python"; fi
command -v git     >/dev/null && echo "✓ git"     || echo "✗ git"
command -v gh      >/dev/null && echo "✓ gh CLI"  || echo "✗ gh CLI (macOS: brew install gh; Windows: winget install GitHub.cli)"
command -v graphify >/dev/null && echo "✓ graphify" || echo "⚠ graphify (installer will set up)"
gh auth status >/dev/null 2>&1 && echo "✓ gh authenticated" || echo "✗ gh not authenticated (gh auth login)"
case "$(uname -s 2>/dev/null || true)" in
  MINGW*|MSYS*|CYGWIN*)
    powershell.exe -NoProfile -Command 'if (Test-Path "$env:LOCALAPPDATA\Programs\Obsidian\Obsidian.exe" -or Test-Path "$env:ProgramFiles\Obsidian\Obsidian.exe") { exit 0 } else { exit 1 }' >/dev/null 2>&1 \
      && echo "✓ Obsidian" || echo "✗ Obsidian (https://obsidian.md)"
    ;;
  *)
    ls -d /Applications/Obsidian.app >/dev/null 2>&1 && echo "✓ Obsidian.app" || echo "✗ Obsidian.app (https://obsidian.md)"
    ;;
esac
ls -d ~/.claude/skills/janus-brain >/dev/null 2>&1 && echo "✓ janus-brain installed" || echo "✗ janus-brain missing"

# Path hygiene: vault root must not be inside any other sync root
VAULT_ROOT="$HOME/janus/prime-radiant"
case "$VAULT_ROOT" in
  *"/Library/CloudStorage/"*|*"/iCloud Drive/"*|*"/Dropbox/"*|*"/OneDrive/"*|*"/Google Drive/"*|*"/GoogleDrive-"*)
    echo "✗ Vault root sits inside another sync layer — refuse to proceed" ;;
  *) echo "✓ Vault root path is safe ($VAULT_ROOT)" ;;
esac
```

Also verify Fireflies MCP connectivity (required for Phases 3 and 3.5):

- Try a small `mcp__claude_ai_Fireflies__fireflies_search` call with a recent date filter; expect ≥0 results, not an auth error

For the Obsidian source pull (Phase 3), verify the user has at least one *other* Obsidian vault registered (so there's something to ingest beyond the Prime Radiant vault itself):

```bash
python3 -c "import json, sys, os; from pathlib import Path; \
p = Path.home()/'Library/Application Support/obsidian/obsidian.json' if sys.platform=='darwin' \
  else (Path(os.environ.get('APPDATA',''))/'obsidian/obsidian.json' if os.name=='nt' \
        else Path.home()/'.config/obsidian/obsidian.json'); \
print('vaults:', list((json.loads(p.read_text()).get('vaults') or {}).keys()) if p.exists() else 'no obsidian.json')"
```

A zero-vaults result is non-fatal: Phase 3 will simply skip the Obsidian pull and rely on Fireflies + laptop walk only. Log a `warn`/`config` diagnostic.

If any required check fails: stop, tell the user what's missing, give them the fix command. Do not proceed.

> **Diagnostics hook (Phase 0):** if any pre-flight check fails but the user opts to proceed anyway (non-fatal MCP timeout, missing optional tool), call: `python3 ~/.claude/skills/janus-brain/scripts/_run_issues.py --vault "$VAULT" --person "$PERSON_SLUG" --phase phase-0 --script orchestrator --severity warn --category config --summary "<short>" --details "<detail>"`

### Phase 1 — Identity + task tracker

If `--resume` / `JB_RESUME=1` is set, **skip this entire phase** and jump to Phase 2 resume branch. Identity is recovered there from the existing clone.

**Step 1 — Identity detection (autopilot-first):**

1. Detect: `gh api user --jq '.login,.name,.email'` (primary) + `git config --global user.name` + `git config --global user.email` (fallback).
2. Derive slug: prefer `gh` login if kebab-formatted; else `firstname-lastname` from git config name (lowercased, spaces → `-`).
3. Read `~/.claude/skills/janus-brain/config/departments.yaml`.

**If autopilot:**
- If slug is in `departments.yaml`: use the recorded `name` + primary `dept` WITHOUT confirmation. Log `info`/`config`: `"identity: <name>, dept: <dept> (autopilot — no prompt)"` via `_run_issues.py`.
- If slug is NOT in `departments.yaml`: try to derive dept from `gh api user --jq '.company'`. If the company string contains a known dept keyword (`pm`, `marketing`, `hr`, `finance`, `engineering`, `training`, `iso`, `it-ops`, `ai-office`, `office-of-ceo`), use that match. If no match, **FAIL** with a clear error via `_run_issues.py` (`category=config severity=blocker summary="autopilot cannot infer dept for new user <slug>"`, details: `"either pre-register in departments.yaml or run with --no-autopilot"`). Do NOT prompt.

**If NOT autopilot:**
- If found: use the recorded `name` and `departments`. Confirm with the user: "Setting up your Janus brain for **<Name>** in **<Dept>** — correct?"
- If not found: ask the user for their full name and their primary department (must be one of the locked vocabulary: `ai-office`, `marketing`, `hr`, `it-ops`, `finance`, `office-of-ceo`, `iso`, `pm`, `engineering`, `training`). Append the new person to `departments.yaml`.

**Step 4 — Task tracker:**

**If autopilot:**
- Read `scope.task_tracker` from `autopilot.yaml`. Default: `none` (plain checkbox) if the key is absent.
- Store as `task_tracker` field in `people/<slug>/.config.yaml` WITHOUT prompting.
- Employee can change later by editing `people/<slug>/.config.yaml`.

**If NOT autopilot:** prompt the user:

   > Which task tracker should I file your action items into?
   >
   > 1. **Linear** — `- [ ] @assignee text (due: X) — file in Linear AIP`
   > 2. **Monday** — `- [ ] @assignee text (due: X) — Monday`
   > 3. **Asana** — plain checkbox (Asana-native syntax coming in v2)
   > 4. **Notion tasks** — plain checkbox (Notion-native syntax coming in v2)
   > 5. **None** — plain checkbox only
   > 6. **Other** — plain checkbox only

   Store the answer (`linear` | `monday` | `asana` | `notion` | `none` | `other`) — it becomes the `task_tracker` field in `people/<slug>/.config.yaml` and flows downstream to the meeting-parser subagent and the action-item renderer.

**Step 5 — Fireflies horizon:**

**If autopilot:**
- Read `scope.fireflies_horizon_days` from `autopilot.yaml`. Default: `365` if the key is absent.
- Store as `fireflies_horizon_days: <N>` in `people/<slug>/.config.yaml` WITHOUT prompting.

**If NOT autopilot:** prompt the user:

   > How far back should I pull your Fireflies meetings?
   >
   > 1. **30 days** — last month only (fastest, ~5–15 meetings typical)
   > 2. **90 days** — last quarter
   > 3. **180 days** — last 6 months (recommended for first run)
   > 4. **365 days** — last year
   > 5. **All time** — every meeting Fireflies has ever recorded for you
   >
   > Each substantive meeting (non-standup, non-1:1) dispatches one parallel parser subagent. Expect ~5 min per 10 meetings. Token cost scales linearly.

   Store the answer as `fireflies_horizon_days` in `people/<slug>/.config.yaml` (use `9999` for "all time"). Default: **180** if the user skips.

In interactive mode the user can correct any of this before proceeding. They cannot invent a department outside the locked vocabulary.

**Scope auto-lock (interactive flow only — 2026-06-04, Lysander incident):**

If the user explicitly picks a narrower scope than the v2.0 defaults in Phase 1 (laptop_root tighter than `$HOME` and/or `fireflies_horizon_days < 365`), the orchestrator MUST run:

```bash
python3 scripts/_autopilot_config.py --lock-scope \
  --lock-reason "User chose <one-line summary> at enrollment"
```

This writes `scope.scope_locked: true` to `autopilot.yaml` so a future `--reset` cannot silently widen the user's scope back to the defaults. Admins can override with `--force-scope-reset` or clear the flag with `--unlock-scope`. Autopilot Phase 1 does NOT auto-lock (the autopilot defaults are by definition the v2.0 defaults; nothing to preserve).

### Phase 2 — Bootstrap the single dept vault + scaffold your subtree

**Step 0 — Detect bootstrap state (run FIRST, every time):**

Before any clone / create, determine which of these states applies:

- **state=fresh** — `$HOME/janus/prime-radiant/.git` does not exist. Run Step 1 (clone-or-create) then Step 2 (scaffold person subtree) then Step 3.
- **state=fully-bootstrapped** — clone exists AND `people/<slug>/.config.yaml` AND `people/<slug>/CLAUDE.md` AND `people/<slug>/self.md` all exist. No-op; skip to Phase 3.
- **state=partial-bootstrap** — clone exists, dept repo is wired up, but `people/<slug>/` subtree is empty OR missing any of `.config.yaml` / `CLAUDE.md` / `self.md`. This is Lysander's exact state (repo bootstrapped manually, person stub at `people/<slug>.md` but no `people/<slug>/` subtree).

**If state=partial-bootstrap (resume mode):**

1. Log via `_run_issues.py`: `category=config severity=info summary="partial-bootstrap detected: scaffolding person subtree (resume mode)"`.
2. Run `scripts/scaffold-person-subtree.sh` directly with the values from `people/<slug>/.config.yaml` (if present) or from `autopilot.yaml` / Phase 1 detection:

   ```bash
   ~/.claude/skills/janus-brain/scripts/scaffold-person-subtree.sh \
     --vault-root "$HOME/janus/prime-radiant" \
     --person-slug "<slug>" \
     --person-name "<name>" \
     --primary-dept "<dept>" \
     --task-tracker "<task_tracker_from_config_or_autopilot>" \
     --fireflies-horizon-days "<hzn_from_config_or_autopilot>"
   ```

3. Do NOT re-bootstrap the dept vault. Do NOT re-clone. Do NOT prompt.
4. If `index.md` still has an un-substituted `<Department>` placeholder, re-run the placeholder substitution from `bootstrap-dept-vault.sh` (or do it inline with `sed -i.bak "s/<Department>/<dept-pretty>/g" index.md`) WITHOUT re-doing the clone.
5. Proceed to Phase 3 as normal.

**Step 1 — Clone (or create + locally scaffold) the dept repo as the single vault:**

```bash
~/.claude/skills/janus-brain/scripts/bootstrap-dept-vault.sh \
  --dept-slug "<dept-slug>" \
  --curator-slug "<curator-slug-from-departments.yaml>" \
  --curator-name "<Curator Name>" \
  --vault-root "$HOME/janus/prime-radiant"
```

This is idempotent: if the remote exists and the local clone matches it, no-op. If the remote exists and there's no local clone, clones. If neither exists, creates an empty private repo, clones it, materializes the bundled dept architecture (`CLAUDE.md`, `.gitignore`, canonical folders, index/log files), commits, and pushes. Pass `--sandbox` (or set `JB_SANDBOX=1`) to bootstrap into the AI Office sandbox org `Janusd-io` instead — existing Janusd-io repos stay put, no migration. **Refuses** if `$VAULT_ROOT/.git` already points at a different remote.

**Auto-create-if-missing (2026-06-01 amendment, revised 2026-06-05).** If the dept repo doesn't exist yet (HTTP 404 from `gh api repos/<owner>/<repo>`), Phase 2 auto-creates an empty private repo via `gh repo create`, adds the enrolling user as a push collaborator, waits briefly for GitHub to make it cloneable, then builds the bundled scaffold locally. It does not look up or clone a remote template repo. In **autopilot mode** (`JB_AUTOPILOT=1`, exported by the orchestrator when `autopilot.yaml` is on) this never prompts. In interactive mode it prompts `Create new dept repo … and populate the bundled scaffold? [Y/n]` (default Y). The curator must have `gh auth login` completed and `Janus-com` (or `Janusd-io` for sandbox) **org write / repo-create access**; if not, the create call fails clearly and the user is told to contact Jehad (org admin).

**Step 2 — Scaffold `people/<your-slug>/` inside the vault:**

```bash
~/.claude/skills/janus-brain/scripts/scaffold-person-subtree.sh \
  --vault-root "$HOME/janus/prime-radiant" \
  --person-slug "<person-slug>" \
  --person-name "<Person Name>" \
  --primary-dept "<dept-slug>" \
  --task-tracker "<linear|monday|asana|notion|none|other>"
```

Creates `people/<slug>/.config.yaml`, `CLAUDE.md` (from the `personal-claude-md.md` template), `self.md`, `sources/`, `meetings/`, `private/`, and `.review-queue.md`. Idempotent.

**Step 3 — Add the vault to Obsidian's known-vaults config:**

```bash
~/.claude/skills/janus-brain/scripts/register-vault.sh "$HOME/janus/prime-radiant"
```

The helper refuses to edit `obsidian.json` while Obsidian is running (Fix
2.17 — Obsidian holds an in-memory copy and rewrites on quit, silently
discarding our edit). If the helper exits 3 because Obsidian is open,
print: "Obsidian is running. Quit it (Cmd+Q) and re-run `register-vault.sh`,
or open the folder via Obsidian's 'Open folder as vault' UI."

### Phase 3 — Source pulls (Obsidian + Fireflies)

**Obsidian** — pull recent notes from the user's *other* local Obsidian vaults into `people/<slug>/sources/obsidian/<vault-name>/`. Replaces the Notion MCP pull (deprecated 2026-05-20: Notion is no longer authoritative — the user's knowledge lives in their other Obsidian vaults). The fetcher auto-discovers vaults from Obsidian's own state file (`~/Library/Application Support/obsidian/obsidian.json` on macOS, `%APPDATA%\obsidian\obsidian.json` on Windows, `~/.config/obsidian/obsidian.json` on Linux), excludes the Prime Radiant vault itself, then walks each remaining vault for `*.md` files modified in the last 60 days.

```bash
python3 ~/.claude/skills/janus-brain/scripts/fetch-obsidian.py \
    --vault "$HOME/janus/prime-radiant" \
    --person "<person-slug>" \
    --horizon-days 60 \
    --max-files 200
```

Each captured note lands at `people/<slug>/sources/obsidian/<source-vault-name-kebab>/<note-slug>.md` with PR frontmatter:

```yaml
---
type: source
source_type: obsidian
slug: <kebab-case>
title: <H1 of source note, or filename stem>
created: <YYYY-MM-DD from source file mtime>
captured_by: <person-slug>
obsidian_vault: <source vault folder name>
obsidian_path: <relative path inside source vault>
audience: department
sensitivity: dept           # default; enrichment classifier may revise
sensitivity_confidence: 0.5
---
```

The fetcher preserves the source note's body verbatim (Phase 5 still enriches it) and carries `tags` / `aliases` through from any existing source frontmatter. If `obsidian.json` is missing or contains no external vaults, the fetcher exits 0 with a warning — non-fatal.

**Fireflies** — pull the user's recent meetings directly to `people/<slug>/meetings/` (no inbox staging). **The Fireflies MCP is the canonical path; the REST script `scripts/fetch-fireflies.py` is deprecated** and retained only for offline fallback:

1. **List meetings** — `mcp__claude_ai_Fireflies__fireflies_get_transcripts` with `mine: true`, `fromDate: <today - fireflies_horizon_days from .config.yaml; default 180 days ago>`, `limit: 200`, `format: "json"`. If the MCP returns a `next` cursor or hits the 200-record cap, **paginate**: call again with the appropriate cursor/offset until exhausted or you've collected ≥500 meetings. At the 500-meeting hard ceiling, autopilot logs a scope warning and stops paging; interactive mode warns the user and asks whether to narrow the horizon. We **ignore** Fireflies' own summary / keywords / action_items — those are shallow and anonymize speakers. The parser subagent in Phase 3.5 does its own extraction.

2. **Skip recurring/personal meetings** — title matches `*standup*`, `*1:1*`, `*one on one*`.

3. **For each kept transcript**, call `mcp__claude_ai_Fireflies__fireflies_get_transcript` with the `id`. Parse: `Speakers:` (real attendee list), `Title`, `Transcript Url`, `Duration`. The sentences start after the `Sentences:` prefix on the first sentence line and continue until the `Title:` line.

4. **Stage one meeting note per meeting**, directly in `people/<slug>/meetings/`:

   - **Meeting note** at `people/<slug>/meetings/<YYYY-MM-DD>-<meeting-slug>.md` — frontmatter + empty digest scaffolding. Use the shape in `templates/meeting-source.md`. Set `task_tracker` from Phase 1. The `## Transcript` section links back to Fireflies via the meeting's deep URL — we do **not** stage a separate transcript file. The raw transcript stays in Fireflies (canonical store); keep it in memory just long enough to pass to the Phase 3.5 parser subagent, then discard.

   Default the meeting note's `audience: department` and `dept_scope: [<dept-slug>]`; the parser subagent in Phase 3.5 may revise based on the actual attendee mix.

Print the count of Obsidian notes + Fireflies meetings staged.

> **Diagnostics hook (Phase 3):** if Fireflies returns 0 transcripts despite recent meetings being expected, call: `python3 ~/.claude/skills/janus-brain/scripts/_run_issues.py --vault "$VAULT" --person "$PERSON_SLUG" --phase phase-3 --script orchestrator --severity warn --category mcp --summary "Fireflies returned 0 transcripts for horizon=<N>d" --details "<paging or filter detail>"`. For Obsidian 0-hits (no external vaults discovered) → same script with `--category config --summary "no external Obsidian vaults discovered"`.

### Phase 3.5 — Fireflies enrichment (parse transcripts into digests)

Every Fireflies meeting note staged in Phase 3 lives at `people/<slug>/meetings/<date>-<slug>.md` and points at the canonical Fireflies URL for the raw transcript (we no longer stage a `.transcript.md` sibling — the raw transcript stays in Fireflies). Before the generic enrichment pass touches them, run the dedicated meeting parser — it produces the standup-schema digest (Summary · Decisions · Action items · 🎯 This week · 🏔️ Long horizon · Findings · Open questions · Blockers · Tool mentions · Topics · Related) and creates one `decisions/<slug>.md` per substantive decision plus stubs for previously-unknown attendees.

**Step 1 — Discover the meetings to parse:**

```bash
VAULT="$HOME/janus/prime-radiant"
PERSON="<person-slug>"
ls "$VAULT/people/$PERSON/meetings/"*.md
```

(Since 2026-05-15 / parser_version 3, no `.transcript.md` siblings are staged, so no exclusion grep is needed.)

**Step 1.5 — Re-enrollment guard (skip already-processed meetings).**

Before dispatching parser subagents, filter out meetings already at the current `PARSER_VERSION` (currently **3**). For each meeting in scope:

1. Read frontmatter from `people/<slug>/meetings/<meeting-slug>.md`.
2. If `parser_version: 3` AND `parsed_at` is set AND `<vault>/.state/meeting-digest/<meeting-slug>.json` exists, skip dispatching a subagent for that meeting.
3. Log an `info`/`subagent` diagnostic: `meeting <meeting-slug> already processed (parser_version 3) — skipped`. Use `python3 ~/.claude/skills/janus-brain/scripts/_run_issues.py --vault "$VAULT" --person "$PERSON_SLUG" --phase phase-3.5 --script orchestrator --severity info --category subagent --summary "meeting <slug> already processed (parser_version 3) — skipped"`.

This makes `/janus-brain` cheap to re-run against the same Fireflies account: only NEW meetings (or meetings whose parser_version is older than 3) get a subagent.

**Step 2 — Dispatch one meeting-parser subagent per remaining meeting, IN A SINGLE MESSAGE (parallel).**

Cap: 10 concurrent. If more than 10 meetings, dispatch in batches of 10, waiting between batches.

Each subagent gets the prompt from `~/.claude/skills/janus-brain/prompts/meeting-parser-subagent.md` with substitutions:

- `PERSON_SLUG` — kebab slug for the vault owner
- `DEPT_SLUGS` — comma-separated dept slugs from `config/departments.yaml`
- `VAULT_PATH` — absolute vault path (`$HOME/janus/prime-radiant`)
- `MEETING_FILE` — absolute path to the meeting note
- `OUT_FILE` — `<VAULT>/.state/meeting-digest/<meeting-slug>.json`
- `PEOPLE_ROSTER` — paste the `people:` block from `config/departments.yaml`
- `TASK_TRACKER` — the answer from Phase 1
- `RAW_TRANSCRIPT` — the verbatim transcript text fetched via Fireflies MCP (passed inline in the prompt; no on-disk sibling file)

The orchestrator fetches the raw transcript for each meeting via `mcp__claude_ai_Fireflies__fireflies_get_transcript` (using the `fireflies_id` from the meeting note frontmatter) and substitutes it into the subagent prompt under `RAW_TRANSCRIPT`. The subagent reads the meeting note's frontmatter + the inlined `RAW_TRANSCRIPT` and writes its JSON manifest to `OUT_FILE`. **Subagents do not modify the vault directly. Subagents do NOT read transcripts from disk** — they receive them inline.

**Step 3 — Wait for all manifests, then run the applier (deterministic):**

```bash
python3 ~/.claude/skills/janus-brain/scripts/apply-meeting-digests.py \
    --vault "$VAULT" \
    --person "$PERSON" \
    --depts "<comma-sep dept slugs>" \
    --ingest-dir "$VAULT/.state/meeting-digest"
```

The applier rewrites each meeting note with the standup-schema digest sections + a `## Transcript` section that deep-links to Fireflies (no sibling file), writes `decisions/<slug>.md` per substantive decision (never overwrites), creates `people/<slug>.md` stubs for newly-mentioned people, and renders action items formatted per the person's `task_tracker` (read from their `.config.yaml`). Idempotent.

Print the report. Failures are surfaced inline; the applier exits non-zero if any meeting rewrite was skipped due to an error.

> **Diagnostics hook (Phase 3.5):** if a subagent dispatch errors or returns an empty manifest, call: `python3 ~/.claude/skills/janus-brain/scripts/_run_issues.py --vault "$VAULT" --person "$PERSON_SLUG" --phase phase-3.5 --script orchestrator --severity error --category subagent --summary "meeting parser failed: <meeting-slug>" --details "<dispatch error or empty manifest>"` per affected meeting.

### Phase 4 — Laptop walk

```bash
python3 ~/.claude/skills/janus-brain/scripts/walk-and-filter.py \
    --root "$HOME" \
    --vault "$HOME/janus/prime-radiant" \
    --config ~/.claude/skills/janus-brain/config \
    --max-files 5000
# Manifest defaults to <vault>/.state/manifest.json. Pass --out only when
# you need to redirect (legacy callers).
```

**5k file hard-stop applies and is now enforced by the walker.** If it exits non-zero with the top-5-subdirs message:

- **If autopilot:** do NOT prompt. Re-run the walker scoped to `scope.laptop_root` (default `~/Documents`) using `scope.laptop_exclude_dirs` and `--max-files` from `scope.max_files`. Log a `category=scope severity=warn` issue: `"phase-4: 5k cap hit; auto-narrowed to scope.laptop_root=<path>"`. The 200-item-per-fire queue throttling in v2.0 makes oversized inventories safe.
- **If NOT autopilot:** show the top-5-subdirs message to the user and ask which to include. Most people's first run wants to start narrow: `~/Documents/`, maybe `~/Desktop/`. Target ≤ 200 files for the first run (token-cost discipline).

Once the walker returns a manageable count, show the summary block (notes / docs / pdfs / code / images / config / excluded).

**If autopilot:** proceed straight to Phase 4.5 using `scope.laptop_root` (default `~`), `scope.laptop_exclude_dirs`, `scope.categories`, and `scope.max_files` (default `10000`) from `autopilot.yaml`. Log `category=scope severity=info` summary `"phase-4 autopilot: walk complete, proceeding to extraction (no prompt)"`. Do NOT ask the user to narrow.

**If NOT autopilot:** ask: "Walk complete. Narrow scope, or proceed to extraction (Phase 4.5)?"

**Scope warning (Fix 2.11):** If `total_included > 200`, autopilot logs the warning via `_run_issues.py` and continues with queue throttling. Interactive mode also tells the user loudly:

> "Phase 5 enrichment caps at ~168 files (8 chunks × 21 files). With <N> files in scope, only <X>% will be enriched by the LLM classifier. The rest stay at default `sensitivity: dept` (then go through the heuristic credential sweep in Phase 6). Consider narrowing to `~/Documents/` for the first run, or accept partial enrichment."

### Phase 4.5 — Content extraction (full conversion to markdown)

Decide which categories to extract.

**If autopilot:** use the default `text-only` (`notes,docs,pdfs,slides`) — equivalent to choice (b) below. Override via `scope.extract_categories` in `autopilot.yaml` if the operator has set a custom value. Do NOT prompt.

**If NOT autopilot:** **Pause and ask the user** which categories to extract: (a) all / (b) text-only / (c) documents only / (d) skip. See REWRITE-SPEC.md for prompt copy. Then run:

| Choice | Command |
| --- | --- |
| (a) all | `JB_PERSON_SLUG=<slug> ~/.claude/skills/janus-brain/scripts/extract-content.sh` |
| (b) text-only | `JB_PERSON_SLUG=<slug> ~/.claude/skills/janus-brain/scripts/extract-content.sh --only-categories notes,docs,pdfs,slides` |
| (c) documents only | `JB_PERSON_SLUG=<slug> ~/.claude/skills/janus-brain/scripts/extract-content.sh --only-categories pdfs,docs` |
| (d) skip | _(don't run the extractor; proceed to Phase 5 directly)_ |

Tools used (all local, free): `pdftotext` + `pdfimages` (both from poppler), `pandoc`, `pandas`, `tesseract`. Each output lands at `people/<slug>/sources/laptop/<category>/<slug>.md` with frontmatter (`original_path`, `original_size`, `extracted_with`, plus default `sensitivity: dept`, `sensitivity_confidence: 0.5`; the Phase 5 classifier revises these). The wrapper auto-detects `JB_PERSON_SLUG` when exactly one `people/<slug>/` subtree exists in the vault, so the env var prefix can be omitted on a fresh single-person enrollment.

**Embedded images (multilingual + visual content, 2026-05-15).** DOCX, PPTX, ODT, RTF, EPUB, and HTML sources are extracted with `pandoc --extract-media`, which writes inline images to a sibling `_media/<source-stem>/` folder and rewrites the markdown body to reference them. PDFs additionally run `pdfimages -png` (poppler) and gain a trailing `## Embedded images` section listing the extracted files as Obsidian embeds. When `media_count > 0`, the source frontmatter carries `media_count: N` + `media_dir: <vault-relative-path>` so the Phase 5 subagent can find and caption each image. `pdfimages` missing → PDF text extracts but images are skipped with a `warn`/`extraction` diagnostic (non-fatal).

**Deduplication (2026-06-01, two layers).**

- **Layer 2a — exact content dedup (cheap, at queue-build time).**
  `build-enrollment-queue.py` calls `scripts/_content_fingerprint.py` to
  compute a `content_sha256` for every laptop / Obsidian / inbox item
  (first 5 MB for binaries, full text for markdown / `.txt` / `.html`).
  The map `content_sha256 → first_path_seen` is persisted at
  `.state/content-fingerprints.json` and re-loaded on every run
  (idempotent). When a duplicate fingerprint appears, the queue record is
  written with `status: "skipped"` and
  `last_error: "duplicate of <first_path>"`; it is never re-ingested.
  Files > 100 MB are excluded with a counter (`skipped_oversize`).
- **Layer 2b — semantic / cross-language dedup (during enrichment).**
  After Phase 4.5 produces a normalised markdown body, the enrichment
  subagent computes a language-agnostic fingerprint: `title_hash`
  (sha256 of lowercased, depunctuated title) + `body_first500_hash`
  (sha256 of first 500 chars). These are stored at
  `.state/semantic-fingerprints.jsonl`. Phase 5 skips enrichment when
  another file has identical `title_hash` OR (same `lang` AND identical
  `body_first500_hash`); the duplicate is logged via `_run_issues.py`
  (`category: extraction`, `severity: info`) and the queue record marked
  `skipped: "near-dup of <path>"`.
- **Cross-language pairs are NOT collapsed by Layer 2b alone** — an
  English PDF + Arabic PDF of the same content keep distinct
  `body_first500_hash` values and both survive. In autopilot mode we
  default to "keep both, log for later review": a one-line entry is
  appended to `people/<slug>/.review-queue.md` asking the curator whether
  to collapse. Never lose data silently.

**Language detection.** Every extracted source body is run through a lightweight stdlib-only script-block heuristic that emits `language: <code>` in frontmatter (`en`, `ar`, `zh`, `ja`, `ko`, `ru`, `eu`, `unknown`). Non-English sources gain `needs_translation: true`. The Phase 5 enrichment subagent translates these into English; the Phase 6 applier swaps the body and preserves the original as a `## Original (<lang>)` appendix. Files in the unenriched remainder (past the Phase 5 cap) keep the flag — re-target them later with `/janus-brain enrich --files <list>`.

### Phase 4.7 — Inbox sweep (Obsidian Web Clipper drains)

Obsidian Web Clipper writes clipped articles, blog posts, and research papers as raw markdown / HTML / PDF directly into `<vault>/inbox/`. The dept CLAUDE.md (§5.1 + §6) documents the curation rule by hand; Phase 4.7 automates it inside the background-fill loop so each auto-sync fire (12:00 + 17:00 LOCAL) drains the inbox without human touch.

**Trigger.** Any time `<vault>/inbox/` contains at least one unswept item (`*.md`, `*.markdown`, `*.html`, `*.htm`, `*.pdf` that does NOT already carry `swept: true` in its frontmatter and isn't under `inbox/.swept/`).

**Default behavior (autopilot).** `process-queue-slice.py claim` invokes `scripts/sweep-inbox.py --max-items 20` after writing the slice manifest. Up to 20 items per fire keeps the per-fire token budget bounded; remaining items wait for the next fire. Re-running on a clean inbox is a no-op.

**Subagent role.** `classifier` (haiku by default; see `_autopilot_config.model_for("classifier")`). One subagent call per inbox item, prompted with `prompts/inbox-sweep-subagent.md`. The subagent returns strict JSON; the deterministic applier in `sweep-inbox.py` writes `sources/articles/<slug>.md` with full frontmatter (title, authors, source_url, captured_at, sensitivity + confidence, topics, related). PDFs are copied alongside as `sources/articles/<slug>.pdf` (markdown is the indexable layer, PDF is the source of truth for figures).

**Sweep mechanics.**
- Markdown items with existing frontmatter get marked `swept: true` + `swept_to: <vault-rel-path>` in place. Re-runs skip them.
- Bare markdown / HTML / PDF get moved to `<vault>/inbox/.swept/<original-name>` to keep the inbox clean and re-runs idempotent.
- Each new `sources/articles/<slug>.md` path is appended to `.state/new-stubs-this-run.jsonl` so Phase 6.5 backlinks pick it up.
- Failures log via `_run_issues.py` (category `extraction`, phase `phase-4.7`) and never block the slice.

**Token cost.** ~5–10k tokens per fire at 20 items via haiku (~250–500 input + ~250–500 output per item). Cheap enough to run on every fire.

**Manual run.** `python3 ~/.claude/skills/janus-brain/scripts/sweep-inbox.py --vault <v> [--dry-run] [--max-items N] [--person <slug>]`.

### Phase 5 — Enrichment (parallel subagents) + sensitivity classifier

**Full-fidelity ingest for documents (no summarization). Structured digest only for meetings.** Documents (PDFs, DOCX, HTML, PPTX, etc.) land in the vault with their **complete body** preserved verbatim — never paraphrased, never truncated. Only meetings go through the structured-digest schema (`prompts/meeting-parser-subagent.md`). The Phase 6 applier rejects any document manifest carrying a forbidden `summary:` frontmatter field (`category: classification`, `severity: error`).

Split the `included` list into chunks of 18-22 files each, grouped by source directory. Cap at 8 chunks total.

**Dispatch ALL chunks as parallel general-purpose Agent calls IN A SINGLE MESSAGE.**

Each subagent receives the prompt from `~/.claude/skills/janus-brain/prompts/enrichment-subagent.md` with substitutions: `CHUNK_NUM`, `TOTAL_CHUNKS`, `PERSON_SLUG`, `DEPT_SLUGS`, `VAULT_PATH`, `OUT_FILE`, file list.

**Sensitivity classification** — every source frontmatter must have `sensitivity` (one of `dept` | `self` | `confidential`) and `sensitivity_confidence` (0.0–1.0). Heuristics in the subagent:

- credentials / API keys / passwords → `confidential`
- HR / salary / performance review / legal / health / family / personal finance → `confidential`
- 1:1 personal manager context → `self`
- default → `dept`

The subagent emits these per-source in its manifest. **The applier (Phase 6) routes accordingly.**

**CLAUDE.md routing rules (mandatory — read the dept `CLAUDE.md` §5.1 before emitting `source_path` values):**

- Fireflies meetings → `people/<slug>/meetings/<date>-<slug>.md`
- Articles / PDFs / papers → `sources/articles/<slug>.md` (binary twin kept alongside)
- Slack / docs / laptop files → `people/<slug>/sources/laptop/<category>/<slug>.md`
- Inbox drops are swept by Phase 4.7 (`sweep-inbox.py`), not by the enrichment subagent.

The Phase 6 applier accepts `--claudemd-routing-check` to audit each manifest against these rules; mismatches are logged as `classification` warnings (non-blocking).

**Rules adapted for the single-vault layout:**

1. Files have already been extracted by Phase 4.5 to `people/<slug>/sources/laptop/<category>/<slug>.md` with FULL content. The subagent's job is enrichment on top of that content, not summarisation.
2. **For images flagged `needs_vision_description: true`** — open the file at `original_path` (you have vision) and append a `## Visual description` heading.
3. **Subagents DO NOT modify existing wiki pages directly.** Race conditions. Write only to the source's own page and proposed creates as PROPOSALS in the manifest.
4. **Subagents include `draft_content` for every `proposed_pages_created`.** No half-proposals.
5. **Translation pass (2026-05-15).** For every source where `needs_translation: true` (or `language != en`), the subagent emits a faithful English `translated_body` (± 30% word count) in its manifest, plus `original_language`, `translation_confidence`, and optional `translation_notes`. Code blocks, fenced YAML/JSON, wikilinks, and the `> **Project context:**` callout are preserved verbatim. The Phase 6 applier swaps the body and keeps the original as a `## Original (<lang>)` appendix.
6. **Image caption pass (2026-05-15).** For every entry in a source's `_media/<stem>/` folder, the subagent uses its vision capability to produce one short English `caption` (≤ 25 words, descriptive not interpretive) and emits the list under `media_captions`. Decorative or unreadable images carry `skip: true` + a `reason`. The Phase 6 applier injects each caption as a `_Caption: <text>_` line directly below its image reference.

**Cost note.** Translation roughly doubles output tokens per non-English file; image captioning adds one vision call per non-decorative image. Both are bounded by the Phase 5 file cap (~168 files / 8 chunks × 21). When a chunk manifest contains `translated_body` or `media_captions`, the applier in Phase 6 integrates them automatically — no separate dispatch.

Wait for all chunks to complete. Verify each chunk's manifest exists.

**Coverage logging (Fix 2.11).** After all chunks return, write
`<vault>/.state/phase5-coverage.json` with shape:

```json
{
  "total_files": 0,
  "files_enriched": 0,
  "percent_covered": 0.0,
  "unenriched_files": ["people/<slug>/sources/laptop/notes/foo.md", "..."]
}
```

Surface this number to the user during Phase 8 ("X% of laptop sources were
LLM-enriched; the rest passed only through the heuristic credential sweep").

> **Diagnostics hook (Phase 5):** if `unenriched_files` is non-empty, call: `python3 ~/.claude/skills/janus-brain/scripts/_run_issues.py --vault "$VAULT" --person "$PERSON_SLUG" --phase phase-5 --script orchestrator --severity warn --category scope --summary "<N> laptop files un-enriched (cap reached)" --details "Phase 5 cap=168; total=<T>" --counts '{"unenriched": <N>, "total": <T>}'`.

### Phase 6 — Apply proposals + sensitivity routing + validate

Run the canonical applier (Fix 2.9, ships in `scripts/`):

```bash
python3 ~/.claude/skills/janus-brain/scripts/apply-enrichment-digests.py \
    --vault "$HOME/janus/prime-radiant" \
    --person "<person-slug>" \
    --ingest-dir "$HOME/janus/prime-radiant/.state/ingest"
```

It does, per chunk manifest:

- For each `files_processed` entry: update frontmatter (`sensitivity`,
  `sensitivity_confidence`, `sensitivity_reason`), inject a `> Related: [[a]],
  [[b]]` blockquote callout if `wikilink_additions` is non-empty. If `sens in
  {self, confidential}` or `sens == dept` with confidence < 0.7 → move to
  `people/<slug>/private/<same-relative-path>`. Log low-confidence moves to
  `.review-queue.md`. Idempotent.
- For each `proposed_pages_created` with `draft_content` → write to
  `<vault>/<path>` (refuses to overwrite existing pages).
- Manifests with absolute (`/Users/...`) paths are **rejected wholesale** and
  written to `<ingest-dir>/<chunk>.rejected.json` for re-dispatch (Fix 2.8).
- **Translation integration (2026-05-15):** when `translated_body` is present
  AND the source's frontmatter does not yet carry `original_language`, the
  applier rewrites the body as `<translated_body>` + `---` + `## Original
  (<lang>)` appendix (verbatim pre-translation body); flips `language: en`,
  adds `original_language`, `translation_confidence`, optional
  `translation_notes`; removes `needs_translation`. Idempotent — re-runs
  short-circuit when `original_language` is already set.
- **Caption injection (2026-05-15):** for each `media_captions` entry with
  `skip: false` and non-empty `caption`, the applier walks the body and
  inserts `_Caption: <text>_` directly below the image reference (matches
  `![[...]]` and `![alt](path)`; suffix-matches both the full
  `image_rel_path` and the basename so the subagent doesn't need exact
  paths). Idempotent — existing `_Caption: ` lines are not duplicated.

Then run the **heuristic credential sweep unconditionally** (Fix 2.11) — the
safety net for the ~90% of files Phase 5 didn't enrich:

```bash
python3 ~/.claude/skills/janus-brain/scripts/heuristic-sensitivity-sweep.py \
    --vault "$HOME/janus/prime-radiant" \
    --person "<person-slug>"
```

After applying, run the validator + index rebuild:

```bash
python3 ~/.claude/skills/janus-brain/scripts/ingest-to-radiant.py \
    --vault "$HOME/janus/prime-radiant" \
    --person "<person-slug>" \
    --ingest-dir "$HOME/janus/prime-radiant/.state/ingest" \
    --templates ~/.claude/skills/janus-brain/templates
```

> **Diagnostics hook (Phase 6):** if the applier exits non-zero, call: `python3 ~/.claude/skills/janus-brain/scripts/_run_issues.py --vault "$VAULT" --person "$PERSON_SLUG" --phase phase-6 --script orchestrator --severity error --category subagent --summary "apply-enrichment-digests exited non-zero" --details "<exit-code + stderr>"`.

### Phase 6.5 — Bidirectional source → entity backlinks (Fix 2.13)

After the Phase 6 applier finishes, run the backlinker so every entity
page under `decisions/`, `projects/`, `vendors/`, `concepts/`, `processes/`
and the top-level `people/<slug>.md` stubs grows a `## Sources` section
listing the sources that reference it (newest first, ≤ 50) and a
`sources:` frontmatter list. Idempotent — the section + list are replaced
on each run.

```bash
python3 ~/.claude/skills/janus-brain/scripts/backlink-sources-to-entities.py \
    --vault "$HOME/janus/prime-radiant"
```

Then ensure every emitted wikilink resolves, including tool/vendor/concept
links added by meetings or enrichment:

```bash
python3 ~/.claude/skills/janus-brain/scripts/ensure-wikilink-stubs.py \
    --vault "$HOME/janus/prime-radiant" \
    --person "<person-slug>"
```

### Phase 6.6 — Stub-fill subagents (synthesize entity bodies from sources)

Phase 6.5 just told every entity *which* sources reference it. Phase 6.6
asks a Claude subagent to read those sources and write a real body for
each **newly-created** stub — replacing the empty template scaffolding
sections (`## Goal`, `## Status`, `## Key decisions`, …) with summarized
content + slug-form `[[wikilinks]]` to related entities.

**Scope (default).** Only stubs created during the *current* run. The
detectors live in `apply-meeting-digests.py` and
`apply-enrichment-digests.py`: every time they write a new stub under
`projects/`, `vendors/`, `people/`, `concepts/`, or `processes/`, they
append a JSONL entry to `<vault>/.state/new-stubs-this-run.jsonl`. The
orchestrator reads that list and dispatches one subagent per stub.

**Detection heuristic** (for orchestrator self-checks): a stub is
"empty" if the body between the H1 and `## Sources` consists mostly of
section headers + parenthetical placeholders + the `_Mention context:_`
provenance line. The applier re-checks this on disk and refuses to
overwrite anything that already has substantive content (hand-edits
win).

**Batch cap.** Up to 20 stub-fill subagents per run. If
`new-stubs-this-run.jsonl` contains > 20 entries, the orchestrator logs
a `warn`/`scope` diagnostic and queues the remainder for the next
`/janus-brain sync` run.

**Cost note.** One subagent per stub is real token cost. Default scope
(current-run new stubs only) is what keeps it bounded. A `--backfill-all`
flag for `apply-stub-enrichment.py` exists for catch-up runs; do NOT
make it the default.

Orchestrator flow per stub:

1. Read the next entry from `new-stubs-this-run.jsonl`.
2. Read the entity file's `## Sources` section (populated by Phase 6.5).
3. For each listed source, clip a context excerpt around the wikilink
   to keep the prompt bounded.
4. Substitute the values into
   `~/.claude/skills/janus-brain/prompts/stub-fill-subagent.md` and
   dispatch the subagent. It writes a JSON manifest at
   `<vault>/.state/stub-enrichment/stub-fill-<slug>.json`.
5. After all subagents finish, run the applier:

```bash
python3 ~/.claude/skills/janus-brain/scripts/apply-stub-enrichment.py \
    --vault "$HOME/janus/prime-radiant" \
    --person "<person-slug>"
```

The applier preserves existing frontmatter and the `## Sources`
section, bumps `updated:` to today, and adds `stub_filled_at: <today>`
to the frontmatter for tracking. Idempotent — re-running over the same
manifests after hand-edits is a no-op.

After stub enrichment, re-run `ensure-wikilink-stubs.py` once more because
enriched bodies can introduce new wikilinks.

> **Diagnostics hook (Phase 6.6):** if > 20 stubs need filling, call:
> `python3 ~/.claude/skills/janus-brain/scripts/_run_issues.py --vault "$VAULT" --person "$PERSON_SLUG" --phase phase-6.6 --script orchestrator --severity warn --category scope --summary "stub-fill batch cap exceeded" --counts '{"queued": <N>}'`.

### Phase 7 — Lint + report + push gate

Run a vault health check (with diagnostics logging):

```bash
python3 ~/.claude/skills/janus-brain/scripts/lint-vault.py \
    --vault "$HOME/janus/prime-radiant" --quiet \
    --person "<person-slug>" --log-issue
# Optional diagnostic: list orphan .md files grouped by parent dir.
~/.claude/skills/janus-brain/scripts/lint-vault.sh --orphans
```

If lint errors exceed 50, also log a scope warning:

```bash
# (orchestrator decides) — only if errors > 50
python3 ~/.claude/skills/janus-brain/scripts/_run_issues.py \
    --vault "$HOME/janus/prime-radiant" --person "<person-slug>" \
    --phase phase-7 --script orchestrator \
    --severity warn --category lint \
    --summary "lint errors exceed threshold (>50)" \
    --counts '{"errors": <N>}'
```

Then write the per-person reports (Fix §3 — idempotent, overwritten on each run). The writer produces BOTH a brief `.last-run-report.md` and a comprehensive `.last-run-diagnostic-report.md` in the style of `REPORT-2026-05-14-first-run-jehad.md`:

```bash
python3 ~/.claude/skills/janus-brain/scripts/write-last-run-report.py \
    --vault "$HOME/janus/prime-radiant" \
    --person "<person-slug>"
# Outputs:
#   people/<person-slug>/.last-run-report.md             (brief summary)
#   people/<person-slug>/.last-run-diagnostic-report.md  (full diagnostic)
```

**Surface to the user verbatim:**

1. The 1-line severity summary printed by the writer (`Issues found: N blocker, N error, N warn`).
2. The top 3 issues by severity if any blocker/error.
3. The paths of both reports.

**Blocker gate:** if any `blocker` severity issues exist in `<vault>/.state/run-issues.jsonl`, stop here with the message `"DO NOT PUSH UNTIL THESE ARE TRIAGED"`. Do not run Phase 8 until blockers are resolved.

### Phase 7.5 — Evolution loop: observe, learn, answer, link

The brain must keep improving after enrollment. Every background-fill and
steady-state sync runs an observe/learn pass that looks for knowledge debt:
open questions that may already be answerable, orphan pages, weakly enriched
sources, empty stubs, and decisions missing causal/semantic links.

Run the deterministic candidate scanner:

```bash
python3 ~/.claude/skills/janus-brain/scripts/evolution-candidates.py \
    --vault "$HOME/janus/prime-radiant" \
    --person "<person-slug>"
```

Outputs:

- `<vault>/.state/evolution-candidates.json` — machine-readable backlog.
- `<vault>/pulse/<YYYY-MM-DD>-evolution-candidates.md` — human-readable
  maintenance pulse committed to the repo.

If candidates exist and the run still has budget, dispatch one bounded
`evolution` subagent with `prompts/evolution-subagent.md`. It may:

- answer a `questions/` page only when the answer already lives in cited vault
  pages;
- add `related:` / `sources:` edges and body wikilinks to reduce orphaning;
- strengthen decision pages by linking the meeting/source that caused the
  decision and the projects/entities it affects;
- leave weak candidates untouched when evidence is insufficient;
- create a new `questions/` page for ambiguous/high-stakes follow-up.

Safety rules:

- Evidence beats cleverness. Never invent an answer because the graph "seems"
  to imply it.
- Prefer links and cited `## Evidence` sections over broad rewrites.
- Do not delete old pages or rewrite history; supersede and cross-link.
- Do not promote private/self/confidential content out of
  `people/<slug>/private/`.
- Keep the pass bounded: max 10 open questions, 20 link repairs, 20 weak-source
  retargets per sync. The rest remains in the next evolution report.

After the evolution subagent applies changes, re-run:

```bash
python3 ~/.claude/skills/janus-brain/scripts/ensure-wikilink-stubs.py \
    --vault "$HOME/janus/prime-radiant" \
    --person "<person-slug>"
python3 ~/.claude/skills/janus-brain/scripts/backlink-sources-to-entities.py \
    --vault "$HOME/janus/prime-radiant"
python3 ~/.claude/skills/janus-brain/scripts/lint-vault.py \
    --vault "$HOME/janus/prime-radiant" --quiet \
    --person "<person-slug>" --log-issue
```

> **Diagnostics hook (Phase 7.5):** if `evolution-candidates.py` exits
> non-zero, call `_run_issues.py` with `severity=warn`, `category=lint`,
> `phase=phase-7.5`, and summary `"evolution candidate scan failed"`.

### Phase 7.6 — Remediation and recommendations

Failures are inputs to the brain, not dead ends. After Phase 7.5, inspect
recent `run-issues.jsonl`, `agent-ledger-summary.json`, and queue failures.

First generate deterministic candidates:

```bash
python3 ~/.claude/skills/janus-brain/scripts/remediation-candidates.py \
    --vault "$HOME/janus/prime-radiant"
```

Outputs:

- `<vault>/.state/remediation-candidates.json`
- `<vault>/pulse/<YYYY-MM-DD>-remediation-candidates.md`

Automatic remediation is allowed for safe local fixes:

- retry transient MCP/network/extraction failures;
- requeue interrupted queue items;
- reclaim stale locks;
- use alternate local extractors (`pdftotext` → OCR, `pandoc` fallback, etc.);
- install/verify allowed local dependencies through the installer pathways;
- rerun link/stub/backlink helpers after partial graph failures.

Manual escalation is required for:

- GitHub/Claude/Fireflies login;
- paid tools or license prompts;
- encrypted/password-protected files;
- privacy-ambiguous classification;
- private-to-dept promotion;
- delete/merge/supersede of high-stakes pages.

Recommendation flow:

1. Search the employee/dept vault first.
2. If the answer or best practice exists internally, link it and cite it.
3. If missing and external research is allowed by the user/session, use only
   redacted non-private queries. Never send raw private file contents,
   meeting text, employee names, or confidential client details to external
   search.
4. Save durable findings as `sources/articles/` or `pulse/` notes with
   citations and confidence.
5. If uncertainty remains, create/update a `questions/` page rather than
   pretending the issue is resolved.

Every remediation/recommendation action must append an `agent-ledger.py`
record with `agent=remediation`, `agent=research`, or
`agent=recommendation`.

### Phase 8 — Commit + push + open

**No federation. No sibling clones. No AIO read-only clone.** Single vault, one `git push`, and only after Phase 7 is clear:

```bash
cd "$HOME/janus/prime-radiant"
git add -A
git commit -m "janus-brain bootstrap for <person-slug> ($(date -u +%Y-%m-%d))" || true
git push
```

Before pushing, verify the privacy paths are ignored:

```bash
git -C "$HOME/janus/prime-radiant" check-ignore -q "people/<person-slug>/private/" \
  && git -C "$HOME/janus/prime-radiant" check-ignore -q "people/<person-slug>/.review-queue.md"
```

`private/` and `.review-queue.md` are gitignored (per `templates/dept-gitignore`, applied at bootstrap time) — they never reach GitHub. Everything else is now visible to your dept teammates.

> **Diagnostics hook (Phase 8):** if `git push` fails or is refused, call: `python3 ~/.claude/skills/janus-brain/scripts/_run_issues.py --vault "$VAULT" --person "$PERSON_SLUG" --phase phase-8 --script orchestrator --severity error --category git --summary "git push failed" --details "<git stderr>"`.

**Tell the user how to enable the Obsidian Git plugin** for transparent ongoing sync:

```
1. Open the vault in Obsidian
2. Settings → Community plugins → Turn on (one-time per vault; accept disclaimer)
3. Browse → search "Git" → install "Git" by vinzent03 → Enable
4. Settings → Git → set:
   - Auto pull interval (minutes): 5
   - Auto pull on startup: on
   - Auto backup interval (minutes): 5
   - Commit message template: "vault backup: {{date}} {{hostname}}"
   - Pull strategy: rebase
```

After this, the plugin auto-pulls every 5 min (latest team knowledge appears in your vault) and auto-commits + pushes every 5 min (your edits propagate back to the dept repo).

**Cowork-side commit responsibility.** When the user runs `/janus-brain sync` or similar workflows in Cowork/Code mode, the skill should `git pull` at the start and run Phase 7 before `git add -A && git commit && git push` at the end.

Open the vault in Obsidian:

```bash
case "$(uname -s 2>/dev/null || true)" in
  MINGW*|MSYS*|CYGWIN*) start "" "$HOME/janus/prime-radiant" ;;
  *) open -a Obsidian "$HOME/janus/prime-radiant" ;;
esac
```

(If Obsidian was already running, instruct the user to quit Obsidian completely and reopen it — the vault switcher will show `prime-radiant`.)

Final user-facing summary:

```
Janus brain ready.

Vault: ~/janus/prime-radiant
  remote: Janusd-io/janus-prime-radiant-<dept-slug>
  your subtree: people/<your-slug>/

Content:
  • <N1> Obsidian notes imported into people/<slug>/sources/obsidian/
  • <N2> Fireflies meetings parsed (digests link back to Fireflies transcripts)
  • <N3> laptop documents enriched into people/<slug>/sources/laptop/
  • <N4> new wiki pages at the vault root (decisions, projects, concepts, …)
  • <N5> items routed to private/ (sensitivity=self|confidential)
  • <N6> items logged to .review-queue.md (low-confidence classifications)

Lint:
  <X> errors, <Y> warnings — review with /janus-brain lint

Next steps:
  1. Open Obsidian — your "prime-radiant" vault is in the vault switcher
  2. Settings → Community plugins → install "Git" by vinzent03 → enable
  3. Skim people/<your-slug>/.review-queue.md and confirm or move flagged items
  4. Browse index.md / decisions/ / projects/ to see what was cataloged
```

---

## Subcommands (lightweight; the meat is `/janus-brain` for power users)

- `/janus-brain` — first-run autopilot (everything above)
- `/janus-brain sync` — pull yesterday's Obsidian + Fireflies + re-enrich new laptop files + push
- `/janus-brain status` — health check (vault size, last sync, review-queue length)
- For everything else (`exclude`, `reset`, custom scope, etc.), redirect users to `/janus-brain`

---

## Migration

### Legacy `entities/<sub>/` → top-level (2026-06-01)

Vaults bootstrapped before the v1.0.0 13-dir layout (2026-05-22) have content at:

- `entities/internal/<slug>.md` → should be `people/<slug>.md`
- `entities/external/<slug>.md` → should be `people/<slug>.md` with `external: true`
- `entities/vendors/<slug>.md`  → should be `vendors/<slug>.md`

The lint flags these paths but does not migrate. Use the one-shot:

```bash
# preview
python3 ~/.claude/skills/janus-brain/scripts/migrate-legacy-entities.py \
    --vault ~/janus/prime-radiant --dry-run

# live (first time — keep originals so you can diff)
python3 ~/.claude/skills/janus-brain/scripts/migrate-legacy-entities.py \
    --vault ~/janus/prime-radiant --keep-source

# verified? drop --keep-source on second pass to clean up
python3 ~/.claude/skills/janus-brain/scripts/migrate-legacy-entities.py \
    --vault ~/janus/prime-radiant
```

Behavior:

- Each file is moved (or merged, if the destination already exists). Merges
  prefer newer frontmatter (`updated:` wins) and dedupe `sources:` /
  `related:` arrays. The destination gains `migrated_from: <old vault-rel
  path>` for audit. External-person migrations add `external: true`.
- Body merges: if the source has different content from the destination,
  it is appended under a `## Merged from \`<old path>\`` section so
  nothing is lost.
- Wikilinks of the form `[[entities/internal/<slug>]]`,
  `[[entities/external/<slug>]]`, `[[entities/vendors/<slug>]]` (with or
  without an alias) are rewritten across the entire vault to the slug-form
  `[[<slug>]]`. Slug-form wikilinks already in the vault are untouched.
- Empty `entities/<sub>/` directories are removed; non-empty ones are
  left in place with a `warn`/`lint` diagnostic.
- Idempotent: re-running after a successful migration exits 0 with
  `nothing to migrate`.

Check `<vault>/people/<slug>/.last-run-diagnostic-report.md` for the
migration summary (per-file actions + final counts). After migration,
commit + push to publish the new layout to the dept repo.

For Jehad's AIO vault specifically, the expected output is ~75 files
migrated (~15 internal + ~1 external + ~36 vendors + leftovers — actual
count depends on current vault state).

### v2 → v3 meetings (2026-05-15)

Vaults bootstrapped before parser_version 3 contain `.transcript.md` sibling files next to each meeting note (duplicates of what's already in Fireflies). Clean them up with the one-shot migration script:

```bash
# preview
python3 ~/.claude/skills/janus-brain/scripts/migrate-v2-to-v3-meetings.py \
    --vault ~/janus/prime-radiant --all-people --dry-run

# apply
python3 ~/.claude/skills/janus-brain/scripts/migrate-v2-to-v3-meetings.py \
    --vault ~/janus/prime-radiant --all-people
```

The script deletes every `*.transcript.md` sibling and rewrites every meeting note with `parser_version: 2` to use the Fireflies-URL `## Transcript` section (bumping `parser_version` to 3 + refreshing `parsed_at`). Idempotent: re-running is a no-op once everything is v3. Logs to `.state/run-issues.jsonl`. Use `--person <slug>` instead of `--all-people` to scope to a single person.

---

## Cost discipline

A first run with the default scope (≤ 200 files + ~30 Obsidian notes from other local vaults + ~20 Fireflies meetings) dispatches roughly 6-10 parallel subagents. Token cost is meaningful but bounded.

If the user's scope balloons past 1000 files at Phase 4, **stop and narrow**.

---

## Failure modes

| Failure | Recovery |
| --- | --- |
| `gh` not authenticated | `gh auth login` (choose GitHub.com, HTTPS, web browser) |
| `gh` user lacks `Janus-com` (or `Janusd-io` sandbox) access | Ask Michael / org admin to add the user to the org and the relevant Team |
| `gh repo create` fails | User lacks create-repo permission in `Janus-com` (production) or `Janusd-io` (sandbox) — same fix as above |
| Vault root inside iCloud/Drive/Dropbox/OneDrive | Refuse to proceed; instruct user to move the vault root |
| `$VAULT_ROOT/.git` exists with different remote | bootstrap-dept-vault.sh refuses; move or remove the old vault |
| Fireflies MCP not connected | Send to Claude Desktop → Settings → Connectors → Fireflies |
| `obsidian.json` missing / no external Obsidian vaults | Non-fatal; Phase 3 skips Obsidian pull. To populate: open any non-Prime-Radiant folder via Obsidian's "Open folder as vault" so it gets registered, then re-run `/janus-brain sync` |
| Department not in locked vocabulary | Escalate via `questions/ingest-*.md`; user proceeds with closest existing department |
| Subagent chunk fails | Re-dispatch that specific chunk with the same prompt |
| `git push` fails | Likely auth or remote-mismatch. Run `git -C ~/janus/prime-radiant remote -v` and `gh auth status` |
| "Where did file X end up?" | `~/.claude/skills/janus-brain/scripts/where-is.sh <original-path-fragment>` — greps `original_path:` frontmatter across `people/*/sources/` and `people/*/private/` and reports vault path + sensitivity + reason. |
| `pdfimages` missing | PDF text still extracts; embedded images are skipped with a `warn`/`extraction` diagnostic. `brew install poppler` provides both binaries. |
| Non-English source not translated | Either Phase 5 hit its file cap (the file kept `needs_translation: true` — re-target with `/janus-brain enrich --files <list>`), or the subagent flagged `translation_confidence: low`. The original is always preserved in the `## Original (<lang>)` appendix. |

---

## Admin remote inspection (2026-06-04)

Every `process-queue-slice.py claim` and every `build-enrollment-queue.py --incremental` writes a PII-free health snapshot to `<vault>/.state/last-status.json`. This file is the ONE `.state/*` artefact that is committed to the dept repo (see `templates/dept-gitignore` — `!.state/last-status.json` exception). It exists so admins can verify enrollment health remotely without making bad inferences from incomplete GitHub contents (gitignored queue state, in-flight content, etc.).

Inspect any dept vault via:

```bash
~/.claude/skills/janus-brain/scripts/admin-inspect-vault.sh Janus-com/janus-prime-radiant-<dept>
```

The script fetches `.state/last-status.json` via `gh api`, pretty-prints queue counts, rescan timestamps, scope, and recent issues, then runs an anomaly scan (failed > 5, walk > 48h old, est_days_to_drain > 14, error/blocker issues in 24h, optional scope drift via `JB_DEPT_NORM_SCOPE`).

Snapshot schema (`version: 1`): counts + timestamps + scope summary only. No file paths, no content, no PII. Safe for every dept member to read.

## See also

- `~/.claude/skills/janus-brain/templates/personal-claude-md.md` — the per-person rulebook (lands as `people/<slug>/CLAUDE.md`)
- `~/.claude/skills/janus-brain/prompts/meeting-parser-subagent.md` — standup-schema meeting digest spec
- `~/.claude/skills/janus-brain/prompts/enrichment-subagent.md` — generic source enrichment + sensitivity classification
- `~/.claude/skills/janus-brain/config/departments.yaml` — locked dept vocabulary + per-person roster
- `REWRITE-SPEC.md` (repo root) — 2026-05-14 single-vault architecture spec

## Janus Prime Radiant programme

This skill implements the Janus Prime Radiant programme (Michael Bruck, programme owner) under the **single-vault model** (rewrite 2026-05-14). One GitHub repo per department; every employee in that dept clones it as their single Obsidian vault and contributes to it via Git. The personal repo + federation machinery from the earlier two-vault design has been deleted. A future read-only "CEO brain" skill will federate across dept repos — out of scope here. Substrate (Git on GitHub) per Michael's 2026-05-13 brief.
