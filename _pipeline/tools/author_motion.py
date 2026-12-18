"""Rig-stage finishing + procedural motion proof for a skinned creature GLB (UniRig skeleton from TRELLIS Studio).

blender -b --factory-startup --python author_motion.py -- --rig RIG.glb --bible creature.json --variant base --out DIR --asset Troll
  [--family biped_monster|quadruped|winged_quadruped|many_legged|serpentine|rigid_object|hover] [--fps 30] [--no-video]

1. Cleans the import (drops helper meshes), adds a ground 'root' bone above the UniRig root (root motion convention).
2. Detects chains from geometry (forward -Y, up +Z, creature's left = +X): legs (reach the ground), arms (lateral, above the hips),
   head/neck (forward, central), tail (behind, central), wings (lateral, above the back) and the spine path.
3. Authors the bible's required clips procedurally (FK, world-axis rotations, root motion on 'root').
4. Writes SKM_<Asset>.glb (mesh + skeleton + all clips), .blend, skeleton_map.json, deformation_report.json,
   clip_manifest.json, a deformation sheet and a review video.
These are motion PROOFS (timing, contacts, root motion, deformation check), not final animation.
"""
import bpy, sys, os, json, math, hashlib, argparse, re
from mathutils import Vector, Quaternion, Matrix
a = sys.argv[sys.argv.index('--') + 1:]
ap = argparse.ArgumentParser()
for k in ('rig', 'bible', 'variant', 'out', 'asset'): ap.add_argument('--' + k, required=True)
ap.add_argument('--family', default=None); ap.add_argument('--fps', type=int, default=30); ap.add_argument('--no-video', action='store_true')
A = ap.parse_args(a); os.makedirs(A.out, exist_ok=False)
bible = json.load(open(A.bible, encoding='utf-8-sig')); family = A.family or bible['production']['family']
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.fps = A.fps
bpy.ops.import_scene.gltf(filepath=A.rig)
arm = next(o for o in sc.objects if o.type == 'ARMATURE')
skinned = [o for o in sc.objects if o.type == 'MESH' and any(m.type == 'ARMATURE' for m in o.modifiers)]
for o in [o for o in sc.objects if o.type == 'MESH' and o not in skinned]: bpy.data.objects.remove(o)   # Studio helper meshes
for act in list(bpy.data.actions): bpy.data.actions.remove(act)
mesh = skinned[0]
V = [mesh.matrix_world @ v.co for v in mesh.data.vertices]
zmin = min(v.z for v in V); H = max(v.z for v in V) - zmin
W = max(v.x for v in V) - min(v.x for v in V); L = max(v.y for v in V) - min(v.y for v in V)
# ---- add root bone --------------------------------------------------------------------------------------------
bpy.context.view_layer.objects.active = arm; arm.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
eb = arm.data.edit_bones; old_roots = [b for b in eb if b.parent is None]
if not (len(old_roots) == 1 and old_roots[0].name == 'root'):   # procedural rigs (e.g. constructs) already carry a ground root
    root = eb.new('root'); root.head = Vector((0, 0, 0)); root.tail = Vector((0, -0.15 * H, 0)); root.roll = 0
    for b in old_roots: b.parent = root; b.use_connect = False
bpy.ops.object.mode_set(mode='OBJECT')
bones = arm.data.bones; M = arm.matrix_world
def head(b): return M @ b.head_local
def tail(b): return M @ b.tail_local
kids = {b.name: [c.name for c in b.children] for b in bones}
leaves = [b for b in bones if not b.children and b.name != 'root']
def linear_depth(b):
    d = 1
    while b.children:
        if len(b.children) > 1: return 99
        b = b.children[0]; d += 1
    return d
def sub_len(b):
    n = 0.0
    while True:
        n += (M @ b.tail_local - M @ b.head_local).length
        if not b.children: return n
        b = b.children[0]
def is_hand(b):   # 2+ short linear child chains (fingers/claws/hook prongs): the limb continues through it
    return len(b.children) >= 2 and all(linear_depth(c) <= 3 and sub_len(c) < 0.3 * H for c in b.children)
def chain_up(leaf):
    c = [leaf]
    while c[-1].parent and c[-1].parent.name != 'root' and (len(c[-1].parent.children) == 1 or is_hand(c[-1].parent)): c.append(c[-1].parent)
    return list(reversed(c))   # base -> leaf
def _clen(c): return sum((M @ b.tail_local - M @ b.head_local).length for b in c)
_best = {}
for ch in (chain_up(l) for l in leaves):   # one chain per limb base: keep the longest digit
    k = ch[0].name
    if k not in _best or _clen(ch) > _clen(_best[k]): _best[k] = ch
chains = list(_best.values())
cx = sum(v.x for v in V) / len(V); cy = sum(v.y for v in V) / len(V)
roles = {}
used = set()
def take(role, ch): roles[role] = [b.name for b in ch]; used.update(id(c) for c in [ch])
legs = [c for c in chains if tail(c[-1]).z - zmin < 0.15 * H and len(c) >= 2]
NLEG = 2 if family.startswith('biped') else (12 if family in ('many_legged', 'serpentine') else 4)
legs = sorted(legs, key=lambda c: tail(c[-1]).z)[:NLEG]   # a drooping tail can reach the ground too
legs.sort(key=lambda c: head(c[0]).y)            # front first (more negative y)
other = [c for c in chains if c not in legs]
def lat(c): return abs(tail(c[-1]).x - cx)
def side(c): return 'l' if tail(c[-1]).x > cx else 'r'   # creature faces -Y: its left is +X
def clen(c): return sum((tail(b) - head(b)).length for b in c)
if family.startswith('biped'):
    # sides from the hip (chain base), not the foot: crouched/striding poses put both feet on one side
    lg = sorted(legs[:2], key=lambda c: head(c[0]).x)
    if len(lg) == 2: take('leg_r', lg[0]); take('leg_l', lg[1])
    elif lg: take('leg_' + side(lg[0]), lg[0])
    # arms: the two longest upper chains; side from where the hand ends up relative to the other arm
    arms = sorted([c for c in other if head(c[0]).z - zmin > 0.45 * H and len(c) >= 2], key=lambda c: -clen(c))[:2]
    arms.sort(key=lambda c: tail(c[-1]).x)
    if len(arms) == 2: take('arm_r', arms[0]); take('arm_l', arms[1])
    elif arms: take('arm_' + side(arms[0]), arms[0])
elif family == 'serpentine':
    # body = the skeleton's longest bone path (UniRig branches legs off it, so single-child chains break it up);
    # its forward end is the head. Every other chain of 2+ bones is a leg.
    nb_ = [b for b in bones if b.name != 'root']; ln_ = {b.name: (tail(b) - head(b)).length for b in nb_}
    adj_ = {b.name: [] for b in nb_}
    for b in nb_:
        if b.parent and b.parent.name != 'root': adj_[b.name].append(b.parent.name); adj_[b.parent.name].append(b.name)
    def far_(s0):
        dist = {s0: ln_[s0]}; prev = {s0: None}; stack = [s0]
        while stack:
            u = stack.pop()
            for v in adj_[u]:
                if v not in dist: dist[v] = dist[u] + ln_[v]; prev[v] = u; stack.append(v)
        e = max(dist, key=dist.get); out = []
        while e: out.append(e); e = prev[e]
        return out
    P_ = far_(far_(nb_[0].name)[0])
    if tail(bones[P_[-1]]).y < tail(bones[P_[0]]).y: P_.reverse()   # P_[0] = head end (forward is -Y)
    def depth_(n):
        d, b = 0, bones[n]
        while b.parent: d += 1; b = b.parent
        return d
    r_ = min(P_, key=depth_); i_ = P_.index(r_)
    hs_ = list(reversed(P_[:i_])); ts_ = P_[i_ + 1:]   # both ordered parent -> child from r_
    roles['head'] = hs_[-2:] if hs_ else [r_]; roles['spine'] = [r_] + hs_[:-2]; roles['tail'] = ts_
    SERP_BODY = P_
    onpath = set(P_)
    for i, c in enumerate(sorted([c for c in chains if len(c) >= 2 and not any(b.name in onpath for b in c) and tail(c[-1]).z - zmin < 0.3 * H and clen(c) < 0.35 * L],
                                 key=lambda c: (round(head(c[0]).y / max(1e-6, 0.08 * L)), tail(c[-1]).x))): take(f'leg_{i}', c)
    # arms on an upper body (marilith, yuan-ti abomination, wastrilith): off-path chains starting high up (Claude 2026-12-13, outside review)
    _taken = {n for v in roles.values() for n in v}
    ups = sorted([c for c in chains if len(c) >= 2 and not any(b.name in onpath or b.name in _taken for b in c) and head(c[0]).z - zmin > 0.35 * H and clen(c) > 0.08 * H], key=lambda c: -clen(c))[:6]
    for i, c in enumerate(sorted(ups, key=lambda c: (-tail(c[-1]).z, tail(c[-1]).x))): take(f'arm_{i}', c)
elif family == 'many_legged':
    # numbered legs, front to back then right to left; off-centre upper chains are arms / tendrils (xorn arms, roper strands)
    band = max(1e-6, 0.08 * L)
    for i, c in enumerate(sorted(legs, key=lambda c: (round(head(c[0]).y / band), tail(c[-1]).x))): take(f'leg_{i}', c)
    if family == 'many_legged':
        ups = sorted([c for c in other if len(c) >= 2 and clen(c) > 0.15 * H and lat(c) > 0.15 * W], key=lambda c: -clen(c))[:6]
        for i, c in enumerate(sorted(ups, key=lambda c: math.atan2(tail(c[-1]).x - cx, -(tail(c[-1]).y - cy)))): take(f'arm_{i}', c)
else:
    # sides by relative order of the hips (like bipeds): a striding pose can put both feet of a pair on one side of the centroid,
    # and side() then gave both the same role, so one leg was lost (Claude 2026-12-09)
    fr = sorted(legs[:2], key=lambda c: head(c[0]).x); hd = sorted(legs[2:4], key=lambda c: head(c[0]).x)
    for pre, pair in (('leg_front_', fr), ('leg_hind_', hd)):
        if len(pair) == 2: take(pre + 'r', pair[0]); take(pre + 'l', pair[1])
        elif pair: take(pre + side(pair[0]), pair[0])
    if family == 'winged_quadruped':
        wings = sorted([c for c in other if len(c) >= 3 and head(c[0]).z - zmin > 0.5 * H and lat(c) > 0.15 * W], key=lambda c: -lat(c))
        # two most lateral upper chains; sides by relative order of the wing tips, not vs the centroid (Claude 2026-12-09)
        wings = sorted(wings[:2], key=lambda c: tail(c[-1]).x)
        if len(wings) == 2: take('wing_r', wings[0]); take('wing_l', wings[1])
        elif wings: take('wing_' + side(wings[0]), wings[0])
rest = [c for c in other if not any(set(b.name for b in c) <= set(v) for v in roles.values())]
if family == 'serpentine': rest = []   # head / spine / tail already come from the body path
tg = [c for c in rest if c[0].name.lower().startswith('tongue')]   # procedural chest rig (rig_rigid_object.py)
if tg:
    take('tongue', max(tg, key=len)); rest = [c for c in rest if c not in tg]
central = [c for c in rest if lat(c) < 0.2 * W]
if family.startswith('biped') and rest:
    take('head', max(rest, key=lambda c: tail(c[-1]).z))   # biped: highest remaining chain
elif rest:
    named = [c for c in rest if any(k in c[0].name.lower() for k in ('head', 'jaw', 'mouth', 'maw', 'door', 'lid'))]
    pool = named or central or rest   # a named maw wins (constructs: stove door, chest lid)
    hc = min(pool, key=lambda c: tail(c[-1]).y - 0.5 * (tail(c[-1]).z - zmin)); take('head', hc)
    tl = [c for c in rest if c is not hc and tail(c[-1]).y > cy]
    if tl: take('tail', max(tl, key=lambda c: tail(c[-1]).y))
# spine: root child path to the head chain base
spine = list(roles.get('spine') or [])
if 'head' in roles and family != 'serpentine':
    spine = []
    b = bones[roles['head'][0]].parent
    while b and b.name != 'root': spine.append(b.name); b = b.parent
    spine.reverse()
roles['spine'] = spine
# named-role rigs (tools/multileg/multileg_build.py): every bone is ml__<role>__<i>, so roles come from the names, not geometry
ML_NAMED = [b.name for b in bones if b.name.startswith('ml__')]
if ML_NAMED:
    roles = {}
    for n in sorted(ML_NAMED, key=lambda n: (n.split('__')[1], int(n.split('__')[2]))): roles.setdefault(n.split('__')[1], []).append(n)
    roles.pop('abdomen', None)   # follows the body, no clip drives it
    print('ML_NAMED roles', sorted(roles))
# ---- anatomy-guided second pass (Claude 2026-12-14, all-131 re-rig list: most 'missing' limbs were unmapped UniRig branches):
# tools/anatomy_expect.json says how many legs/arms/wings/tail the creature has; branches no role uses are offered to the
# missing parts only when their geometry fits (legs end low, wings reach out sideways high up, a tail trails behind).
# Extra chains beyond the anatomy (eye stalks, mouth tentacles) become tendril_N instead of legs/arms. The gate's check 3 still
# reports what stays missing.
def _anat_pass():
    _sl = os.path.normpath(A.bible).split(os.sep); _sl = _sl[_sl.index('creatures') + 1] if 'creatures' in _sl else ''
    try: e = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'anatomy_expect.json'), encoding='utf-8')).get(_sl)
    except Exception: e = None
    if not e or family == 'hover' and 'body' in bones: return []
    ex = dict(zip(('legs', 'arms', 'wings', 'tail'), e[:4])); log = []
    taken = {n for v in roles.values() for n in v}
    tops = [b for b in bones if b.name != 'root' and b.name not in taken and (b.parent is None or b.parent.name in taken or b.parent.name == 'root')]
    br = []
    for t in tops:
        ch = [t]
        while ch[-1].children: ch.append(max(ch[-1].children, key=lambda c: (M @ c.tail_local - M @ c.head_local).length + sub_len(c)))
        br.append(ch)
    def cnt(pre): return sum(1 for r in roles if r.startswith(pre) and roles[r])
    def reaches(c): return clen(c) >= 0.98 * (head(c[0]).z - zmin)   # a 'leg' that cannot touch the floor is not one (2026-12-14)
    def use(role, ch, why): roles[role] = [b.name for b in ch]; br.remove(ch); log.append(f'{role} <- {ch[0].name} ({len(ch)} bones, {why})')
    # wings: lateral, starting in the upper body, reaching out past a quarter of the width
    if ex['wings'] and cnt('wing') < ex['wings']:
        cand = sorted([c for c in br if len(c) >= 3 and head(c[0]).z - zmin > 0.4 * H and lat(c) > 0.25 * W and clen(c) > 0.25 * H], key=lambda c: -lat(c))[:2]
        for c in sorted(cand, key=lambda c: tail(c[-1]).x):
            r = 'wing_' + side(c)
            if not roles.get(r): use(r, c, 'lateral upper branch')
    # tail: trails behind the body centre, not reaching the head end
    if ex['tail'] == 1 and not roles.get('tail'):
        cand = [c for c in br if len(c) >= 2 and tail(c[-1]).y > cy + 0.15 * L and head(c[0]).y > cy - 0.1 * L and clen(c) > 0.15 * max(L, H)]
        if not cand: cand = [c for c in br if len(c) >= 5 and head(c[0]).y > cy and clen(c) > 0.3 * max(L, H)]   # drooping tail (deinonychus)
        if cand: use('tail', max(cand, key=lambda c: tail(c[-1]).y), 'branch trailing behind')
    # legs: end in the lower third (single-bone legs allowed: giant crab)
    if ex['legs'] and cnt('leg') < ex['legs']:
        cand = sorted([c for c in br if tail(c[-1]).z - zmin < 0.35 * H and clen(c) > 0.08 * H and tail(c[-1]).z < head(c[0]).z and reaches(c)], key=lambda c: tail(c[-1]).z)[:ex['legs'] - cnt('leg')]
        if len(cand) < ex['legs'] - cnt('leg') and not family.startswith('biped'):   # splayed legs, flippers, a raised paw: chains starting in the lower half
            cand += sorted([c for c in br if c not in cand and head(c[0]).z - zmin < 0.5 * H and clen(c) > 0.15 * H and len(c) >= 2 and reaches(c)], key=lambda c: -clen(c))[:ex['legs'] - cnt('leg') - len(cand)]
        for c in sorted(cand, key=lambda c: head(c[0]).y):
            if family.startswith('biped'): opts = ['leg_' + side(c), 'leg_' + ('r' if side(c) == 'l' else 'l')]
            elif family in ('quadruped', 'winged_quadruped', 'rigid_object'):
                fb = 'front' if tail(c[-1]).y < cy else 'hind'; ob = 'hind' if fb == 'front' else 'front'
                opts = [f'leg_{fb}_{side(c)}', f'leg_{ob}_{side(c)}', f'leg_{fb}_' + ('r' if side(c) == 'l' else 'l')]
            else: opts = [f'leg_{i}' for i in range(24)]
            r = next((o for o in opts if not roles.get(o)), None)
            if r: use(r, c, 'low branch')
    # arms: start in the upper body
    if ex['arms'] and cnt('arm') < ex['arms']:
        cand = sorted([c for c in br if head(c[0]).z - zmin > 0.35 * H and clen(c) > 0.1 * H and len(c) >= 2], key=lambda c: -clen(c))[:ex['arms'] - cnt('arm')]
        for c in cand:
            opts = (['arm_' + side(c), 'arm_' + ('r' if side(c) == 'l' else 'l')] if family.startswith('biped') else []) + [f'arm_{i}' for i in range(12)]
            r = next((o for o in opts if not roles.get(o)), None)
            if r: use(r, c, 'upper branch')
    # more legs/arms than the anatomy has: the shortest extras become tendrils (eye stalks, mouth tentacles, rug corners)
    k = 0
    for part, pre in (('legs', 'leg'), ('arms', 'arm')):
        x = ex[part]
        if x is None: continue
        have = sorted([r for r in roles if r.startswith(pre) and roles[r]], key=lambda r: clen([bones[n] for n in roles[r]]))
        for r in have[:max(0, len(have) - x)]:
            roles[f'tendril_{k}'] = roles.pop(r); log.append(f'tendril_{k} <- {r} (anatomy has {x} {part})'); k += 1
    return log
ANAT_MAP = _anat_pass() if not ML_NAMED else []
if ANAT_MAP: print('ANAT_MAP', ANAT_MAP)
if family == 'hover' and 'body' in bones:   # rig_hover.py: body + jaw, no limbs (UniRig'd hover creatures keep detected roles)
    roles = {'spine': [n for n in ('body',) if n in bones], 'head': [n for n in ('jaw',) if n in bones]}
# ---- winged family with no wing chains (UniRig often skins folded wings to the spine): add wing bones + weights --------
added_wings = []
def add_wings():
    sp = roles.get('spine') or []
    fl = [roles[r][0] for r in ('leg_front_l', 'leg_front_r') if roles.get(r)]
    if not sp or not fl: return
    fy = sum(head(bones[n]).y for n in fl) / len(fl)
    back = [n for n in sp if head(bones[n]).y > fy] or sp
    z_back = max(max(head(bones[n]).z, tail(bones[n]).z) for n in back) + 0.04 * H
    hy = head(bones[roles['head'][0]]).y if roles.get('head') else min(v.y for v in V)
    sx = sum(head(bones[n]).x for n in back) / len(back)
    region = [i for i, v in enumerate(V) if v.z > z_back and v.y > hy + 0.08 * L]
    if len(region) < 200: return
    mw_inv = mesh.matrix_world.inverted(); new = {}
    bpy.ops.object.mode_set(mode='EDIT'); eb = arm.data.edit_bones; Mi = M.inverted()
    for sd, sgn in (('l', 1), ('r', -1)):
        idx = [i for i in region if (V[i].x - sx) * sgn > 0]
        if len(idx) < 100: continue
        zs = sorted(V[i].z for i in idx); zlow = zs[int(len(zs) * 0.15)]
        low = [V[i] for i in idx if V[i].z <= zlow]
        c = sum(low, Vector()) / len(low); sh = Vector((sx + (c.x - sx) * 0.5, c.y, z_back))
        tip = max((V[i] for i in idx), key=lambda v: (v - sh).length)
        par = min(sp, key=lambda n: (head(bones[n]) - sh).length)
        names = []
        for k in range(3):
            b = eb.new(f'wing_{sd}_{k + 1}'); b.head = Mi @ sh.lerp(tip, k / 3); b.tail = Mi @ sh.lerp(tip, (k + 1) / 3)
            b.parent = eb[par] if k == 0 else eb[names[-1]]; b.use_connect = k > 0; names.append(b.name)
        new[sd] = (names, idx, sh, tip)
    bpy.ops.object.mode_set(mode='OBJECT')
    for sd, (names, idx, sh, tip) in new.items():
        groups = [mesh.vertex_groups.get(n) or mesh.vertex_groups.new(name=n) for n in names]
        dvec = tip - sh; dl = dvec.length; dn = dvec / dl
        for i in idx:
            v = V[i]; b = min(1.0, max(0.0, (v.z - z_back) / (0.12 * H))); b = b * b * (3 - 2 * b)
            if b <= 0: continue
            t = min(1.0, max(0.0, (v - sh).dot(dn) / dl))
            hat = [max(0.0, 1 - abs(t - (k + 0.5) / 3) * 3) for k in range(3)]; hs = sum(hat) or 1.0
            mv = mesh.data.vertices[i]
            for g in mv.groups: g.weight *= (1 - b)
            for k, gr in enumerate(groups):
                w = b * hat[k] / hs
                if w > 1e-4: gr.add([i], w, 'ADD')
        roles['wing_' + sd] = names; added_wings.append({'side': sd, 'bones': names, 'vertices': len(idx), 'shoulder': list(sh), 'tip': list(tip)})
if family == 'winged_quadruped' and not (roles.get('wing_l') or roles.get('wing_r')):
    add_wings(); bones = arm.data.bones
    print('ADDED_WINGS', json.dumps([{k: w[k] for k in ('side', 'bones', 'vertices')} for w in added_wings]))
expected = {'biped_monster': ['leg_l', 'leg_r', 'arm_l', 'arm_r', 'head', 'spine'],
            'quadruped': ['leg_front_l', 'leg_front_r', 'leg_hind_l', 'leg_hind_r', 'head', 'spine', 'tail'],
            'rigid_object': ['head', 'spine'] + ([] if roles.get('tongue') else ['leg_front_l', 'leg_front_r', 'leg_hind_l', 'leg_hind_r']),
            'many_legged': ['head', 'spine'],   # leg / arm counts vary (xorn 3+3, roper tendrils only): reported as legs_rigged / arms_rigged
            'serpentine': ['head', 'spine', 'tail'],
            'hover': ['head', 'spine'],
            'winged_quadruped': ['leg_front_l', 'leg_front_r', 'leg_hind_l', 'leg_hind_r', 'wing_l', 'wing_r', 'head', 'spine', 'tail']}.get(family, [])
_slug = os.path.normpath(A.bible).split(os.sep)
_slug = _slug[_slug.index('creatures') + 1] if 'creatures' in _slug else ''
try: _ov = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rig_expect_overrides.json'), encoding='utf-8')).get(_slug, {})
except Exception: _ov = {}
not_expected = [r for r in expected if r in _ov.get('not_expected', [])]
expected = [r for r in expected if r not in not_expected]
missing = [r for r in expected if not roles.get(r)]
print('ROLES', json.dumps(roles), 'MISSING', missing)
# ---- posing helpers ----------------------------------------------------------------------------------------------
pose = arm.pose; RQ = {b.name: (M.to_quaternion() @ b.matrix_local.to_quaternion()) for b in bones}
for pb in pose.bones: pb.rotation_mode = 'QUATERNION'
X, Y, Z = Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))
def wq(axis, deg): return Quaternion(axis, math.radians(deg))
def setrot(name, qworld):
    r = RQ[name]; pose.bones[name].rotation_quaternion = r.inverted() @ qworld @ r
def clear():
    for pb in pose.bones: pb.rotation_quaternion = Quaternion(); pb.location = Vector()
def chain_rot(role, axis, degs):
    """degs: one angle per bone in the chain (or a single angle spread over the first bone)."""
    ch = roles.get(role) or []
    for i, n in enumerate(ch):
        d = degs[i] if isinstance(degs, (list, tuple)) and i < len(degs) else (degs if not isinstance(degs, (list, tuple)) else 0)
        if d: setrot(n, wq(axis, d))
def spine_rot(axis, deg):
    sp = roles.get('spine') or []
    for n in sp[1:] or sp: setrot(n, wq(axis, deg / max(1, len(sp[1:] or sp))))
TUNE = {'AMP': 1.0, 'RK': 1.0, 'MISS': 0.0, 'SWING': 0.0}   # per-clip retune factors, reset after each clip (2026-12-14)
def root_loc(x=0, y=0, z=0, rot=None):
    pb = pose.bones['root']; r = RQ['root']
    pb.location = r.inverted() @ Vector((x * TUNE['RK'], y * TUNE['RK'], z * TUNE['RK']))
    if rot is not None: pb.rotation_quaternion = r.inverted() @ rot @ r
def key(f):
    for pb in pose.bones:
        pb.keyframe_insert('rotation_quaternion', frame=f); pb.keyframe_insert('location', frame=f)
clips = []
def act_fcurves(act):   # Blender 4.4+ layered actions keep F-curves in channelbags
    if hasattr(act, 'fcurves'): return list(act.fcurves)
    out = []
    for ly in getattr(act, 'layers', []):
        for st in ly.strips:
            for cb in getattr(st, 'channelbags', []): out.extend(cb.fcurves)
    return out
# ---- ground contact (Claude 2026-12-13, UT29 review: feet slid, legs over-extended, no weight transfer) ----------------
# Every leg gets an IK target. Clips either plant the feet where they stand (fn.lock: idle, hits, casts, attacks; legs listed
# in fn.free stay FK) or a gait sets the targets (fn.gait). The IK pose is baked back to plain FK keys on every frame.
FOOT = {}
if family not in ('hover', 'rigid_object'):
    for _r in [r for r in roles if r.startswith('leg') and roles[r] and len(roles[r]) >= 2 and sum(1 for q in roles if q.startswith('leg') and roles[q]) > 1]:   # 1-bone legs stay FK   # one leg = a pseudopod (2026-12-14)
        _pb = pose.bones[roles[_r][-1]]; _e = bpy.data.objects.new('ik_' + _r, None); sc.collection.objects.link(_e)
        _e.location = tail(bones[roles[_r][-1]]); _ik = _pb.constraints.new('IK'); _ik.target = _e; _ik.chain_count = len(roles[_r])
        _ik.use_tail = True; _ik.use_stretch = False; _ik.influence = 0.0
        FOOT[_r] = {'e': _e, 'ik': _ik, 'pb': _pb, 'rest': tail(bones[roles[_r][-1]]).copy(), 'hip': head(bones[roles[_r][0]]).copy()}
_hips = sorted(F['hip'].z - zmin for F in FOOT.values())
LEGH = max(0.15 * H, _hips[len(_hips) // 2]) if _hips else 0.5 * H
GZ = min((F['rest'].z for F in FOOT.values()), default=zmin)   # ground contact height of the lowest foot (legacy; per-leg 'gz' below)
# Per-leg ground (Claude 2026-12-14): UniRig foot tails often sit below the floor or above the sole, so each foot plants where
# its own sole (lowest vertex skinned mainly to its last two bones) touches the mesh ground zmin. A raised sole = tucked leg.
_dom = {}
for _o in skinned:
    _gi = {g.index: g.name for g in _o.vertex_groups}; _mw = _o.matrix_world
    for _v in _o.data.vertices:
        _b = max(((g.weight, _gi.get(g.group)) for g in _v.groups), default=(0.0, None))
        if _b[1] and _b[0] > 0.4: _z = (_mw @ _v.co).z; _dom[_b[1]] = min(_z, _dom.get(_b[1], _z))
for _r, F in FOOT.items():
    _sole = min((_dom[n] for n in roles[_r][-2:] if n in _dom), default=None)
    F['lift'] = max(0.0, _sole - zmin) if _sole is not None else 0.0
    F['gz'] = F['rest'].z - F['lift']
print('SOLE', {r_: round(F['lift'], 3) for r_, F in FOOT.items()})
UNDER_HIP = family.startswith('biped') or family in ('quadruped', 'winged_quadruped')   # splayed many-legged bodies keep their footprint
for _r, F in FOOT.items():
    F['len'] = sum(bones[n].length for n in roles[_r])
    F['stand'] = Vector((F['rest'].x, F['hip'].y if UNDER_HIP else F['rest'].y, F['gz']))
    F['stand0'] = F['stand'].copy(); _d = F['stand'] - F['hip']   # MQ-7 still judges stand0 (2026-12-14)
    if _d.length > 0.97 * F['len']: F['stand'] = F['hip'] + _d.normalized() * 0.97 * F['len']
def half_reach(crouch):   # longest half-stance every leg can reach without locking straight (UT29 review: elephant legs over-extended)
    hs = [math.sqrt(max(0.0, (0.95 * F['len']) ** 2 - (F['hip'].z - F['gz'] - crouch) ** 2 - (F['hip'].x - F['stand'].x) ** 2)) for F in FOOT.values()]
    hs = sorted(hs); print('REACH', [round(h_ / LEGH, 2) for h_ in hs], [(r_, round(F['len'], 2), round(F['hip'].z - F['gz'], 2)) for r_, F in FOOT.items()])
    ok = [h_ for h_, F in zip(hs, FOOT.values()) if 0.98 * F['len'] >= F['hip'].z - F['gz']]   # legs that reach the ground
    hs_ = sorted(ok) or hs   # shortest reaching leg sets the stride (front legs of the aurochs dragged with the median, 2026-12-14)
    return max(0.12 * LEGH, min(0.45 * LEGH, hs_[0])) if hs_ else 0.3 * LEGH   # median: a leg that cannot reach the ground (mesh posed mid-gallop) must not shrink every stride
PLANT = {}
def plant(fn):
    tg = {}
    for r, F in FOOT.items():
        p = PLANT.get(r) if getattr(fn, 'gait', False) else None
        if p is None and getattr(fn, 'lock', False) and r not in getattr(fn, 'free', ()): p = F['stand']
        if p is not None: tg[r] = p
    if not tg: return
    for r, F in FOOT.items():
        if r in tg: F['e'].location = tg[r]; F['ik'].influence = 1.0
        else: F['ik'].influence = 0.0
    bpy.context.view_layer.update()
    for r in tg:   # how far the IK foot ends from a target near the ground = the slide/skid this frame will show (2026-12-14)
        F = FOOT[r]
        if tg[r].z - F['gz'] < 0.1 * LEGH: TUNE['MISS'] = max(TUNE['MISS'], (arm.matrix_world @ F['pb'].tail - tg[r]).length)
        if getattr(fn, 'gait', False):   # leg swing from vertical, as MQ-3 measures it
            hp = arm.matrix_world @ pose.bones[roles[r][0]].head; v = hp - tg[r]
            a0 = math.atan2(F['hip'].y - F['stand'].y, max(1e-6, F['hip'].z - F['gz']))
            TUNE['SWING'] = max(TUNE['SWING'], abs(math.degrees(math.atan2(v.y, max(1e-6, v.z)) - a0)))
    bases = {n: arm.convert_space(pose_bone=pose.bones[n], matrix=pose.bones[n].matrix, from_space='POSE', to_space='LOCAL') for r in tg for n in roles[r]}
    for F in FOOT.values(): F['ik'].influence = 0.0
    for n, mb in bases.items(): pose.bones[n].rotation_quaternion = mb.to_quaternion(); pose.bones[n].location = Vector()
def _clip_once(cid, seconds, fn, loop, root_motion, note=''):
    act = bpy.data.actions.new(f'{A.asset}_{cid}'); arm.animation_data_create(); arm.animation_data.action = act
    n = max(2, int(round(seconds * A.fps))); TUNE['MISS'] = 0.0; TUNE['SWING'] = 0.0; _eff = [r for r in (getattr(fn, 'eff', None) or []) if roles.get(r)]; _ep = {}
    for f in range(n + 1):
        t = f / n; clear(); PLANT.clear(); fn(t); plant(fn); key(f + 1)
        if _eff and cid.startswith('attack_'):
            bpy.context.view_layer.update()
            for r in _eff: _ep.setdefault(r, []).append(arm.matrix_world @ pose.bones[roles[r][-1]].tail)
    _travel = max((max((p - ps[0]).length for p in ps) for ps in _ep.values()), default=None)
    for fc in act_fcurves(act):
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
    # QA measurements: loop closure (root-relative, cm / deg) and 'all translation lives on root'
    def snap(f):
        sc.frame_set(f); rinv = (arm.matrix_world @ pose.bones['root'].matrix).inverted()
        return {pb.name: rinv @ arm.matrix_world @ pb.matrix for pb in pose.bones if pb.name != 'root'}
    loop_cm = loop_deg = None
    if loop:
        a0, a1 = snap(1), snap(n + 1)
        loop_cm = max((a0[k].translation - a1[k].translation).length for k in a0) * 100
        loop_deg = max(math.degrees(a0[k].to_quaternion().rotation_difference(a1[k].to_quaternion()).angle) for k in a0)
    non_root_translation = max((abs(c) for fc in act_fcurves(act) if 'location' in fc.data_path and '"root"' not in fc.data_path
                                for kp in fc.keyframe_points for c in (kp.co[1],)), default=0.0)
    tr = arm.animation_data.nla_tracks.new(); tr.name = cid; st = tr.strips.new(cid, 1, act); tr.mute = True
    arm.animation_data.action = None; act.use_fake_user = True
    hit_t = getattr(fn, 'hit_t', None)
    notifies = [{'name': 'Hit', 'frame': 1 + int(round(hit_t * n))}] if hit_t is not None else []
    clips.append({'eff': getattr(fn, 'eff', None), 'free': list(getattr(fn, 'free', []) or []), 'id': cid, 'action': act.name, 'frames': n + 1, 'seconds': round(seconds, 3), 'loop': loop, 'root_motion': root_motion, 'note': note,
                  'notifies': notifies, 'loop_error_cm': None if loop_cm is None else round(loop_cm, 3),
                  'loop_error_deg': None if loop_deg is None else round(loop_deg, 3), 'non_root_translation_m': round(non_root_translation, 6),
                  'ik_miss_cm': round(TUNE['MISS'] * 100, 1), 'swing_deg': round(TUNE['SWING'], 1), 'quick_travel_H': None if _travel is None else round(_travel / H, 3)})
_RANGED = r'breath|belch|spit|gaze|spray|roar|howl|scream|shriek|beam|cone|spore|web|ink|cast|ray'
def _undo_clip():
    c = clips.pop()
    for tr in list(arm.animation_data.nla_tracks):
        if tr.name == c['id']: arm.animation_data.nla_tracks.remove(tr)
    bpy.data.actions.remove(bpy.data.actions[c['action']])
def clip(cid, seconds, fn, loop, root_motion, note=''):
    # Automatic retune (Claude 2026-12-14; hand tuning of the all-131 motion list made automatic):
    #  gait clip whose IK cannot reach a planted target (MQ-1 slide)  -> stride and cycle x0.8, same speed
    #  locked clip (attack/hit/idle) whose feet cannot stay planted   -> body lunge x0.7
    #  attack whose striking part travels < 0.17 H (MQ-5)              -> strike amplitude x1.3
    tries = []
    for k in range(5):
        _clip_once(cid, seconds, fn, loop, root_motion, note)
        c = clips[-1]; miss = c['ik_miss_cm'] / 100; tr = c['quick_travel_H']; tries.append({'swing_deg': c['swing_deg'], 'ik_miss_cm': c['ik_miss_cm'], 'travel_H': tr, 'amp': TUNE['AMP'], 'rk': TUNE['RK']})
        if k == 4: break
        if (miss > 0.04 * LEGH or c['swing_deg'] > 38) and getattr(fn, 'gait', False) and hasattr(fn, 'rebuild'):
            _undo_clip(); fn = fn.rebuild(0.8); seconds *= 0.8; continue
        if miss > 0.04 * LEGH and getattr(fn, 'lock', False) and TUNE['RK'] > 0.3:
            _undo_clip(); TUNE['RK'] *= 0.7; continue
        if cid.startswith('attack_') and tr is not None and tr < 0.17 and TUNE['AMP'] < 2.0 and not re.search(_RANGED, cid):
            _undo_clip(); TUNE['AMP'] *= 1.3; continue
        break
    if len(tries) > 1: clips[-1]['retune'] = tries; clips[-1]['note'] += f" [auto-retune x{len(tries) - 1}: amp {TUNE['AMP']:.2f}, lunge {TUNE['RK']:.2f}]"; print('RETUNE', cid, tries)
    TUNE['AMP'] = 1.0; TUNE['RK'] = 1.0
S = lambda t, k=1, p=0: math.sin(2 * math.pi * (k * t + p))
legH = H * 0.5
# ---- clip library ------------------------------------------------------------------------------------------------
def idle(t):
    spine_rot(X, 2.5 * S(t)); chain_rot('head', Z, [3 * S(t, 1, .25)]); chain_rot('tail', Z, [6 * S(t, 1, .1), 6 * S(t, 1, .2), 6 * S(t, 1, .3)])
    for w in ('wing_l', 'wing_r'): chain_rot(w, Y, [2 * S(t) * (1 if w.endswith('l') else -1)])
    for ar in ('arm_l', 'arm_r'): chain_rot(ar, X, [3 * S(t, 1, .2)])
    for i, ar in enumerate(NUM_ARMS): chain_rot(ar, X, [5 * S(t, 1, .15 * i), 5 * S(t, 1, .15 * i + .2)])
    chain_rot('tongue', X, [6 * S(t, 1, .1 * k) for k in range(8)])
    for i, r in enumerate(sorted(x for x in roles if x.startswith('tendril_'))): chain_rot(r, X, [8 * S(t, 1, .13 * i + .1 * k) for k in range(8)])
    if family == 'serpentine': body_wave(t, 4)
NUM_ARMS = sorted([r for r in roles if r.startswith('arm_') and r[4:].isdigit()], key=lambda r: int(r[4:]))
NUM_LEGS = sorted([r for r in roles if r.startswith('leg_') and r[4:].isdigit()], key=lambda r: int(r[4:]))
BODY = list(globals().get('SERP_BODY') or ((roles.get('spine') or []) + (roles.get('tail') or [])))   # serpentine: head end -> tail end
def body_wave(t, amp, waves=1.0):
    n = max(1, len(BODY))
    for i, b in enumerate(BODY):
        u = i / n; setrot(b, wq(Z, amp / max(1.0, n / 8) * S(t, 1, -waves * u)))
def gait_targets(t, speed, cycle_s, legs_phase, duty, lift):
    # stance: the foot stays put in the world while the body passes over it (no sliding); swing: eased arc forward
    D = speed * cycle_s; Sst = D * duty; body_y = -D * t; done = set()
    for r, ph in legs_phase.items():
        F = FOOT.get(r)
        if not F: continue
        u = (t + ph) % 1.0
        if u < duty: off = -Sst / 2 + Sst * (u / duty); z = 0.0
        else:
            v = (u - duty) / (1 - duty); vh = max(0.0, min(1.0, (v - 0.12) / 0.7)); e = vh * vh * (3 - 2 * vh)   # travel only while lifted (MQ-1 touchdown skid, 2026-12-14)
            ts = t - v * (1 - duty); y0 = -D * ts + Sst / 2; y1 = -D * (ts + 1 - duty) - Sst / 2   # world lift-off and landing
            off = y0 + (y1 - y0) * e - body_y; z = lift * LEGH * math.sin(math.pi * v)
        sp_ = F['stand']   # neutral foot under the hip, on the ground
        PLANT[r] = Vector((sp_.x, sp_.y + body_y + off, sp_.z + z)); done.add(r)
    return done
def walk_factory(stride_m, legs_phase, cycle_s, duty=0.65, lift_h=0.12, crouch=0.0):
    speed = stride_m / cycle_s
    def walk(t):
        planted = gait_targets(t, speed, cycle_s, legs_phase, duty, lift_h)
        for role, ph in legs_phase.items():
            if not roles.get(role) or role in planted: continue
            s = S(t, 1, ph); lift = max(0.0, S(t, 1, ph + 0.25))
            chain_rot(role, X, [-22 * s, 28 * lift, -10 * lift])
        for ar, ph in (('arm_l', .5), ('arm_r', 0)): chain_rot(ar, X, [16 * S(t, 1, ph)])
        spine_rot(Z, 4 * S(t)); chain_rot('head', Z, [-3 * S(t)]); chain_rot('tail', Z, [8 * S(t, 1, .2), 10 * S(t, 1, .35)])
        if family == 'serpentine': body_wave(t, 14, 1.5)
        for i, ar in enumerate(NUM_ARMS): chain_rot(ar, X, [8 * S(t, 1, .5 * i), 6 * S(t, 1, .5 * i + .25)])
        chain_rot('tongue', X, [5 * S(t, 2, .1 * k) for k in range(8)])
        if not FOOT:
            if family == 'rigid_object':   # legless object: hop twice per cycle, rocking forward
                spine_rot(X, 6 * S(t, 2)); root_loc(y=-speed * cycle_s * t, z=0.07 * H * abs(S(t, 1))); return
            spine_rot(X, 3 * S(t, 1)); root_loc(y=-speed * cycle_s * t); return   # legless crawler (roper): glide on its base
        if FOOT:   # body dips at each footfall, sways over the supporting foot (bipeds)
            sway = 0.03 * LEGH * math.cos(2 * math.pi * (t - duty / 2)) if family.startswith('biped') else 0.0
            dip = (0.035 if duty < 0.5 else 0.02) * LEGH
            root_loc(x=sway, y=-speed * cycle_s * t, z=-crouch - dip * (0.5 + 0.5 * S(t, 2, .25))); return
        root_loc(y=-speed * cycle_s * t, z=0.015 * H * abs(S(t, 2)))
    walk.gait = True
    walk.rebuild = lambda k: walk_factory(stride_m * k, legs_phase, cycle_s * k, duty, lift_h, crouch)[0]   # retune: shorter stride, same speed
    return walk, speed
# Root speed follows the statblock (ASOT: seconds = route_cm * 6 / (walk_feet * 30.48)), so 30 ft = 1.524 m/s.
FT_PER_ROUND = 0.3048 / 6.0
modes = (bible.get('behaviour') or {}).get('movement_modes') or {}
stat_walk = float(modes.get('walk') or 30) * FT_PER_ROUND
# Natural walk: Froude number v^2/(g*leg) <= 0.25 (animals switch to a run near 0.5). A statblock speed above that is a trot or
# gallop for the body (horse 60 ft = 3 m/s), so move_walk keeps the natural walk speed and an added move_run clip carries the
# statblock speed (Claude 2026-12-13, UT29 review: the horse walk read as a gallop).
GAITED = bool(FOOT) and family != 'serpentine'
nat_walk = math.sqrt(0.25 * 9.81 * LEGH)
walk_target = min(stat_walk, nat_walk) if GAITED else stat_walk
RUN = GAITED and stat_walk > 1.3 * walk_target
DUTY = 0.62 if family.startswith('biped') else (0.7 if family in ('quadruped', 'winged_quadruped') else 0.6)
WCR = 0.06 * LEGH   # walking crouch: soft knees give the feet reach
stride0 = (2 * 0.9 * half_reach(WCR + 0.02 * LEGH) / DUTY) if GAITED else (0.45 * H if family.startswith('biped') else 0.35 * L)
cyc = min(2.5, max(0.7, stride0 / walk_target))          # stride the legs can reach, cycle retimed to hit the speed
phase = {'leg_l': 0, 'leg_r': .5} if family.startswith('biped') else {'leg_hind_l': 0, 'leg_front_l': .25, 'leg_hind_r': .5, 'leg_front_r': .75}
if NUM_LEGS:
    lp = {r: (tail(bones[roles[r][-1]]).x, tail(bones[roles[r][-1]]).y) for r in NUM_LEGS}
    if family == 'serpentine':   # wave runs head->tail; left/right half a cycle apart
        y0 = min(v[1] for v in lp.values())
        phase = {r: ((p[1] - y0) / max(1e-6, L) + (0.5 if p[0] > cx else 0.0)) % 1.0 for r, p in lp.items()}
    else:                         # many legs: order around the body; <=4 legs spread evenly, more legs alternate (tripod gait)
        ring = sorted(NUM_LEGS, key=lambda r: math.atan2(lp[r][0] - cx, -(lp[r][1] - cy)))
        phase = {r: (i / len(ring) if len(ring) <= 4 else 0.5 * (i % 2)) for i, r in enumerate(ring)}
walk, walk_speed = walk_factory(walk_target * cyc, phase, cyc, DUTY, 0.12, WCR if GAITED else 0.0)
if RUN:   # bipeds run, four-legged bodies trot (diagonal pairs)
    run_phase = {'leg_l': 0, 'leg_r': .5} if family.startswith('biped') else ({'leg_hind_l': 0, 'leg_front_r': .03, 'leg_hind_r': .5, 'leg_front_l': .53} if not NUM_LEGS else phase)
    _rd = 0.4 if family.startswith('biped') else 0.45; RCR = 0.1 * LEGH
    rcyc = min(2.0, max(0.3, (2 * 0.9 * half_reach(RCR + 0.035 * LEGH) / _rd) / stat_walk))
    run, run_speed = walk_factory(stat_walk * rcyc, run_phase, rcyc, _rd, 0.2, RCR)
fly_target = float(modes.get('fly') or 0) * FT_PER_ROUND or 2.5 * L
def climb(t):
    if not family.startswith('biped'):   # gait in place, root rises (wall-aligned in engine)
        walk(t); root_loc(z=0.4 * H * t); return
    for ar, ph in (('arm_l', 0), ('arm_r', .5)): chain_rot(ar, X, [40 + 40 * S(t, 1, ph), -20 * max(0, S(t, 1, ph))])
    for lg, ph in (('leg_l', .5), ('leg_r', 0)): chain_rot(lg, X, [-25 * max(0, S(t, 1, ph)), 30 * max(0, S(t, 1, ph))])
    spine_rot(X, -10); root_loc(z=0.4 * H * t)
def fly(t):
    for w, sg in (('wing_l', 1), ('wing_r', -1)): chain_rot(w, Y, [sg * 35 * S(t, 2), sg * 15 * S(t, 2, .1)])
    for lg in ('leg_front_l', 'leg_front_r'): chain_rot(lg, X, [45, -30])
    for lg in ('leg_hind_l', 'leg_hind_r'): chain_rot(lg, X, [-45, 30])
    spine_rot(X, -6); root_loc(y=-fly_target * t, z=0.6 * H + 0.04 * H * S(t, 2, .25))   # 1 s clip: root speed = fly_target
burrow_target = float(modes.get('burrow') or 0) * FT_PER_ROUND
swim_target = float(modes.get('swim') or 0) * FT_PER_ROUND or walk_target
def swim(t):   # paddle with the limbs, body undulates side to side, wings folded; root moves at swim speed just below the surface line
    for role, ph in phase.items():
        if roles.get(role): chain_rot(role, X, [-30 * S(t, 1, ph), 20 * max(0.0, S(t, 1, ph + .25))])
    for w, sg in (('wing_l', 1), ('wing_r', -1)): chain_rot(w, Y, [sg * 10])
    body_wave(t, 10); chain_rot('head', X, [-6]); chain_rot('tail', Z, [14 * S(t, 1, .2), 18 * S(t, 1, .35), 20 * S(t, 1, .5)])
    root_loc(y=-swim_target * 1.2 * t, z=-0.3 * H)
def burrow(t):   # digs in: gait, nose down, root sinks below the ground while moving forward
    walk(t); k = min(1.0, t / 0.8); spine_rot(X, 18 * k); chain_rot('head', X, [20 * k])
    root_loc(y=-burrow_target * 2.0 * t, z=-1.05 * H * k * k * (3 - 2 * k))
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def env(t, a, b, c):   # anticipation eases into the windup (0..a), the strike accelerates into the hit at b, holds a beat, eases back by c
    h = 0.08           # (Claude 2026-12-13, UT29 review: attacks lacked anticipation, impact and recovery)
    K = TUNE['AMP']   # strike amplitude, raised by the retune when the strike barely moves (MQ-5)
    if t < a: return K * ease(t / a), 0.0
    if t < b: u = (t - a) / (b - a); u = u * u; return K * (1 - u), K * u
    if t < b + h: return 0.0, K
    return 0.0, K * (1 - ease((t - b - h) / max(1e-6, c - b - h)))
def bite(t):   # rear the head back, lunge and snap down
    w, s = env(t, .4, .52, 1.0); chain_rot('head', X, [-32 * w + 42 * s, -12 * w + 18 * s])   # stronger rear-back and snap (MQ-5, 2026-12-14)
    spine_rot(X, (-16 * w + 30 * s) if family.startswith('biped') else (-12 * w + 16 * s))
    root_loc(y=0.05 * max(L, 0.6 * H) * w - 0.16 * max(L, 0.6 * H) * s, z=-0.04 * H * s)
bite.eff = ['head']; bite.hit_b = .52
def gore(t):  # drop the head, drive forward, toss the horns up (UT29 review: gore read as nothing)
    w, s = env(t, .4, .55, 1.0); chain_rot('head', X, [32 * w - 30 * s, 10 * w - 12 * s]); spine_rot(X, 8 * w - 8 * s)
    root_loc(y=0.05 * L * w - 0.16 * L * s, z=-0.04 * H * w)
gore.eff = ['head']; gore.hit_b = .55
def limb_attack(role_list, lunge=0.05):
    if not role_list: return bite   # legless bodies (worms): fall back to a bite strike (Claude 2026-12-09)
    arm_like = all(not r.startswith('leg') for r in role_list)
    def f(t):
        w, s = env(t, .4, .52, 1.0)
        for r in role_list:
            if arm_like: chain_rot(r, X, [45 * w - 100 * s, -55 * w + 25 * s])   # draw back, then swing through forward (UT29 review)
            else: chain_rot(r, X, [-70 * w, 60 * w])                          # lift the leg high, then drive it down onto the ground
        sg = 1 if role_list[0].endswith('r') else -1
        spine_rot(Z, sg * (-14 * w + 22 * s)); chain_rot('head', X, [-6 * w + 6 * s])
        root_loc(y=0.02 * max(L, H) * w - lunge * max(L, H) * s, z=-0.04 * H * s)
    f.free = [r for r in role_list if r.startswith('leg')]; f.eff = list(role_list); f.hit_b = .52
    return f
def tail_attack(t):
    w, s = env(t, .35, .52, 1.0); chain_rot('tail', Z, [-35 * w + 60 * s, -30 * w + 50 * s, -25 * w + 40 * s]); spine_rot(Z, 12 * w - 18 * s)
tail_attack.eff = ['tail']; tail_attack.hit_b = .52
def hit(t):
    k = math.sin(math.pi * min(1, t / 0.5)) if t < .5 else max(0, 1 - (t - .5) / .5) * 0.3
    spine_rot(X, -12 * k); chain_rot('head', X, [-15 * k]); root_loc(y=0.06 * max(L, H) * k)
def death(t):
    k = min(1, t / 0.7); s = k * k * (3 - 2 * k)
    for r in [r for r in roles if r.startswith('leg')]: chain_rot(r, X, [-25 * s, 45 * s])
    chain_rot('head', X, [30 * s]); root_loc(rot=wq(Y, 85 * s), z=0)
def cast(t):
    k = math.sin(math.pi * t); chain_rot('head', X, [-20 * k])
    for ar in ('arm_l', 'arm_r', 'leg_front_l', 'leg_front_r'): chain_rot(ar, X, [-60 * k])
    spine_rot(X, -8 * k)
idle.lock = hit.lock = cast.lock = True; cast.free = ['leg_front_l', 'leg_front_r']
lib = {'idle': (2.0, idle, True, False, 'breathing, head and tail sway'),
       'move_walk': (cyc, walk, True, True, f'root speed {walk_speed:.2f} m/s' + (f' (natural walk; statblock {stat_walk:.2f} m/s is in move_run)' if RUN else '')),
       'move_climb': (1.6, climb, True, True, 'vertical climb proof: root rises; needs a wall-aligned setup in engine'),
       'move_fly': (1.0, fly, True, True, 'two wingbeats per second, legs tucked'),
       'hit_react': (1.0, hit, False, True, ''), 'death': (2.0, death, False, True, 'rolls onto its side about the ground root'),
       'cast': (1.5, cast, False, False, ''),
       'move_burrow': (2.0, burrow, False, True, 'digs below ground while moving at burrow speed'),
       'move_swim': (1.2, swim, True, True, 'paddling swim at swim speed, body sunk 0.3 H (water line)')}
SLAM_ARMS = [r for r in ('arm_l', 'arm_r') if roles.get(r)] or NUM_ARMS[:2]
def slam(t):   # two-handed overhead hammer blow; armless bodies rear up and crash down (UT29 review: golem/troll arms barely moved)
    w, s_ = env(t, .45, .58, 1.0)
    if SLAM_ARMS:
        for r in SLAM_ARMS: chain_rot(r, X, [-165 * w - 40 * s_, -35 * w + 10 * s_])
        spine_rot(X, -16 * w + 30 * s_); chain_rot('head', X, [-12 * w + 12 * s_])
        root_loc(y=0.02 * H * w - 0.08 * H * s_, z=-0.10 * H * s_)
    else:
        spine_rot(X, -14 * w + 12 * s_); chain_rot('head', X, [-12 * w + 10 * s_])
        for r in ('leg_front_l', 'leg_front_r'): chain_rot(r, X, [-35 * w + 15 * s_])
        root_loc(y=-0.08 * max(L, H) * s_, z=0.12 * H * w - 0.03 * H * s_)
slam.eff = SLAM_ARMS or ['head']; slam.free = [] if SLAM_ARMS else ['leg_front_l', 'leg_front_r']; slam.hit_b = .58
def belch(t):  # open the 'head' (stove door / maw), recoil, close
    k = min(1.0, t / 0.25) if t < 0.25 else (1.0 if t < 0.7 else max(0.0, 1 - (t - 0.7) / 0.3)); k = k * k * (3 - 2 * k)
    chain_rot('head', Z, [-75 * k]); spine_rot(X, 6 * k * math.sin(math.pi * min(1, t / 0.7))); root_loc(y=0.03 * L * k)
def lash(role_list, spread=1.0):   # tongue / tendril / pseudopod: whip the chain forward, tip leads
    def f(t):
        w, s_ = env(t, .35, .5, 1.0)
        for r in role_list:
            n = len(roles.get(r) or [])
            chain_rot(r, X, [(-25 * w + 40 * s_) * spread * (0.6 + 0.4 * k / max(1, n)) for k in range(n)])
        root_loc(y=-0.03 * max(L, H) * s_)
    f.eff = list(role_list)
    return f
def constrict(t):   # coil the body: every body bone bends the same way, then squeeze
    w, s_ = env(t, .3, .55, 1.0); n = max(1, len(BODY))
    for b in BODY: setrot(b, wq(Z, (6 * w + 26 * s_) / max(1.0, n / 8)))
    chain_rot('head', X, [12 * s_])
def swallow(t):    # lunge-bite, hold, gulp (head lifts, body ripples)
    w, s_ = env(t, .3, .45, 1.0); chain_rot('head', X, [-20 * w + 25 * s_, 10 * s_]); root_loc(y=-0.1 * max(L, H) * s_)
    g = max(0.0, math.sin(math.pi * min(1, max(0, (t - .5) / .5)))); chain_rot('head', X, [-25 * g]); spine_rot(X, -6 * g)
def breath(t):     # rear the head back, then thrust forward with the jaw open
    w, s_ = env(t, .4, .55, 1.0); chain_rot('head', X, [-30 * w + 15 * s_, -10 * s_]); spine_rot(X, -10 * w + 6 * s_)
    root_loc(y=0.02 * L * w - 0.03 * L * s_)
HOVER = family == 'hover'
def hbob(t, k=1, amp=0.04): return amp * H * S(t, k, .25)
def hrot(x=0, y=0, z=0):   # compose body rotations (spine_rot would overwrite)
    for n in roles.get('spine') or []: setrot(n, wq(Z, z) @ wq(Y, y) @ wq(X, x))
def h_idle(t):   # float in place: bob, slow yaw drift, jaw chatter
    hrot(x=4 * S(t), z=5 * S(t, 1, .3)); chain_rot('head', X, [4 * max(0, S(t, 2))]); root_loc(z=hbob(t))
def h_glide(target, cycle):
    def f(t):   # glide forward at the statblock speed, nose dipped, bobbing
        spine_rot(X, 8 + 3 * S(t, 2)); chain_rot('head', X, [3 * max(0, S(t, 2))]); root_loc(y=-target * cycle * t, z=hbob(t, 2))
    return f
def h_hover(t):   # hold position against drift: small sway on every axis
    hrot(x=3 * S(t, 2), y=6 * S(t)); root_loc(x=0.05 * H * S(t), z=hbob(t, 1, .06))
def h_ray(t):     # rear back, jaw gapes, recoil as the ray fires
    w, s_ = env(t, .4, .5, 1.0); spine_rot(X, -14 * w + 8 * s_); chain_rot('head', X, [18 * w + 10 * s_]); root_loc(y=0.05 * L * s_, z=0.08 * H * w)   # jaw gape capped at 28 deg: 50 stretched the flameskull seam (Claude 2026-12-13)
def h_bite(t):    # hover bite: draw back, dart forward and snap (2026-12-14, MQ-5 on the gazer)
    w, s_ = env(t, .4, .52, 1.0); spine_rot(X, -10 * w + 14 * s_); chain_rot('head', X, [-16 * w + 24 * s_])
    root_loc(y=0.06 * max(L, H) * w - 0.22 * max(L, H) * s_, z=0.04 * H * w - 0.04 * H * s_)
h_bite.eff = ['head']; h_bite.hit_b = .52
def h_hit(t):
    k = math.sin(math.pi * min(1, t / 0.5)) if t < .5 else max(0, 1 - (t - .5) / .5) * 0.3
    hrot(x=-18 * k, z=12 * k); root_loc(y=0.15 * max(L, H) * k, z=0.05 * H * k)
def h_death(t):   # flames gutter: drops to the ground, bounces, rolls to its side
    k = min(1, t / 0.6); s_ = k * k; b = 0.0 if t < 0.6 else 0.08 * zmin * math.sin(math.pi * min(1, (t - 0.6) / 0.25))
    r = 0.0 if t < 0.6 else min(1, (t - 0.6) / 0.4); chain_rot('head', X, [25 * r])
    root_loc(z=-zmin * s_ + b, rot=wq(Y, 80 * r * r * (3 - 2 * r)))
def h_cast(t):
    k = math.sin(math.pi * t); spine_rot(X, -10 * k); chain_rot('head', X, [22 * k]); root_loc(z=0.1 * H * k)
if HOVER:
    _hc = 1.0
    lib.update({'idle': (2.0, h_idle, True, False, 'floats: bob and drift, jaw chatter'),
                'move_walk': (_hc, h_glide(walk_target, _hc), True, True, f'slow glide at walk speed {walk_target:.2f} m/s'),
                'move_fly': (_hc, h_glide(fly_target, _hc), True, True, f'glide at fly speed {fly_target:.2f} m/s'),
                'move_hover': (2.0, h_hover, True, False, 'holds position (hover)'),
                'hit_react': (1.0, h_hit, False, True, ''), 'death': (2.0, h_death, False, True, 'drops to the ground and rolls'),
                'cast': (1.5, h_cast, False, False, 'jaw opens, rises')})
def attack_fn(cid):
    if HOVER: return h_ray if re.search(_RANGED, cid) else h_bite
    nm = cid.split('_', 1)[1]
    if nm == 'constrict': return constrict
    if nm == 'swallow': return swallow
    if 'breath' in nm: return breath
    if nm in ('pseudopod', 'tendril', 'tentacle', 'tongue'):
        if roles.get('tongue'): return lash(['tongue'])
        if NUM_ARMS: return lash(NUM_ARMS if nm == 'tendril' else NUM_ARMS[:1])
    if nm == 'slam' or (nm in ('hooves', 'hoof', 'stomp') and not SLAM_ARMS): return slam
    if nm.startswith('belch'): return belch
    if nm in ('bite', 'beak'): return bite
    if nm in ('gore', 'horn', 'horns', 'tusk', 'tusks', 'ram', 'butt', 'antlers', 'charge', 'trample'): return gore
    if nm == 'tail': return tail_attack
    biped = family.startswith('biped')
    if nm in ('rend',): return limb_attack(['arm_l', 'arm_r'] if biped else ['leg_front_l', 'leg_front_r'])
    if nm in ('claws',): return limb_attack(['arm_l', 'arm_r'] if biped else ['leg_front_l', 'leg_front_r'])
    if biped: return limb_attack(['arm_r'])
    if 'leg' in nm and NUM_LEGS: return limb_attack(NUM_LEGS[:2])   # foreleg strike: the front pair, not a rider's arm (multileg 2026-12-18)
    if NUM_ARMS: return limb_attack(NUM_ARMS[:1])
    return limb_attack(['leg_front_r'] if roles.get('leg_front_r') else NUM_LEGS[:1])
skipped = []
for c in bible['behaviour']['clips']:
    if c.get('status') != 'required': skipped.append({'id': c['id'], 'reason': c.get('reason')}); continue
    cid = c['id']
    if cid.startswith('attack_'):
        fn = attack_fn(cid); nm = cid.split('_', 1)[1]
        fn.hit_t = getattr(fn, 'hit_b', None) or (0.55 if nm in ('slam', 'constrict', 'breath', 'lightning_breath') else (0.3 if nm.startswith('belch') else (0.45 if nm == 'swallow' else 0.5)))   # strike frame of the windup/strike envelope
        fn.lock = not HOVER and family != 'rigid_object'
        clip(cid, 1.2, fn, False, True, c.get('source_action', ''))   # 1.2 s: room for anticipation and recovery
    elif cid in lib:
        sec, fn, loop, rm, note = lib[cid]; clip(cid, sec, fn, loop, rm, note)
    else: skipped.append({'id': cid, 'reason': 'no procedural template'})
if RUN and not any(c['id'] == 'move_run' for c in clips):
    clip('move_run', rcyc, run, True, True, f'added: statblock speed {stat_walk:.2f} m/s is a run for this body (Froude {stat_walk ** 2 / (9.81 * LEGH):.2f})')
# ---- MP-4: measured root speed of move clips vs statblock ------------------------------------------------------------
targets = {'move_run': stat_walk if RUN else None, 'move_walk': walk_target, 'move_fly': fly_target if modes.get('fly') else None, 'move_swim': swim_target if modes.get('swim') else None}
for c in clips:
    if c['id'] not in targets: continue
    arm.animation_data.action = bpy.data.actions[c['action']]
    sc.frame_set(1); p0 = arm.pose.bones['root'].matrix.translation.copy()
    sc.frame_set(c['frames']); p1 = arm.pose.bones['root'].matrix.translation.copy()
    dur = max(1e-6, (c['frames'] - 1) / A.fps); spd = (p1 - p0).length / dur
    c['root_speed_m_s'] = round(spd, 4); c['target_speed_m_s'] = round(targets[c['id']], 4) if targets[c['id']] else None
    c['speed_error_pct'] = round(100 * (spd - targets[c['id']]) / targets[c['id']], 2) if targets[c['id']] else None
arm.animation_data.action = None
# ---- MQ: motion quality checks (Claude 2026-12-13, UT29 review; thresholds in the rules doc) ------------------------------
# MQ-1 feet slide while planted; MQ-2 feet sink into the ground; MQ-3 leg swings past 40 deg from vertical (over-extension);
# MQ-4 a walk with a flight phase or Froude > 0.5 (reads as a run/gallop); MQ-5 an attack whose striking part travels < 0.15 H
# (barely moves); MQ-6 the strike's peak speed is not at the Hit notify.
mq_flags = []
for r, F in FOOT.items():   # MQ-7: a leg chain shorter than its hip height can never plant (tucked mesh pose, or the chain starts below the hip)
    _need = (F['hip'] - F['stand0']).length
    if 0.98 * F['len'] < _need and _need > (F['hip'] - F['rest']).length + 0.02 * LEGH: mq_flags.append(f"{r}: cannot reach the ground (chain {F['len']:.2f} m, needs {_need:.2f} m, sole raised {F['lift'] * 100:.0f} cm): mesh posed with the leg tucked (MQ-7; run tools/leg_pose_fix.py)")
CHECK = lambda cid: cid in ('idle', 'hit_react', 'cast', 'move_walk', 'move_run') or cid.startswith('attack_')
for c in clips:
    if not CHECK(c['id']): continue
    arm.animation_data.action = bpy.data.actions[c['action']]; q = {}
    feet = {r: [] for r in FOOT}; hips = {r: [] for r in FOOT}; eff = {}; rinv = []
    effr = [r for r in (c.get('eff') or []) if roles.get(r)] or (['head'] if roles.get('head') else [])
    for fr in range(1, c['frames'] + 1):
        sc.frame_set(fr); W_ = arm.matrix_world
        for r in FOOT: feet[r].append(W_ @ pose.bones[roles[r][-1]].tail); hips[r].append(W_ @ pose.bones[roles[r][0]].head)
        ri = (W_ @ pose.bones['root'].matrix).inverted(); rinv.append(ri)
        for r in effr: eff.setdefault(r, []).append((ri @ (W_ @ pose.bones[roles[r][-1]].tail)) if (c.get('root_motion') and not c['id'].startswith('attack_')) else (W_ @ pose.bones[roles[r][-1]].tail))   # in-place attacks: the visible lunge counts (2026-12-14)
    if FOOT:
        cont = 0.03 * LEGH; slide = 0.0; pen = 0.0; reach = 0.0; flight = 0; nf = c['frames']
        _free = set(c.get('free') or [])
        for r in [r for r in FOOT if r not in _free]:
            rz = max(FOOT[r]['gz'], FOOT[r]['stand'].z); run_ = 0.0; pts = feet[r]
            for i in range(1, nf):
                if pts[i].z - rz < cont and pts[i - 1].z - rz < cont: run_ += math.hypot(pts[i].x - pts[i - 1].x, pts[i].y - pts[i - 1].y)
                else: slide = max(slide, run_); run_ = 0.0
            slide = max(slide, run_); pen = max(pen, max(FOOT[r]['gz'] - p.z for p in pts))
            a0 = math.atan2(FOOT[r]['hip'].y - FOOT[r]['stand'].y, max(1e-6, FOOT[r]['hip'].z - FOOT[r]['gz']))   # standing leg angle (splayed legs lean)
            for p, hp in zip(pts, hips[r]):
                v = hp - p; reach = max(reach, abs(math.degrees(math.atan2(v.y, max(1e-6, v.z)) - a0)))
        for i in range(nf): flight += all(feet[r][i].z - FOOT[r]['gz'] >= cont for r in FOOT)
        q.update({'max_slide_cm': round(slide * 100, 1), 'max_sink_cm': round(pen * 100, 1), 'max_leg_swing_deg': round(reach, 1), 'flight_frames': flight})
        if slide > 0.05 * LEGH: mq_flags.append(f"{c['id']}: feet slide {slide * 100:.0f} cm while planted (MQ-1)")
        if pen > 0.03 * LEGH: mq_flags.append(f"{c['id']}: feet sink {pen * 100:.0f} cm into the ground (MQ-2)")
        if reach > 40 and c['id'].startswith('move'): mq_flags.append(f"{c['id']}: legs swing {reach:.0f} deg from vertical (over-extended, MQ-3)")
        if c['id'] == 'move_walk':
            fro = (c.get('root_speed_m_s') or 0) ** 2 / (9.81 * LEGH); q['froude'] = round(fro, 2)
            if flight: mq_flags.append(f'move_walk: {flight} frames with no foot on the ground (reads as a run/gallop, MQ-4)')
            if fro > 0.5: mq_flags.append(f'move_walk: Froude {fro:.2f} > 0.5 is a run speed for this body (MQ-4)')
    if c['id'].startswith('attack_') and eff:
        amp = max(max((p - ps[0]).length for p in ps) for ps in eff.values()) / max(1e-6, H); q['strike_travel_H'] = round(amp, 3)
        _ranged = re.search(r'breath|belch|spit|gaze|spray|roar|howl|scream|shriek|beam|cone|spore|web|ink|cast|ray', c['id'])   # projected attacks: the body barely moves by design
        q['ranged'] = bool(_ranged)
        if amp < 0.15 and not _ranged: mq_flags.append(f"{c['id']}: the striking part ({', '.join(eff)}) travels only {amp:.2f} H (barely moves, MQ-5)")
        ps = max(eff.values(), key=lambda v: max((p - v[0]).length for p in v)); sp = [(ps[i] - ps[i - 1]).length for i in range(1, len(ps))]
        pk = 1 + max(range(len(sp)), key=lambda i: sp[i]); hitf = (c['notifies'] or [{'frame': pk}])[0]['frame']; q['peak_speed_frame'] = pk
        if abs(pk - hitf) > 0.15 * c['frames']: mq_flags.append(f"{c['id']}: fastest motion at frame {pk}, Hit notify at {hitf} (impact off the hit, MQ-6)")
    c['qc'] = q
arm.animation_data.action = None
for F in FOOT.values(): F['pb'].constraints.remove(F['ik']); bpy.data.objects.remove(F['e'])
# ---- deformation report -------------------------------------------------------------------------------------------
vg = {g.index: g.name for g in mesh.vertex_groups}; bone_names = {b.name for b in bones}
unweighted = sum(1 for v in mesh.data.vertices if not any(g.weight > 1e-4 and vg.get(g.group) in bone_names for g in v.groups))
maxinf = max(len([g for g in v.groups if g.weight > 1e-4]) for v in mesh.data.vertices)
os.makedirs(os.path.join(A.out, 'review'), exist_ok=True)
deform = {'unweighted_vertices': unweighted, 'max_influences': maxinf, 'worst_volume_loss_pct': None,
          'note': 'volume-loss probe not built yet; judge from the deformation sheet', 'bones': len(bones), 'vertices': len(mesh.data.vertices)}
skel = {'family': family, 'roles': roles, 'family_bones_missing': missing, 'not_expected': not_expected, 'expect_note': _ov.get('why', ''), 'legs_rigged': sum(1 for r in roles if r.startswith('leg')), 'arms_rigged': sum(1 for r in roles if r.startswith('arm')), 'root': {'name': 'root'}, 'rig_engine': ('multileg procedural (tools/multileg)' if ML_NAMED else 'UniRig via TRELLIS Studio (creature mode)'), 'added_wings': added_wings,
        'convention': 'Blender: forward -Y, up +Z, creature left = +X; root bone at ground origin carries root motion'}
# ---- review renders -------------------------------------------------------------------------------------------------
sc.render.engine = 'BLENDER_WORKBENCH'; shd = sc.display.shading; shd.light = 'STUDIO'; shd.color_type = 'TEXTURE'
sc.render.resolution_x = sc.render.resolution_y = 640; sc.render.film_transparent = False
world = bpy.data.worlds.new('w'); sc.world = world; world.color = (0.35, 0.35, 0.37)
size = max(H, L, W) * 1.4
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = 'ORTHO'; cam.data.ortho_scale = size
tgt = bpy.data.objects.new('tgt', None); sc.collection.objects.link(tgt)
cl = tgt.constraints.new('COPY_LOCATION'); cl.target = arm; cl.subtarget = 'root'; cl.use_z = False
cam.parent = tgt; d = size * 2; zc = max(0.0, zmin)   # hover rigs float above the ground root
cam.location = (d * 0.7, -d * 0.7, zc + H * 0.5 + d * 0.35)
cam.rotation_euler = (Vector((0, 0, zc + H * 0.45)) - Vector(cam.location)).to_track_quat('-Z', 'Y').to_euler()
plane_me = bpy.data.meshes.new('ground'); s2 = size * 3
plane_me.from_pydata([(-s2, -s2, 0), (s2, -s2, 0), (s2, s2, 0), (-s2, s2, 0)], [], [(0, 1, 2, 3)]); g = bpy.data.objects.new('ground', plane_me); sc.collection.objects.link(g)
sheet_frames = []
for c in clips:
    act = bpy.data.actions[c['action']]; arm.animation_data.action = act
    for k, fr in enumerate((1, c['frames'] // 3, (2 * c['frames']) // 3, c['frames'])):
        sc.frame_set(fr); p = os.path.join(A.out, 'review', f"{c['id']}_{k}.png"); sc.render.filepath = p; bpy.ops.render.render(write_still=True); sheet_frames.append(p)
video = None
if not A.no_video:
    frames_dir = os.path.join(A.out, 'review', 'video_frames'); os.makedirs(frames_dir, exist_ok=True); i = 0
    for rep in range(1):
        for c in clips:
            act = bpy.data.actions[c['action']]; arm.animation_data.action = act
            for fr in range(1, c['frames'] + 1):
                sc.frame_set(fr); sc.render.filepath = os.path.join(frames_dir, f'f{i:05d}.png'); bpy.ops.render.render(write_still=True); i += 1
    video = os.path.join(A.out, 'review', f'{A.asset}_motion_proof.mp4')
    vs = bpy.data.scenes.new('vid'); vs.render.fps = A.fps; vs.render.resolution_x = vs.render.resolution_y = 640
    vs.sequence_editor_create(); files = sorted(os.listdir(frames_dir))
    strip = vs.sequence_editor.strips.new_image('frames', os.path.join(frames_dir, files[0]), 1, 1) if hasattr(vs.sequence_editor, 'strips') else vs.sequence_editor.sequences.new_image('frames', os.path.join(frames_dir, files[0]), 1, 1)
    for f in files[1:]: strip.elements.append(f)
    vs.frame_end = len(files); ims = vs.render.image_settings
    if hasattr(ims, 'media_type'): ims.media_type = 'VIDEO'   # Blender 5.x
    ims.file_format = 'FFMPEG'; vs.render.ffmpeg.format = 'MPEG4'; vs.render.ffmpeg.codec = 'H264'
    vs.render.filepath = video; bpy.ops.render.render(animation=True, scene=vs.name)
    bpy.data.scenes.remove(vs)
arm.animation_data.action = None; sc.frame_set(1)
for o in (cam, tgt, g): bpy.data.objects.remove(o)
# ---- export ---------------------------------------------------------------------------------------------------------
for tr in arm.animation_data.nla_tracks: tr.mute = False
glb = os.path.join(A.out, f'SKM_{A.asset}.glb')
bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); mesh.select_set(True)
bpy.ops.export_scene.gltf(filepath=glb, export_format='GLB', use_selection=True, export_animations=True, export_animation_mode='ACTIONS',
                          export_force_sampling=True, export_frame_range=False, export_def_bones=False, export_skins=True)
blend = os.path.join(A.out, f'SKM_{A.asset}.blend'); bpy.ops.wm.save_as_mainfile(filepath=blend)
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
json.dump(skel, open(os.path.join(A.out, 'skeleton_map.json'), 'w'), indent=1)
json.dump(deform, open(os.path.join(A.out, 'deformation_report.json'), 'w'), indent=1)
req_ids = [c['id'] for c in bible['behaviour']['clips'] if c.get('status') == 'required']
have = {c['id'] for c in clips}
loops = [c['loop_error_cm'] for c in clips if c['loop'] and c['loop_error_cm'] is not None]
man = {'format': 'asot.creature_clip_manifest', 'schema_version': '0.1.0', 'asset': A.asset, 'variant': A.variant, 'family': family, 'fps': A.fps,
       'missing_required': [i for i in req_ids if i not in have],
       'root_motion_ok': all(c['non_root_translation_m'] < 1e-5 for c in clips),
       'worst_loop_error_cm': max(loops) if loops else 0.0,
       'worst_loop_error_deg': max([c['loop_error_deg'] for c in clips if c['loop_error_deg'] is not None] or [0.0]),
       'attacks_have_hit_notify': all(c['notifies'] for c in clips if c['id'].startswith('attack_')),
       'worst_speed_error_pct': max([abs(c['speed_error_pct']) for c in clips if c.get('speed_error_pct') is not None] or [None], key=lambda v: -1 if v is None else v),
       'speed_rule': 'move_walk = min(statblock, natural walk at Froude 0.25); move_run (when added) = statblock feet * 30.48 / 6 cm/s (ASOT FASOTNpcRaceWalkSpeed)',
       'motion_qc_flags': mq_flags, 'leg_height_m': round(LEGH, 3),
       'clips': clips, 'skipped': skipped, 'glb': {'path': glb, 'sha256': sha(glb)}, 'blend': blend, 'review_video': video, 'review_frames': sheet_frames,
       'source_rig': {'path': A.rig, 'sha256': sha(A.rig)}, 'method': 'procedural FK proof (author_motion.py); not final animation'}
json.dump(man, open(os.path.join(A.out, 'clip_manifest.json'), 'w'), indent=1)
print('MOTION_OK', json.dumps({'motion_qc_flags': mq_flags, 'qa': {k: man[k] for k in ('missing_required', 'root_motion_ok', 'worst_loop_error_cm', 'worst_loop_error_deg', 'attacks_have_hit_notify', 'worst_speed_error_pct')}, 'fcurves': len(act_fcurves(bpy.data.actions[clips[0]['action']])) if clips else 0, 'clips': [c['id'] for c in clips], 'skipped': skipped, 'missing_roles': missing, 'unweighted': unweighted, 'maxinf': maxinf}))
