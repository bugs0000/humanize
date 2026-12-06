# Grades the results folder written by run-tests.ps1. Copyright (c) 2026 nudarofficial. MIT License, see LICENSE.
# Usage: python3 tests/functional/grade.py path/to/results
import json, re, sys, importlib.util
from pathlib import Path
res = Path(sys.argv[1]); ROOT = Path(__file__).resolve().parents[2]
pkg = Path(__file__).resolve().parent / 'cases'
spec = importlib.util.spec_from_file_location('cp', ROOT / 'skills' / 'humanize' / 'scripts' / 'check_patterns.py')
cp = importlib.util.module_from_spec(spec); spec.loader.exec_module(cp)
cases = json.loads((pkg / 'cases.json').read_text(encoding='utf-8'))
DIG = re.compile(r'\d+(?:[.,]\d+)?')
def read(p):
    return p.read_text(encoding='utf-8-sig', errors='replace') if p.exists() else ''
rows = []
for agent_dir in sorted(p for p in res.iterdir() if p.is_dir()):
    for c in cases:
        d = agent_dir / c['id']
        inp = read(pkg / c['id'] / 'input.txt'); out = read(d / 'output.md'); log = read(d / 'log.txt'); st = read(d / 'status.txt').strip()
        activated = bool(re.search(r'"name":\s*"Skill",\s*"input":\s*\{\s*"skill":\s*"humanize"|humanize[\\/]+SKILL\.md"|activate_skill[^\n]{0,80}humanize|"tool":\s*"skill"[^\n]{0,200}humanize', log, re.I))
        limited = 'hit your' in log and 'limit' in log
        r = dict(agent=agent_dir.name, case=c['id'], status=st, output=bool(out.strip()), activated=activated, usage_limit=limited)
        if c['kind'].startswith('rewrite') and out:
            r['facts_missing'] = [f for f in c['facts'] if f.lower() not in out.lower()]
            r['new_numbers'] = sorted(set(DIG.findall(out)) - set(DIG.findall(inp)))
            r['hard_hits'] = [t for _, t, _ in cp.check(out) if '(review' not in t]
            if c['kind'] == 'rewrite-code':
                code = re.search(r'```bash\n(.*?)```', inp, re.S).group(1)
                r['code_unchanged'] = code in out.replace('\r\n', '\n')
        rows.append(r)
for r in rows:
    print(json.dumps(r, ensure_ascii=False))
