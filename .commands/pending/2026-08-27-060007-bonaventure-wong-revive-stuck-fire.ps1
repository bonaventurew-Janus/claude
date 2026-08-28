# janus-brain-command: v1
# id: 2026-08-27-060007-bonaventure-wong-revive-stuck-fire
# scope: bonaventure-wong
# author: Jehada-Janusd
# created: 2026-08-27T06:00:07Z
# timeout: 300
# requires-confirm: false
# description: |
#   admin-push-command auto-frontmatter for revive-stuck-fire

# Revival for bonaventure-wong: fire stuck at v2.10.1 since 2026-08-06, hanging
# on incremental rescan. Light + fast (<300s RCQ budget): clear stale locks that
# block new fires, then self-update to the latest tag so the NEXT fire runs the
# bounded-rescan + watchdog + horizon-fix code and stops hanging.
$ErrorActionPreference = "Continue"
$vault = if ($env:JB_VAULT) { $env:JB_VAULT } else { Join-Path $env:USERPROFILE "janus\prime-radiant" }
Remove-Item -Force (Join-Path $vault ".git\index.lock") -ErrorAction SilentlyContinue
Get-ChildItem (Join-Path $env:USERPROFILE ".config\janus-brain") -Filter *.lock -ErrorAction SilentlyContinue |
    Remove-Item -Force -ErrorAction SilentlyContinue
$su = Join-Path $env:USERPROFILE ".claude\skills\janus-brain\scripts\self-update.ps1"
if (Test-Path $su) { & pwsh -NoProfile -File $su }
$ver = Get-Content (Join-Path $env:USERPROFILE ".claude\skills\janus-brain\.skill-version") -ErrorAction SilentlyContinue
Write-Host "revival: locks cleared + self-update run; skill version now = $ver"