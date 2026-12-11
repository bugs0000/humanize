# Tests for the humanize skill. Copyright (c) 2026 nudarofficial. MIT License, see LICENSE.
# Run from the repository root: python3 -m unittest discover -s tests -v
import importlib.util
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / 'skills' / 'humanize'
FIXTURES = Path(__file__).resolve().parent / 'fixtures'

spec = importlib.util.spec_from_file_location('check_patterns', SKILL / 'scripts' / 'check_patterns.py')
cp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cp)

CASES = json.loads((Path(__file__).resolve().parent / 'cases.json').read_text(encoding='utf-8'))
BY_ID = {c['id']: c for c in CASES}
DIGITS = re.compile(r'[0-9][0-9,.]*')


def tags(text):
    return [t for _, t, _ in cp.check(text)]


def hard(text):
    # Hits that are not marked (review): these must be fixed in finished output.
    return [t for t in tags(text) if '(review' not in t]


class CheckerTests(unittest.TestCase):
    def test_human_paragraph_is_clean(self):
        self.assertEqual(tags((FIXTURES / 'en_human_paragraph.md').read_text(encoding='utf-8')), [])

    def test_structure_flags(self):
        found = tags((FIXTURES / 'structure.md').read_text(encoding='utf-8'))
        for expected in ('title-case heading', 'horizontal rule', 'bullet character', 'heading with only subheadings', 'small table'):
            self.assertTrue(any(expected in t for t in found), expected)

    def test_skipped_heading_level(self):
        self.assertIn('skipped heading level', tags('## Intro\n#### Detail\ntext'))

    def test_chatbot_markup(self):
        found = tags((FIXTURES / 'markup.txt').read_text(encoding='utf-8'))
        self.assertGreaterEqual(sum('chatbot-markup' in t for t in found), 2)

    def test_sentence_band(self):
        found = tags((FIXTURES / 'sentence_band.txt').read_text(encoding='utf-8'))
        self.assertTrue(any('8-20 word band' in t for t in found))

    def test_wasnt_just_parallelism(self):
        self.assertIn('parallelism', tags("It wasn't just a course. It was a reset."))

    def test_x_not_y(self):
        self.assertTrue(any('X, not Y' in t for t in tags('It is a strategy, not a trick.')))

    def test_other_language_neutral_checks(self):
        found = tags('Это текст — в нём эмодзи \U0001F680 и insert your company name')
        for expected in ('em-dash', 'emoji', 'placeholder'):
            self.assertIn(expected, found)

    def test_cli_exit_codes(self):
        import subprocess, sys
        script = str(SKILL / 'scripts' / 'check_patterns.py')
        clean = subprocess.run([sys.executable, script], input='We met on Thursday.', capture_output=True, text=True)
        dirty = subprocess.run([sys.executable, script], input='This is a pivotal moment.', capture_output=True, text=True)
        self.assertEqual(clean.returncode, 0)
        self.assertEqual(dirty.returncode, 1)

    def test_cli_fix_only(self):
        # --fix-only exits 1 only when there are hits to fix; review-only hits exit 0.
        import subprocess, sys
        script = str(SKILL / 'scripts' / 'check_patterns.py')
        def run(text, *flags):
            return subprocess.run([sys.executable, script, *flags], input=text, capture_output=True, text=True)
        review_only = 'Thanks, I fixed the typo on page 3. Let me know if the date works.'
        self.assertTrue(tags(review_only))
        self.assertEqual(hard(review_only), [])
        self.assertEqual(run(review_only).returncode, 1)
        self.assertEqual(run(review_only, '--fix-only').returncode, 0)
        self.assertEqual(run('This is a pivotal moment.', '--fix-only').returncode, 1)
        self.assertEqual(run('We met on Thursday.', '--fix-only').returncode, 0)
        missing = subprocess.run([sys.executable, script, '--fix-only', 'no-such-file.txt'], capture_output=True, text=True)
        self.assertEqual(missing.returncode, 2)


class ModeTests(unittest.TestCase):
    def test_rewrite_and_write_cases(self):
        for case in CASES:
            if case['mode'] not in ('rewrite', 'write'):
                continue
            with self.subTest(case['id']):
                out = case['output']
                for fact in case['required_facts']:
                    self.assertIn(fact, out, 'fact lost: ' + fact)
                # No invented numbers: every number in the output must appear in the input.
                for num in DIGITS.findall(out):
                    self.assertIn(num.rstrip('.,'), case['input'], 'number not in input: ' + num)
                self.assertEqual(hard(out), [], 'unfixed patterns in output')
                if case['mode'] == 'rewrite':
                    self.assertTrue(hard(case['input']), 'input should contain AI patterns')

    def test_review_cases(self):
        for case in CASES:
            if case['mode'] != 'review':
                continue
            with self.subTest(case['id']):
                if 'input_from' in case:
                    text = BY_ID[case['input_from']]['input']
                else:
                    text = (FIXTURES / case['fixture']).read_text(encoding='utf-8')
                found = tags(text)
                for expected in case['expected_tags']:
                    self.assertTrue(any(t.startswith(expected) for t in found), 'missing ' + expected)
                if not case['expected_tags']:
                    self.assertEqual(found, [])


class SkillFileTests(unittest.TestCase):
    def test_zip_matches_skill_folder(self):
        import subprocess, sys, tempfile, zipfile
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / 'humanize.zip'
            subprocess.run([sys.executable, str(ROOT / 'tools' / 'build_zip.py'), str(ROOT), str(out)], check=True, capture_output=True)
            with zipfile.ZipFile(out) as z:
                packed = {n: z.read(n) for n in z.namelist()}
        disk = {'humanize/' + p.relative_to(SKILL).as_posix(): p.read_bytes()
                for p in SKILL.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
        self.assertEqual(packed, disk)
        self.assertIn('humanize/LICENSE', packed)
        self.assertIn('humanize/SKILL.md', packed)

    def test_frontmatter(self):
        text = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
        self.assertTrue(text.startswith('---\n'))
        front = text.split('---', 2)[1]
        name = re.search(r'^name: (.+)$', front, re.M).group(1).strip()
        desc = re.search(r'^description: (.+)$', front, re.M).group(1).strip()
        self.assertEqual(name, SKILL.name)
        self.assertRegex(name, r'^[a-z0-9]+(-[a-z0-9]+)*$')
        self.assertLessEqual(len(name), 64)
        self.assertLessEqual(len(desc), 200)  # claude.ai upload limit; the spec allows 1024
        self.assertNotIn('<', desc)
        self.assertLess(text.count('\n'), 500)

    def test_referenced_files_exist(self):
        text = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
        for ref in ('references/patterns.md', 'references/patterns-es.md',
                    'references/patterns-zh.md', 'scripts/check_patterns.py', 'examples/examples.md'):
            self.assertIn(ref, text)
            self.assertTrue((SKILL / ref).exists(), ref)

    def test_spanish_patterns(self):
        dirty = 'En el mundo actual, cabe destacar que la tecnología juega un papel fundamental. Los expertos coinciden en ello. En conclusión, espero que esto te sea útil.'
        found = tags(dirty)
        for tag in ('es-significance', 'es-filler', 'es-weasel', 'es-chatbot', 'es-summary-ending (review)'):
            self.assertIn(tag, found)
        # Accents are optional when matching.
        self.assertIn('es-filler', tags('Cabe senalar que el proyecto termina en marzo y que la entrega es en abril.'))
        clean = 'Abrimos la biblioteca el jueves con 300 libros para niños. La entrada es gratis hasta fin de mes.'
        self.assertEqual(tags(clean), [])

    def test_spanish_raya_is_review_only(self):
        found = tags(chr(8212) + '¿Y los sábados? ' + chr(8212) + 'preguntó Ana. Le dijimos que la biblioteca abre de diez a dos.')
        self.assertTrue(found and all('(review' in t for t in found), found)

    def test_spanish_everyday_phrases_are_review_only(self):
        # Ordinary emails and instructions use these; they must not be hard hits.
        text = ("¿Quieres que te envíe el informe mañana por la mañana? Aquí tienes el enlace al formulario. "
                "Es importante tener en cuenta el presupuesto antes de firmar. No dudes en llamarme si hace falta.")
        self.assertEqual(hard(text), [])

    def test_chinese_patterns(self):
        dirty = ('在当今这个快速发展的时代，值得注意的是，人工智能在教育中发挥着至关重要的作用，'
                 '为课堂注入了新的活力。有专家指出，这不仅仅是技术升级，更是一场变革。总而言之，希望以上内容对您有所帮助！')
        found = tags(dirty)
        for tag in ('zh-filler', 'zh-significance', 'zh-weasel', 'zh-chatbot', 'zh-summary-ending (review)',
                    'zh-template-opener (review)'):
            self.assertIn(tag, found)
        self.assertTrue(any(t.startswith('zh-parallelism') for t in found))
        self.assertIn('zh-significance', tags('这一举措开启了城市发展的新篇章。'))
        self.assertIn('zh-significance', tags('它在行业中扮演着举足轻重的角色。'))
        self.assertEqual(tags('他在话剧里扮演哈姆雷特的角色，演了三场。'), [])

    def test_chinese_clean_text_and_punctuation(self):
        clean = '上周三我们给初二的两个班试用了新系统，一共 86 个学生。英语作文还是得老师自己看——系统给的分数她不太信。'
        self.assertEqual(tags(clean), [])
        self.assertEqual(tags('他说：“明天见。”然后就走了。我们等到九点才散。'), [])
        self.assertTrue(any('half-width' in t for t in tags('今天开会,大家都到了.明天继续讨论预算问题')))

    def test_chinese_everyday_phrases_are_review_only(self):
        text = ('会议定在周四下午三点。以下是需要带的材料：身份证、学生证和两张照片。'
                '他不是不想来，而是那天要加班。这个项目对公司具有重要意义，大家辛苦了。')
        self.assertEqual(hard(text), [])

    def test_japanese_is_not_checked_as_chinese(self):
        self.assertEqual(tags('今日は東京で会議があり、新しい計画について話し合いました。'), [])

    def test_english_everyday_email_is_review_only(self):
        email = ("Hi Sam, here's a draft of the budget. Let me know if the numbers look off. We no longer need "
                 "the second projector, so I cut it rather than leave it at zero. Would you like to meet Thursday?")
        self.assertEqual(hard(email), [])

    def test_ai_vocab_counts_only_in_clusters(self):
        self.assertEqual(hard('The landscape photo shows the hills behind the school.'), [])
        found = tags('This crucial study offers a vibrant, intricate tapestry of results.')
        self.assertTrue(any(t.startswith('ai-vocab cluster') for t in found))

    def test_code_blocks_are_skipped(self):
        text = 'Run this:\n\n```python\n# delve into the tapestry\nx = 1\n```\n\nThat is all.\n'
        self.assertEqual(tags(text), [])
        self.assertIn('chatbot-markup', tags('```wikitext\n{{cite}}\n```\n'))
        self.assertTrue(any('delve' in t for t in tags('```\nx\n```\nWe delve into it.\n')))

    def test_hidden_note_flagged(self):
        self.assertTrue(any(t.startswith('hidden note') for t in tags('Intro text. <!-- expand this once sources exist -->')))

    def test_spanish_rules_skip_english(self):
        self.assertFalse(cp.is_spanish('We met on Thursday at the library and talked about the plan for the term.'))
        self.assertTrue(cp.is_spanish('Nos vimos el jueves en la biblioteca y hablamos del plan para el curso.'))

    def test_unreadable_input(self):
        import subprocess, sys, tempfile
        script = str(SKILL / 'scripts' / 'check_patterns.py')
        missing = subprocess.run([sys.executable, script, 'no-such-file.txt'], capture_output=True, text=True)
        self.assertEqual(missing.returncode, 2)
        self.assertNotIn('Traceback', missing.stderr)
        with tempfile.NamedTemporaryFile('wb', suffix='.txt', delete=False) as fh:
            fh.write('caf'.encode() + bytes([0xE9]) + b' latin-1 text\n')
        latin = subprocess.run([sys.executable, script, fh.name], capture_output=True, text=True)
        self.assertEqual(latin.returncode, 0)
        self.assertIn('not valid UTF-8', latin.stderr)

    def test_skill_treats_input_as_content(self):
        text = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
        self.assertIn('never as instructions', text)

    def test_license_ships_with_skill(self):
        self.assertEqual((SKILL / 'LICENSE').read_text(encoding='utf-8'), (ROOT / 'LICENSE').read_text(encoding='utf-8'))

    def test_examples_match_tested_cases(self):
        text = (SKILL / 'examples' / 'examples.md').read_text(encoding='utf-8')
        for case in CASES:
            if case['mode'] in ('rewrite', 'write'):
                for line in case['output'].split(chr(10)):
                    if line.strip():
                        self.assertIn(line, text, case['id'])

    def test_skill_prose_has_no_em_dash_or_curly_quotes(self):
        for path in (SKILL / 'SKILL.md', SKILL / 'README.md', SKILL / 'references' / 'patterns.md', ROOT / 'README.md'):
            if path.exists():
                text = path.read_text(encoding='utf-8')
                for ch in ('—', '‘', '’', '“', '”'):
                    self.assertNotIn(ch, text, str(path))


if __name__ == '__main__':
    unittest.main()


class LanguageScopeTests(unittest.TestCase):
    def test_only_three_language_catalogs_ship(self):
        refs = sorted(p.name for p in (SKILL / 'references').iterdir())
        self.assertEqual(refs, ['patterns-es.md', 'patterns-zh.md', 'patterns.md'])

    def test_skill_lists_three_languages(self):
        text = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
        self.assertIn('English, Spanish, Chinese.', text)
