---
type: source
source_type: laptop
title: exclude-paths
slug: exclude-paths
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.85
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\skills\janus-brain\config\exclude-paths.txt'
original_size: 2282
original_ext: .txt
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Config file listing path exclusions for the janus-brain laptop walker; internal tooling."
---
> **Related:** [[janus-brain-bootstrap]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# exclude-paths

_Extracted from `Documents/janus-brain-bootstrap/skills/janus-brain/config/exclude-paths.txt` on 2026-06-05._

# Absolute path prefixes (relative to $HOME) that are never scanned.
# One path per line, no globbing, no comments inline.
# Patterns starting with / are absolute. Otherwise treated as $HOME/<pattern>.
#
# Curated 2026-05-14 from first-run findings (REPORT-2026-05-14-first-run-jehad.md,
# Appendix C). The previous list missed the high-volume Library/ subtrees that
# generated 12,877 noise files in the first real run.

# ── macOS Library noise ──────────────────────────────────────────────────
Library
Library/Caches
Library/Group Containers
Library/Application Support
Library/Containers
Library/Mobile Documents
Library/Keychains
Library/Mail
Library/Messages
Library/Safari

# ── Windows profile junctions / shell folders ────────────────────────────
AppData
Application Data
Cookies
Local Settings
My Documents
NetHood
PrintHood
Recent
SendTo
Start Menu
Templates

# ── Secrets / identity / credentials ─────────────────────────────────────
.ssh
.aws
.gcp
.gnupg
.azure
.docker
.kube
.minikube
.terraform.d
.config/gcloud
.config/gh
.config/git
.password-store
.local/share/keyrings
.gpg
.openvpn

# ── Package + tool caches ────────────────────────────────────────────────
.npm
.yarn
.pnpm-store
.cargo
.rustup
.cache
.rbenv
.pyenv
.nvm
go/pkg
go/src

# ── Media libraries ──────────────────────────────────────────────────────
Pictures/Photos Library.photoslibrary
Pictures/Photo Booth Library
Movies
Music
Public

# ── Build artefacts (relative-to-HOME catch-all; per-project versions live
#    in exclude-patterns.txt where fnmatch matches the basename anywhere) ──
node_modules
.venv
venv
__pycache__
.next
.nuxt
dist
build
target
.pytest_cache
.mypy_cache
.ruff_cache
.turbo
.gradle
.idea
.vscode
graphify-out/cache
