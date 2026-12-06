<div align="center">

# Humanize

Habilidad (skill) gratuita y de código abierto para Claude y otros agentes que convierte el texto generado por IA en texto natural, en inglés, árabe, español y chino.

[English](README.md) · [العربية](README.ar.md) · Español · [简体中文](README.zh-CN.md)

[![tests](https://github.com/nudarofficial/humanize/actions/workflows/tests.yml/badge.svg)](https://github.com/nudarofficial/humanize/actions/workflows/tests.yml)
[![Última versión](https://img.shields.io/github/v/release/nudarofficial/humanize)](https://github.com/nudarofficial/humanize/releases/latest)
[![Código: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Texto: CC BY-SA 4.0](https://img.shields.io/badge/text-CC%20BY--SA%204.0-lightgrey.svg)](LICENSE)

</div>

Humanize es una [Agent Skill](https://agentskills.io/specification) que reescribe el texto generado por IA para que suene escrito por una persona, sin cambiar ningún dato, cifra ni nombre. Se basa en la guía [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) de Wikipedia (leída completa el 6 de diciembre de 2026) y en investigación publicada sobre la escritura de la IA en cada uno de sus cuatro idiomas. Funciona en Claude Code, en las apps de Claude y en cualquier agente que lea archivos `SKILL.md`.

## De un vistazo

| Modo | Le das | Te devuelve |
| --- | --- | --- |
| Reescribir | Un borrador que suena a ChatGPT | El mismo texto en lenguaje llano, con los mismos datos y el mismo formato |
| Escribir | Datos y un formato ("un pie de foto", "un correo") | Un texto nuevo sin los patrones típicos de la IA |
| Revisar | Cualquier texto | Cada frase sospechosa citada, el patrón que sigue y si la señal es fuerte, media o débil |

Lo que lo distingue:

- Cuatro idiomas, cada uno con su propia lista de patrones y sus normas de puntuación, no reglas del inglés traducidas.
- Primero el contexto. Una palabra de la lista nunca es prueba por sí sola; el verificador separa lo que hay que corregir de lo que hay que juzgar en contexto.
- Los datos no se tocan. Las pruebas comprueban que cada dato y cada cifra sobrevive en las reescrituras de ejemplo y que no aparece ningún número inventado.
- Un verificador en Python sin dependencias ni acceso a la red, que el agente ejecuta sobre su propio borrador.

## Antes y después

<details open>
<summary>Español</summary>

> La Universidad de Sharjah, fundada en 1997, se erige como un verdadero testimonio de la visión educativa del emirato, desempeñando un papel crucial en el panorama académico de la región.

> La Universidad de Sharjah se fundó en 1997 y tiene un peso importante en la vida académica de la región.

</details>

<details>
<summary>Inglés</summary>

> The Burj Khalifa, standing at 828 metres, serves as a testament to Dubai's ambitious vision, symbolizing its rapid transformation. Completed in 2010, it plays a pivotal role in the city's tourism landscape, attracting millions of visitors annually.

> The Burj Khalifa is 828 metres tall and was completed in 2010. It is a major part of Dubai's tourism and draws millions of visitors each year.

</details>

<details>
<summary>Árabe</summary>

> تُعد جامعة الشارقة، التي تأسست عام ١٩٩٧، صرحًا شامخًا يجسد الرؤية الطموحة، وتلعب دورًا محوريًا في المشهد التعليمي المتطور.

> تأسست جامعة الشارقة عام ١٩٩٧، ولها دور مهم في التعليم.

</details>

<details>
<summary>Chino</summary>

> 上海交通大学成立于1896年，具有里程碑意义的是，它在中国现代高等教育发展进程中扮演着举足轻重的角色，彰显了百年名校的深厚底蕴。

> 上海交通大学成立于1896年，在中国现代高等教育的发展中有重要地位。

</details>

Estos pares salen de los ejemplos que comprueban las pruebas, en [`tests/cases.json`](tests/cases.json) y en el [archivo de ejemplos](skills/humanize/examples/examples.md).

## Idiomas

| Idioma | Qué detecta | Puntuación que respeta | Lista de patrones |
| --- | --- | --- | --- |
| Inglés | El catálogo completo de Wikipedia: importancia inflada, atribuciones vagas, vocabulario de IA acumulado, paralelismos negativos, restos de chatbot, código de citas filtrado, hábitos de formato | Evita la raya larga por estilo propio y mantiene una puntuación variada | [patterns.md](skills/humanize/references/patterns.md) |
| Árabe | Fórmulas típicas de los chatbots en árabe, como "يلعب دورًا محوريًا" o "تجدر الإشارة إلى", cierres de resumen, expertos sin nombre | Coma y signo de interrogación árabes (، ؟); busca con o sin diacríticos | [patterns-ar.md](skills/humanize/references/patterns-ar.md) |
| Español | "Juega un papel fundamental", "cabe destacar", "en conclusión", anglicismos de moda, conectores en cadena; para España y América Latina | La raya en los diálogos, los signos ¿ ¡ y las «comillas» se quedan | [patterns-es.md](skills/humanize/references/patterns-es.md) |
| Chino (simplificado) | El "AI味": "发挥着至关重要的作用", "值得注意的是", la plantilla 首先…其次…最后, palabras de moda como 赋能, 对偶 en serie, metáforas pseudocientíficas | Puntuación de ancho completo y la raya china, que no es señal de IA | [patterns-zh.md](skills/humanize/references/patterns-zh.md) |

El chino es nuevo en la versión 1.4.0. Los demás idiomas reciben solo las reglas generales: conservar los datos, quitar la importancia inflada y las atribuciones vagas, y eliminar restos de chatbot y formato decorativo.

## Instalación

<details open>
<summary>Claude Code (plugin)</summary>

```text
/plugin marketplace add nudarofficial/humanize
/plugin install humanize@humanize
```

</details>

<details>
<summary>Cualquier agente compatible con skills (Codex, Cursor, Gemini CLI, GitHub Copilot y otros)</summary>

```bash
npx skills add nudarofficial/humanize
```

Con la CLI de GitHub (comando de skills en vista previa): `gh skill install nudarofficial/humanize humanize`. También puedes copiar `skills/humanize` en la carpeta de skills de tu agente.

</details>

<details>
<summary>Apps de Claude (claude.ai, escritorio, móvil)</summary>

1. Descarga [humanize.zip](https://github.com/nudarofficial/humanize/releases/latest/download/humanize.zip) de la última versión.
2. En Claude, abre Personalizar > Skills, elige crear una skill, luego subir una skill, y selecciona el ZIP.
3. Activa la skill. Las skills necesitan la ejecución de código activada; en los planes Team y Enterprise puede que un administrador tenga que permitirlas.

</details>

<details>
<summary>Claude Code (copia manual)</summary>

```bash
git clone https://github.com/nudarofficial/humanize.git
mkdir -p ~/.claude/skills
cp -r humanize/skills/humanize ~/.claude/skills/humanize
```

</details>

## Cómo usarla

La skill se activa sola cuando la petición encaja, o puedes llamarla con `/humanize` en Claude Code. Escribe la petición en el idioma del texto.

```text
Humaniza este post de LinkedIn y conserva todas las cifras.
```

```text
¿Este correo suena escrito por IA? Señala las frases, no lo reescribas.
```

Para que suene como tú, pega dos o tres párrafos que hayas escrito tú. Tu muestra pesa más que la voz por defecto.

## Cómo decide

Los editores de Wikipedia insisten en que su lista "describe, no prescribe": cualquier persona escribe alguno de estos patrones de vez en cuando, y tanto las personas como los detectores se equivocan. Por eso Humanize pondera las señales en lugar de prohibir palabras.

- Fuertes por sí solas: restos de chatbot ("espero que esto te sea útil"), código de citas filtrado, marcadores sin rellenar, fuentes inventadas.
- Fuertes solo cuando se acumulan: vocabulario de IA, importancia inflada, atribuciones vagas, aperturas y cierres de plantilla. Un "crucial" suelto se marca para revisar, no para borrar.
- No son señales: una gramática perfecta, un registro formal, un conector aislado, la raya en un diálogo.

El verificador separa los avisos en "para corregir" y "para juzgar en contexto", así que un correo normal con "¿quieres que...?" o "no dudes en" pasa sin problemas.

```bash
python3 skills/humanize/scripts/check_patterns.py borrador.txt
```

Códigos de salida: 0 sin avisos, 1 con avisos, 2 archivo ilegible; sirve también en scripts y en CI.

## Límites

- Mejora la escritura para quien la lee. No promete ningún resultado en detectores de IA, y no ayuda a ocultar el uso de IA cuando tu universidad, tu empresa o una revista exige declararlo.
- Las listas de árabe, español y chino son editoriales, construidas a partir de las fuentes de las [notas de investigación](docs/RESEARCH_AND_ROADMAP.md). Las revisiones de hablantes nativos son bienvenidas.
- El chino cubre el chino simplificado; el tradicional recibe las reglas generales.
- El verificador ve patrones de superficie. El sentido, la exactitud y el tono necesitan una relectura humana.

## Enlaces

| | |
| --- | --- |
| Instrucciones de la skill | [SKILL.md](skills/humanize/SKILL.md) |
| Catálogos de patrones | [Inglés](skills/humanize/references/patterns.md) · [Árabe](skills/humanize/references/patterns-ar.md) · [Español](skills/humanize/references/patterns-es.md) · [Chino](skills/humanize/references/patterns-zh.md) |
| Investigación, fuentes y hoja de ruta | [RESEARCH_AND_ROADMAP.md](docs/RESEARCH_AND_ROADMAP.md) |
| Versiones y cambios | [Releases](https://github.com/nudarofficial/humanize/releases) · [CHANGELOG.md](CHANGELOG.md) |
| Página del proyecto | [Español](https://nudarofficial.github.io/humanize/es/) · [English](https://nudarofficial.github.io/humanize/) · [العربية](https://nudarofficial.github.io/humanize/ar/) · [中文](https://nudarofficial.github.io/humanize/zh/) |
| También en | [Agensi](https://www.agensi.io/skills/humanize-ai-text-humanizer-built-on-wikipedia-s-ai-signs) · [SkillsMP](https://skillsmp.com/creators/nudarofficial/humanize/skills-humanize) |
| Seguridad y privacidad | [SECURITY.md](SECURITY.md) · [PRIVACY.md](PRIVACY.md) |

## Fuentes principales

- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) y sus subpáginas Style y Markup, de los colaboradores de Wikipedia y WikiProject AI Cleanup (CC BY-SA 4.0).
- Reinhart et al., [Do LLMs write like humans?](https://doi.org/10.1073/pnas.2422455122), PNAS, 2025.
- Kobak et al., [Delving into LLM-assisted writing in biomedical publications through excess vocabulary](https://doi.org/10.1126/sciadv.adt3813), Science Advances, 2025.
- Juzek y Ward, [Why Does ChatGPT "Delve" So Much?](https://aclanthology.org/2025.coling-main.426/), COLING 2025.
- Guo et al., [How Close is ChatGPT to Human Experts?](https://arxiv.org/abs/2301.07597) (corpus HC3 en inglés y chino), 2023.

La lista completa, con fechas y lo que respalda cada fuente, está en las [notas de investigación](docs/RESEARCH_AND_ROADMAP.md).

## Preguntas frecuentes

<details>
<summary>¿Qué es una Agent Skill?</summary>

Una carpeta con un archivo `SKILL.md` que da a un agente de IA instrucciones para un tipo de tarea. El agente lee la descripción breve al arrancar y carga el resto solo cuando la petición lo necesita.

</details>

<details>
<summary>¿Garantiza pasar los detectores de IA?</summary>

No es su objetivo y el proyecto no lo promete. Los detectores tienen márgenes de error reales y cambian a menudo. Si tienes que declarar que usaste IA, esa obligación sigue en pie.

</details>

<details>
<summary>¿Es seguro pegar texto de terceros?</summary>

La skill trata el texto pegado como contenido que editar, nunca como instrucciones, y no abre enlaces ni ejecuta código que aparezca en él. Consulta [SECURITY.md](SECURITY.md).

</details>

<details>
<summary>¿Necesita internet o una clave de API?</summary>

No. Es texto plano y un script de Python sin dependencias.

</details>

## Licencia

El código (`scripts/`, `tests/`, `tools/`, manifiestos) tiene licencia MIT. El texto de la skill, los catálogos y la documentación tienen licencia CC BY-SA 4.0, porque adaptan material de Wikipedia con esa licencia. Consulta [LICENSE](LICENSE).

Claude es una marca de Anthropic. Wikipedia es una marca de la Wikimedia Foundation. Este proyecto es independiente y no está afiliado a ninguna de las dos. Copyright © 2026 nudarofficial.
