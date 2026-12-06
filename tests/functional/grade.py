# Grades one run folder written by run-tests.ps1. Copyright (c) 2026 nudarofficial. MIT License, see LICENSE.
# Usage: python3 tests/functional/grade.py path/to/runs/<stamp>   (or a legacy results folder)
# Prints one JSON line per agent and case, then a pass/fail table. Automatic checks:
#   all cases   loaded:   the agent called/loaded the humanize skill (from its log)
#               answer:   output.md exists and is not empty
#   rewrite     facts:    every required fact is still there; no number that wasn't in the input;
#                         no hard (non-review) checker hits left; code block unchanged (edge case)
#   review-ai   quotes:   at least 3 of the expected AI phrases are quoted; strength words present
#   review-human strong:  how many lines rate a phrase as strong (expected 0 or 1); read these by hand
# A human must still read every answer: the script can't judge meaning, tone or fluency.
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CASES_DIR = Path(__file__).resolve().parent / 'cases'
spec = importlib.util.spec_from_file_location('cp', ROOT / 'skills' / 'humanize' / 'scripts' / 'check_patterns.py')
cp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cp)
DIG = re.compile(r'\d+(?:[.,]\d+)?')
LOADED = re.compile(r'"name":\s*"Skill",\s*"input":\s*\{\s*"skill":\s*"humanize"'
                    r'|humanize[\\/]+SKILL\.md'
                    r'|activate_skill[^\n]{0,120}humanize'
                    r'|"tool":\s*"skill"[^\n]{0,300}humanize', re.I)
BLOCKED = re.compile(r"hit your [\w-]+ limit|usage limit reached|rate limit exceeded|quota exceeded|exceeded your (current )?quota"
                     r"|not logged in|please (log|sign) in|authentication (failed|required)|invalid api key", re.I)  # same pattern as run-tests.ps1
STRENGTH = re.compile(r'\b(strong|medium|weak|fuerte|media|débil|debil)\b|强|中等|弱', re.I)
STRONG_LINE = re.compile(r'\b(strong|fuerte)\b|信号强|强信号|：强|: 强|（强）|\(强\)', re.I)
NEGATED = re.compile(r'\b(no|not|none|sin|ningún|ninguna|nada)\b[^.\n]{0,30}\b(strong|fuerte)|没有[^。\n]{0,10}强|无[^。\n]{0,6}强', re.I)


def read(p):
    return p.read_text(encoding='utf-8-sig', errors='replace') if p.exists() else ''


def grade(run):
    cases = json.loads((CASES_DIR / 'cases.json').read_text(encoding='utf-8'))
    rows = []
    for agent_dir in sorted(p for p in run.iterdir() if p.is_dir() and p.name not in ('pkg', 'backup')):
        for c in cases:
            d = agent_dir / c['id']
            if not d.exists():
                continue
            inp = read(CASES_DIR / c['id'] / 'input.txt')
            out = read(d / 'output.md')
            log = read(d / 'log.txt')
            r = dict(agent=agent_dir.name, case=c['id'], status=read(d / 'status.txt').strip(),
                     loaded=bool(LOADED.search(log)), answer=bool(out.strip()))
            blocked = BLOCKED.search(log)
            if blocked:
                r['blocked'] = blocked.group(0)
            checks = [r['loaded'], r['answer']]
            if out and c['kind'].startswith('rewrite'):
                r['facts_missing'] = [f for f in c['facts'] if f.lower() not in out.lower()]
                r['new_numbers'] = sorted(set(DIG.findall(out)) - set(DIG.findall(inp)))
                # The skill keeps the author's own emoji, so an emoji only counts if the input had none.
                had_emoji = any(t == 'emoji' for _, t, _ in cp.check(inp))
                r['hard_hits_left'] = sorted({t for _, t, _ in cp.check(out) if '(review' not in t and not (t == 'emoji' and had_emoji)})
                checks += [not r['facts_missing'], not r['new_numbers'], not r['hard_hits_left']]
                if c['kind'] == 'rewrite-code':
                    code = re.search(r'```bash\n(.*?)```', inp, re.S).group(1)
                    r['code_unchanged'] = code in out.replace('\r\n', '\n')
                    checks.append(r['code_unchanged'])
            elif out and c['kind'] == 'review-ai':
                r['quoted'] = [q for q in c['must_quote'] if q.lower() in out.lower()]
                r['strength_words'] = bool(STRENGTH.search(out))
                checks += [len(r['quoted']) >= 3, r['strength_words']]
            elif out and c['kind'] == 'review-human':
                lines = [l for l in out.splitlines() if STRONG_LINE.search(l) and not NEGATED.search(l)]
                r['strong_lines'] = len(lines)
                checks.append(len(lines) <= 1)
            r['auto_pass'] = all(checks)
            rows.append(r)
    return rows


if __name__ == '__main__':
    rows = grade(Path(sys.argv[1]))
    for r in rows:
        print(json.dumps(r, ensure_ascii=False))
    print()
    for r in rows:
        print(f"{r['agent']:9} {r['case']:20} {'PASS' if r['auto_pass'] else 'FAIL':5} {r['status']}")
    sys.exit(0 if rows and all(r['auto_pass'] for r in rows) else 1)
