---
type: lesson
slug: 2026-06-26-janus-brain-v0.4.6-aio-bug-and-ceo-settings-report
title: "Janus Brain v0.4.6 — bug report, fixes, CEO-tier settings to universalize, and enrollment health (for AIO / Jehad)"
created: 2026-06-26
updated: 2026-06-26
captured_by: bonaventure-wong
audience: org
sensitivity: dept
tags: [janus-brain, v0.4.6, aio, bugs, ceo-tier, enrollment, headless, cron, fireflies, lessons]
related: [office-of-ceo, 2026-06-05-janus-brain-update-aio-report, 2026-06-04-windows-enrollment-postmortem]
---

# Janus Brain v0.4.6 — bug report, fixes & CEO-tier settings to universalize

**For:** Jehad (AIO / repo owner) — to harden `Janusd-io/janus-brain-bootstrap` so the next enrollment + update has zero manual intervention.
**From:** Office of CEO enrollment (Bonaventure Wong), Windows 11 / PowerShell 7.6 / Claude CLI 2.1.x.
**Date:** 2026-06-26. **Update path:** `v0.1.5 (cc0d714)` → **production tag `v0.4.6`**.
**Companion docs:** [[2026-06-05-janus-brain-update-aio-report]], [[2026-06-04-windows-enrollment-postmortem]].

> **TL;DR.** The v0.4.6 update succeeded and the brain runs daily on autopilot via the Claude CLI (23/25 fires green, last 6 consecutive clean, queue drained to steady-state, Fireflies reachable from the CLI). **Two v0.4.6 design wins** retire our worst earlier bugs: the **quarantine model** (kills the auto-push privacy leak) and **native queue self-exclusion**. But the update needed **manual intervention** because of **3 bugs that block hands-off enrollment** (bootstrap doesn't install the skill; private-repo 404; `.state/` gitignore makes the health snapshot un-publishable). Plus **5 owner/CEO settings** we apply by hand still **revert on every reinstall** because the skill reads them from hardcoded files, not config. This report lists every item with the exact upstream fix.

---

## PART 1 — Bugs found & how we resolved them

Legend: **✅ fixed upstream in v0.4.6** · **🔧 worked around locally (needs upstream)** · **🟡 open (cosmetic)**

| # | Bug | Sev | Root cause | Status | Upstream fix for Jehad |
|---|-----|-----|-----------|--------|------------------------|
| 1 | **Queue self-poisoning** — the laptop walk enqueued the vault's own pages + the `janus-brain-bootstrap` repo into themselves (98% junk in a slice on 2026-06-05). | High | `build-enrollment-queue.py::_scan_laptop` walked `$HOME` without excluding the vault/bootstrap. | ✅ **Fixed in v0.4.6** — native `exclude_roots` + `_is_under()`, fed by `vault`, `scope.laptop_exclude_dirs`, and bootstrap path. | None — verified present. Keep it. |
| 2 | **Auto-push privacy leak** — the Obsidian-Git plugin auto-pushed *pre-classification* confidential content into dept-repo history (raced the sync). | High | Enrichment wrote into **tracked** paths before sensitivity was decided; 5-min auto-commit caught the intermediate state. | ✅ **Fixed in v0.4.6** — **quarantine model**: content extracts to gitignored `.incoming/`, and Phase 6 promotes to a tracked path **only after** classification. "Unclassified is never in a tracked path." | None — verified. This is the single most important fix; confirm it ships in every future release. |
| 3 | **Bootstrap does not install the skill.** `bootstrap-install.ps1` updates the repo + registers the task but leaves the skill on the OLD version. | **High** | Step 4 calls `install.ps1 -InstallAutoSync`, which in v0.4.6 is a **task-only mode that `exit`s (~line 686) before the skill `Copy-Item` (~line 974)**. The new files (e.g. `_remote_command_queue.ps1`) never land. | 🔧 Worked around — ran **full `install.ps1`** manually after the bootstrap. | In `bootstrap-install.ps1` Step 4, run the **full** `install.ps1` (it can do skill-copy **and** auto-sync), or make `-InstallAutoSync` perform the full install before the task block. **This blocks every hands-off update.** |
| 4 | **Public bootstrap one-liner 404s.** `iwr raw.githubusercontent.com/.../main/bootstrap-install.ps1 \| iex` fails. | Med | The repo is **private**; unauthenticated `raw.githubusercontent.com` returns 404. | 🔧 Worked around — fetched the script from the user's authenticated local clone (`git show v0.4.6:bootstrap-install.ps1`). | Either ship the bootstrap as a **release asset / `gh api` fetch** (auth-aware), or document the gh-authenticated one-liner. The current README one-liner cannot work for private-repo enrollees. |
| 5 | **`.state/` gitignore bug — admin health snapshot never publishes** (fleet-wide). `[14] Snapshot pushed to remote` failed; remote returns 404 for `.state/last-status.json`. | Med | `.gitignore` ignores the **whole** `.state/` dir, so `!.state/last-status.json` (and `!lint-report.json`, `!command-results.jsonl`) negations are **inert** — git can't re-include a file under a fully-ignored directory. | 🔧 Worked around — `git add -f .state/last-status.json` (once tracked, gitignore no longer blocks updates). | In `templates/dept-gitignore`, change `.state/` → **`.state/*`** so the `!` negations work. Migrate existing vaults (one-line script). |
| 6 | **Verifier check [16] is a false-positive** — passed while #5 was broken. | Low | [16] only greps that the `!.state/last-status.json` **line exists**, not that the file is actually trackable. | 🔧 n/a | Make [16] test *effective* tracking (`git check-ignore` should report NOT ignored), not text presence. |
| 7 | **Verifier check [13] date-parse failure** — `[13] Snapshot fresh` fails even when fresh. | Low | Cannot parse `snapshot_at` in US `MM/DD/YYYY HH:MM:SS`. | 🟡 Open (cosmetic). | Parse ISO/locale robustly. |
| 8 | **`include_recurring_meetings` is not a config knob.** Owner wants standups/1:1s included; skill skips them. | Low/feat | The standup/1:1 skip is **hardcoded** in `SKILL.md` Phase 3 step 2 + `meeting-parser-subagent.md`; no config gate. | 🔧 Re-applied to both files (reverts each reinstall). | Honor `scope.include_recurring_meetings` (default = skip for normal users; this owner sets it true). See Part 2. |
| 9 | **OneDrive/CrossDevice not excluded by default on Windows.** | Low | `WINDOWS_SKIP_DIRS` lacks cloud roots; only *offline* placeholders are skipped (via `_is_windows_special`), so locally-cached cloud files are walked. | 🔧 Set `scope.laptop_exclude_dirs: ["~/OneDrive","~/CrossDevice"]` (durable — read natively). | Consider default-excluding `~/OneDrive` + `~/CrossDevice` for Windows enrollments, or document the knob in the CEO template. |
| 10 | **Tesseract PATH false-negative** (2026-06-05). Installer reported "tesseract missing — install manually" though it was installed. | Low | `Get-Command tesseract` ran **before** PATH refresh after the winget install. | 🔧 Added `C:\Program Files\Tesseract-OCR` to user PATH; OCR verified (`tesseract 5.4.0`). | After a winget install, probe the package's default install dir + `Refresh-PathFromRegistry` before declaring a tool missing. |
| 11 | **Reinstall reverts local skill patches (META).** Every hand-fix to files under `~/.claude/skills/janus-brain/` is wiped by the next `install.ps1`. | Med | The installer copies the repo skill over the install dir. | n/a (inherent) | **Architectural principle:** anything owner-specific must live in `autopilot.yaml` (preserved across installs) **and be read by skill code** — never hardcoded in skill files. This is what makes #8 durable. |

**Already-leaked history (2026-06-05 incident):** the pre-quarantine confidential blobs remain in older pushed commits. Owner decision stands: **leave history as-is** (no force-push). v0.4.6's quarantine model prevents recurrence.

---

## PART 2 — CEO / owner settings we applied by hand that should become UNIVERSAL

These are the customizations this Office-of-CEO machine needs. Today some live durably in `autopilot.yaml` (good) and some are hand-edits to skill files that **revert on every update** (bad). To make CEO-tier "set once, survives forever," Jehad should make each one **native + config-driven** in the repo.

| Setting / behavior | What we did locally | Where it lives now | What Jehad should do to universalize |
|---|---|---|---|
| **Confidential never deleted, always kept** | Relocate confidential/self → `private/` (gitignored), never `rm`. | ✅ v0.4.6 quarantine + "do not delete, supersede" cover this natively; knob `scope.confidential_never_delete: true` documents intent. | Make `confidential_never_delete` an **explicit, documented guarantee** read by the appliers (so a future refactor can't reintroduce delete-to-scrub). Keep quarantine. |
| **Include standups / 1:1s** (full meeting coverage) | Un-skip recurring meetings. | 🔧 Hand-edits to `SKILL.md` Phase 3 + `meeting-parser-subagent.md` (**revert on reinstall**); knob `scope.include_recurring_meetings: true` in `autopilot.yaml` (preserved but currently inert). | Gate the standup/1:1 skip on `scope.include_recurring_meetings` (default `false` = skip; CEO sets `true`). Then the knob alone controls it — no file edits. |
| **Exclude cloud-sync roots from scope** | Don't walk `~/OneDrive`, `~/CrossDevice`. | ✅ Durable: `scope.laptop_exclude_dirs: ["~/OneDrive","~/CrossDevice"]` (read natively by v0.4.6). | Add these to the **Windows CEO-tier default** `laptop_exclude_dirs` so it's there from enrollment. |
| **Sensitivity floor** | `sensitivity_floor: confidential`. | ✅ In `autopilot.yaml` (preserved); also in bootstrap `$CeoTierYaml`. | Already universal in the CEO template. Keep. |
| **Scope lock** | `scope_locked: true` so `--reset` can't widen scope. | ✅ Preserved; in `$CeoTierYaml`. | Already universal. Keep. |
| **Publishable health snapshot** | Force-track `.state/last-status.json`. | 🔧 Local force-track (works because tracked files bypass gitignore). | Fix via bug #5 (`.state/*`) so it's automatic for everyone. |

**Important nuance about scope for this machine.** The bootstrap `$CeoTierYaml` sets a *narrow* default (`laptop_root: "~/Documents"`, `max_files: 3000`). **This owner runs whole-home** (`laptop_root: "~"`, `max_files: 50000`) under an explicit, informed authorization (recorded in `scope_locked_reason`, re-confirmed 2026-06-26). So this vault is a **documented exception to the narrow CEO default** — not a misconfiguration. Both modes should remain supported; the CEO template stays narrow, and whole-home requires explicit owner sign-off (as here).

---

## PART 3 — Enrollment health (daily autopilot, Fireflies, cron)

**All three questions: YES, with one operational caveat.** Evidence below is from this machine on 2026-06-26.

### Q1 — Does it run daily on autopilot via the CLI? **YES.**
- The Windows Scheduled Task `JanusBrainSync` runs `pwsh.exe … headless-sync.ps1`, which calls **`claude -p "/janus-brain sync"`** headlessly (no GUI).
- **Fire history: 25 fires logged, 23 success / 2 fail.** The **last 6 consecutive fires (2026-06-23 → 06-25, both daily slots) all `exit=0`.** The 2 failures were 2026-06-16 and 06-19 (transient `claude exit=1`); the system **auto-recovered** — the **work queue has fully drained** (`mode: steady-state`, `queue_drained_at: 2026-06-25`).
- Order of operations is safe: laptop slice completes + pushes first, then a **bounded** Fireflies meeting pass — so a Fireflies hiccup can't strand laptop work.

### Q2 — Does the CLI have Fireflies access? **YES.**
- `claude mcp list` (run headless) → **`claude.ai Fireflies … ✓ Connected`** (also Google Drive ✓, Slack ✓).
- The pipeline is using it: `last-status.json` shows the `fireflies` scope active (21 processed) and `meeting-intelligence` ran (36). Meetings are being digested.

### Q3 — Are the cron jobs reliable now and in future? **YES, with one caveat.**
- Task state **Ready**; correctly configured by v0.4.6:
  - Shell: **pwsh 7.6.3** (verifier [9] passes).
  - Hardening baked into the task action: `$env:PYTHONUTF8='1'` (kills the old cp1252 crash) + `$env:JB_SKILL_VERSION='v0.4.6'`.
  - Triggers: **daily 12:00 + 17:00 LOCAL**; `StartWhenAvailable=True`, `RunOnlyIfNetworkAvailable=True`.
- **The one caveat (by design):** `LogonType=Interactive` → the task **only fires while the user is logged into Windows** (the CLI needs the user's authenticated session). If the laptop is off/logged-out at 12:00 & 17:00, that fire is skipped and `StartWhenAvailable` catches up at next logon. This is acceptable for a personal laptop but worth stating to every enrollee. (A future option: a logon/idle trigger or a "catch-up on wake" fire.)
- The 2 historical failures were transient and are not systemic; no recurring failure pattern. `LastRunTime` currently shows the "never run since re-registration" sentinel (`30/11/1999`, code `267011`) only because the update re-created the task; it repopulates after the next fire.

---

## PART 4 — Prioritized AIO action checklist

**P0 — blocks hands-off enrollment/update (do first):**
1. **Bug #3** — make `bootstrap-install.ps1` actually install the skill (run full `install.ps1`, or fix `-InstallAutoSync` to full-install).
2. **Bug #4** — fix the private-repo install path (release asset / `gh api`, or doc the authenticated one-liner).

**P1 — correctness / privacy / fleet visibility:**
3. **Bug #5** — `templates/dept-gitignore`: `.state/` → `.state/*` (+ migrate existing vaults) so health snapshots publish.
4. **Bug #6** — verifier [16] should test effective tracking, not text presence.
5. Confirm the **quarantine model (#2)** and **queue self-exclusion (#1)** remain in every future release (regression guard).

**P2 — make CEO/owner settings universal (stop the reinstall treadmill):**
6. **Bug #8** — gate standup/1:1 skip on `scope.include_recurring_meetings`.
7. **Bug #9** — Windows CEO default `laptop_exclude_dirs` includes `~/OneDrive`, `~/CrossDevice`.
8. **Bug #11 (principle)** — keep all owner-specific behavior in `autopilot.yaml`-read code paths, never hardcoded skill files.
9. Document the **whole-home CEO exception** (this vault) vs the narrow CEO template default.

**P3 — cosmetic:**
10. **Bug #7** — verifier [13] robust date parsing.
11. **Bug #10** — installer probes install dir + refreshes PATH before declaring a tool missing.

---

*Generated for the AI Office. Contains no PII — incident specifics (the 2026-06-05 confidential docs) are referenced generically and remain only in the owner's gitignored `private/` tree.*
