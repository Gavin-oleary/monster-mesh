---
format: asot.creature_skeleton_animation_standard
schema_version: 0.1.0
status: provisional (PD-11); first family = biped_monster, proven on the Hook horror slice
written: 2026-12-06
---
# Skeleton families, root motion and the AnimBP plan

## Why families
AI riggers invent a new skeleton per mesh, so clips can't be shared. One template skeleton per body-plan family lets every creature in the family share clips and retarget assets. AI (UniRig in Studio, SkinTokens proposed) is used for **skin weights onto the family skeleton**, not for inventing bones.

## First family: biped_monster
Template: `skeleton_biped_monster.json` (bone list, parents, rest positions as fractions of height, retarget chains). Covers Hook horror, Troll, ogres, ghouls, gnolls, bugbears, minotaurs and most upright monsters. Names follow the UE5 mannequin wherever a bone has a counterpart, so the owned Fab mannequin packs (`41_Animations_Monsters`, `Animations_Creature`, `Creatures_Pack`, `MorbidMotions_Pack`) retarget with default chains.

### Root bone rule (all families)
- Top bone is `root`, at the origin on the ground, identity rotation, no skin weights.
- `pelvis` is root's child and carries the body. Nothing else parents to root except `ik_*` bones.
- **Root motion lives on `root`**: forward travel and yaw only (no pitch, roll or Z, except jumps and climbs, which may add Z). Every clip except idle has root motion (Gavin, 2026-12-06).
- In Blender the creature faces **-Y**; walking forward moves root toward -Y. Exported to Unreal this becomes the mannequin convention (mesh faces +Y), and the creature Blueprint's mesh component is yawed -90 degrees so the **actor faces +X**, which is ASOT's forward. This is how MetaHuman and mannequin Blueprints already work; the slice confirms it in ASOT's layout space (UE-5).

### Rig build steps (rig stage)
1. Fit: scale the template to the bible height, then move joints to the creature's landmarks (Blender, `blender_agent_studio`). For the slice this is hand-guided; UniRig's predicted joints are used as hints for the fit.
2. Skin: A/B **Blender heat weights vs Studio `creature_rig` (UniRig) weights transferred onto the family bones**; keep whichever passes the deformation poses (RG-R3 to RG-R5). SkinTokens joins the A/B if Gavin approves installing it.
3. Deformation report: 8 test poses (arms up, arms forward, crouch, lunge, twist left/right, head look, hook swing) rendered to a sheet, plus local volume loss per pose.

## Clip set (from the bible, per creature)
idle (loops, no root motion) · one `move_<mode>` per movement mode in the statblock (walk, climb, fly, swim, burrow, hover) · one `attack_<action>` per attack or save action · hit_react · death · cast (required only with spellcasting or innate magic, otherwise `not_required` with a reason). Hook horror: idle, move_walk, move_climb, attack_hook, hit_react, death; cast not required.
Sources, in order: owned Fab packs retargeted through the family IK Retargeter; Unreal Control Rig keyed in engine for gaps; generated motion (Kimodo is humanoid-only; AnyTop proposed) as experiments. Speeds: 5e speed per 6 s round, so 30 ft = 152 cm/s; move clips within 10% (MP-4) or the AnimBP scales play rate.

## Unreal assets
Shared per family, under `/Game/ASOT/Creatures/_Shared/Families/BipedMonster/`:
| Asset | Purpose |
|---|---|
| `SK_Family_BipedMonster` + `SKM_Family_BipedMonster_Proxy` | Reference skeleton and a grey proxy body |
| `IKR_Family_BipedMonster` | IK Rig with the retarget chains in the JSON |
| `RTG_Manny_To_BipedMonster`, `RTG_<Pack>_To_BipedMonster` | IK Retargeters from the owned packs' skeletons |
| `ABP_Family_BipedMonster` | **Template** Animation Blueprint (skeleton-agnostic) holding all logic |
| `BPI_CreatureAnim` | Interface ASOT calls: `SetMoveMode(Mode)`, `SetMoveSpeed(cmps)`, `PlayAction(ClipId)`, `PlayHitReact()`, `PlayDeath()`, `PlayCast()` |
| `BP_Creature_Base` | Actor base: capsule from the bible, query collision, no physics simulation, mesh yaw -90, implements the ASOT body contract (tags, entity id) |

Per creature, under `/Game/ASOT/Creatures/<Slug>/`: `SK_<Slug>` (made **compatible** with the family skeleton so family clips play directly), `SKM_<Slug>_<Variant>`, `PHYS_<Slug>`, `ABP_<Slug>` (child of the template with its clips assigned), `AM_<Slug>_<ClipId>` montages, `BP_<Slug>_<Variant>` (child of `BP_Creature_Base`).

### AnimBP layout
- **Locomotion state machine**: Idle, Move (per mode: walk, climb, fly...), with mode switches driven by `SetMoveMode`. Move uses the clip's root motion speed to pick play rate against `SetMoveSpeed`.
- **DefaultSlot** above locomotion for montages: attacks (`PlayAction(attack_hook)`), hit react (additive on upper body where the family allows, full body otherwise), cast, death (ends holding the last frame; the body stays on the ground).
- **Root Motion Mode: "Root Motion from Montages Only"** (PD-11). This is the networked-safe mode: attacks, hit reacts and death move the body through root motion; locomotion clips keep their root motion data for speed matching, while ASOT's authoritative relocate events decide where the body actually goes. If ASOT wants animation-driven travel, the lane switches the mode; the clips don't change.
- Anim notifies on every attack: `Hit` (frame the blow lands, MP-5), `FootPlant_L/R` on move clips.

## Other families (later, not built in Phase 1.5)
quadruped and winged_quadruped (Griffon: flight source is D15), flyer, serpentine, many_legged, swimmer, hover, amorphous (no skeleton: morph or vertex animation, classic LOD path), rigid_object (Animated Stove: root + body + hinged parts, keyed in Control Rig), biped_humanoid (retargets to Manny / MetaHuman directly).
