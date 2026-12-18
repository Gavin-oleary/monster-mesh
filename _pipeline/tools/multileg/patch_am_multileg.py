# Patch author_motion.py for named-role rigs (multileg addendum, Claude 2026-12-18). Idempotent; backup .bak_multileg.
import shutil, sys, os
p = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'author_motion.py')
s = open(p, encoding='utf-8').read()
d = "    if biped: return limb_attack(['arm_r'])\n"
legfix = d + "    if 'leg' in nm and NUM_LEGS: return limb_attack(NUM_LEGS[:2])   # foreleg strike: the front pair, not a rider's arm (multileg 2026-12-18)\n"
if 'ML_NAMED' in s:
    if 'foreleg strike' not in s:
        assert s.count(d) == 1; s = s.replace(d, legfix); open(p, 'w', encoding='utf-8').write(s); print('patched foreleg')
    else: print('already patched')
    sys.exit(0)
shutil.copy(p, p + '.bak_multileg')
assert s.count(d) == 1; s = s.replace(d, legfix)
a = "roles['spine'] = spine\n"
assert s.count(a) == 1
s = s.replace(a, a + """# named-role rigs (tools/multileg/multileg_build.py): every bone is ml__<role>__<i>, so roles come from the names, not geometry
ML_NAMED = [b.name for b in bones if b.name.startswith('ml__')]
if ML_NAMED:
    roles = {}
    for n in sorted(ML_NAMED, key=lambda n: (n.split('__')[1], int(n.split('__')[2]))): roles.setdefault(n.split('__')[1], []).append(n)
    roles.pop('abdomen', None)   # follows the body, no clip drives it
    print('ML_NAMED roles', sorted(roles))
""")
b = "ANAT_MAP = _anat_pass()\n"
assert s.count(b) == 1
s = s.replace(b, "ANAT_MAP = _anat_pass() if not ML_NAMED else []\n")
c = "'rig_engine': 'UniRig via TRELLIS Studio (creature mode)'"
assert s.count(c) == 1
s = s.replace(c, "'rig_engine': ('multileg procedural (tools/multileg)' if ML_NAMED else 'UniRig via TRELLIS Studio (creature mode)')")
open(p, 'w', encoding='utf-8').write(s); print('patched', p)
