# Pipeline addendum: creatures with more than four legs (ML route)

Claude, 2026-12-18. Asked for by Gavin after drider v004 still looked wrong.

## Why the normal route fails for these bodies

Image-to-3D (Pixal3D and TRELLIS.2) handles big masses well but not eight thin legs. In concept art the legs overlap,
cross the body and are foreshortened, so the mesh comes back with legs fused into each other and into the body (drider
v001 to v004, giant spider). UniRig then guesses a skeleton from that geometry. On drider v004 it found 1 leg and 6
"arms" (gate check 3), and no amount of motion tuning can fix a rig whose legs are not separate. Better art helps the
body and rider. It does not fix the legs, because no single picture shows eight clean legs.

## The ML route (route `ML` in place of the usual generate, finish and UniRig steps)

1. **Generate and finish as usual.** Keep the best body read: abdomen, cephalothorax and, for taurs, the rider's torso,
   head and weapon. The legs in that mesh don't matter.
2. **`tools/multileg/multileg_build.py`** (Blender, about 2 minutes)
   - *Segment.* Voxelise the finished mesh. mesh_finish solidifies open shells into hollow double walls, so the tool
     floods from outside to fill them, then runs a morphological opening of radius `thick_r_frac`·length. What survives
     is the body. A thin part counts as a leg if it reaches the floor or if more than 30% of it sticks out past the body.
     Thin ridges and spikes lying on the body stay. For taurs, a rider column is found where most of the filled volume
     stands high up (a raised sword weighs little), and the column is protected. Arms that touch the column stay.
   - *Loose protrusions (ML-8, Gavin 2026-12-18).* A thin part sticking out of the body shell for more than
     `protrude_frac`·H goes too, unless it is a rider's arm. An arm joins the rider column at shoulder height. A weapon
     whose arm was lost joins only at the waist or through surface ridges. This caught the v004 sword left standing on
     the abdomen.
   - *Cut and clean.* Delete the leg faces, drop leftover islands, fill the holes. The body is then yaw-aligned (rider
     to abdomen becomes +Y, or the long axis for spiders and beetles) and centred.
   - *Build legs* from `tools/multileg/bodyplans.json`: legs per side, attach ring, yaw per pair, segment lengths,
     pitches and radii, spines. The femur pitch is searched so each foot lands on the floor. Left and right are
     mirrored. The leg texture is tileable chitin noise in the palette of the cut-away leg texels.
   - *Rig.* One 4-bone chain per leg, plus spine, abdomen, head and (taur) spine 2/3 and two 3-bone arms placed from
     the rider's shape. Every bone is named `ml__<role>__<i>`. Body weights are Gaussian by distance and limited by
     region (spider bones below the waist, rider bones above it, each arm on its own side). Leg weights are rigid per
     segment with blends at the joints.
   - Writes `SM_<slug>.glb` (static), `<slug>_rig_multileg.glb`, `multileg_report.json`, debug and look renders.
3. **Motion**: `run_motion_w01.ps1 -Rig 07_rig\base\multileg_aN\<slug>_rig_multileg.glb`. `author_motion.py` (patched
   by `tools/multileg/patch_am_multileg.py`, backup `.bak_multileg`) reads roles from the `ml__` names instead of
   guessing them. The existing many-legged gait (alternating tetrapod around the body ring), IK feet, auto-retune,
   MQ checks and rig_gate all run unchanged. A foreleg attack now strikes with the front pair instead of the first arm.

## Checks (in multileg_report.json `flags` / `warnings`)

| id | check |
|----|-------|
| ML-1 | legs built = plan count (and rider arms found, for taurs) |
| ML-2 | every foot on the floor |
| ML-3 | left and right feet mirror within 5% of body length |
| ML-4 | no two feet closer than 8% of body length (legs would cross) |
| ML-5 | warning: under 2% of faces cut, so generated legs may still be fused (look at debug_segment) |
| ML-6 | warning: leg span vs bible length off by more than 10% (tune `leg_len_frac`) |
| ML-7 | warning: body yaw over 60 degrees, so check the generator facing |
| ML-8 | flag: something still stands more than `protrude_frac`·H above the body outside the rider (debris or a loose weapon). Warning: loose protrusions were removed, so check debug_segment |

The usual gate then checks rig anatomy (legs and arms against anatomy_expect.json) and motion (MQ-1 to MQ-7).

## Body plans

`arachnid` (spiders), `arachnid_taur` (drider, chitine), `insect` (6 legs: beetles, kruthik, ankheg), `sprawler`
(8- and 12-legged reptiles: basilisk, aurumvorax, behir). Creatures map to plans under `creatures`, and per-creature
`params` override any value. Not covered yet: crabs and scorpions (claws need their own generator) and myriapods.

## Drider result (ml_a8 on v004)

- Rig gate: 8 legs and 2 arms rigged (was 1 and 6). Walk, climb, idle, bite, foreleg, hit and death pass. Walk speed
  is within 1.8% of target.
- ml_a8 also removes the loose sword debris (ML-8), and the rig gate passes on motion_proof_ml_v002. The rider in the
  v004 mesh is still crude and has no real arms; its quality is limited by the input art. Rebuild from Gavin's new drider art: rerun
  generate and finish, then this tool. The legs no longer depend on the art.
- Files: `creatures/drider/04_mesh/multileg/base/ml_a8/`, `07_rig/base/multileg_a8/`, `07_rig/base/motion_proof_ml_v002/`.

## Run it

```
blender -b --factory-startup --python tools\multileg\multileg_build.py -- --mesh <finished SM.glb> --slug <slug> --out <creature>\04_mesh\multileg\base\ml_aN --target-cm <bible length>
copy <out>\<slug>_rig_multileg.glb <creature>\07_rig\base\multileg_aN\
tools\run_motion_w01.ps1 -Slug <slug> -Rig 07_rig\base\multileg_aN\<slug>_rig_multileg.glb -Asset <Asset> -Tag motion_proof_ml_v001 -Bible <bible ver>
```
