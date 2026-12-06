# Tests for the functional test kit and its grader. Copyright (c) 2026 nudarofficial. MIT License, see LICENSE.
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('grade', HERE / 'functional' / 'grade.py')
grade = importlib.util.module_from_spec(spec)
spec.loader.exec_module(grade)
CASES = json.loads((HERE / 'functional' / 'cases' / 'cases.json').read_text(encoding='utf-8'))
LOADED = '{"type":"assistant","message":{"content":[{"type":"tool_use","name": "Skill", "input": {"skill": "humanize"}}]}}'


class FunctionalKitTests(unittest.TestCase):
    def test_every_case_has_input_and_prompt(self):
        kinds = {c['kind'] for c in CASES}
        self.assertEqual(kinds, {'rewrite', 'rewrite-code', 'review-ai', 'review-human'})
        self.assertEqual({c['lang'] for c in CASES}, {'en', 'es', 'zh'})
        for c in CASES:
            d = HERE / 'functional' / 'cases' / c['id']
            self.assertTrue((d / 'input.txt').read_text(encoding='utf-8').strip(), c['id'])
            prompt = (d / 'prompt.txt').read_text(encoding='utf-8')
            self.assertIn('input.txt', prompt)
            self.assertIn('output.md', prompt)
            self.assertNotIn('skill', prompt.lower())  # the agent must pick the skill itself
            if c['kind'] == 'review-ai':
                self.assertGreaterEqual(len(c['must_quote']), 3)

    def _run(self, files):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        for rel, text in files.items():
            p = Path(tmp.name) / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding='utf-8')
        return {r['case']: r for r in grade.grade(Path(tmp.name))}

    def test_grader_passes_good_answers_and_fails_bad_ones(self):
        rows = self._run({
            'claude/en-rewrite-formal/log.txt': LOADED,
            'claude/en-rewrite-formal/output.md': 'The Burj Khalifa is 828 metres tall and was completed in 2010. It draws millions of visitors to Dubai each year.',
            'claude/es-rewrite-social/log.txt': LOADED,
            'claude/es-rewrite-social/output.md': 'Terminé el curso de Marketing Digital de Adobe. Cabe destacar que la analítica juega un papel fundamental.',
            'claude/zh-review-ai/log.txt': LOADED,
            'claude/zh-review-ai/output.md': '“值得注意的是”：强\n“发挥着至关重要的作用”：强\n“总而言之”：中',
            'claude/en-review-human/log.txt': 'no skill used',
            'claude/en-review-human/output.md': 'No strong signs.',
            'claude/edge-en-email-code/log.txt': LOADED,
            'claude/edge-en-email-code/output.md': 'We moved 3 of the 5 services on 2 December; billing and search move on 9 December. Dana',
        })
        self.assertTrue(rows['en-rewrite-formal']['auto_pass'])
        self.assertFalse(rows['es-rewrite-social']['auto_pass'])  # AI phrases left in
        self.assertTrue(rows['zh-review-ai']['auto_pass'])
        self.assertFalse(rows['en-review-human']['auto_pass'])   # skill not loaded
        self.assertFalse(rows['edge-en-email-code']['code_unchanged'])

    def test_missing_answer_is_a_failure(self):
        rows = self._run({'claude/en-rewrite-formal/log.txt': "You've hit your 5-hour limit", 'claude/en-rewrite-formal/status.txt': 'no output'})
        self.assertFalse(rows['en-rewrite-formal']['auto_pass'])


if __name__ == '__main__':
    unittest.main()


class DetectionPatternTests(unittest.TestCase):
    def test_powershell_and_grader_use_the_same_pattern(self):
        import re
        ps = (HERE / 'functional' / 'run-tests.ps1').read_text(encoding='utf-8')
        ps_pattern = re.search(r'-match "([^"]+)"\) \{ \$status = "\$status \(limit or sign-in error', ps).group(1)
        self.assertEqual(ps_pattern, grade.BLOCKED.pattern)

    def test_detection_strings(self):
        hits = ["You've hit your 5-hour limit · resets 6:30pm", 'Error: Not logged in · Please run /login',
                'Invalid API key · Please run /login', 'You exceeded your current quota', 'Authentication failed']
        misses = ['leave quotations unchanged', '{"type":"rate_limit_event","status":"allowed"}',
                  'The word limit is 200', 'We authenticate users with SSO']
        for t in hits:
            self.assertTrue(grade.BLOCKED.search(t), t)
        for t in misses:
            self.assertFalse(grade.BLOCKED.search(t), t)
