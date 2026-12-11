# Contributing to Humanize

Thanks for helping. The most useful contributions are small and easy to check.

## Good ways to help

- **Missed pattern:** AI phrasing that Humanize or the checker did not catch. Open a [Missed pattern](https://github.com/nudarofficial/humanize/issues/new?template=missed-pattern.yml) issue.
- **False positive:** the checker flagged normal human writing. Open a [False positive](https://github.com/nudarofficial/humanize/issues/new?template=false-positive.yml) issue.
- **Native-speaker review:** the Spanish and Chinese pattern lists are editorial. Corrections from native speakers are especially welcome.
- **Agent report:** you ran Humanize in an agent that is not marked "Install tested" in the README. Tell us the agent, its version, the install command and what happened.

Questions, ideas and before/after examples go in [Discussions](https://github.com/nudarofficial/humanize/discussions).

## Before you open a pull request

1. For anything bigger than a typo, open an issue first so we can agree on the approach.
2. Keep the fact rule: an example rewrite must keep every fact, number and name, and must not add new ones.
3. Run the tests: `python3 -m unittest discover -s tests -v`
4. If you change the checker, run it on a sample: `python3 skills/humanize/scripts/check_patterns.py sample.txt`
5. Add a short line to [CHANGELOG.md](CHANGELOG.md) under the next version.

## Where things live

| What | File |
| --- | --- |
| Skill instructions | [skills/humanize/SKILL.md](skills/humanize/SKILL.md) |
| Pattern catalogs | [English](skills/humanize/references/patterns.md) · [Spanish](skills/humanize/references/patterns-es.md) · [Chinese](skills/humanize/references/patterns-zh.md) |
| Checker | [skills/humanize/scripts/check_patterns.py](skills/humanize/scripts/check_patterns.py) |
| Examples | [skills/humanize/examples/examples.md](skills/humanize/examples/examples.md) |
| Test cases | [tests/cases.json](tests/cases.json) |

## Adding a pattern

- Give a source: a section of Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), a study, or several real examples.
- Say whether the sign is strong on its own or only in clusters. One word is never proof.
- Add at least one example that should be flagged and one ordinary human sentence that should not.

## Style

Plain language and short sentences. English text in this repository avoids em dashes as house style.

## License of contributions

Code (`scripts/`, `tests/`, `tools/`, manifests) is MIT. The skill text, pattern catalogs and documentation are CC BY-SA 4.0. By contributing, you agree that your contribution is released under the license of the files you change. See [LICENSE](LICENSE).
