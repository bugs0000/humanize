# Humanize functional tests: installs the skill, runs 7 text tasks in each agent CLI
# that is installed and signed in, and saves every answer and log to results.zip.
# Run from this folder:  powershell -ExecutionPolicy Bypass -File .\run-tests.ps1
# It only reads and writes inside this folder and the agents' skill folders.
$ErrorActionPreference = 'Continue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8
$base = $PSScriptRoot
Set-Location $base
$pkg = Join-Path $base 'pkg'
if (Test-Path $pkg) { Remove-Item $pkg -Recurse -Force }
Expand-Archive -Path (Join-Path $base 'humanize-tests.zip') -DestinationPath $pkg -Force
$results = Join-Path $base 'results'
if (Test-Path $results) { Remove-Item $results -Recurse -Force }
New-Item -ItemType Directory $results | Out-Null
$backup = Join-Path $base 'backup'
New-Item -ItemType Directory $backup -Force | Out-Null

# 1. Install the skill. Any older copy is moved into .\backup first.
$h = $HOME
$old = @("$h\.agents\skills\humanize", "$h\.gemini\skills\humanize", "$h\.copilot\skills\humanize",
         "$h\.claude\skills\humanize", "$h\.config\opencode\skills\humanize", "$h\.codex\skills\humanize")
foreach ($p in $old) {
  if (Test-Path $p) {
    $dest = Join-Path $backup (($p.Substring($h.Length + 1)) -replace '[\\/]', '_')
    if (Test-Path $dest) { Remove-Item $dest -Recurse -Force }
    Move-Item $p $dest
    "moved old copy: $p -> $dest" | Out-File -Append -Encoding utf8 (Join-Path $results 'install.txt')
  }
}
New-Item -ItemType Directory "$h\.agents\skills" -Force | Out-Null
Copy-Item (Join-Path $pkg 'skill') "$h\.agents\skills\humanize" -Recurse
"installed: $h\.agents\skills\humanize" | Out-File -Append -Encoding utf8 (Join-Path $results 'install.txt')
if (Get-Command claude -ErrorAction SilentlyContinue) {
  New-Item -ItemType Directory "$h\.claude\skills" -Force | Out-Null
  Copy-Item (Join-Path $pkg 'skill') "$h\.claude\skills\humanize" -Recurse
  "installed: $h\.claude\skills\humanize" | Out-File -Append -Encoding utf8 (Join-Path $results 'install.txt')
}

# 2. Versions.
$agents = 'claude', 'codex', 'copilot', 'gemini', 'opencode'
$py = (Get-Command python -ErrorAction SilentlyContinue), (Get-Command py -ErrorAction SilentlyContinue) | Where-Object { $_ } | Select-Object -First 1
$vf = Join-Path $results 'versions.txt'
"OS: $([System.Environment]::OSVersion.VersionString)  PowerShell: $($PSVersionTable.PSVersion)" | Out-File -Encoding utf8 $vf
"Python: $(if ($py) { & $py.Source --version 2>&1 } else { 'not found' })" | Out-File -Append -Encoding utf8 $vf
foreach ($a in $agents) {
  $c = Get-Command $a -ErrorAction SilentlyContinue
  if ($c) { "$a : $((& $a --version 2>&1 | Select-Object -First 1)) ($($c.Source))" | Out-File -Append -Encoding utf8 $vf }
  else { "$a : not installed" | Out-File -Append -Encoding utf8 $vf }
}

# 3. Run each case in each installed agent, in a fresh folder, with a 7-minute limit.
$cases = Get-Content -Raw -Encoding UTF8 (Join-Path $pkg 'cases\cases.json') | ConvertFrom-Json
$run = {
  param($agent, $wd, $prompt)
  [Console]::OutputEncoding = [System.Text.Encoding]::UTF8
  $OutputEncoding = [System.Text.Encoding]::UTF8
  Set-Location $wd
  switch ($agent) {
    'claude'   { & claude -p $prompt --output-format stream-json --verbose --allowedTools 'Skill,Read,Write,Edit,Glob,Bash(python:*),Bash(py:*),Bash(python3:*)' 2>&1 }
    'codex'    { & codex exec --skip-git-repo-check --sandbox workspace-write --json $prompt 2>&1 }
    'copilot'  { & copilot -p $prompt --allow-all-tools 2>&1 }
    'gemini'   { & gemini -p $prompt -y -o stream-json 2>&1 }
    'opencode' { & opencode run --format json $prompt 2>&1 }
  }
}
foreach ($a in $agents) {
  if (-not (Get-Command $a -ErrorAction SilentlyContinue)) { continue }
  foreach ($c in $cases) {
    $wd = Join-Path $results "$a\$($c.id)"
    New-Item -ItemType Directory $wd -Force | Out-Null
    Copy-Item (Join-Path $pkg "cases\$($c.id)\input.txt") $wd
    $prompt = Get-Content -Raw -Encoding UTF8 (Join-Path $pkg "cases\$($c.id)\prompt.txt")
    Write-Host "[$a] $($c.id) ..."
    $start = Get-Date
    $job = Start-Job -ScriptBlock $run -ArgumentList $a, $wd, $prompt
    if (Wait-Job $job -Timeout 420) { $out = Receive-Job $job; $status = 'finished' }
    else { Stop-Job $job; $out = Receive-Job $job; $status = 'timeout' }
    Remove-Job $job -Force
    $out | Out-File -Encoding utf8 (Join-Path $wd 'log.txt')
    "$status in $([int]((Get-Date) - $start).TotalSeconds)s" | Out-File -Encoding utf8 (Join-Path $wd 'status.txt')
  }
}

# 4. Package the results.
$zip = Join-Path $base 'results.zip'
if (Test-Path $zip) { Remove-Item $zip -Force }
Compress-Archive -Path (Join-Path $results '*') -DestinationPath $zip
Write-Host "Done. Results: $zip"
