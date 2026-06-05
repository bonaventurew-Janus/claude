---
type: source
source_type: laptop
title: REQUIRED-FILES
slug: required-files
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.90
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\scripts\REQUIRED-FILES.txt'
original_size: 2107
original_ext: .txt
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Installer file manifest for janus-brain skill; tooling reference with no credentials or personal content."
---
> **Related:** [[janus-brain-bootstrap]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# REQUIRED-FILES

_Extracted from `Documents/janus-brain-bootstrap/scripts/REQUIRED-FILES.txt` on 2026-06-05._

# REQUIRED-FILES.txt — single source of truth for installer verification.
#
# Both install.sh and install.ps1 read this file at "Verify install" step.
# Lines beginning with `#` and blank lines are ignored. Paths use forward
# slashes (POSIX); install.ps1 normalizes to backslashes on Windows.
#
# Anchored at <skill-root> (~/.claude/skills/janus-brain/).

SKILL.md
README.md
INSTALL.md

config/exclude-patterns.txt
config/exclude-paths.txt
config/include-extensions.txt
config/departments.yaml

scripts/_filelock.py
scripts/_run_issues.py
scripts/_agent_ledger_client.py
scripts/agent-ledger.py
scripts/discover.sh
scripts/walk-and-filter.py
scripts/ingest-to-radiant.py
scripts/fetch-fireflies.py
scripts/apply-meeting-digests.py
scripts/ensure-wikilink-stubs.py
scripts/evolution-candidates.py
scripts/remediation-candidates.py
scripts/extract-content.py
scripts/extract-content.sh
scripts/auto-sync.sh
scripts/headless-sync.sh
scripts/auto-sync.ps1
scripts/headless-sync.ps1
scripts/auto-sync-prelude.sh
scripts/com.janus.brain-sync.plist.template
scripts/bootstrap-dept-vault.sh
scripts/bootstrap-dept-vault.ps1
scripts/scaffold-person-subtree.sh
scripts/lint-vault.py
scripts/lint-vault.sh
scripts/nightly-sync.sh
scripts/install-cron.sh
scripts/build-enrollment-queue.py
scripts/process-queue-slice.py

templates/personal-claude-md.md
templates/personal-self-page.md
templates/decision.md
templates/meeting-source.md
templates/vendor.md
templates/project.md
templates/process.md
templates/concept.md
templates/person-stub.md
templates/dept-gitignore

references/privacy-filter.md
references/prime-radiant-personal.md

prompts/enrichment-subagent.md
prompts/meeting-parser-subagent.md
prompts/evolution-subagent.md

agents/README.md
agents/enrollment-orchestrator.md
agents/source-discovery.md
agents/extraction.md
agents/sensitivity-classifier.md
agents/meeting-intelligence.md
agents/graph-linker.md
agents/evolution.md
agents/remediation-recommendation.md
agents/health-qa.md

briefs/personal-prime-radiant-proposal.md
