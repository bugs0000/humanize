# Builds the functional test kit in dist/functional-kit/. Copyright (c) 2026 nudarofficial. MIT License, see LICENSE.
# Usage, from the repository root: python3 tools/build_functional_kit.py
# Output: humanize-tests.zip (skill/ = skills/humanize, cases/ = tests/functional/cases),
# run-tests.ps1, run-tests.cmd and README.md. Copy the folder to the test machine and
# double-click run-tests.cmd.
import shutil, zipfile
from pathlib import Path
root = Path(__file__).resolve().parent.parent
out = root / 'dist' / 'functional-kit'
out.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(out / 'humanize-tests.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for prefix, src in (('skill', root / 'skills' / 'humanize'), ('cases', root / 'tests' / 'functional' / 'cases')):
        for p in sorted(src.rglob('*')):
            if p.is_file() and '__pycache__' not in p.parts:
                info = zipfile.ZipInfo(prefix + '/' + p.relative_to(src).as_posix(), date_time=(2026, 12, 6, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, p.read_bytes())
for name in ('run-tests.ps1', 'run-tests.cmd', 'README.md'):
    shutil.copyfile(root / 'tests' / 'functional' / name, out / name)
print(out)
