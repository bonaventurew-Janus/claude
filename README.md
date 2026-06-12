# janus-prime-radiant-template

Canonical root layout for **Janus Prime Radiant** department vaults.

This repo is cloned (and rsynced, minus `.git`/`.github`) by `bootstrap-dept-vault.sh` into each new `Janusd-io/janus-prime-radiant-<dept>` repo. Every Janus employee then clones the dept repo as their single local Obsidian vault at `~/janus/prime-radiant/`.

## What's in here

```
.
├── CLAUDE.md          ← dept-level rulebook (placeholders filled at bootstrap)
├── TEMPLATE-VERSION   ← stamped into BOOTSTRAPPED-FROM-VERSION on derived repos
├── index.md           ← root catalog (extended per-dept)
├── decisions/         ← decisions captured from meetings + notes
├── projects/          ← project hubs
├── processes/         ← how-tos, runbooks
├── vendors/           ← vendor / tool pages
├── concepts/          ← frameworks, methodologies
├── people/            ← per-employee subtrees (people/<slug>/)
└── .gitignore         ← canonical dept .gitignore (private/, .review-queue.md, .state/, …)
```

## See also

- `Janusd-io/janus-brain-bootstrap` — installer for the `/janus-brain` Claude skill
- `~/.claude/skills/janus-brain/SKILL.md` — the orchestration spec
- `REWRITE-SPEC.md` (in the skill) — 2026-05-14 single-vault architecture brief
