# Family template skeletons: quadruped and winged_quadruped

Built on 2026-12-07 with `_tools/scripts/build_family_skeletons.py` (Blender 5.3, headless). The bone layout comes from the Rigify metarigs:
- **quadruped**: Rigify horse.
- **winged_quadruped**: Rigify wolf body (digitigrade, for griffon, hippogriff, dragon and wyvern types) plus a Rigify bird wing.

Status: provisional, alongside `00_governance/skeleton_biped_monster.json`. These files are not in governance yet.

## Files
| File | What |
|---|---|
| `SK_Family_Quadruped.fbx` / `.blend` | 40 bones: `root` plus 39 deform bones |
| `SK_Family_WingedQuadruped.fbx` / `.blend` | 48 bones: `root` plus 47 deform bones |
| `skeleton_quadruped.json`, `skeleton_winged_quadruped.json` | Bone list, parents, roles, head/tail in metres and as fractions of height (same format as `skeleton_biped_monster.json`) |
| `griffon_fit/` | Winged template fitted to Griffon base v003, with overlays, a deformation test and a test run of `author_motion.py` (see below) |

## Conventions
These follow `SKELETON_ANIMATION_STANDARD.md`:
- **Axes and units.** Blender is Z-up, in metres, with the creature facing **-Y**. The FBX is exported in cm (`FBX_SCALE_ALL`, so the armature has scale 1 in Unreal). In Unreal the mesh faces +Y, and the Blueprint yaws the mesh -90 so the actor faces +X.
  - The coordinator's brief asked for "X-forward". I followed the governance standard instead, because it is Gavin's 2026-12-06 decision and matches the mannequin packs.
- **Root.** `root` sits at the origin on the ground, with identity orientation and no weights. `pelvis` is its only child.
- **Names.** Names are UE5-mannequin style with `_l`/`_r` suffixes; the creature's left is +X. Front legs use the arm names (`clavicle`, `upperarm`, `lowerarm`, `hand`) so mannequin-style chains retarget.
- **Bone roll.** Roll is set by `GLOBAL_POS_Z`.
- **No `ik_*` bones.** `author_motion.py` would treat them as leaf chains under `root`. Add them in Unreal (virtual bones or IK Rig goals) if needed.

## Bones (left side; each `_l` bone has an `_r` mirror)
**quadruped (horse layout)**
- Spine: `root > pelvis > spine_01..spine_05`
- Neck and head: `spine_05 > neck_01..neck_04 > head > jaw`
- Tail: `pelvis > tail_01..tail_05`
- Front leg: `spine_04 > clavicle_l > upperarm_l > lowerarm_l > hand_l > hand_toe_l > hand_toe_end_l` (the last bone is the hoof)
- Hind leg: `pelvis > thigh_l > calf_l > foot_l > ball_l > ball_end_l`

**winged_quadruped (wolf body plus bird wing)**
- Spine: `root > pelvis > spine_01..spine_04`
- Neck and head: `spine_04 > neck_01 > neck_02 > head > jaw` (`jaw` is the beak or lower jaw)
- Tail: `pelvis > tail_01..tail_04`
- Front leg: `spine_04 > clavicle_l > upperarm_l > lowerarm_l > hand_l > hand_toe_l`
- Hind leg: `pelvis > thigh_l > calf_l > foot_l > ball_l`
- Wing: `spine_04 > wing_clavicle_l > wing_upperarm_l (shoulder) > wing_lowerarm_l (elbow) > wing_hand_l (wrist) > wing_primary_01_l..wing_primary_04_l`
  - All four primaries are children of `wing_hand_l`.
  - The template wings are spread in a T-pose, with wing length equal to body length; you fit them per creature.

## Using with `tools/author_motion.py`
The templates are laid out so that the script's geometry-based chain finder resolves every role. **Rules to keep when editing:**
1. Every limb, neck/head and tail is a linear chain, with one child per bone, up to the bone where it branches off the spine or pelvis.
2. The only branch inside a limb is `wing_hand_*` with its primaries. The primaries must stay single bones, each shorter than 0.3 × creature height. That way `is_hand()` passes through the wrist and the wing chain is at least 3 bones long.
3. Don't add secondary or covert feather bones to `wing_lowerarm`/`wing_upperarm`. A branch there splits the wing chain and the script would then add its own `wing_*_1..3` bones.
4. Don't add ears, mane or other short side chains on the neck or head. They become extra chains and can be picked as `head` or `tail`.

Roles the script resolves on the fitted griffon (`griffon_fit/author_motion_test/skeleton_map.json`):

| Role | Bones |
|---|---|
| `leg_front_l/r` | clavicle, upperarm, lowerarm, hand, hand_toe |
| `leg_hind_l/r` | thigh, calf, foot, ball |
| `wing_l/r` | wing_clavicle, wing_upperarm, wing_lowerarm, wing_hand, longest primary |
| `head` | neck_01, neck_02, head, jaw |
| `tail` | tail_01..tail_04 |
| `spine` | pelvis, spine_01..spine_04 |

Run it as: `--family winged_quadruped` (or `quadruped`) with a skinned GLB of the fitted template. Because the template already has a ground `root`, the script doesn't add one.

## Griffon v003 fit (`griffon_fit/`)
- **Input:** `creatures/griffon/04_mesh/finished/base/v003/SM_Griffon.glb`, read only. The mesh is 0.79 × 2.44 × 1.62 m with 50k triangles.
- **Script:** `_tools/scripts/fit_winged_template.py`. It fits from geometry landmarks:
  - feet from ground-contact clusters
  - the torso top between the feet
  - the most-forward vertices for the head
  - for each wing: the shoulder (lowest wing vertices), the elbow (highest point) and the tip (most rearward wing vertex)
- **Overlays:** `griffon_template_fit_rest_{side,34}.png`; posed versions with every chain swung 45° are `griffon_template_fit_pose_{side,34}.png`.
- **Skinning:** Blender heat weighting failed outright, with 0 bones weighted ("failed to find solution"). The fit therefore uses a proximity fallback: the 4 nearest bones per vertex, weighted 1/d⁴. All 47 deform bones get weights, every vertex is weighted, and the maximum is 4 influences.
  - This is only good enough to test the pipeline. The pose renders show wing feathers tearing away from the body. Final weights should come from the UniRig or SkinTokens transfer onto these bones (step 2 of the rig build in the standard).
- **`author_motion.py` test** (`griffon_fit/author_motion_test/`):
  - all 9 winged_quadruped roles found, `MISSING []`
  - 8 clips authored: idle, move_walk, move_fly, attack_beak, attack_claws, attack_rend, hit_react, death
  - QA: root motion OK and loop error 0
  - run time 7.5 s with `--no-video`
- **Fit quality, honestly:**
  - Good: legs, tail root, the neck to beak line, and the wing shoulder → elbow → wrist arc.
  - Coarse: the front toes stop short of the talons, the spine is a straight line, and the tail chain doesn't follow the curled tail.
  - It is a template placement, not a finished rig fit. Hand-guided landmark tweaks, as the standard's fit step describes, are still expected.
