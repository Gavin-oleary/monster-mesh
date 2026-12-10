import shutil
p = 'Z:/creatures-monsters/_pipeline/tools/author_motion.py'
s = open(p, encoding='utf-8').read()
old = ("    fr = sorted(legs[:2], key=lambda c: tail(c[-1]).x); hd = sorted(legs[2:4], key=lambda c: tail(c[-1]).x)\n"
       "    for c in fr: take('leg_front_' + side(c), c)\n"
       "    for c in hd: take('leg_hind_' + side(c), c)\n")
new = ("    # sides by relative order of the hips (like bipeds): a striding pose can put both feet of a pair on one side of the centroid,\n"
       "    # and side() then gave both the same role, so one leg was lost (Claude 2026-12-09)\n"
       "    fr = sorted(legs[:2], key=lambda c: head(c[0]).x); hd = sorted(legs[2:4], key=lambda c: head(c[0]).x)\n"
       "    for pre, pair in (('leg_front_', fr), ('leg_hind_', hd)):\n"
       "        if len(pair) == 2: take(pre + 'r', pair[0]); take(pre + 'l', pair[1])\n"
       "        elif pair: take(pre + side(pair[0]), pair[0])\n")
assert s.count(old) == 1, 'pattern not found'
shutil.copy(p, p + '.bak_quadsides')
open(p, 'w', encoding='utf-8').write(s.replace(old, new))
print('patched')
