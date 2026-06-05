---
type: lesson
slug: 2026-06-05-janus-brain-update-aio-report
title: "Janus-brain update v0.1.5 → cc0d714 on Windows — update report, fixes & daily-ops status (Office of CEO)"
created: 2026-06-05
updated: 2026-06-05
captured_by: bonaventure-wong
audience: org
sensitivity: dept
tags: [janus-brain, update, windows, headless-sync, security, daily-ops, lessons]
related: [office-of-ceo, 2026-06-04-windows-enrollment-postmortem]
---

# Janus-brain update report — v0.1.5 → cc0d714 (Office of CEO, Windows)

**Who:** Bonaventure Wong, Office of CEO · **Repo:** `Janus-com/janus-prime-radiant-office-of-ceo`
**Machine:** Windows 11, PowerShell 7.6.2, Claude CLI 2.1.162 · **Date:** 2026-06-05 (Asia/Dubai, +04:00)
**Why this doc:** Records how the **first post-enrollment update** went on Windows, the bugs hit and fixed during the verifying sync, what is confirmed working with no issues, and the current state of daily brain operations. Written for the **AI Office** to harden the skill and to track one open security item the owner has ruled on. Companion to [[2026-06-04-windows-enrollment-postmortem]].

> **TL;DR** — Update applied cleanly: repo pulled `v0.1.5 → cc0d714` (+8 commits: multi-agent layer, evolution loop, agent ledger, headless-sync parity, Windows hardening), skill re-installed (78 → 88 files), headless auto-sync refreshed to **Claude-CLI mode** at 12:00/17:00 local, OCR fixed and confirmed. A verifying `/janus-brain sync` ran clean (exit 0) but surfaced **one high-severity design flaw (queue self-poisoning), one applier bug, and a privacy incident from the Obsidian-Git auto-push racing the sync**. The laptop slice completed and pushed; lint dropped 194 → 14 errors, **0 blockers**. Daily ops are healthy and on track to drain in ~2.5 days. **5 items marked ⬆️ for AIO to upstream.**
>
> **⚠️ Key lesson for AIO:** **re-running `install.ps1` reverts any local script patches** (it copies the repo's scripts over `~/.claude/skills/janus-brain/`). cc0d714 had absorbed most of the 2026-06-04 Windows enrollment fixes (YAML backslash quoting, UTF-8 lint, `walk-and-filter` exclusions) but **not** the `build-enrollment-queue.py` vault/bootstrap/OneDrive exclusions — which silently regressed and re-poisoned the queue. Every un-upstreamed local fix is a reinstall-time landmine; all must be merged into the repo.

---

## 1. What the update changed

- **Source repo:** `~/Documents/janus-brain-bootstrap` was pinned at detached tag `v0.1.5` (`4987b3f`). Fast-forwarded `main` to `cc0d714` (+8 commits). Note: the **latest released tag is still `v0.1.5`** but `main` carries 8 unreleased commits — the "latest version" lives on `main`, not on a tag. ⬆️ *AIO: consider cutting a `v0.1.6` tag so enrollees can pin to a release rather than tracking `main`.*
- **Commits pulled:** `Harden pandas setup for Windows enrollment` · `Fix Windows enrollment postmortem issues` · `Harden general enrollment bootstrap and sync` · `Add living brain evolution loop` · `Add macOS headless auto-sync parity` · `Implement multi-agent orchestration layer` · `Add specialist agent ledger records` · `Tighten headless sync parity`.
- **Installer:** `install.ps1` re-run — backed up prior skill to `janus-brain.bak`, copied **88 files**, verified all required files present. The vault was **not** touched (no re-enrollment; existing vault reused as designed).
- **Headless auto-sync refreshed:** `install.ps1 -InstallAutoSync` re-registered the `JanusBrainSync` scheduled task in **headless Claude-CLI mode** (`headless-sync.ps1`), firing 12:00 + 17:00 **local** time.

---

## 2. What is confirmed working (no issues)

- **Install verification** (`install.ps1 -Check`): skill installed; git, gh, python, python3 shim, bash (Git Bash), pandas/openpyxl all ✓.
- **Auth:** `gh` authenticated (`bonaventurew-Janus`, scopes `gist, read:org, repo`); Claude CLI authenticated (Bonaventure Wong / bonaventurew@janusd.com).
- **MCP visibility to the CLI** (`claude mcp list`): **Fireflies ✓, Google Drive ✓, Slack ✓** connected. Asana / Google Calendar / Gmail / Notion / monday / Linear / Figma / Canva show "needs auth" — **not required** by Janus-brain; no action.
- **Extraction toolchain complete:** `pdftotext` (poppler) ✓, `pandoc` ✓, `pandas` ✓, and **`tesseract` v5.4.0 OCR ✓** (see fix #5). English + OSD language data present.
- **Vault integrity:** present at `%USERPROFILE%\janus\prime-radiant`, remote `Janus-com/janus-prime-radiant-office-of-ceo`, `origin/main` in sync, working tree clean. No data loss from the update.
- **System clock:** correct (`2026-06-05 +04:00`). The scheduler's `LastRunTime = 11/30/1999` is the Windows **"never-run sentinel"** (`LastTaskResult 267011 = SCHED_S_TASK_HAS_NOT_RUN`) after re-registration — **not** a clock or sync fault.

---

## 3. Issues hit during the update + verifying sync, and their fixes

### A. Fixed in this session (operator-side)
1. **Tesseract false-negative on Windows.** `install.ps1` reported `tesseract missing — install manually`, but the UB-Mannheim package was in fact already installed at `C:\Program Files\Tesseract-OCR\`; the installer's `Get-Command` check ran before PATH refreshed in the same session.
   - **Fix now:** confirmed `tesseract v5.4.0` works, added its dir to the user PATH. OCR is operational.
   - ⬆️ **AIO action:** in `Test-Cmd`, after a winget install also probe the package's default install dir (and `Refresh-PathFromRegistry`) before declaring failure, so OCR isn't wrongly reported missing.
2. **Duplicate skill `janus-brain.bak`.** The installer's backup copy sits *inside* `~/.claude/skills/`, so Claude loaded it as a second `janus-brain.bak` skill.
   - **Fix now:** removed the `.bak` directory; only `janus-brain` remains.
   - ⬆️ **AIO action:** write the backup outside the skills root (e.g. `~/.claude/skill-backups/`) so it is never surfaced as a duplicate skill.
3. **Headless fires default `JB_PERSON=unknown`.** The scheduled task does not set `JB_PERSON`, so `headless-sync.ps1` runs the incremental rescan with `--person unknown`. The orchestrator recovers the slug from the vault, but the ledger records `person` correctly only after that.
   - **Fix now:** ran the manual sync with `JB_PERSON=bonaventure-wong` set.
   - ⬆️ **AIO action:** auto-detect the single `people/<slug>/` subtree in `headless-sync.ps1`/`.sh` when `JB_PERSON` is unset.

### B. Found and fixed by the orchestrator during the sync (need upstream fixes)
4. **🔴 Queue self-poisoning (high severity).** The claimed 200-item slice was **98% junk**: 178 copies of the vault's own `concepts/`/`decisions/` pages + 18 of the `janus-brain-bootstrap` skill's own docs, and only **4 genuine user files**. The cold-walk had enqueued the vault and the bootstrap clone into themselves.
   - **Fixed this run:** deleted the 196 junk extracts and **purged 1,071 poisoned queue entries** (1,053 vault-self + 18 bootstrap). **955 genuine items remain pending.**
   - **Root cause confirmed:** `build-enrollment-queue.py::_scan_laptop()` (the script the headless rescan uses) walks the home root but is **never passed the vault path**, so it descends into both the vault and the bootstrap repo. `walk-and-filter.py` *does* exclude them; the queue builder does not. The cc0d714 reinstall reverted the prior local guard.
   - **Re-applied locally this session:** added a vault + `Documents/janus-brain-bootstrap` prune to `_scan_laptop`, and re-added `OneDrive`/`CrossDevice` to `WINDOWS_SKIP_DIRS` (owner scope decision). Verified by dry-run: full walk dropped **2,387 → 1,316 genuine laptop files**, no hang. ⚠️ **This is a local patch the next reinstall will revert.**
   - ⬆️ **AIO action (priority):** upstream the exclusion into `build-enrollment-queue.py::_scan_laptop` (pass the vault path + bootstrap path and prune them) so it is not lost on the next update. This is the single biggest correctness bug this run.
5. **Applier glob mismatch → stale-manifest replay.** `apply-enrichment-digests.py` globs `chunk_*.json` (underscore); leftover prior-fire manifests in `.state/ingest/` were re-applied and moved 138 already-published docs into `private/`.
   - **Fixed this run:** reverted the erroneous moves and archived the stale manifests.
   - ⬆️ **AIO action:** namespace ingest manifests per `run-id` and clear/relocate `.state/ingest/` at the start/end of each fire so a later fire can't replay an earlier one.
6. **cp1252 encoding** surfaced as a root cause on some Windows reads (recorded by the orchestrator). ⬆️ **AIO action:** force `encoding="utf-8"` on all text reads/writes in the Python scripts.

---

## 4. 🔒 Security incident (owner has ruled — recorded for the AIO)

**What happened.** The 4 genuine files in the slice were all **confidential third-party HR/legal documents**. The sensitivity classifier correctly scored them `confidential` and the applier routed them to local `people/<slug>/private/` (gitignored) — they are **not** in the working tree and will **not** be pushed going forward.

**The leak.** The **Obsidian Git community plugin auto-commits and pushes every 5 minutes** and **raced the sync**, capturing pre-classification intermediate states into git history (`vault backup` commits ~14:19–14:30) **before** the orchestrator could move the files. Those commits were **already pushed** to the dept repo, so the content is reachable via `git show <sha>:<path>` by the repo's readers even though `HEAD` (`477dbeb`) is clean.

**Owner decision (Bonaventure Wong, 2026-06-05):**
- **Leaked history: leave as-is**, consistent with the standing `push-all` policy. No `filter-repo`, no force-push, no collaborator re-clone.
- **Auto-push race: leave the Obsidian Git plugin enabled** (the confidential files are now in gitignored `private/`, so the documents themselves won't re-leak).

**Residual risk to note:** the historical commits remain on the remote and should be treated as already-exposed. ⬆️ **AIO action (design, independent of this owner's choice):** the orchestrator should classify sensitivity **before** any content lands on a committable path, or hold a commit-lock that pauses the Obsidian-Git plugin during a fire, so a future enrollee's confidential content cannot reach pushed history via the auto-push race.

---

## 5. Verifying-sync results (`/janus-brain sync`, 14:16–14:45, exit 0)

- **Mode:** background-fill, autopilot, scope-locked. 5 parallel sonnet enrichment subagents.
- **Slice:** claimed 200, extracted & enriched 200; laptop slice **committed and pushed** (`477dbeb`).
- **Agent ledger (last by scope):** sensitivity-classifier processed 200 (remaining 0) · graph-linker 149 backlinks (remaining 12) · evolution 78 candidates, 7 link repairs + 20 decision edges · inbox sweep 1 · orchestrator slice complete.
- **Lint progression:** 194 → 17 → 15 → **14 errors / 9 warnings, 0 blockers.** The 14 are pre-existing (the `anthropic-singapore-office` cluster, a `janus.md` collision, prior-fire project pages) — not introduced by this run.
- **Fireflies (step B):** deferred this fire (laptop work prioritized; nothing stranded). Next scheduled fire will pick up meetings.

---

## 6. Daily operations status

- **Scheduler:** `JanusBrainSync` registered, headless Claude-CLI mode, **next fire 17:00 local today**, then 12:00 + 17:00 daily. Requires the user logged into Windows with network at fire time (task runs as the interactive user).
- **Queue health (post-sync):** pending **955**, in_progress 0, done 204, failed **0**, skipped 1,228 (the skipped count includes the purged poison + content-dedup). Per-fire capacity 200 → **~5 fires / ~2.5 days to drain**, inside the 7-day target. ✅
- **Rescan health:** laptop + Obsidian rescans current (within the hour). **`Fireflies fetch: never`** — headless fires currently defer Fireflies, so this warning persists. ⬆️ **AIO action:** confirm whether the headless CLI can drive the Fireflies MCP (it shows ✓ Connected to the CLI) and, if so, let a fire run the ≤10-meeting parse; otherwise document that meeting ingestion is interactive-only on this profile.
- **Live vault sync:** Obsidian Git plugin auto-pull/commit/push every 5 min while Obsidian is open (per owner decision, left enabled).
- **Evolution loop:** active — 78 maintenance candidates queued; pulse notes committed.

---

## 7. AIO upstream checklist (⬆️)

1. **Exclude vault root + `janus-brain-bootstrap` + OneDrive/CrossDevice from `build-enrollment-queue.py::_scan_laptop`** (fix #4 — priority; caused 98% junk). *Re-applied locally this session; will revert on next reinstall until upstreamed.*
2. **Namespace ingest manifests per run-id / clear `.state/ingest/` per fire** (fix #5 — prevents stale-manifest replay).
3. **Classify sensitivity before content is committable, or pause Obsidian-Git during a fire** (§4 — privacy design).
4. **Force UTF-8 on all Python file I/O** (fix #6 — Windows cp1252).
5. **Installer:** probe default install dir after winget (tesseract false-negative, fix #1); write skill backup outside `~/.claude/skills/` (fix #2); auto-detect person slug in headless wrapper (fix #3).
6. **Release hygiene:** tag a `v0.1.6` so enrollees pin to a release, not `main`.
7. **Honor two new owner-preference knobs as first-class config** (added to this owner's `autopilot.yaml` `scope:` block 2026-06-05; the SKILL.md/prompt wiring that reads them is local and reverts on reinstall — upstream both the knobs and the wiring):
   - `scope.include_recurring_meetings` (default false) — when true, Phase 3 step 2 and `meeting-parser-subagent.md` must NOT skip standups/1:1s/one-on-ones. This owner wants full meeting coverage.
   - `scope.confidential_never_delete` (default true is safest) — make the **PRIVACY HARD RULE** canonical: confidential/self artifacts (incl. derived stubs + `questions/` escalations) are **relocated to `private/`, never deleted**, even when scrubbing a leak from the working tree. The 2026-06-05 leak cleanup *deleted* 2 escalation questions + 2 stubs; that should have been a relocate.
8. **Optional:** archive resolved `ingest-*` questions to `questions/.resolved/` instead of deleting, so the answered-history is browsable in Obsidian (not only via git).
