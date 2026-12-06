# Humanize functional tests. Copyright (c) 2026 nudarofficial. MIT License, see LICENSE.
# Installs the skill, runs 7 real text tasks in each agent CLI that is installed and
# signed in, and saves every answer and log under runs\<timestamp>\. Earlier runs are
# never deleted or overwritten.
#
# Run: double-click run-tests.cmd, or
#   powershell -ExecutionPolicy Bypass -File .\run-tests.ps1 [-Agents claude,gemini] [-SkipInstall]
#
# What it touches outside this folder: it installs the skill into ~\.agents\skills\humanize
# (and ~\.claude\skills\humanize when Claude Code is installed), after moving any older copy
# into this folder's backup\. It reads no credentials; each agent uses its own sign-in.
# The runs count against each agent account's usage limits.
param(
  [string[]]$Agents = @('claude', 'codex', 'copilot', 'gemini', 'opencode'),
  [switch]$SkipInstall,
  [int]$TimeoutSeconds = 420
)
$ErrorActionPreference = 'Continue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8
$base = $PSScriptRoot
Set-Location $base

$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$runDir = Join-Path $base "runs\$stamp"
New-Item -ItemType Directory $runDir -Force | Out-Null
$pkg = Join-Path $runDir 'pkg'
Expand-Archive -Path (Join-Path $base 'humanize-tests.zip') -DestinationPath $pkg -Force
$note = Join-Path $runDir 'run.txt'
"Run $stamp started $(Get-Date -Format o)" | Out-File -Encoding utf8 $note

# 1. Install the skill (skip with -SkipInstall). Older copies go to backup\<stamp>\.
if (-not $SkipInstall) {
  $h = $HOME
  $backup = Join-Path $base "backup\$stamp"
  $old = @("$h\.agents\skills\humanize", "$h\.gemini\skills\humanize", "$h\.copilot\skills\humanize",
           "$h\.claude\skills\humanize", "$h\.config\opencode\skills\humanize", "$h\.codex\skills\humanize")
  foreach ($p in $old) {
    if (Test-Path $p) {
      New-Item -ItemType Directory $backup -Force | Out-Null
      $dest = Join-Path $backup (($p.Substring($h.Length + 1)) -replace '[\\/]', '_')
      Move-Item $p $dest
      "moved older copy: $p -> $dest" | Out-File -Append -Encoding utf8 $note
    }
  }
  New-Item -ItemType Directory "$h\.agents\skills" -Force | Out-Null
  Copy-Item (Join-Path $pkg 'skill') "$h\.agents\skills\humanize" -Recurse
  "installed: $h\.agents\skills\humanize" | Out-File -Append -Encoding utf8 $note
  if (Get-Command claude -ErrorAction SilentlyContinue) {
    New-Item -ItemType Directory "$h\.claude\skills" -Force | Out-Null
    Copy-Item (Join-Path $pkg 'skill') "$h\.claude\skills\humanize" -Recurse
    "installed: $h\.claude\skills\humanize" | Out-File -Append -Encoding utf8 $note
  }
}
$ver = (Select-String -Path (Join-Path $pkg 'skill\SKILL.md') -Pattern 'version:' | Select-Object -First 1).Line.Trim()
"skill $ver" | Out-File -Append -Encoding utf8 $note

# 2. Versions.
$vf = Join-Path $runDir 'versions.txt'
"OS: $([System.Environment]::OSVersion.VersionString)  PowerShell: $($PSVersionTable.PSVersion)" | Out-File -Encoding utf8 $vf
$py = @((Get-Command python -ErrorAction SilentlyContinue), (Get-Command py -ErrorAction SilentlyContinue)) | Where-Object { $_ } | Select-Object -First 1
"Python: $(if ($py) { & $py.Source --version 2>&1 } else { 'not found' })" | Out-File -Append -Encoding utf8 $vf
foreach ($a in 'claude', 'codex', 'copilot', 'gemini', 'opencode') {
  $c = Get-Command $a -ErrorAction SilentlyContinue
  if ($c) { "$a : $((& $a --version 2>&1 | Select-Object -First 1))" | Out-File -Append -Encoding utf8 $vf }
  else { "$a : not installed" | Out-File -Append -Encoding utf8 $vf }
}

# 3. Run each case in a fresh folder. Tool permissions are kept as narrow as each CLI allows
#    while still letting the agent read input.txt, load the skill and write output.md.
$cases = Get-Content -Raw -Encoding UTF8 (Join-Path $pkg 'cases\cases.json') | ConvertFrom-Json
$run = {
  param($agent, $wd, $prompt)
  # npm installs agents as .ps1 shims; allow them in this job's process only.
  Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
  [Console]::OutputEncoding = [System.Text.Encoding]::UTF8
  $OutputEncoding = [System.Text.Encoding]::UTF8
  Set-Location $wd
  switch ($agent) {
    'claude'   { & claude -p $prompt --output-format stream-json --verbose --allowedTools 'Skill,Read,Write,Edit,Glob,Bash(python:*),Bash(py:*),Bash(python3:*)' 2>&1 }
    'codex'    { & codex exec --skip-git-repo-check --sandbox workspace-write --json $prompt 2>&1 }
    'copilot'  { & copilot -p $prompt --allow-all-tools --deny-tool 'shell(git push)' --deny-tool 'shell(curl:*)' --deny-tool 'shell(Invoke-WebRequest:*)' 2>&1 }
    'gemini'   { & gemini -p $prompt --approval-mode yolo -o stream-json 2>&1 }
    'opencode' { & opencode run --format json $prompt 2>&1 }
  }
  "__EXIT_CODE__=$LASTEXITCODE"
}
$summary = @()
foreach ($a in $Agents) {
  if (-not (Get-Command $a -ErrorAction SilentlyContinue)) {
    $summary += [pscustomobject]@{ agent = $a; case = '*'; status = 'not installed'; exit = ''; seconds = 0; output = $false }
    continue
  }
  foreach ($c in $cases) {
    $wd = Join-Path $runDir "$a\$($c.id)"
    New-Item -ItemType Directory $wd -Force | Out-Null
    Copy-Item (Join-Path $pkg "cases\$($c.id)\input.txt") $wd
    $prompt = Get-Content -Raw -Encoding UTF8 (Join-Path $pkg "cases\$($c.id)\prompt.txt")
    Write-Host "[$a] $($c.id) ..."
    $start = Get-Date
    $job = Start-Job -ScriptBlock $run -ArgumentList $a, $wd, $prompt
    if (Wait-Job $job -Timeout $TimeoutSeconds) { $status = 'finished' } else { Stop-Job $job; $status = 'timeout' }
    $out = Receive-Job $job
    Remove-Job $job -Force
    $out | Out-File -Encoding utf8 (Join-Path $wd 'log.txt')
    $m = $out | Out-String | Select-String '__EXIT_CODE__=(-?\d+)' -AllMatches
    $exit = if ($m) { $m.Matches[-1].Groups[1].Value } else { 'unknown' }
    $hasOut = (Test-Path (Join-Path $wd 'output.md')) -and ((Get-Item (Join-Path $wd 'output.md')).Length -gt 0)
    if ($status -eq 'finished' -and -not $hasOut) { $status = 'no output' }
    # Look only for real limit or sign-in errors (the plain word "quota" also appears in skill text).
    if (($out | Out-String) -match "hit your [\w-]+ limit|usage limit reached|rate limit exceeded|quota exceeded|exceeded your (current )?quota|not logged in|please (log|sign) in|authentication (failed|required)|invalid api key") { $status = "$status (limit or sign-in error in log)" }
    $secs = [int]((Get-Date) - $start).TotalSeconds
    "$status; exit $exit; $secs s" | Out-File -Encoding utf8 (Join-Path $wd 'status.txt')
    $summary += [pscustomobject]@{ agent = $a; case = $c.id; status = $status; exit = $exit; seconds = $secs; output = $hasOut }
  }
}
$summary | Export-Csv -NoTypeInformation -Encoding UTF8 (Join-Path $runDir 'summary.csv')

# 4. Package this run only. Earlier runs and zips are left alone.
Remove-Item $pkg -Recurse -Force
$zip = Join-Path $base "runs\$stamp.zip"
Compress-Archive -Path (Join-Path $runDir '*') -DestinationPath $zip
$missing = @($summary | Where-Object { -not $_.output -and $_.status -ne 'not installed' }).Count
Write-Host ""
$summary | Format-Table -AutoSize | Out-String | Write-Host
Write-Host "Run folder: $runDir"
Write-Host "Results zip: $zip"
if ($missing -gt 0) { Write-Host "WARNING: $missing case(s) produced no answer. See status.txt and log.txt in each case folder." -ForegroundColor Yellow }
