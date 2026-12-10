---
format: asot.creature_qa_checklist
schema_version: 0.1.0
status: provisional (generated from qa_criteria.json; edit the JSON)
---
# Creature QA pass criteria per stage

Machine checks run in `creature_pipeline.py validate <stage>`; **error** blocks the stage, **warn** shows on the review sheet. "Human" items are what Gavin judges at his gates (until he names his own reject reasons, PD-20).

## Budgets per size class

| Class | Nanite skinned: max tris / texture | Classic LOD: LOD0 tris / texture |
|---|---|---|
| T | 100,000 / 2048 | 8,000 / 1024 |
| S | 200,000 / 2048 | 15,000 / 2048 |
| M | 300,000 / 4096 | 30,000 / 2048 |
| L | 500,000 / 4096 | 50,000 / 4096 |
| H | 800,000 / 4096 | 80,000 / 4096 |
| G | 1,000,000 / 4096 | 120,000 / 4096 |

## bible_draft (validation)

| id | check | level |
|---|---|---|
| BD-1 | creature.json passes asot.creature_bible 1.0.0 schema and cross-field rules | error |
| BD-2 | lore status recorded | error |
| BD-3 | at least one sourced appearance fact | error |

## look_canon (Gavin gate)

| id | check | level |
|---|---|---|
| LC-1 | every variant has at least one canon image with its edition | error |
| LC-2 | view plan lists the views to fill | error |

Human checklist:
- [ ] Edition choice and variant list are right
- [ ] Silhouette reads at game distance
- [ ] Palette and materials are agreed

## ref_gapfill (validation)

| id | check | level |
|---|---|---|
| RG-1 | every required view has at least one candidate per variant | error |
| RG-2 | candidates at least 1024 px on the long side | error |
| RG-3 | each candidate records tool, version, seed and input hashes | error |
| RG-4 | background removed or plain | warn |

## references (Gavin gate)

| id | check | level |
|---|---|---|
| RF-1 | all required views approved for this variant | error |
| RF-2 | bible version bumped with the approved views folded in | error |
| RF-3 | every image has origin, edition, licence class and role | error |

Human checklist:
- [ ] Views agree with each other (same creature from every side)
- [ ] No view contradicts the bible features

## route_select (validation)

| id | check | level |
|---|---|---|
| RS-1 | route chosen | error |
| RS-2 | reason given | error |
| RS-3 | kitbash base rendered and checked, not a name match | error |

## mesh_source (validation)

| id | check | level |
|---|---|---|
| MS-1 | each job records tool, image digest or version, seed, spec and input sha256 | error |
| MS-2 | at least one candidate (slice: Studio and Spark both) | error |
| MS-3 | re-runs went to new attempt folders (nothing deleted) | error |

## mesh_finish (Gavin gate)

| id | check | level |
|---|---|---|
| MF-1 | one closed piece (attachments are separate variant meshes) | error |
| MF-2 | no non-manifold edges | error |
| MF-3 | no holes | error |
| MF-4 | triangles within the size-class budget | error |
| MF-5 | primary measure within tolerance of the bible (default 5%) | error |
| MF-6 | origin on the ground (lowest point within 0.5 cm of Z=0) | error |
| MF-7 | has UVs | error |
| MF-8 | texture set at the size-class resolution | warn |
| MF-9 | no baked-in top lighting in base colour (PD-12) | warn |
| MF-10 | base colour inside the PBR range (no pure black or white) | warn |
| MF-11 | silhouette matches the approved views (tool not built yet: PD-13) | warn |

Human checklist:
- [ ] Looks like the approved views from every side
- [ ] Surface detail survives (no melted or blobby areas)
- [ ] Materials read correctly (chitin vs claw vs eye)
- [ ] Scale feels right next to the 180 cm reference figure
- [ ] Facing: front of creature toward -Y in Blender

## rig (validation)

| id | check | level |
|---|---|---|
| RG-R1 | all required family bones present (SKELETON_ANIMATION_STANDARD.md) | error |
| RG-R2 | top bone is 'root' at the origin with identity rotation | error |
| RG-R3 | every vertex weighted | error |
| RG-R4 | at most 8 bone influences per vertex | error |
| RG-R5 | test poses lose no more than 15% local volume (candy-wrapper check) | warn |

## motion_proof (Gavin gate)

| id | check | level |
|---|---|---|
| MP-1 | every required clip in the bible exists | error |
| MP-2 | root motion is on the root bone for every non-idle clip | error |
| MP-3 | looping clips close within 1 cm / 2 degrees | error |
| MP-4 | move clip speed within 10% of statblock speed (30 ft = 152 cm/s) | warn |
| MP-5 | each attack has a Hit notify frame | error |

Human checklist:
- [ ] Movement has weight for the creature's size
- [ ] Attacks read clearly and match the statblock action
- [ ] Hit react and death look right; death ends on the ground

## export (validation)

| id | check | level |
|---|---|---|
| EX-1 | FBX re-import keeps bone count | error |
| EX-2 | FBX re-import keeps vertex count | error |
| EX-3 | every texture and clip listed with sha256 | error |

## unreal_stage (Gavin gate)

| id | check | level |
|---|---|---|
| UE-1 | SKM_, SK_, PHYS_, ABP_, BP_, MI_, T_ present under /Game/ASOT/Creatures/<Slug>/ | error |
| UE-2 | no references outside the creature folder or /Game/ASOT/Creatures/_Shared | error |
| UE-3 | body has query collision and does not simulate physics (ASOT contract) | error |
| UE-4 | in-engine size matches the bible | error |
| UE-5 | actor forward is +X | error |
| UE-6 | Nanite enabled, fallback mesh built | error |
| UE-7 | PD-01 crowd test: 24 copies animating add no more than 4 ms GPU on SAGE | warn |

Human checklist:
- [ ] Size reads right next to the player
- [ ] Lit correctly under Lumen (no black or missing shadows)
- [ ] Collision matches the body

## asot_handoff (integration owner)

| id | check | level |
|---|---|---|
| AH-1 | asset_key per variant | error |
| AH-2 | statblock pin + pointer + sha per variant | error |
