---
format: asot.creature_scale_facing
schema_version: 0.1.0
status: provisional (PD-04, PD-05, PD-06)
written: 2026-12-06
---
# Bible scale measurement and forward axis

## One size field drives every tool
`creature.json -> scale`:
```json
"primary_measure": "height",
"measures": {"height": {"cm": 274, "provenance": {"status": "provisional_lore", "fact_id": "hook-horror.lore.04"}}},
"stance": "hunched_biped", "forward": "+X_actor", "up": "+Z", "origin": "ground_center",
"tolerance_pct": 5, "space_ft": 10, "capsule_cm": {"radius": 68.0, "half_height": 137.0}
```
- **primary_measure** says which dimension the lore number describes: `height` (upright bipeds, objects), `length` nose to tail (quadrupeds, drakes, serpents), `wingspan` (when only that is known), `diameter` (oozes, beholders). The validator rejects `height` for quadruped, serpentine and flyer stances.
- Other measures may be recorded (Griffon: length 244, height 152, wingspan 762) and are checked at the gate by eye; only the primary one is enforced (MF-5, UE-4) within `tolerance_pct` (default 5%).
- Provenance: a lore figure is `provisional_lore` (later `source_confirmed`); with no figure, the size-category default is `provisional_default`.

### Size-category defaults (PD-05), used only when lore has no figure
| 5e size | Space | Default primary measure | Capsule radius |
|---|---|---|---|
| Tiny | 2.5 ft | 60 cm | 17 cm |
| Small | 5 ft | 120 cm | 34 cm |
| Medium | 5 ft | 180 cm | 34 cm (ASOT player r 34 / hh 88) |
| Large | 10 ft | 340 cm | 68 cm |
| Huge | 15 ft | 680 cm | 102 cm |
| Gargantuan | 20 ft | 1,200 cm | 136 cm |
Capsule radius = space x 0.223 (the player's 34 cm on a 5 ft square, PD-06); half-height = half the height, at least the radius. Defaults sit near the middle of the Spark ladder's height bands.

### How each tool uses it
| Tool | Input |
|---|---|
| Studio (TRELLIS / Pixal3D) | `height_m` only when primary_measure is height; otherwise generate unscaled |
| Spark batch | size class from `identity.size_category`; scale is not trusted for non-upright bodies |
| `mesh_finish.py` | `--measure <primary> --target-cm <cm>`: rescales the mesh so that axis matches, then grounds it. This is the step that makes size right, whatever the generator did |
| Unreal stage | UE-4 checks the imported bounds against the same number; capsule comes from `capsule_cm` |

## Forward axis
| Space | Creature faces | Up | Units |
|---|---|---|---|
| Generators (glTF) | the input image's front | +Y | metres |
| Blender (mesh_finish, rig, motion) | **-Y** | +Z | metres |
| Unreal skeletal mesh asset | +Y (mannequin convention) | +Z | cm |
| Unreal actor (`BP_Creature_Base`, ASOT layouts) | **+X** (mesh component yaw -90) | +Z | cm |
The bible stores `forward: "+X_actor"`, ASOT's convention. `mesh_finish.py --yaw-deg` turns a generated mesh to face -Y; the review renders show the front so the gate confirms it. In engine, UE-5 checks that the actor's forward vector points out of the creature's face.
