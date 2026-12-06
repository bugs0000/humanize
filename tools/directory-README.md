# humanize: free AI text humanizer skill for Claude, in English, Arabic, Spanish and Chinese

humanize rewrites robotic, AI-generated writing into natural human writing without changing the facts or the meaning. It follows Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) guide as read on 6 December 2026, and it adds its own lists of the stock phrases that Arabic, Spanish and Chinese chatbot output repeat, such as "يلعب دورًا محوريًا", "cabe destacar" and "值得注意的是".

This is the Claude directory edition. It contains the skill, its pattern catalogs and examples. The optional Python checker, the tests and the project website live in the full repository: https://github.com/nudarofficial/humanize

## What it does

humanize has three modes.

- Rewrite: paste a draft and get it back in plain, specific language, with every fact, number and name kept.
- Write: give the facts and get new text that avoids AI writing patterns from the start.
- Review: ask whether a text sounds AI-generated and get each suspect phrase quoted, with the pattern it matches and how strong the signal is.

It never adds sources, quotes or statistics you didn't provide, and it leaves quotations, code and citations untouched. It makes no promise about AI detectors; the aim is writing that reads better to people.

## Using it

Once the plugin is installed, ask in plain words. For example:

- "Humanize this LinkedIn post. Keep every number." followed by the text.
- "Write a short Instagram caption from these facts." followed by the facts.
- "Does this cover letter sound AI-generated? Point to the phrases, don't rewrite."
- "أعد صياغة هذا المنشور بلغة طبيعية، واحتفظ بكل الأرقام."

To match your own voice, paste two or three paragraphs you wrote yourself and ask the agent to follow them.

## Languages

English gets the full pattern catalog. Arabic, Spanish and Simplified Chinese get their own pattern lists ([patterns-ar.md](skills/humanize/references/patterns-ar.md), [patterns-es.md](skills/humanize/references/patterns-es.md), [patterns-zh.md](skills/humanize/references/patterns-zh.md)) on top of the language-independent rules.

## Files

- [skills/humanize/SKILL.md](skills/humanize/SKILL.md): workflow, modes, output format and rules
- [skills/humanize/references/patterns.md](skills/humanize/references/patterns.md): the pattern catalog adapted from Wikipedia
- [skills/humanize/references/patterns-ar.md](skills/humanize/references/patterns-ar.md): Arabic stock phrases (editorial list)
- [skills/humanize/references/patterns-es.md](skills/humanize/references/patterns-es.md): Spanish stock phrases and punctuation (editorial list)
- [skills/humanize/references/patterns-zh.md](skills/humanize/references/patterns-zh.md): Simplified Chinese patterns and punctuation (editorial list)
- [skills/humanize/examples/examples.md](skills/humanize/examples/examples.md): finished rewrites and reviews in English, Arabic, Spanish and Chinese

## Links

- Full repository, checker, tests and changelog: https://github.com/nudarofficial/humanize
- Project page: https://nudarofficial.github.io/humanize/ (Arabic: https://nudarofficial.github.io/humanize/ar/)
- Issues and support: https://github.com/nudarofficial/humanize/issues
- Privacy: [PRIVACY.md](PRIVACY.md). humanize collects no data.

## License

Code is MIT. The skill text, references and examples are CC BY-SA 4.0, adapted from Wikipedia's Signs of AI writing (Wikipedia contributors, CC BY-SA 4.0). See [LICENSE](LICENSE).

Copyright © 2026 nudarofficial. Maintained by nudarofficial. Claude is a trademark of Anthropic; this project is independent and not affiliated with Anthropic or the Wikimedia Foundation.
