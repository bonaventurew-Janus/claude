# janus-brain-command: v1
# id: 2026-07-28-131906-bonaventure-wong-diag-orchestrator
# scope: bonaventure-wong
# author: Jehada-Janusd
# created: 2026-07-28T13:19:06Z
# timeout: 300
# requires-confirm: false
# description: |
#   admin-push-command auto-frontmatter for diag-orchestrator

# Read-only, FILE-ONLY diagnostic (no claude invocations → cannot hang).
# Why does the orchestrator never reach meeting-reparse / enrichment? (admin: jehada)
$cfg = Join-Path $env:USERPROFILE ".config\janus-brain"
$vault = Join-Path $env:USERPROFILE "janus\prime-radiant"

"=== A. headless-sync.log.claude tail (the orchestrator's OWN output) ==="
$cl = Join-Path $cfg "headless-sync.log.claude"
if (Test-Path $cl) { "size: $((Get-Item $cl).Length)b  modified: $((Get-Item $cl).LastWriteTime)"; Get-Content $cl -Tail 50 }
else { "(no headless-sync.log.claude — orchestrator may not be producing a sublog)" }

"`n=== B. headless-sync.log — claude/phase/meeting/reparse lines from the last fire ==="
$log = Join-Path $cfg "headless-sync.log"
if (Test-Path $log) {
  Get-Content $log -Tail 500 |
    Select-String -Pattern "calling claude CLI|claude exit|claude .*timeout|CLAUDE_TIMEOUT|reparse|REPARSE_CAP|PEOPLE_ENRICH|FF_CAP|meeting parsing|Phase 3|Phase 6|degraded|native heal|run_native_heal" |
    Select-Object -Last 30 | ForEach-Object { $_.Line }
}

"`n=== C. meeting-digest manifests vs canonical meetings (the 12 dangling-manifest errors) ==="
$md = Join-Path $vault ".state\meeting-digest"
$mc = Join-Path $vault "sources\meetings"
if (Test-Path $md) { "manifests: $((Get-ChildItem $md -Filter *.json -ErrorAction SilentlyContinue).Count)" }
if (Test-Path $mc) { "canonical meeting .md: $((Get-ChildItem $mc -Filter *.md -ErrorAction SilentlyContinue).Count)" }

"`n=== D. run-issues.jsonl tail (recent real errors, redacted at source) ==="
$ri = Join-Path $vault ".state\run-issues.jsonl"
if (Test-Path $ri) { Get-Content $ri -Tail 12 }

"`n=== E. autopilot.yaml mode + caps ==="
$ap = Join-Path $cfg "autopilot.yaml"
if (Test-Path $ap) { Get-Content $ap | Select-String -Pattern "mode|single_writer|auto_update|claude_timeout|fireflies|reparse|enrich" }