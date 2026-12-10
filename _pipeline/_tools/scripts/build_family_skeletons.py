"""Build ASOT family template skeletons (quadruped, winged_quadruped) from Rigify metarig layouts.

blender -b --factory-startup --python build_family_skeletons.py -- <out_dir>

Conventions (00_governance/SKELETON_ANIMATION_STANDARD.md + skeleton_biped_monster.json):
  * Blender Z-up, metres, creature faces -Y (exported to UE as cm; the Blueprint mesh is yawed -90 so the actor faces +X).
  * Top bone 'root' at the origin on the ground, identity orientation, no weights. 'pelvis' is its only child.
  * UE5-mannequin names wherever a bone has a counterpart; suffix _l/_r; creature's left = +X.
  * Every limb, neck/head and tail is a LINEAR chain, so tools/author_motion.py finds it from leaf->base walks;
    the only branching inside a limb is wing_hand_* -> primaries (short, so author_motion's is_hand() passes through).
  * No ik_* bones in these exports (they are leaves under root and would be mistaken for chains by author_motion);
    add them in Unreal (virtual bones / IK Rig goals) if needed.
Outputs per family: SK_Family_<Name>.fbx (deform skeleton only), SK_Family_<Name>.blend, skeleton_<family>.json.
"""
import bpy, addon_utils, sys, os, json
from mathutils import Vector

OUT = sys.argv[sys.argv.index('--') + 1]
os.makedirs(OUT, exist_ok=True)
addon_utils.enable('rigify', default_set=True)


def metarig_points(kind):
    """{metarig bone name: (head, tail)} in metres for one Rigify metarig."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    addon_utils.enable('rigify', default_set=True)
    getattr(bpy.ops.object, f'armature_{kind}_metarig_add')()
    a = bpy.context.active_object
    return {b.name: (b.head_local.copy(), b.tail_local.copy()) for b in a.data.bones}


def mirror(name):
    return name[:-2] + '_r' if name.endswith('_l') else name


def mx(v):
    return Vector((-v.x, v.y, v.z))


def quadruped_spec(P, body):
    """Map a horse or wolf metarig onto clean names. Returns [(name, parent, head, tail, role)] for the left side + centre."""
    B = []
    def add(name, parent, src, role, head=None, tail=None):
        h, t = P[src] if src else (head, tail)
        B.append((name, parent, head if head is not None else h, tail if tail is not None else t, role))
    if body == 'horse':
        add('pelvis', 'root', 'spine.001', 'spine')
        for i, s in enumerate(['spine.002', 'spine.003', 'spine.004', 'spine.005', 'spine.006'], 1):
            add(f'spine_0{i}', 'pelvis' if i == 1 else f'spine_0{i - 1}', s, 'spine')
        chest = 'spine_04'
        necks = ['neck.001', 'neck.002', 'neck.003', 'neck.004']; last_spine = 'spine_05'
        add_head_src = 'head'
        jaw_h, jaw_t = P['jaw'][0], P['jaw.001'][1]
        tails = ['tail.001', 'tail.002', 'tail.003', 'tail.004', 'tail.005']
        front = [('clavicle_l', 'shoulder.L'), ('upperarm_l', 'upper_arm.L'), ('lowerarm_l', 'forearm.L'),
                 ('hand_l', 'forefoot.L'), ('hand_toe_l', 'f_toe.L'), ('hand_toe_end_l', 'f_hoof.L')]
        hind = [('thigh_l', 'thigh.L'), ('calf_l', 'lower_leg.L'), ('foot_l', 'hind_foot.L'), ('ball_l', 'r_toe.L'), ('ball_end_l', 'r_hoof.L')]
    else:  # wolf: digitigrade body for griffon / dragon / big cats
        add('pelvis', 'root', 'spine.004', 'spine')
        for i, s in enumerate(['spine.005', 'spine.006', 'spine.007', 'spine.008'], 1):
            add(f'spine_0{i}', 'pelvis' if i == 1 else f'spine_0{i - 1}', s, 'spine')
        chest = 'spine_04'
        necks = ['spine.009', 'spine.010']; last_spine = 'spine_04'
        add_head_src = 'spine.011'
        hh, ht = P['spine.011']
        jaw_h = hh.lerp(ht, 0.35) + Vector((0, 0, -0.05)); jaw_t = ht + Vector((0, 0, -0.09))
        tails = ['spine.003', 'spine.002', 'spine.001', 'spine']
        front = [('clavicle_l', 'shoulder.L'), ('upperarm_l', 'front_thigh.L'), ('lowerarm_l', 'front_shin.L'),
                 ('hand_l', 'front_foot.L'), ('hand_toe_l', 'front_toe.L')]
        hind = [('thigh_l', 'thigh.L'), ('calf_l', 'shin.L'), ('foot_l', 'foot.L'), ('ball_l', 'toe.L')]
    prev = last_spine
    for i, s in enumerate(necks, 1):
        add(f'neck_0{i}', prev, s, 'neck'); prev = f'neck_0{i}'
    add('head', prev, add_head_src, 'head')
    add('jaw', 'head', None, 'head', jaw_h, jaw_t)
    prev = 'pelvis'
    for i, s in enumerate(tails, 1):
        add(f'tail_0{i}', prev, s, 'tail'); prev = f'tail_0{i}'
    prev = chest
    for n, s in front:
        add(n, prev, s, 'leg_front'); prev = n
    prev = 'pelvis'
    for n, s in hind:
        add(n, prev, s, 'leg_hind'); prev = n
    return B


def add_wings(B, Pbird, n_primaries=4):
    """Bird wing (shoulder, humerus, forearm, hand + primaries) scaled to the body and set on the chest, spread in a T-pose."""
    by = {b[0]: b for b in B}
    chest = by['spine_04']; body_len = (by['pelvis'][2] - by['head'][3]).length
    sh_h = Pbird['shoulder.L'][0]; tip = Pbird['Wing.002.L'][1]
    s = body_len * 1.0 / (tip - sh_h).length          # default wing length = body length (fit later per creature)
    top = max(chest[2].z, chest[3].z) + 0.18 * body_len
    anchor = Vector((0.06 * body_len, chest[2].lerp(chest[3], 0.3).y, top))
    def P(v): return anchor + (v - sh_h) * s
    chain = [('wing_clavicle_l', 'shoulder.L'), ('wing_upperarm_l', 'Wing.L'), ('wing_lowerarm_l', 'Wing.001.L'), ('wing_hand_l', 'Wing.002.L')]
    prev = 'spine_04'
    for n, src in chain:
        h, t = Pbird[src]
        B.append((n, prev, P(h), P(t), 'wing')); prev = n
    hand_h, hand_t = P(Pbird['Wing.002.L'][0]), P(Pbird['Wing.002.L'][1])
    span = (hand_t - hand_h).length
    for k in range(n_primaries):           # fan from the wrist toward the tip, swept back (+Y)
        f = k / max(1, n_primaries - 1)
        h = hand_h.lerp(hand_t, 0.35 + 0.45 * f)
        t = h + Vector((0.55 * span * (0.4 + 0.6 * f), 0.25 * span * (1.2 - f), 0))
        B.append((f'wing_primary_0{k + 1}_l', 'wing_hand_l', h, t, 'wing'))
    return B


def build(name, family, B, note):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.unit_settings.system = 'METRIC'; sc.unit_settings.scale_length = 1.0
    arm_data = bpy.data.armatures.new(f'SK_Family_{name}'); arm = bpy.data.objects.new(f'SK_Family_{name}', arm_data)
    sc.collection.objects.link(arm); bpy.context.view_layer.objects.active = arm; arm.select_set(True)
    full = []
    for (n, p, h, t, role) in B:
        full.append((n, p, h, t, role))
        if n.endswith('_l'):
            full.append((mirror(n), mirror(p) if p else p, mx(h), mx(t), role))
    height = max(max(h.z, t.z) for _, _, h, t, _ in full)
    bpy.ops.object.mode_set(mode='EDIT'); eb = arm_data.edit_bones
    r = eb.new('root'); r.head = (0, 0, 0); r.tail = (0, -0.15 * height, 0); r.use_deform = False
    for (n, p, h, t, role) in full:
        b = eb.new(n); b.head = h; b.tail = t; b.use_deform = True
    for (n, p, h, t, role) in full:
        b = eb[n]; b.parent = eb[p]
        b.use_connect = (b.parent.tail - b.head).length < 1e-4 and p not in ('root',)
    # roll: bones' local Z toward world +Z (pitch/yaw consistent for retargeting)
    bpy.ops.armature.select_all(action='SELECT'); bpy.ops.armature.calculate_roll(type='GLOBAL_POS_Z')
    bpy.ops.object.mode_set(mode='OBJECT')
    bones = [{'name': 'root', 'parent': None, 'role': 'root', 'deform': False, 'head': [0, 0, 0]}]
    for (n, p, h, t, role) in full:
        bones.append({'name': n, 'parent': p, 'role': role, 'deform': True,
                      'head_m': [round(c, 4) for c in h], 'tail_m': [round(c, 4) for c in t],
                      'head_frac_h': [round(c / height, 4) for c in h]})
    spec = {'format': 'asot.creature_family_skeleton', 'schema_version': '0.1.0', 'family': family,
            'status': 'provisional template (built from Rigify metarig layout)', 'source': note,
            'units': 'metres in the .blend; FBX exported in cm (FBX_SCALE_ALL); creature faces -Y in Blender; root at (0,0,0)',
            'height_m': round(height, 4), 'bone_count': len(bones), 'deform_bone_count': len(bones) - 1,
            'author_motion_roles': {
                'leg_front_l/r': 'clavicle -> upperarm -> lowerarm -> hand -> hand_toe[-> hand_toe_end]',
                'leg_hind_l/r': 'thigh -> calf -> foot -> ball[-> ball_end]',
                'head': 'neck_01.. -> head -> jaw', 'tail': 'tail_01..', 'spine': 'pelvis -> spine_0N',
                'wing_l/r': 'wing_clavicle -> wing_upperarm -> wing_lowerarm -> wing_hand -> wing_primary_0N'},
            'bones': bones}
    stem = os.path.join(OUT, f'SK_Family_{name}')
    json.dump(spec, open(os.path.join(OUT, f'skeleton_{family}.json'), 'w'), indent=1)
    bpy.ops.wm.save_as_mainfile(filepath=stem + '.blend')
    bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True)
    bpy.ops.export_scene.fbx(filepath=stem + '.fbx', use_selection=True, object_types={'ARMATURE'},
                             apply_scale_options='FBX_SCALE_ALL', axis_forward='-Y', axis_up='Z',
                             use_armature_deform_only=False, add_leaf_bones=False, bake_anim=False,
                             primary_bone_axis='Y', secondary_bone_axis='X')
    print('BUILT', name, len(bones), 'bones', round(height, 3), 'm')
    return spec


horse, wolf, bird = metarig_points('horse'), metarig_points('wolf'), metarig_points('bird')
specs = [
    build('Quadruped', 'quadruped', quadruped_spec(horse, 'horse'), 'Rigify horse metarig (Blender 5.3)'),
    build('WingedQuadruped', 'winged_quadruped', add_wings(quadruped_spec(wolf, 'wolf'), bird),
          'Rigify wolf metarig body + Rigify bird metarig wing (Blender 5.3)'),
]
json.dump([{k: s[k] for k in ('family', 'bone_count', 'height_m')} for s in specs], open(os.path.join(OUT, 'build_summary.json'), 'w'), indent=1)
