# Functional tests

These run real tasks through each agent's own CLI, which unit tests can't do.

1. Build the kit: zip `skills/humanize` as `skill/` and this `cases/` folder as `cases/` into `humanize-tests.zip`, next to `run-tests.ps1` and `run-tests.cmd`.
2. On Windows, double-click `run-tests.cmd`. It installs the skill into `~/.agents/skills/humanize` (and `~/.claude/skills/humanize` when Claude Code is installed), moves any older copy into `backup/`, and runs the seven cases in every agent CLI it finds: Claude Code, Codex, GitHub Copilot, Gemini CLI and OpenCode. Each agent must already be signed in. The agents run with their tools allowed inside the case folders, and the runs count against your plan's usage.
3. Grade: `python3 tests/functional/grade.py results`. For each case it reports whether the agent loaded Humanize, whether an answer was saved, missing facts, numbers that weren't in the input, AI patterns the checker still finds, and whether the code block survived. Read the answers too: the script can't judge meaning or tone.
