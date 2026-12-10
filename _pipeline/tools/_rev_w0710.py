from pathlib import Path
p = Path(r'Z:\creatures-monsters\_pipeline\tools\record_w0710_looks.py'); t = p.read_text(encoding='utf-8')
if 'REV = ' not in t:
    t = t.replace("CARD = {}", "CARD = {}\nREV = {'drider': 'v002', 'ochre-jelly': 'v002'}  # re-record after an MF-1 re-finish: new artifact paths", 1)
    t = t.replace("home = ROOT / 'creatures' / slug;", "home = ROOT / 'creatures' / slug; RV = REV.get(slug, 'v001');", 1)
    n0 = t.count("'v001'")
    t = t.replace("/ 'v001' /", "/ RV /")
    t = t.replace("/ wv / SHEET.name", "/ wv / RV / SHEET.name")
    print('v001 refs before', n0, 'after', t.count("'v001'"))
    p.write_text(t, encoding='utf-8')
print('ok')
