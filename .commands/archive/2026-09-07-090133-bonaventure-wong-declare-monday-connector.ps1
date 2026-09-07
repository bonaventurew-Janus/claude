# janus-brain-command: v1
# id: 2026-09-07-090133-bonaventure-wong-declare-monday-connector
# scope: bonaventure-wong
# author: Jehada-Janusd
# created: 2026-09-07T09:01:34Z
# timeout: 300
# requires-confirm: false
# description: |
#   admin-push-command auto-frontmatter for declare-monday-connector

# Declare the connectors this office's work depends on.
#
# Why this is being pushed rather than asked for: the coo-boards skill writes
# meeting outcomes to the Monday boards, and the Monday connector on this
# machine is registered but unauthenticated. That state has no tools, so a run
# reads its meetings, writes nothing to Monday, and still reports success —
# which is what happened for the three applied runs in PR #4.
#
# Declaring the dependency does not fix the connector. It makes the machine SAY
# that the connector is unusable, on every fire and on the fleet dashboard,
# instead of looking healthy. janus-brain >= v2.11.25 then tries to fix it
# itself on each fire: if a MONDAY_API_TOKEN is present in
# ~/.config/janus-brain/.env (same channel as FIREFLIES_API_KEY) it registers a
# token-authenticated Monday MCP and no browser sign-in is ever needed.
#
# Idempotent and non-destructive: backs the file up, does nothing if the key is
# already declared, and never touches any other setting.

$ErrorActionPreference = 'Stop'
$cfg = Join-Path $env:USERPROFILE '.config\janus-brain\autopilot.yaml'

if (-not (Test-Path $cfg)) {
    Write-Output "autopilot.yaml not found at $cfg — nothing to do."
    exit 0
}

$text = Get-Content -LiteralPath $cfg -Raw -Encoding UTF8

if ($text -match '(?m)^\s*required_connectors\s*:') {
    Write-Output "required_connectors already declared — leaving it alone."
    exit 0
}

$backup = "$cfg.pre-monday-declare.bak"
Copy-Item -LiteralPath $cfg -Destination $backup -Force
Write-Output "backed up -> $backup"

$block = @'

# Connectors this machine's work depends on (janus-brain v2.11.23+).
# A connector that is registered but unauthenticated exposes no tools, so a
# fire reads its inputs, writes nothing on that side, and still reports
# success. Only what is listed here raises an alarm - an account carries many
# unrelated connectors and warning about all of them would be noise.
# monday is listed because coo-boards is meant to write meeting outcomes to
# the boards; until it is usable the fleet row says so instead of looking green.
required_connectors: [fireflies, monday]
'@

# UTF8 without BOM: a BOM on line 1 breaks the mini YAML parser the fleet uses
# (PyYAML is not installed on these machines).
$out = $text.TrimEnd("`r", "`n") + "`n" + $block + "`n"
[System.IO.File]::WriteAllText($cfg, $out, (New-Object System.Text.UTF8Encoding($false)))

# Verify by reading it back the way the skill will.
$check = Get-Content -LiteralPath $cfg -Raw -Encoding UTF8
if ($check -match '(?m)^\s*required_connectors\s*:\s*\[fireflies,\s*monday\]') {
    Write-Output "declared required_connectors: [fireflies, monday]"
} else {
    Write-Output "WRITE VERIFY FAILED - restoring backup"
    Copy-Item -LiteralPath $backup -Destination $cfg -Force
    exit 1
}

$probe = Join-Path $env:USERPROFILE '.claude\skills\janus-brain\scripts\_connector_health.py'
if (Test-Path $probe) {
    foreach ($py in @('python3', 'python', 'py')) {
        try {
            & $py $probe 2>&1 | Select-Object -Last 4
            break
        } catch { continue }
    }
}
exit 0