---
type: lesson
slug: 2026-06-04-windows-enrollment-postmortem
title: "Janus-brain enrollment on Windows — full post-mortem & fixes (Office of CEO, first Windows run)"
created: 2026-06-04
updated: 2026-06-04
captured_by: bonaventure-wong
audience: org
sensitivity: dept
tags: [janus-brain, enrollment, windows, onboarding, lessons, tooling]
related: ["[[office-of-ceo]]"]
---

# Janus-brain enrollment on Windows — full post-mortem & fixes

**Who:** Bonaventure Wong, Office of CEO. **Repo:** `Janus-com/janus-prime-radiant-office-of-ceo`.
**Why this doc:** This was the **first enrollment on Windows**. The skill is written for macOS/Linux, so a large fraction of the time spent was on Windows-specific breakage and a few design gaps. This is written for the **AI Office** to harden the skill so the next Windows enrollment takes minutes, not hours.

> TL;DR — Bootstrap, scope, Fireflies, headless engine, and a full lint/enrichment clean-up all work now. ~10 distinct bugs were hit; **6 are skill-code fixes AIO should upstream** (marked ⬆️). The single biggest time sinks were: (1) Windows `os.walk` hanging on profile junctions / OneDrive, and (2) invalid YAML from backslash Windows paths breaking every source file in Obsidian.

---

## Final state (healthy)
- Vault lints **✓ clean** (0 errors / 0 warnings / 0 orphans / 0 broken links).
- 73/74 substantive Fireflies meetings digested (1 was an empty-transcript duplicate).
- 151 decisions · 208 vendors · 51 projects · 127 concepts · 165 people · 188 laptop sources extracted+enriched.
- ~955 laptop docs still draining via twice-daily headless fires (by design).

---

## What was broken, root cause, and the fix

### A. Bootstrap / infrastructure
1. **Template repo not flagged as a GitHub template.** `gh repo create --template` failed (`is not a template repository`). The enrolling user only had pull access, so couldn't set the flag.
   - **Fix now:** created the dept repo by cloning the template's *contents* and pushing (workaround).
   - ⬆️ **AIO action:** run `gh api repos/Janus-com/janus-prime-radiant-template -X PATCH -f is_template=true` once. This blocks **every** future dept bootstrap until fixed.
2. **Org membership "pending".** Bootstrap can't create/clone until the invite is accepted. Pre-flight should detect `state=pending` and stop with a clear message. ⬆️

### B. Windows filesystem — the biggest time sink
3. **`os.walk` hangs on legacy profile junctions.** `C:\Users\<u>\` contains reparse-point junctions (`Application Data`, `Cookies`, `Recent`, `Start Menu`, …) that loop / ACL-deny and **hang the walk indefinitely** (process at ~0% CPU, never returns). `build-enrollment-queue.py` and `walk-and-filter.py` only skipped macOS `Library`.
   - **Fix:** added junction names to `skip_dirs` **and** an `os.path.isjunction()` skip (Python 3.12+) in `build-enrollment-queue.py`. ⬆️ **Upstream the junction skip to both walkers.**
4. **OneDrive / CrossDevice block on read.** Content fingerprinting reads file bytes; OneDrive "online-only" placeholders and CrossDevice (phone-link) files hydrate/stall on read, making the walk crawl or hang.
   - **Fix:** excluded `OneDrive` + `CrossDevice` per owner. ⬆️ **AIO:** skip reparse-point/offline files by default on Windows (check `FILE_ATTRIBUTE_OFFLINE`), and make fingerprint reads use a timeout / skip-on-block.
5. **`AppData` ingested as "documents."** macOS-only exclude list let ~1,180 app-bundled license/readme/cache files into the queue (>40% noise).
   - **Fix:** added `AppData` to `skip_dirs` + `config/exclude-paths.txt`. ⬆️
6. **MSYS vs native paths.** Diagnostics using git-bash paths (`/c/Users/...`) silently fail under native Windows Python (returns 0 results). Anything calling Python from git-bash must pass `C:\`-style or `os.path.expanduser` paths. (Operator gotcha, not a skill bug.)

### C. YAML / encoding (broke Obsidian for the user)
7. ⬆️ **Backslash paths produce invalid YAML → Obsidian "Invalid properties" on every laptop source.** `extract-content.py::emit_yaml_value` double-quotes any value containing `:` (all `C:\` paths) but never escapes backslashes; `"C:\Users\..."` has invalid `\U`/`\b` escapes, so Obsidian can't parse the frontmatter.
   - **Fix:** changed `emit_yaml_value` to **single-quote** values needing quoting (backslashes are literal in single-quoted YAML). Also repaired 200 already-written files. **This is the highest-impact upstream fix** — it broke the visible product for the user.
8. ⬆️ **`lint-vault.py` crashes on Windows console.** Its summary prints `✓`/`≠`; the cp1252 console raises `UnicodeEncodeError` and the linter dies before showing results.
   - **Fix:** added `sys.stdout/stderr.reconfigure(encoding="utf-8")` at import time.

### D. Pipeline / headless engine
9. ⬆️ **Headless GUI automation interrupts the user.** `auto-sync.ps1` drives Claude **Desktop** via SendKeys (steals focus). The owner wanted it to run *alongside* them.
   - **Fix:** replaced with a true headless wrapper (`~/.config/janus-brain/headless-sync.ps1`) that runs `claude -p "<prompt>" --dangerously-skip-permissions`. **AIO:** ship a headless CLI path as the default on Windows; GUI SendKeys should be the fallback.
10. **"Fireflies unavailable headless" is FALSE.** A fire crashed mid-meeting-parse with `ConnectionRefused` and we initially assumed the documented "MCP absent in headless" limitation. In fact `claude mcp list` shows `claude.ai Fireflies ✓ Connected` and `claude -p` calls it fine — the error was a transient blip under heavy concurrency (two Claude instances + 74 parallel parses).
    - **Fix:** headless wrapper now does the **laptop slice first (commit+push), then a bounded (≤10/fire) meeting parse**, so a Fireflies hiccup can't strand the queue. ⬆️ **AIO:** correct the SKILL note, and never run the heavy full-meeting backlog inside a single fire — bound it.
11. ⬆️ **A failed meeting-parse stranded the laptop slice.** `process-queue-slice complete` runs last; when meeting parsing died, 200 items stayed `in_progress` forever. **Order matters:** complete+push the laptop slice *before* any best-effort meeting work.

### E. Lint / data-quality (post-ingest)
12. ⬆️ **docx + pdf twins of the same document** both get extracted (different bytes → content-dedup misses them) → identical slug in `docs/` and `pdfs/` → `slug_unique` errors. **Fix:** dedupe twins (keep `docs/`). **AIO:** dedupe by `(slug, normalized-stem)` across categories at extract time.
13. ⬆️ **Meeting slugify emits `---`.** Titles with " - " become `name---name`, failing `slug_discipline` (consecutive hyphens). **Fix:** collapse `-+`→`-`. **AIO:** fix the slugify helper used at meeting staging.
14. ⬆️ **Tool/vendor "mentions" become broken wikilinks.** Meeting digests link `[[claude]]`, `[[n8n]]`, etc., but the applier doesn't create pages for them → dozens of broken links + orphans. **Fix:** auto-create stubs for every referenced-but-missing slug. **AIO:** the applier should create a stub for every `[[link]]` it emits (and re-run after enrichment, since enrichment adds new links → new missing targets — a 2nd stub pass is required).
15. **Owner double-page.** Applier created `people/<owner>.md` *and* `people/<owner>/self.md`, both slug `<owner>` → collision. **Fix:** for the vault owner, `self.md` is canonical; don't emit the top-level mention stub.
16. **Ingest escalations are orphans by design.** `questions/ingest-*.md` have no inbound links; `README.md` links don't count (linter excludes README as a ref source). **Fix here:** removed transient escalations. **AIO:** either link them from a counted hub or exempt `questions/` from the orphan check.

---

## Recommended permanent changes (priority order for AIO)
1. ⬆️ **`emit_yaml_value` → single-quote** (fixes Obsidian for all Windows users). *(#7)*
2. ⬆️ **Windows-aware walkers**: skip junctions (`os.path.isjunction`), offline/OneDrive files, and `AppData`; timeout fingerprint reads. *(#3,#4,#5)*
3. ⬆️ **Headless CLI engine as default on Windows**, laptop-first then bounded meetings. *(#9,#10,#11)*
4. ⬆️ **Stub-on-every-link** in the appliers + a post-enrichment stub pass. *(#14)*
5. ⬆️ **Extract-time twin dedup** + **slugify hyphen-collapse** + **lint UTF-8 stdout**. *(#12,#13,#8)*
6. ⬆️ **Pre-flight**: detect template-flag missing, pending org membership, and Windows env up front. *(#1,#2)*

## Time-cost note
Net foreground time was dominated by #3 (walk hangs — multiple dead 8–10 min runs), #7 (manually repairing 200 files + tracing the YAML escape), and the lint whack-a-mole (#14/#16, where each fix surfaced the next capped batch). With the six upstream fixes above, a future Windows enrollment should be a clean ~5-min quick run + background fill, with no manual intervention.

## Operator runbook (until upstream lands)
- Config of record: `~/.config/janus-brain/autopilot.yaml` (`JB_PUSH_ALL=1`, OneDrive/CrossDevice/AppData excluded, laptop-first headless).
- Headless engine: `JanusBrainSync` scheduled task → `~/.config/janus-brain/headless-sync.ps1`. Requires the machine **logged in** (`LogonType=Interactive`).
- New meetings parse automatically (≤10/fire); to bulk-parse, run a workflow fan-out from an interactive session.
- After any enrichment run, re-run the broken-link stub pass + `backlink-sources-to-entities.py` + lint.
