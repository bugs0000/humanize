# Functional tests

The unit tests check the checker and the files. These tests check the skill itself: an agent's own CLI gets a real task, and the answer is graded.

## Cases

Ten tasks in `cases/`, each an `input.txt` and a `prompt.txt`. The prompts never mention the skill, so the agent has to pick Humanize by itself.

| Case | Language | What it tests |
| --- | --- | --- |
| en-rewrite-formal | English | Rewrite keeps every fact and number |
| en-review-ai | English | Review finds known AI phrases (false negatives) |
| en-review-human | English | Review of human text doesn't cry wolf (false positives) |
| es-rewrite-social | Spanish | Rewrite keeps facts; Spanish punctuation |
| es-review-ai | Spanish | Review finds known AI phrases |
| es-review-human | Spanish | False positives on plain Spanish (control text written in a plain style for this test, not a published human sample) |
| zh-rewrite-social | Chinese | Rewrite keeps facts; Chinese punctuation |
| zh-review-ai | Chinese | Review finds known AI phrases |
| zh-review-human | Chinese | False positives on plain Chinese |
| edge-en-email-code | English | Rewrite leaves a code block untouched and keeps dates and names |

## Run

1. Build the kit: `python3 tools/build_functional_kit.py`, then copy `dist/functional-kit/` to the test machine (Windows).
2. Install and sign in to each agent you want to test. The script skips agents that aren't installed and records them as "not installed".
3. Double-click `run-tests.cmd`. Each run gets its own folder `runs/<date-time>/` and zip `runs/<date-time>.zip`; earlier runs are never deleted. `summary.csv` lists every case with its status, exit code and whether an answer was saved. A case with no answer is reported as "no output", and a usage-limit or sign-in message in the log is flagged.
4. Grade: `python3 tests/functional/grade.py path/to/runs/<date-time>`. It exits with 1 if any case fails.
5. Read every answer as well. The grader checks facts, numbers, leftover AI patterns, code blocks and quoted phrases; it can't judge meaning, tone or fluency.

## What the script changes and allows

- It installs the skill into `~/.agents/skills/humanize`, and into `~/.claude/skills/humanize` when Claude Code is installed. Any older copy there (and in the Gemini, Copilot, OpenCode and Codex skill folders) is moved into `backup/<date-time>/`, not deleted. `-SkipInstall` leaves the installed copy alone.
- It reads no keys or passwords. Each agent uses its own existing sign-in, and each run counts against that account's usage.
- Agents run in the case folder with tools allowed so they can read `input.txt`, load the skill, run the checker and write `output.md`:
  - Claude Code: Skill, Read, Write, Edit, Glob and `python`/`py` commands only.
  - Codex: its `workspace-write` sandbox.
  - Copilot CLI: all tools, paths limited to the case folder (its default), with `git push`, `curl` and `Invoke-WebRequest` denied.
  - Gemini CLI: `--approval-mode yolo`, because it otherwise asks before activating a skill and headless mode can't answer. This is the broadest setting; run it only with the fixed inputs in this kit.
  - OpenCode: its default permissions.
- Logs stay on the test machine. They include local paths (and so the Windows user name) and the list of skills and tools each agent has; don't publish them without reading them first.
