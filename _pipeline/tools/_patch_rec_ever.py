import shutil
for fn, ev in (('record_w04_back.py', "{'umber-hulk': 'v002'}"), ('record_w03_back.py', "{'owlbear': 'v002'}"), ('record_w02_back.py', "{'manticore': 'v002'}")):
    p = r'Z:\creatures-monsters\_pipeline\tools\\' + fn
    s = open(p, encoding='utf-8', newline='').read()
    if 'EVERS' in s: print('skip', fn); continue
    a = "out = home / '09_exports' / 'packages' / 'base' / EVER"
    if s.count(a) != 1: print('NOMATCH', fn, s.count(a)); continue
    shutil.copy(p, p + '.bak_evers')
    s = s.replace(a, "out = home / '09_exports' / 'packages' / 'base' / EVERS.get(slug, EVER)")
    s = s.replace("TAG, EVER, UVER =", 'EVERS = ' + ev + '   # per-creature export version (wave file export_ver)\nTAG, EVER, UVER =', 1)
    open(p, 'w', encoding='utf-8', newline='').write(s); print('patched', fn)
