import json, shutil
from pathlib import Path
p = Path(r'Z:\creatures-monsters\_pipeline\tools\build_handoff.py')
t = p.read_text(encoding='utf-8')
if 'WAVES_AUTO' in t:
    print('already'); raise SystemExit
shutil.copy(p, str(p) + '.bak_w02')
old = "ALL = {**PILOT, **W01}"
assert t.count(old) == 1
new = ("# WAVES_AUTO: wave files _batches/wNN.wave.json give slug -> (variant, asset) for later waves\n"
       "WAVES = {}\n"
       "for _wf in sorted((Path(__file__).resolve().parent.parent / '_batches').glob('w*.wave.json')):\n"
       "    if _wf.name.startswith(('w00', 'w01')): continue\n"
       "    for _c in json.loads(_wf.read_text())['creatures']: WAVES[_c['slug']] = (_c['variant'], _c['asset'])\n"
       "ALL = {**PILOT, **W01, **WAVES}")
t = t.replace(old, new)
if 'import json' not in t.split('PILOT =')[0]:
    t = t.replace('import ', 'import json, ', 1)
if 'from pathlib import Path' not in t.split('PILOT =')[0] and 'Path' not in t.split('PILOT =')[0]:
    t = t.replace('import ', 'from pathlib import Path\nimport ', 1)
p.write_text(t, encoding='utf-8'); print('patched')
