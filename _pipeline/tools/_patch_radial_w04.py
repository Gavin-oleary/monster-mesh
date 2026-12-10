p = r'Z:\creatures-monsters\_pipeline\tools\record_w04_back.py'
s = open(p, encoding='utf-8', newline='').read()
a = 'RADIAL = set()'
assert s.count(a) == 1
s = s.replace(a, "RADIAL = {'yeti', 'umber-hulk'}   # 2026-12-10: upright bipeds (head over root; umber hulk has no head bone), facing checked by eye in lineup_v003")
open(p, 'w', encoding='utf-8', newline='').write(s); print('ok')
