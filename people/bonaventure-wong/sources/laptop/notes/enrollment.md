---
type: source
source_type: laptop
title: ENROLLMENT
slug: enrollment
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.90
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\ENROLLMENT.md'
original_size: 15101
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Onboarding guide for the Janus Prime Radiant programme; internal dept tooling docs with no credentials."
---
> **Related:** [[janus-brain-bootstrap]], [[jehad-altoutou]], [[michael-bruck]], [[fireflies]], [[obsidian]], [[github]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# ENROLLMENT

_Extracted from `Documents/janus-brain-bootstrap/ENROLLMENT.md` on 2026-06-05._

# Enrollment — onboarding a Janus employee into the Prime Radiant programme

This guide walks one employee from zero to a working Janus brain: a **single GitHub-backed Obsidian vault** at `~/janus/prime-radiant/` on macOS or `%USERPROFILE%\janus\prime-radiant\` on Windows — a clone of their department's shared Prime Radiant repo — populated with their other local Obsidian vaults + Fireflies + selected laptop content. Per-person content lives in `people/<your-slug>/` inside that shared repo. Multiple teammates contribute to the same dept repo over time.

> **2026-05-14 rewrite.** This document describes the single-vault model from [`REWRITE-SPEC.md`](REWRITE-SPEC.md). The earlier two-vault model (separate private personal repo + dept clone + federation) has been retired. See [HANDOVER.md §15](HANDOVER.md) for the migration story.

**Time:** ~15-30 minutes for installer + foreground quick run on a healthy machine. Full historical laptop / Obsidian / Fireflies ingestion continues in background slices over the next 7 days. A cold Windows machine may ask for OS-level installer, browser login, or permission prompts during setup.

**Substrate:** Git on GitHub under the `Janusd-io` org. Each dept gets one private repo (`Janusd-io/janus-prime-radiant-<dept>`), and every employee in that dept clones it as their single Obsidian vault. Sync runs continuously via the Obsidian Git plugin — no cron jobs.

---

## What you'll end up with

```text
~/janus/prime-radiant/                          ← macOS
%USERPROFILE%\janus\prime-radiant\              ← Windows
                                                  single clone of your dept repo
├── decisions/, projects/, processes/, vendors/, concepts/, people/   ← dept-shared
├── people/<your-slug>/
│   ├── .config.yaml          ← task_tracker, primary_dept, …
│   ├── CLAUDE.md             ← rules for your subtree
│   ├── self.md
│   ├── sources/              ← dept-visible (Obsidian-vault notes, laptop docs)
│   ├── meetings/             ← dept-visible meeting digests with Fireflies links
│   ├── private/              ← GITIGNORED (sensitivity=self|confidential)
│   └── .review-queue.md      ← GITIGNORED (low-confidence sensitivity items)
└── .gitignore
```

---

## Auto-sync on Mac and Windows

Background ingestion uses the Claude CLI headless runner by default on both
macOS and Windows. It does not drive Claude Desktop, does not steal focus, and
does not skip just because the employee is actively using the laptop.

macOS:
```bash
./install.sh --install-auto-sync                         # default: 12:00 + 17:00 LOCAL
./install.sh --install-auto-sync --times 09:00,18:00     # override times
./install.sh --auto-sync-status
./install.sh --uninstall-auto-sync
```

Windows:
```powershell
.\install.ps1 -InstallAutoSync                            # default: 12:00 + 17:00 LOCAL
.\install.ps1 -InstallAutoSync -Times @('09:00','18:00')  # override times
.\install.ps1 -AutoSyncStatus
.\install.ps1 -UninstallAutoSync
```

Claude CLI must be authenticated and able to see required MCP/connectors. If
auth or connector access is missing, the scheduled run exits non-zero and logs
details to `~/.config/janus-brain/headless-sync.log*` on macOS or
`%USERPROFILE%\.config\janus-brain\headless-sync.log*` on Windows.

## Windows employees: read this first

The skill ships with a Windows installer and works on Windows 10/11 — but the toolchain differs from macOS. **Run everything from PowerShell 7+ (not Command Prompt)** for best compatibility.

**Install:**
- Use `install.cmd` (double-click) or `install.ps1` (from PowerShell) — **never** `install.sh`.
- Re-run anytime with `.\install.ps1 -Check` to verify.

**Expected human approvals during Windows setup:**
- Windows/UAC or `winget` installer approval for missing tools.
- GitHub browser login if `gh` is not already authenticated.
- Claude Desktop permission prompts for the Code tab's terminal/tool calls.
- Claude CLI login / connector prompts if the CLI cannot see a required tool that Claude Desktop already had.

The installer should not ask the employee to manually install Python packages such as pandas/openpyxl. If it cannot install them automatically, treat that as an installer bug and capture the error.

**Migrating from the previous single-fire daily auto-sync (pre-2026-06-01):**

```powershell
.\install.ps1 -UninstallAutoSync
.\install.ps1 -InstallAutoSync
```

(macOS: `~/.claude/skills/janus-brain/scripts/install.sh --uninstall-auto-sync` followed by `--install-auto-sync`. Or run the repo's `install.sh` directly: `~/Documents/janus-brain-bootstrap/install.sh --uninstall-auto-sync && ~/Documents/janus-brain-bootstrap/install.sh --install-auto-sync`.)

**Required prereqs (installed automatically by the installer if missing):**
- Python 3.10+ (`Python.Python.3.12`)
- Git for Windows — ships **Git Bash**, which Claude Desktop uses to invoke the skill's internal `.sh` scripts (`Git.Git`)
- GitHub CLI (`GitHub.cli`)
- Obsidian for Windows (manual download from <https://obsidian.md>)

**Optional prereqs for full Phase 4.5 content extraction:**
- **Pandoc** (`JohnMacFarlane.Pandoc`) — `.docx` → markdown
- **Tesseract** (`UB-Mannheim.TesseractOCR`) — image OCR
- **Poppler for Windows** (`pdftotext` + `pdfimages`) — PDF text & image extraction. winget has no first-party package; grab a build from <https://github.com/oschwartz10612/poppler-windows> and add its `bin/` to `PATH`. Without it, PDFs degrade gracefully (skipped, not erroring).
- `pandas` + `openpyxl` (auto-installed and verified by the installer; `extract-content.py` also retries once at point of use) — `.xlsx` extraction.

**Known Windows limitations:**
- Headless auto-sync requires the Claude CLI. The installer no longer schedules the GUI `SendKeys` fallback by default because it can skip while the employee is active.
- Claude CLI must be authenticated and have access to the same required connectors/MCP tools. If connector auth is missing, the scheduled run exits non-zero and writes logs to `%USERPROFILE%\.config\janus-brain\headless-sync.log*` instead of failing silently.
- Paths inside the vault use forward-slash form internally (the applier normalizes). Git for Windows handles LF/CRLF via `core.autocrlf`; the skill scripts always write LF.
- The internal `.sh` scripts (e.g. `bootstrap-dept-vault.sh`, `scaffold-person-subtree.sh`) run under Git Bash. Make sure `C:\Program Files\Git\bin` is on `PATH` — `install.ps1` warns if it's missing.

The remainder of this document uses macOS / Linux command examples (`brew`, `~/`). Windows users: substitute `winget` for `brew`, and `$env:USERPROFILE` for `~/`. Inside Git Bash, `~/` works as expected.

---

## 1. Prerequisites (~2 min)

1. **Claude Desktop** is installed and has the Code (or Cowork) tab. The Fireflies connector is connected (Settings → Connectors). Obsidian sources are read directly from your local vaults — no connector needed.
2. **GitHub access is ready.** The installer checks for `gh`, installs it if missing, then starts `gh auth login --web` if the employee is not authenticated. Choose GitHub.com, HTTPS, and browser login. Your GitHub account must be a member of the `Janusd-io` org with access to your dept's Prime Radiant repo. If not, ping Jehad or Michael.
3. **Obsidian** is installed (free download from <https://obsidian.md>). On Windows, Git for Windows / Git Bash is required because the skill's bootstrap helpers are Bash scripts.

## 2. Install the skill (~1 min)

macOS:
```bash
gh repo clone Janusd-io/janus-brain-bootstrap ~/Documents/janus-brain-bootstrap
~/Documents/janus-brain-bootstrap/install.sh
```

Windows PowerShell:
```powershell
gh repo clone Janusd-io/janus-brain-bootstrap "$env:USERPROFILE\Documents\janus-brain-bootstrap"
& "$env:USERPROFILE\Documents\janus-brain-bootstrap\install.ps1"
```

If the repo is already open in Claude Code, just run the installer from that repo. On macOS it auto-installs Homebrew if needed, then `python@3.12`, `gh`, and `pandoc`. On Windows it uses `winget` for Git, GitHub CLI, Python 3.12, Pandoc, and Tesseract where available.

Restart Claude Desktop after install so the new skill loads.

Verify anytime:

macOS: `~/Documents/janus-brain-bootstrap/install.sh --check`

Windows: `& "$env:USERPROFILE\Documents\janus-brain-bootstrap\install.ps1" -Check`

## 3. Run `/janus-brain` (~10–20 min)

Open Claude Desktop → Code or Cowork tab → New chat → type `/janus-brain`.

The skill autopilots through 8 phases:

| Phase | What happens |
| --- | --- |
| **0. Pre-flight** | Verifies tools, MCP connectors, vault-root hygiene |
| **1. Identity + task tracker** | Asks you to confirm your name + dept, then asks which task tracker (Linear / Monday / Asana / Notion tasks / none / other) for action-item formatting |
| **2. Bootstrap + scaffold** | `bootstrap-dept-vault.sh` clones (or creates an empty private repo and builds the bundled scaffold) `Janusd-io/janus-prime-radiant-<your-dept>` to `~/janus/prime-radiant/`. `scaffold-person-subtree.sh` creates your `people/<slug>/` subtree |
| **3. Source pulls** | Other local Obsidian vaults → `people/<slug>/sources/obsidian/<vault-name>/`. Fireflies meetings → `people/<slug>/meetings/` (note links to Fireflies for the transcript) |
| **3.5. Meeting parser** | One Claude subagent per meeting, in parallel. Produces a standup-schema digest (Summary · Decisions · Action items · 🎯 This week · 🏔️ Long horizon · Findings · Open questions · Blockers · Tool mentions · Topics · Related). Raw transcripts stay in Fireflies; the meeting note links back to the Fireflies transcript. Action items are formatted per your `task_tracker` |
| **4. Laptop walk** | Autopilot uses the locked scope from `~/.config/janus-brain/autopilot.yaml`; interactive mode may ask if scope needs narrowing |
| **4.5. Content extraction** | pdftotext / pandoc / pandas / tesseract → markdown. Autopilot uses config defaults; interactive mode may ask extraction breadth |
| **5. Enrichment + sensitivity** | Parallel Claude subagents enrich each source and classify sensitivity (`dept` / `self` / `confidential`) with a confidence score |
| **6. Apply + sensitivity routing** | Decisions / projects / concepts written to vault root. Sources scored `self`, `confidential`, or `dept` <0.7 confidence are moved to `people/<slug>/private/` (gitignored). Low-confidence items also logged to `.review-queue.md` |
| **7. Lint + report + push gate** | Vault lint summary + diagnostic report; blocker issues stop before push |
| **8. Commit + push + open** | `git add && commit && push` from the single vault to the dept repo, then opens Obsidian |

You'll see the final summary block after the foreground run; Obsidian opens automatically. Background auto-sync continues draining the queue after first enrollment.

## 4. Enable Obsidian Git plugin (one-time, ~2 min)

The skill can't install Obsidian community plugins for you (Obsidian gates that behind its UI):

1. Open `~/janus/prime-radiant/` on macOS or `%USERPROFILE%\janus\prime-radiant\` on Windows in Obsidian (the vault switcher should already show it).
2. Settings → Community plugins → Turn on (one-time per vault; accept disclaimer).
3. Browse → search **Git** → install **Git by vinzent03** → Enable.
4. Settings → Git → set:
   - Auto pull interval (minutes): **5**
   - Auto pull on startup: **on**
   - Auto backup interval (minutes): **5**
   - Commit message template: `vault backup: {{date}} {{hostname}}`
   - Pull strategy: **rebase**

That's it — your vault now pulls teammates' work every 5 min and pushes your own edits every 5 min while Obsidian is open.

## 5. Daily use

| Command | Purpose |
| --- | --- |
| `/janus-brain sync` | Pull yesterday's Obsidian + Fireflies, re-enrich any new laptop files, push |
| `/janus-brain status` | Health check (vault size, last sync, review-queue length) |
| `/janus-brain exclude <pattern>` | Add a pattern to your privacy filter |
| `/janus-brain reset` | Wipe local state metadata (keeps the vault) |

## 6. Sensitivity routing — what stays private

The Phase 5 classifier scores every source as one of:

- **`dept`** (default) → stays in `people/<slug>/sources/` and `people/<slug>/meetings/`, pushed to the dept repo.
- **`self`** → personal context (1:1 notes, journal entries) → moved to `people/<slug>/private/` (gitignored).
- **`confidential`** → credentials, HR/salary, legal, health, family, personal finance → moved to `people/<slug>/private/` (gitignored).

Anything scored under 0.7 confidence is also appended to `people/<slug>/.review-queue.md` (also gitignored) so you can confirm or move the file by hand.

You can also explicitly mark a file `sensitivity: self` or `sensitivity: confidential` in its frontmatter; the next sync will re-route it.

## 7. Troubleshooting

| Symptom | Fix |
| --- | --- |
| `gh auth login` fails | Make sure you're using a personal-access GitHub account with `Janusd-io` membership |
| `bootstrap-dept-vault.sh: REFUSED — $LOCAL is already a git repo with a different remote` | You have an old vault at `~/janus/prime-radiant`. Move it (`mv ~/janus/prime-radiant ~/janus/prime-radiant.bak`) and re-run |
| Vault root inside iCloud / Drive / Dropbox / OneDrive | The bootstrap refuses. Move your `~/janus/` or `%USERPROFILE%\janus\` outside those sync layers |
| Fireflies MCP shows zero results | Settings → Connectors in Claude Desktop; re-auth the connector |
| No external Obsidian vaults discovered | Non-fatal. To add one: open any non-Prime-Radiant folder via Obsidian's "Open folder as vault" so it gets registered in `obsidian.json`, then re-run `/janus-brain sync` |
| Subagent chunk fails | Re-dispatch that specific chunk; idempotent |
| `git push` fails | macOS: `git -C ~/janus/prime-radiant remote -v`; Windows: `git -C "$env:USERPROFILE\janus\prime-radiant" remote -v`; then run `gh auth status` and surface the error |

## 8. Migrating from the old two-vault layout

If you previously had `~/janus/prime-radiant/personal/` + `~/janus/prime-radiant/ai-office/`:

1. **Archive** your old personal repo on GitHub (`Janusd-io/janus-prime-radiant-personal-<slug>`).
2. **Delete** both local clones:
   ```bash
   rm -rf ~/janus/prime-radiant/personal ~/janus/prime-radiant/ai-office
   ```
3. **Re-run** `/janus-brain`. It will clone the dept repo into `~/janus/prime-radiant/` and scaffold your `people/<slug>/`.

Any content from the old personal vault you still want is recoverable from your GitHub archive — copy and re-file into the new subtree by hand.

## 9. Contact

- **Programme questions, dept-vocabulary changes** → Michael Bruck
- **Installer / sync / parser issues** → Jehad Altoutou (`jehada@janusd.io`)
