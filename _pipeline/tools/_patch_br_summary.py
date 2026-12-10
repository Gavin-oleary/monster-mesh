from pathlib import Path
p = Path(r'Z:\creatures-monsters\_pipeline\tools\batch_runner.py')
t = p.read_text(encoding='utf-8')
a = "    s = json.loads(sp.read_text()); last = [k for"
if t.count(a) == 1:
    Path(str(p) + '.bak_w03').write_text(t, encoding='utf-8')
    t = t.replace(a, "    s = json.loads(sp.read_text())\n    if not isinstance(s, dict) or 'steps' not in s: continue   # skip gen plans etc.\n    last = [k for")
    p.write_text(t, encoding='utf-8'); print('patched')
else:
    print('pattern count', t.count(a))
