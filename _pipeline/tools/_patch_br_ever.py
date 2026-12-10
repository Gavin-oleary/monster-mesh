import json, shutil
p = 'Z:/creatures-monsters/_pipeline/tools/batch_runner.py'
s = open(p, encoding='utf-8').read()
old = "edir = home / '09_exports' / 'packages' / var / EVER"
assert s.count(old) == 1
shutil.copy(p, p + '.bak_w04v3')
s = s.replace(old, "edir = home / '09_exports' / 'packages' / var / c.get('export_ver', EVER)")
open(p, 'w', encoding='utf-8').write(s)
w = 'Z:/creatures-monsters/_pipeline/_batches/w04.wave.json'
d = json.load(open(w, encoding='utf-8-sig'))
for c in d['creatures']:
    if c['slug'] == 'umber-hulk':
        c['export_ver'] = 'v002'
open(w, 'w', encoding='utf-8').write(json.dumps(d, indent=2))
print('patched')
