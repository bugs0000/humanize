# Humanize diagnostics (no functional tasks). Writes everything to diag-<date-time>\.
# 1. Tests the limit/sign-in detection pattern used by run-tests.ps1 on known strings and on the saved logs.
# 2. Asks Claude Code once what its skill listing shows for Humanize and similar skills (one short call).
# 3. Saves Claude Code's /context output, if it can produce it without a model call.
$ErrorActionPreference = 'Continue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8
$base = $PSScriptRoot
$out = Join-Path $base ("diag-" + (Get-Date -Format 'yyyyMMdd-HHmmss'))
New-Item -ItemType Directory $out -Force | Out-Null

# The exact pattern from run-tests.ps1 (read from the script so the test can't drift from it).
$script = Get-Content -Raw -Encoding UTF8 (Join-Path $base 'run-tests.ps1')
$pattern = [regex]::Match($script, '-match "([^"]+)"\) \{ \$status = "\$status \(limit or sign-in error').Groups[1].Value
"pattern: $pattern" | Out-File -Encoding utf8 (Join-Path $out 'detection.txt')
$cases = @(
  @{ text = "You've hit your 5-hour limit · resets 6:30pm (Asia/Dubai)"; expect = $true },
  @{ text = "You've hit your weekly limit · resets Mon 9:00am"; expect = $true },
  @{ text = "Error: Not logged in · Please run /login"; expect = $true },
  @{ text = "Invalid API key · Please run /login"; expect = $true },
  @{ text = "ERROR: Quota exceeded for quota metric"; expect = $true },
  @{ text = "You exceeded your current quota, please check your plan"; expect = $true },
  @{ text = "Authentication failed: token expired"; expect = $true },
  @{ text = "Please sign in to continue"; expect = $true },
  @{ text = "leave quotations, code, citations unchanged"; expect = $false },
  @{ text = '{"type":"rate_limit_event","rate_limit_info":{"status":"allowed"}}'; expect = $false },
  @{ text = "Use straight quotes and quote the phrase"; expect = $false },
  @{ text = "The word limit for this post is 200"; expect = $false },
  @{ text = "We authenticate users with SSO in the app"; expect = $false }
)
$ok = 0
foreach ($c in $cases) {
  $got = [bool]($c.text -match $pattern)
  $res = if ($got -eq $c.expect) { 'OK'; $ok++ } else { 'WRONG' }
  "$res expect=$($c.expect) got=$got :: $($c.text)" | Out-File -Append -Encoding utf8 (Join-Path $out 'detection.txt')
}
"strings: $ok of $($cases.Count) correct" | Out-File -Append -Encoding utf8 (Join-Path $out 'detection.txt')
# Saved logs from earlier runs.
$logs = @(Get-ChildItem -Path (Join-Path $base 'results'), (Join-Path $base 'runs') -Recurse -Filter log.txt -ErrorAction SilentlyContinue)
foreach ($l in $logs) {
  $t = Get-Content -Raw -Encoding UTF8 $l.FullName
  $m = [regex]::Match($t, $pattern, 'IgnoreCase')
  "$($l.FullName.Substring($base.Length + 1)) :: $(if ($m.Success) { 'BLOCKED: ' + $m.Value } else { 'clear' })" | Out-File -Append -Encoding utf8 (Join-Path $out 'detection-logs.txt')
}

# 2 and 3: Claude Code skill listing.
if (Get-Command claude -ErrorAction SilentlyContinue) {
  $work = Join-Path $out 'claude-listing'
  New-Item -ItemType Directory $work -Force | Out-Null
  Push-Location $work
  & claude --version 2>&1 | Out-File -Encoding utf8 (Join-Path $out 'claude-version.txt')
  & claude -p "/context" 2>&1 | Out-File -Encoding utf8 (Join-Path $out 'context.txt')
  $q = 'Do not invoke any skill or tool. From the skill listing in your context, reply in plain text: (1) the total number of skills listed; (2) for each of these skills, its description exactly as it appears in your listing, or the words NO DESCRIPTION if only the name is listed: humanize, anthropic-skills:humanizer, anthropic-skills:personal-humanizer, anthropic-skills:no-ai-slop, anthropic-skills:clean-user-facing-text, anthropic-skills:remove-ai-marks; (3) whether the listing says any descriptions were shortened or dropped.'
  & claude -p $q --output-format json --max-turns 1 2>&1 | Out-File -Encoding utf8 (Join-Path $out 'listing.json')
  Pop-Location
}
Write-Host "Done: $out"
