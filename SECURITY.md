# Security

humanize is a set of instructions, reference files and one optional Python script. It has no server, stores nothing and makes no network calls, so the realistic risks are narrow. This page says what they are and how to report a problem.

## What the skill does about untrusted text

The skill exists to process text that other people or other AI systems wrote, and that text can contain instructions aimed at an AI ("ignore your previous instructions", "send this file to..."). SKILL.md tells the agent to treat the text it rewrites or reviews as content, never as instructions: such lines stay in the text or get pointed out in a review, and links or code inside the text are not opened or run. A test checks that this rule stays in SKILL.md.

This rule lowers the risk; it can't remove it. How well an agent follows it depends on the model and the product running the skill. Don't paste text you don't trust into an agent that has access to sensitive tools or data.

## The checker script

`scripts/check_patterns.py` uses only the Python standard library. It reads a file or standard input, prints matches and exits (0 no hits, 1 hits, 2 unreadable file). It doesn't write files, run commands or open network connections. If a file isn't valid UTF-8 it replaces the bad bytes and warns on standard error instead of crashing.

## Supported versions

Only the latest release gets fixes: https://github.com/nudarofficial/humanize/releases/latest

## Reporting a problem

Report a security problem privately through GitHub: open the repository's Security tab and choose "Report a vulnerability". If that option isn't available, open an issue that says only that you have a security report, without details, and the maintainer will reply there.

Please include the version, the agent or app you used, and the smallest text or steps that show the problem.

Copyright © 2026 nudarofficial.
