---
format: asot.creature_mesh_finish_chain
schema_version: 0.1.0
status: chain built and tested on one real generator output (crown); Hook horror is the first creature run
written: 2026-12-06
---
# Mesh-finish chain (raw generator mesh -> finished, textured, scaled mesh)

**Tool:** `tools/mesh_finish.py`, Blender 5.3 headless on SAGE. No installs. One command per candidate mesh, output to a new `04_mesh/finished/<variant>/vNNN` folder, never overwritten.

```
blender -b --factory-startup --python tools\mesh_finish.py -- --in <raw.glb> --out <new dir>
   --slug hook-horror --measure height --target-cm 274 --tris 500000 --tex 4096 [--yaw-deg 0]
```
`--measure`, `--target-cm`, `--tris` and `--tex` come from the bible (`scale.primary_measure`, its cm value, and the size-class budget in `qa_criteria.json`).

## Steps
| # | Step | How | Fixes audit item |
|---|---|---|---|
| 1 | Import + join | glTF importer (metres, Y-up to Blender Z-up); join all pieces; apply transforms; record raw tris, shells, holes | |
| 2 | Orient, scale, ground | Optional yaw so the creature faces Blender -Y; scale so the **bible's primary measure** (height Z, length Y, wingspan X, diameter max XY) equals the target; origin at ground centre (lowest point Z=0) | Facing + size measure |
| 3 | Close | Voxel remesh (voxel = longest side / 400, so detail scales with the creature) gives one watertight surface; drop specks under 0.2% of faces | 11,883 open pieces |
| 4 | Budget | Collapse decimate to the size-class triangle budget (Nanite budgets are high, so this is usually a light cut) | |
| 5 | UVs | Smart UV project, 66 degrees, small margin | |
| 6 | Bake | Cycles, raw mesh -> finished mesh: base colour, roughness, metallic (emission routing, no lighting), tangent normal, then AO on the finished mesh; pack ORM | Texture survives the remesh |
| 7 | De-light check | Up vs down luminance ratio and BC range (MATERIAL_TEXTURE_STANDARD.md) | Baked-in lighting |
| 8 | Export | `SM_<slug>.glb` + `.blend`, textures `T_<slug>_BC/N/ORM.png`, `mesh_report.json` (asot.creature_mesh_report 0.1.0) | |
| 9 | Review renders | front, side, back, three-quarter, orthographic, 1024 px | Gate evidence |

`mesh_report.json` feeds the QA checks MF-1 to MF-11 directly (`creature_pipeline.py qa mesh_finish mesh_report=...`).

## Test result: crown (Spark s02, TRELLIS.2 + Hi3D), 2026-12-06
Folder: `Z:\creatures-monsters\_pipeline\_tests\crown_s02\finish_v001\`.

| | Raw | Finished |
|---|---|---|
| Triangles | ~187,000 | 100,000 (Tiny budget) |
| Pieces | 11,883 open | **1 closed** (0 holes, 0 non-manifold edges) |
| Size | 18 cm | 17.96 cm (-0.2%) |
| Origin | | on the ground (0.001 cm) |
| Time | | **31 s** on SAGE (remesh 13 s, bakes 12 s) at 2K |

QA: all hard checks pass. Warnings: base colour has baked-in lighting (ratio 4.86, expected for this source), some pure black texels (p2 = 0), 2K instead of 4K (test setting), silhouette check not built yet. The renders look faithful to the raw model.

## Known limits and next steps
- Voxel remesh welds thin parts that touch (crown filigree survived at /400; hook tips and claws need checking on the Hook horror). Raise `--voxel-div` for spiky creatures; the cost is time, not quality.
- Remesh gives triangles with no edge flow. Fine for Nanite and for heat-map / AI skinning at this density; quad retopology (QuadriFlow built in, ReQuad proposed) stays for route S and for creatures whose rig deforms badly.
- Facing is not detected automatically yet. Until the silhouette tool exists (PD-13), the generator's camera convention gives the yaw (TRELLIS front = the input image's view) and the gate's front render confirms it.
- Studio's `game_preparation` / `baked_game_copy` still deserves one comparison run on the Hook horror (audit gap 1). The Blender chain is the default because it is scripted, versioned and already passes.
- gltfpack is not needed for this path. Propose it only if Spark-side decimation before transfer becomes useful.
