import shutil
p = 'Z:/creatures-monsters/_pipeline/tools/author_motion.py'
s = open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
old = ("        for c in wings:" + nl +
       "            r = 'wing_' + side(c)" + nl +
       "            if r not in roles: take(r, c)" + nl)
new = ("        # two most lateral upper chains; sides by relative order of the wing tips, not vs the centroid (Claude 2026-12-09)" + nl +
       "        wings = sorted(wings[:2], key=lambda c: tail(c[-1]).x)" + nl +
       "        if len(wings) == 2: take('wing_r', wings[0]); take('wing_l', wings[1])" + nl +
       "        elif wings: take('wing_' + side(wings[0]), wings[0])" + nl)
assert s.count(old) == 1, s.count(old)
shutil.copy(p, p + '.bak_wings')
open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
print('patched')
