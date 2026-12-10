---
format: asot.creature_material_standard
schema_version: 0.1.0
status: provisional (PD-02, PD-12)
written: 2026-12-06
---
# Creature material and texture standard

Art direction is **realistic PBR** (Gavin, 2026-12-06). Every creature, generated or kitbashed, ends up on the same master material so Fab-pack creatures and generated ones look like one game.

## Texture set (per material slot)
| Map | Suffix | Channels | Colour space / UE compression | Notes |
|---|---|---|---|---|
| Base colour | `_BC` | RGB (A unused, or opacity mask for masked slots) | sRGB / Default (BC1/BC7) | Albedo only: no baked light, shadow or AO. Dielectrics sRGB 30-240, metals 180-255 |
| Normal | `_N` | RGB tangent space | Linear / Normalmap (BC5) | **DirectX convention (green down)**, which is Unreal's. Blender bakes OpenGL (green up): mesh_finish / export flips G, or the texture import sets "Flip Green Channel" |
| ORM | `_ORM` | R = ambient occlusion, G = roughness, B = metallic | Linear / Masks (no sRGB) | Matches Unreal's own packing and the Fab packs |
| Emissive (optional) | `_E` | RGB | sRGB / Default | Eyes, fire, glow only |
| Subsurface / mask (optional) | `_M` | R = SSS amount, G = thickness, B = tint mask | Linear / Masks | Skin and membranes only |

Resolution comes from the size class (`qa_criteria.json` budgets): Tiny and Small 2K, Medium and up 4K, Huge and Gargantuan may split body and head into two 4K sets. Texel density is not fixed yet: the Hook horror slice measures what one 4K set gives on a 274 cm creature and sets the number.

## Naming and folders
- Textures: `T_<Slug>_<Part>_<Variant>_<Map>`, e.g. `T_HookHorror_Body_Bare_BC`. One-slot creatures drop `<Part>`.
- Material instances: `MI_<Slug>_<Part>_<Variant>`. Material variants (red guard drake) are **only** a new MI plus BC (and maybe ORM).
- Unreal: `/Game/ASOT/Creatures/<Slug>/Materials/` and `/Textures/`. Master materials in `/Game/ASOT/Creatures/_Shared/Materials/`.

## Master materials (built once in the staging project, then shared)
| Asset | Shading model | Use |
|---|---|---|
| `M_Creature_Master` | Default Lit, opaque | Chitin, scales, horn, bone, metal, stone, wood: most creatures |
| `M_Creature_Skin` | Subsurface Profile, opaque | Trolls, giants, flesh, membranes (`SP_Creature_Flesh`) |
| `M_Creature_Masked` | Default Lit, masked | Feather cards, fur cards, tattered wings. **Classic-LOD path only** unless the slice shows masked Nanite skinned meshes behave |
| `M_Creature_Eye` | Default Lit, opaque, high specular | Eyes (separate slot so they can glint) |

Parameters exposed on every master: BC / N / ORM / E textures, `Tint` (multiplies BC, for colour variants), `RoughnessScale`, `NormalStrength`, `EmissiveStrength`, `WetnessAmount` (for ooze or swamp variants), `DetailNormal` + `DetailTiling` (micro-detail, keeps 4K enough on Large+). Static switches only, no dynamic branching, so instances stay cheap. All are Nanite-safe (no world position offset, no pixel depth offset).

## Generated textures: the de-lighting rule
TRELLIS.2 / Hi3D colour can carry the source photo's lighting. `mesh_finish.py` measures it: mean base-colour luminance on up-facing texels over down-facing texels (`delight.ratio_up_over_down`). Provisional pass band 0.67 to 1.5 (PD-12). The crown test read **4.86**, so baked-in lighting is real and expected.
Fix order when a creature fails:
1. Regenerate the texture from the approved, evenly lit reference views (gap-fill views are rendered flat-lit on purpose).
2. A luminance flattening pass in mesh_finish (divide BC by a heavily blurred baked AO and up-vector term, clamp to the PBR range). Not built yet; build it only if step 1 is not enough on the Hook horror.
3. Hand paint (route S).
Roughness and metallic from generators are kept if present; otherwise defaults per surface in the bible (`appearance.materials`): chitin 0.45 / 0, horn 0.5 / 0, metal hooks 0.3 / 1, skin 0.6 / 0, eye 0.05 / 0.

## Checks (see qa_criteria.json, mesh_finish)
MF-8 resolution, MF-9 de-light ratio, MF-10 BC range. Human check at the gate: "materials read correctly (chitin vs claw vs eye)".
