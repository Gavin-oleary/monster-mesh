from pathlib import Path
T = Path(r'Z:\creatures-monsters\_pipeline\tools')
old = "            if 'new artifact paths' not in str(e): raise"
new = "            if 'requires approved' in str(e): print('  ', st, 'BLOCKED', e); return\n            if 'new artifact paths' not in str(e): raise"
for w in ('w03', 'w04'):
    p = T / f'record_{w}_back.py'; t = p.read_text(encoding='utf-8')
    if 'BLOCKED' not in t:
        assert t.count(old) == 1; p.write_text(t.replace(old, new), encoding='utf-8'); print('patched', w)
