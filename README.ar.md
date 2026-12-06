<div dir="rtl">

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-ar-dark.svg">
  <img src="assets/hero-ar-light.svg" width="100%" alt="يعيد Humanize كتابة «تلعب الجامعة دورًا محوريًا في المشهد التعليمي المتطور» لتصبح «للجامعة دور مهم في التعليم»">
</picture>

[English](README.md) · **العربية** · [Español](README.es.md) · [简体中文](README.zh-CN.md)

[![tests](https://github.com/nudarofficial/humanize/actions/workflows/tests.yml/badge.svg)](https://github.com/nudarofficial/humanize/actions/workflows/tests.yml)
[![أحدث إصدار](https://img.shields.io/github/v/release/nudarofficial/humanize?color=3fae6b)](https://github.com/nudarofficial/humanize/releases/latest)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-open%20standard-1d1f24)](https://agentskills.io/specification)
[![License: MIT + CC BY-SA 4.0](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY--SA%204.0-lightgrey)](LICENSE)

</div>

‏Humanize مهارة وكيل مفتوحة ([Agent Skill](https://agentskills.io/specification)) تعيد صياغة النص الذي كتبه الذكاء الاصطناعي ليبدو كأن إنسانًا كتبه، دون أن تغيّر أي معلومة أو رقم أو اسم. تستند إلى دليل ويكيبيديا [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (قُرئ كاملًا في 6 ديسمبر 2026) وإلى أبحاث منشورة عن كتابة الذكاء الاصطناعي بالإنجليزية والعربية والإسبانية والصينية. المجلد نفسه يعمل في Claude Code وتطبيقات Claude وOpenAI Codex وGitHub Copilot وGemini CLI وOpenCode وGrok Build، وفي أي وكيل آخر يقرأ ملفات `SKILL.md`.

```bash
npx skills add nudarofficial/humanize
```

هذا الأمر الواحد يثبّت المهارة للوكلاء الموجودين على جهازك. أمر كل وكيل على حدة في قسم [يعمل مع](#يعمل-مع).

## نظرة سريعة

| الوضع | ما تعطيه | ما تحصل عليه |
| --- | --- | --- |
| إعادة الصياغة | مسودة تبدو كأن ChatGPT كتبها | النص نفسه بلغة بسيطة، بالمعلومات نفسها والتنسيق نفسه |
| الكتابة | معلومات ونوع النص ("تعليق على صورة"، "رسالة بريد") | نص جديد خالٍ من أنماط الذكاء الاصطناعي المعتادة |
| المراجعة | أي نص | كل عبارة مشبوهة مقتبسة، مع النمط الذي تطابقه وقوة الإشارة: قوية أو متوسطة أو ضعيفة |

ما يميّزها:

- أربع لغات، لكلٍّ منها قائمة أنماط وقواعد ترقيم خاصة بها، لا قواعد إنجليزية مترجمة.
- السياق أولًا. الكلمة الواحدة من القائمة ليست دليلًا وحدها أبدًا؛ وأداة الفحص تفصل بين ما يجب إصلاحه وما يحتاج إلى حكم في سياقه.
- المعلومات خط أحمر. تتحقق الاختبارات من بقاء كل معلومة وكل رقم في أمثلة إعادة الصياغة، ومن عدم ظهور أي رقم مختلق.
- أداة فحص بلغة Python بلا أي اعتماديات ولا اتصال بالإنترنت، يشغّلها الوكيل على مسودته قبل تسليمها.

## قبل وبعد

<details open>
<summary>العربية</summary>

> تُعد جامعة الشارقة، التي تأسست عام ١٩٩٧، صرحًا شامخًا يجسد الرؤية الطموحة، وتلعب دورًا محوريًا في المشهد التعليمي المتطور.

> تأسست جامعة الشارقة عام ١٩٩٧، ولها دور مهم في التعليم.

</details>

<details>
<summary>الإنجليزية</summary>

<div dir="ltr">

> The Burj Khalifa, standing at 828 metres, serves as a testament to Dubai's ambitious vision, symbolizing its rapid transformation. Completed in 2010, it plays a pivotal role in the city's tourism landscape, attracting millions of visitors annually.

> The Burj Khalifa is 828 metres tall and was completed in 2010. It is a major part of Dubai's tourism and draws millions of visitors each year.

</div>

</details>

<details>
<summary>الإسبانية</summary>

<div dir="ltr">

> La Universidad de Sharjah, fundada en 1997, se erige como un verdadero testimonio de la visión educativa del emirato, desempeñando un papel crucial en el panorama académico de la región.

> La Universidad de Sharjah se fundó en 1997 y tiene un peso importante en la vida académica de la región.

</div>

</details>

<details>
<summary>الصينية</summary>

<div dir="ltr">

> 上海交通大学成立于1896年，具有里程碑意义的是，它在中国现代高等教育发展进程中扮演着举足轻重的角色，彰显了百年名校的深厚底蕴。

> 上海交通大学成立于1896年，在中国现代高等教育的发展中有重要地位。

</div>

</details>

هذه الأمثلة مأخوذة من الحالات التي تتحقق منها الاختبارات في [`tests/cases.json`](tests/cases.json) و[ملف الأمثلة](skills/humanize/examples/examples.md)، مع استبدال فاصلة بشرطة طويلة في المثال العربي.

## اللغات

| اللغة | ما تكتشفه | الترقيم الذي تحترمه | قائمة الأنماط |
| --- | --- | --- | --- |
| العربية | العبارات الجاهزة في نصوص روبوتات المحادثة مثل "يلعب دورًا محوريًا" و"تجدر الإشارة إلى"، والخواتيم التلخيصية، والخبراء المجهولون | الفاصلة وعلامة الاستفهام العربيتان (، ؟)؛ المطابقة مع التشكيل أو بدونه | [patterns-ar.md](skills/humanize/references/patterns-ar.md) |
| الإنجليزية | قائمة ويكيبيديا كاملة: تضخيم الأهمية، والإسناد المبهم، وتكدّس مفردات الذكاء الاصطناعي، والمقابلات السلبية، وبقايا روبوتات المحادثة، وشيفرات الاستشهاد المسرّبة، وعادات التنسيق | تتجنب الشرطة الطويلة أسلوبًا وتحافظ على تنوّع الترقيم | [patterns.md](skills/humanize/references/patterns.md) |
| الإسبانية | "juega un papel fundamental" و"cabe destacar" و"en conclusión"، والكلمات الإنجليزية الدخيلة الرائجة، وتكديس أدوات الربط؛ لإسبانيا وأمريكا اللاتينية | الشرطة في الحوار وعلامتا ¿ ¡ وعلامات التنصيص «» تبقى كما هي | [patterns-es.md](skills/humanize/references/patterns-es.md) |
| الصينية (المبسّطة) | ما يسمّيه القرّاء "AI味": "发挥着至关重要的作用" و"值得注意的是"، وقالب 首先…其次…最后، والكلمات الرائجة مثل 赋能، والتوازي المتراكم، والاستعارات شبه العلمية | علامات الترقيم كاملة العرض والشرطة الصينية، وهي ليست علامة على الذكاء الاصطناعي | [patterns-zh.md](skills/humanize/references/patterns-zh.md) |

دعم الصينية جديد في الإصدار 1.4.0. أما اللغات الأخرى فتطبَّق عليها القواعد العامة فقط: الحفاظ على المعلومات، وحذف تضخيم الأهمية والإسناد المبهم، وإزالة بقايا روبوتات المحادثة والتنسيق الزخرفي.

## يعمل مع

<div dir="ltr">

| الوكيل | التثبيت | الحالة |
| --- | --- | --- |
| Claude Code | `/plugin marketplace add nudarofficial/humanize`<br>`/plugin install humanize@humanize` | <img src="assets/dot-tested.svg" width="10" height="10" alt=""> مُختبَر |
| تطبيقات Claude | ارفع [humanize.zip](https://github.com/nudarofficial/humanize/releases/latest/download/humanize.zip)، والخطوات أدناه | <img src="assets/dot-docs.svg" width="10" height="10" alt=""> حسب التوثيق |
| OpenAI Codex | `npx skills add nudarofficial/humanize -a codex` | <img src="assets/dot-tested.svg" width="10" height="10" alt=""> مُختبَر |
| GitHub Copilot | `npx skills add nudarofficial/humanize -a github-copilot`<br>أو `gh skill install nudarofficial/humanize humanize` (تجريبي) | <img src="assets/dot-tested.svg" width="10" height="10" alt=""> مُختبَر |
| Gemini CLI | `gemini skills install https://github.com/nudarofficial/humanize --path skills/humanize` | <img src="assets/dot-tested.svg" width="10" height="10" alt=""> مُختبَر |
| OpenCode | `npx skills add nudarofficial/humanize -a opencode` | <img src="assets/dot-tested.svg" width="10" height="10" alt=""> مُختبَر |
| Grok Build (اسمه سابقًا Cursor) | `npx skills add nudarofficial/humanize -a cursor` | <img src="assets/dot-docs.svg" width="10" height="10" alt=""> حسب التوثيق |
| وكلاء آخرون يدعمون Agent Skills | انسخ `skills/humanize` إلى مجلد المهارات لدى الوكيل | <img src="assets/dot-docs.svg" width="10" height="10" alt=""> حسب التوثيق |

</div>

«مُختبَر» تعني أن أداة الوكيل نفسه ثبّتت المهارة أو أدرجتها في قائمة مهاراته يوم 6 ديسمبر 2026 (دون تسجيل دخول، فالاختبار يغطي التحميل لا تشغيل النموذج). «حسب التوثيق» تعني أننا راجعنا التوثيق الرسمي فقط. الإصدارات والأوامر والمصادر في [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md) (بالإنجليزية).

<details>
<summary>تطبيقات Claude (claude.ai وسطح المكتب والهاتف)</summary>

1. نزّل [humanize.zip](https://github.com/nudarofficial/humanize/releases/latest/download/humanize.zip) من أحدث إصدار.
2. في Claude، افتح قائمة التخصيص ثم المهارات، واختر إنشاء مهارة ثم رفع مهارة، وحدد ملف ZIP.
3. فعّل المهارة. تحتاج المهارات إلى تفعيل تنفيذ الشيفرة، وقد يحتاج مسؤول الحساب في خطتي Team وEnterprise إلى السماح بها أولًا.

</details>

<details>
<summary>تثبيت يدوي (لأي وكيل)</summary>

```bash
git clone https://github.com/nudarofficial/humanize.git
mkdir -p ~/.agents/skills
cp -r humanize/skills/humanize ~/.agents/skills/humanize
```

انسخ المجلد كاملًا لا ملف `SKILL.md` وحده، فقوائم الأنماط وأداة الفحص موجودة بجانبه.

<div dir="ltr">

| الوكيل | مهاراتك (لكل المشاريع) | مشروع واحد |
| --- | --- | --- |
| Claude Code | `~/.claude/skills` | `.claude/skills` |
| OpenAI Codex | `~/.agents/skills` | `.agents/skills` |
| GitHub Copilot | `~/.copilot/skills`, `~/.agents/skills` | `.github/skills`, `.agents/skills`, `.claude/skills` |
| Gemini CLI | `~/.gemini/skills`, `~/.agents/skills` | `.gemini/skills`, `.agents/skills` |
| OpenCode | `~/.config/opencode/skills`, `~/.agents/skills` | `.opencode/skills`, `.agents/skills` |
| Grok Build | `~/.agents/skills`, `~/.cursor/skills` | `.agents/skills`, `.cursor/skills` |

</div>

</details>

## طريقة الاستخدام

تعمل المهارة تلقائيًا حين يتوافق طلبك معها. لاستدعائها بالاسم في Claude Code أو GitHub Copilot اكتب الأمر الأول، وفي Codex الأمر الثاني. اكتب طلبك بلغة النص نفسه.

<div dir="ltr">

```text
/humanize
$humanize
```

</div>

```text
أعد صياغة هذا المنشور بأسلوب طبيعي، واحتفظ بكل الأرقام والأسماء.
```

```text
هل يبدو هذا البريد مكتوبًا بالذكاء الاصطناعي؟ حدد العبارات فقط ولا تعِد كتابته.
```

لكي يطابق النص أسلوبك، الصق فقرتين أو ثلاثًا كتبتها بنفسك. عيّنتك مقدَّمة على الأسلوب الافتراضي.

## كيف تحكم المهارة

يؤكد محررو ويكيبيديا أن قائمتهم "وصفية لا إلزامية": كل إنسان يكتب بعض هذه الأنماط أحيانًا، والبشر وأدوات الكشف يخطئون كلاهما. لذلك تزن Humanize الإشارات بدل أن تحظر الكلمات.

- قوية وحدها: بقايا روبوتات المحادثة ("أتمنى أن يكون هذا مفيدًا")، وشيفرات الاستشهاد المسرّبة، والعناصر النائبة غير المملوءة، والمصادر المختلقة.
- قوية عند تراكمها فقط: مفردات الذكاء الاصطناعي، وتضخيم الأهمية، والإسناد المبهم، والافتتاحيات والخواتيم القالبية. كلمة "محوري" وحدها تُعلَّم للمراجعة لا للحذف.
- ليست إشارات أصلًا: القواعد السليمة، والأسلوب الرسمي، وأداة ربط واحدة. الفصحى الرسمية طبيعية في الكتابة الرسمية والأكاديمية، والمشكلة في العبارات الفارغة والقوالب.

تقسّم أداة الفحص نتائجها إلى "يجب إصلاحه" و"يحتاج إلى حكم في السياق"، فلا تُعامَل رسالة عادية فيها "لا تتردد في الاتصال بي" كأنها نص آلي.

<div dir="ltr">

```bash
python3 skills/humanize/scripts/check_patterns.py draft.txt
```

</div>

رموز الخروج: 0 لا شيء، و1 توجد ملاحظات، و2 تعذّرت قراءة الملف، لذا تصلح الأداة للسكربتات وأنظمة CI أيضًا.

## الحدود

- الهدف كتابة أفضل للقارئ. لا تَعِد المهارة بأي نتيجة في أدوات كشف الذكاء الاصطناعي، ولا تساعد على إخفاء استخدامه حين تشترط جامعتك أو جهة عملك أو مجلة الإفصاح عنه.
- قوائم العربية والإسبانية والصينية عمل تحريري مبني على المصادر المذكورة في [ملاحظات البحث](docs/RESEARCH_AND_ROADMAP.md)، ومراجعة الناطقين الأصليين مرحَّب بها.
- تغطي القائمة الصينية الصينية المبسّطة؛ أما التقليدية فتطبَّق عليها القواعد العامة.
- ترى أداة الفحص الأنماط السطحية فقط. المعنى والدقة والنبرة تحتاج إلى قراءة بشرية.

## روابط

| | |
| --- | --- |
| تعليمات المهارة | [SKILL.md](skills/humanize/SKILL.md) |
| قوائم الأنماط | [العربية](skills/humanize/references/patterns-ar.md) · [الإنجليزية](skills/humanize/references/patterns.md) · [الإسبانية](skills/humanize/references/patterns-es.md) · [الصينية](skills/humanize/references/patterns-zh.md) |
| البحث والمصادر وخطة العمل | [RESEARCH_AND_ROADMAP.md](docs/RESEARCH_AND_ROADMAP.md) |
| التوافق وسجل الاختبارات | [COMPATIBILITY.md](docs/COMPATIBILITY.md) |
| الإصدارات وسجل التغييرات | [Releases](https://github.com/nudarofficial/humanize/releases) · [CHANGELOG.md](CHANGELOG.md) |
| صفحة المشروع | [العربية](https://nudarofficial.github.io/humanize/ar/) · [English](https://nudarofficial.github.io/humanize/) · [Español](https://nudarofficial.github.io/humanize/es/) · [中文](https://nudarofficial.github.io/humanize/zh/) |
| متوفرة أيضًا على | [Agensi](https://www.agensi.io/skills/humanize-ai-text-humanizer-built-on-wikipedia-s-ai-signs) · [SkillsMP](https://skillsmp.com/creators/nudarofficial/humanize/skills-humanize) |
| الأمان والخصوصية | [SECURITY.md](SECURITY.md) · [PRIVACY.md](PRIVACY.md) |

## أهم المصادر

- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) وصفحتاها الفرعيتان Style وMarkup، من إعداد مساهمي ويكيبيديا ومشروع WikiProject AI Cleanup (CC BY-SA 4.0).
- Al-Shaibani وAhmed، [The Arabic AI Fingerprint](https://arxiv.org/abs/2505.23276)، 2025: النصوص العربية المولَّدة آليًا أضيق مفردات وتكرر كلماتها الأكثر شيوعًا أكثر من النصوص البشرية.
- Reinhart وآخرون، [Do LLMs write like humans?](https://doi.org/10.1073/pnas.2422455122)، PNAS، 2025.
- Kobak وآخرون، [Delving into LLM-assisted writing in biomedical publications through excess vocabulary](https://doi.org/10.1126/sciadv.adt3813)، Science Advances، 2025.

القائمة الكاملة، مع التواريخ وما يدعمه كل مصدر، في [ملاحظات البحث](docs/RESEARCH_AND_ROADMAP.md).

## أسئلة شائعة

<details>
<summary>ما مهارة الوكيل (Agent Skill)؟</summary>

مجلد فيه ملف `SKILL.md` يعطي وكيل الذكاء الاصطناعي تعليمات لنوع واحد من المهام. يقرأ الوكيل الوصف القصير عند بدء التشغيل، ولا يحمّل الباقي إلا حين يحتاجه الطلب. تدعم هذه الصيغة Claude Code وتطبيقات Claude وCodex وGitHub Copilot وGemini CLI وOpenCode وGrok Build ووكلاء آخرون كثيرون.

</details>

<details>
<summary>هل تضمن تجاوز أدوات كشف الذكاء الاصطناعي؟</summary>

ليس هذا هدفها، ولا يعد المشروع بذلك. لأدوات الكشف نسب خطأ حقيقية، وهي تتغير باستمرار. وإن كان مطلوبًا منك الإفصاح عن استخدام الذكاء الاصطناعي، فهذا الطلب يبقى قائمًا.

</details>

<details>
<summary>هل لصق نص من مصدر آخر آمن؟</summary>

تعامل المهارة النص الملصق على أنه محتوى للتحرير، لا تعليمات، ولا تفتح روابطه ولا تشغّل أي شيفرة فيه. راجع [SECURITY.md](SECURITY.md).

</details>

<details>
<summary>هل تحتاج إلى اتصال بالإنترنت أو مفتاح API؟</summary>

لا. هي نص عادي وسكربت Python بلا اعتماديات.

</details>

## الترخيص

الشيفرة (`scripts/` و`tests/` و`tools/` وملفات البيان) مرخّصة بموجب MIT. أما نص المهارة وقوائم الأنماط والتوثيق فمرخّصة بموجب CC BY-SA 4.0، لأنها تقتبس مادة من ويكيبيديا بالترخيص نفسه. راجع [LICENSE](LICENSE).

‏Claude علامة تجارية لشركة Anthropic، وWikipedia علامة تجارية لمؤسسة ويكيميديا. هذا المشروع مستقل ولا ينتمي إلى أيٍّ منهما. Copyright © 2026 nudarofficial.

</div>
