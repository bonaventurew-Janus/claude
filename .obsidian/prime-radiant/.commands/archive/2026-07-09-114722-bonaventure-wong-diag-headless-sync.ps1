# janus-brain-command: v1
# id: 2026-07-09-114722-bonaventure-wong-diag-headless-sync
# scope: bonaventure-wong
# author: Jehada-Janusd
# created: 2026-07-09T11:47:23Z
# timeout: 300
# requires-confirm: false
# description: |
#   admin-push-command auto-frontmatter for diag-headless-sync

# Read-only diagnostic: why are LLM digest phases skipping? (admin: jehada)
$cfg = Join-Path $env:USERPROFILE ".config\janus-brain"
"=== log files ==="
Get-ChildItem $cfg -Filter "headless-sync.log*" -ErrorAction SilentlyContinue | ForEach-Object { "$($_.Name)  $($_.Length)b  $($_.LastWriteTime)" }
$log = Join-Path $cfg "headless-sync.log"
if (Test-Path $log) { "=== headless-sync.log tail ==="; Get-Content $log -Tail 40 }
"=== claude CLI ==="
try { & claude --version 2>&1 | Select-Object -First 1 } catch { "claude --version FAILED: $_" }
"=== claude mcp list ==="
try { & claude mcp list 2>&1 | Select-Object -First 10 } catch { "claude mcp list FAILED: $_" }
"=== skill version marker ==="
$marker = Join-Path $env:USERPROFILE ".claude\skills\janus-brain\.skill-version"
if (Test-Path $marker) { Get-Content $marker -TotalCount 1 } else { "(no .skill-version marker)" }