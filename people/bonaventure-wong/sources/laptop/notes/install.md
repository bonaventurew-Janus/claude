---
type: source
source_type: laptop
title: INSTALL
slug: install
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.95
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\skills\janus-brain\INSTALL.md'
original_size: 2990
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Canonical install doc for the janus-brain skill; public-style documentation with no credentials."
---
> **Related:** [[janus-brain-bootstrap]], [[fireflies]], [[obsidian]], [[github]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# INSTALL

_Extracted from `Documents/janus-brain-bootstrap/skills/janus-brain/INSTALL.md` on 2026-06-05._

# Install - /janus-brain

## What You Need

- Claude Desktop with the Code or Cowork tab
- Fireflies connector signed in inside Claude Desktop
- Obsidian installed
- GitHub account authorized for `Janusd-io`
- macOS: installer auto-installs Homebrew, Python 3.12, GitHub CLI, Pandoc, pandas, and openpyxl if missing
- Windows: installer uses `winget` for Git, GitHub CLI, Python 3.12, Pandoc, and Tesseract where available; it also installs and verifies pandas/openpyxl

## macOS Install

```bash
gh repo clone Janusd-io/janus-brain-bootstrap ~/Documents/janus-brain-bootstrap
~/Documents/janus-brain-bootstrap/install.sh
```

Verify:

```bash
~/Documents/janus-brain-bootstrap/install.sh --check
```

Uninstall:

```bash
~/Documents/janus-brain-bootstrap/install.sh --uninstall
```

## Windows Install

Run in PowerShell:

```powershell
gh repo clone Janusd-io/janus-brain-bootstrap "$env:USERPROFILE\Documents\janus-brain-bootstrap"
& "$env:USERPROFILE\Documents\janus-brain-bootstrap\install.ps1"
```

Verify:

```powershell
& "$env:USERPROFILE\Documents\janus-brain-bootstrap\install.ps1" -Check
```

Uninstall:

```powershell
& "$env:USERPROFILE\Documents\janus-brain-bootstrap\install.ps1" -Uninstall
```

## What The Installer Does

1. Verifies required tools and installs missing ones where supported.
2. Copies `skills/janus-brain/` into `~/.claude/skills/` on macOS or `%USERPROFILE%\.claude\skills\` on Windows.
3. Backs up any prior install to `janus-brain.bak`.
4. Starts `gh auth login --web` if GitHub CLI is not authenticated.
5. On macOS, writes `Janus Brain - Start Here.md` to the Desktop.

It does **not** create your vault. The first `/janus-brain` run clones your department repo and scaffolds `people/<slug>/`.

## Vault Location

- macOS: `~/janus/prime-radiant/`
- Windows: `%USERPROFILE%\janus\prime-radiant\`

Do not place the vault inside iCloud, Dropbox, Google Drive, OneDrive, or another sync folder. Git and Obsidian Git are the sync layers.

## First Run

1. Restart Claude Desktop so the skill loads.
2. Open a Code or Cowork chat.
3. Type `/janus-brain`.
4. Confirm identity, task tracker, Fireflies horizon, and laptop-scan scope.

## Auto-Sync Optional

macOS launchd:

```bash
~/Documents/janus-brain-bootstrap/install.sh --install-auto-sync --time 07:30
~/Documents/janus-brain-bootstrap/install.sh --auto-sync-status
~/Documents/janus-brain-bootstrap/install.sh --uninstall-auto-sync
```

Windows Scheduled Task:

```powershell
& "$env:USERPROFILE\Documents\janus-brain-bootstrap\install.ps1" -InstallAutoSync -Time "07:30"
& "$env:USERPROFILE\Documents\janus-brain-bootstrap\install.ps1" -AutoSyncStatus
& "$env:USERPROFILE\Documents\janus-brain-bootstrap\install.ps1" -UninstallAutoSync
```

Auto-sync only opens Claude Desktop and types `/janus-brain sync`. It is not a second vault sync system; the Obsidian Git plugin remains the edit sync mechanism.
