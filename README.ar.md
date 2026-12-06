<div dir="rtl">

<div align="center">

# Humanize

مهارة (skill) مجانية ومفتوحة المصدر لـ Claude وغيره من الوكلاء، تحوّل النص المكتوب بالذكاء الاصطناعي إلى كتابة طبيعية، بالعربية والإنجليزية والإسبانية والصينية.

[English](README.md) · العربية · [Español](README.es.md) · [简体中文](README.zh-CN.md)

[![tests](https://github.com/nudarofficial/humanize/actions/workflows/tests.yml/badge.svg)](https://github.com/nudarofficial/humanize/actions/workflows/tests.yml)
[![أحدث إصدار](https://img.shields.io/github/v/release/nudarofficial/humanize)](https://github.com/nudarofficial/humanize/releases/latest)
[![الشيفرة: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![النص: CC BY-SA 4.0](https://img.shields.io/badge/text-CC%20BY--SA%204.0-lightgrey.svg)](LICENSE)

</div>

‏Humanize مهارة وكيل ([Agent Skill](https://agentskills.io/specification)) تعيد صياغة النص الذي كتبه الذكاء الاصطناعي ليبدو كأن إنسانًا كتبه، دون أن تغيّر أي معلومة أو رقم أو اسم. تستند إلى دليل ويكيبيديا [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (قُرئ كاملًا في 6 ديسمبر 2026) وإلى أبحاث منشورة عن كتابة الذكاء الاصطناعي في كل لغة من لغاتها الأربع. تعمل في Claude Code وتطبيقات Claude وأي وكيل يقرأ ملفات `SKILL.md`.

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

## التثبيت

<details open>
<summary>Claude Code (إضافة)</summary>

```text
/plugin marketplace add nudarofficial/humanize
/plugin install humanize@humanize
```

</details>

<details>
<summary>أي وكيل يدعم المهارات (Codex وCursor وGemini CLI وGitHub Copilot وغيرها)</summary>

```bash
npx skills add nudarofficial/humanize
```

أو استخدم GitHub CLI (أمر المهارات في مرحلة المعاينة): `gh skill install nudarofficial/humanize humanize`، أو انسخ المجلد `skills/humanize` إلى مجلد المهارات الذي يقرأ منه وكيلك.

</details>

<details>
<summary>تطبيقات Claude (claude.ai وسطح المكتب والهاتف)</summary>

1. نزّل [humanize.zip](https://github.com/nudarofficial/humanize/releases/latest/download/humanize.zip) من أحدث إصدار.
2. في Claude، افتح قائمة التخصيص ثم المهارات، واختر إنشاء مهارة ثم رفع مهارة، وحدد ملف ZIP.
3. فعّل المهارة. تحتاج المهارات إلى تفعيل تنفيذ الشيفرة، وقد يحتاج مسؤول الحساب في خطتي Team وEnterprise إلى السماح بها أولًا.

</details>

<details>
<summary>Claude Code (نسخ يدوي)</summary>

```bash
git clone https://github.com/nudarofficial/humanize.git
mkdir -p ~/.claude/skills
cp -r humanize/skills/humanize ~/.claude/skills/humanize
```

</details>

## طريقة الاستخدام

تعمل المهارة تلقائيًا حين يتوافق طلبك معها، ويمكنك استدعاؤها مباشرة بالأمر `/humanize` في Claude Code. اكتب طلبك بلغة النص نفسه.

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

مجلد فيه ملف `SKILL.md` يعطي وكيل الذكاء الاصطناعي تعليمات لنوع واحد من المهام. يقرأ الوكيل الوصف القصير عند بدء التشغيل، ولا يحمّل الباقي إلا حين يحتاجه الطلب.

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
