---
format: asot.creature_phase1_5_report
schema_version: 1.0.0
written: 2026-12-06
---
# Phase 1.5 pilot foundations: what's built

**Short version:** the pipeline now has a working spine. The bible format, stage contract, QA checks and runner exist and are tested (17 of 17 tests pass on SAGE). All five pilot creatures have a package with an auto-drafted, validated bible, and each now waits at its first Gavin gate (look canon). The mesh-finish chain, the biggest gap in the audit, is built and turned a real TRELLIS output into a closed, textured, correctly sized mesh in 31 seconds. Standards for materials, skeleton/AnimBP, scale/facing, variants and backups are written. 21 provisional defaults are listed for Gavin to confirm.

Everything lives in `Z:\creatures-monsters\_pipeline\` (mirror of the text files: `/mnt/project-files/phase1_5/_pipeline/`). Nothing was installed, nothing was written to `D:\AI\ASOT_Unreal` or the staging Unreal project, and nothing was scheduled.

## The eight Phase 1.5 items
| # | Item | State | Where |
|---|---|---|---|
| 1 | Bible schema, package template, stage contract, runner check | **Done, tested.** `asot.creature_bible` 1.0.0 (JSON Schema + stdlib validator with cross-field rules). 13-stage creature contract extends the character contract. Runner check: the character runner **hard-codes its stage table** (it does not read `stage_contracts.json`), so `creature_pipeline.py` imports it unchanged and swaps the table in its own process. Same state, fingerprints, stale rules, approvals and rig/export authorizations | `00_governance/stage_contracts.creature.json`, `creature_bible.schema.json`, `tools/creature_pipeline.py` |
| 2 | QA criteria with numbers per stage | **Done.** 51 machine checks across all 13 stages plus human checklists for the 5 Gavin gates; validation reads them straight from JSON | `00_governance/qa_criteria.json`, `QA_CRITERIA.md` |
| 3 | Provisional budgets per size class | **Done** (plan values, now enforced: MF-4) | `qa_criteria.json -> budgets` |
| 4 | Material/texture standard + master material | **Written.** BC / Normal (DirectX) / ORM, four master materials, naming, de-lighting rule and check. The master materials themselves get built in the staging project during the slice | `MATERIAL_TEXTURE_STANDARD.md` |
| 5 | Mesh-finish chain chosen and tested | **Built and tested** on the crown (Spark s02): 11,883 open pieces -> 1 closed mesh, 0 holes, 100k tris, -0.2% size error, grounded, baked BC/N/ORM, 31 s. Flagged baked-in lighting in the source colour (expected) | `tools/mesh_finish.py`, `MESH_FINISH_CHAIN.md` |
| 6 | One skeleton family + retarget + AnimBP template | **Designed**: biped_monster bone list with mannequin names (so owned Fab packs retarget), root-bone rule, rig steps, AnimBP layout (template ABP, locomotion + montage slot, Root Motion from Montages Only), `BPI_CreatureAnim` interface for ASOT. Unreal assets get built in the slice | `SKELETON_ANIMATION_STANDARD.md`, `skeleton_biped_monster.json` |
| 7 | Bible scale fields + variant kinds | **Done, enforced.** `primary_measure` (height/length/wingspan/diameter) drives mesh_finish and the engine check; forward axis per space; six variant kinds, one asset_key per variant | `SCALE_AND_FACING.md`, `VARIANTS.md` |
| 8 | Backups for Z:, X:, Spark | **Script ready, dry-run only.** NAS has 618 GB free, too small for all of Z:+X: (988 GB), so the plan backs up the irreplaceable 111 GB additively and skips re-downloadable Fab packs | `BACKUP_PLAN.md`, `tools/backup_creature_pipeline.ps1` |

## Pilot packages
| Creature | Family | Route | Primary measure | Clips from statblock | Waits at |
|---|---|---|---|---|---|
| Hook horror (bare + feathered) | biped_monster | G | height 274 cm (lore) | idle, walk, climb, hook, hit react, death | look_canon |
| Troll | biped_monster | K | height 274 cm (lore) | idle, walk, bite, claw, rend, hit react, death | look_canon |
| Griffon | winged_quadruped | G | length 244 cm (lore) | idle, walk, fly, beak, claws, rend, hit react, death | look_canon |
| Guard drake (+ red material variant) | quadruped | G after gap-fill | length 180 cm (default) | idle, walk, bite, tail, hit react, death | look_canon |
| Animated Stove | rigid_object | B | height 200 cm (default) | idle, walk, slam, belch fire, hit react, death | look_canon |
Statblock sha256 pins re-verified against the Dnd-Engine bestiary while drafting. Hook horror's feathered look is an **attachment** variant (crest and hook plumes on sockets; same body, rig and clips), recorded as bible v2.

## What's next (the Hook horror vertical slice)
1. **look_canon (your gate):** approve the canon images for bare and feathered. A review sheet is the next thing to build.
2. Gap-fill views -> references (your gate).
3. Generate on Studio and Spark -> `mesh_finish.py` on both -> pick one (your gate). Also one comparison run of Studio's `game_preparation`.
4. Build `SK_Family_BipedMonster`, IK Rig/Retargeter, template AnimBP and `BP_Creature_Base` in the staging project; rig, retarget clips (your motion gate).
5. Import, Nanite check, 24-creature crowd test, in-engine check (your gate).

## Needs Gavin (none blocks the slice today)
See `00_governance/PROVISIONAL_DEFAULTS.md`. The ones worth a look first: PD-01 (24 creatures in view), PD-14 (pipeline auto-approves validation-only gates; your five gates stay), PD-15 (schedule the nightly NAS backup?), PD-08 (statblock spawns its default variant; DM can pick another).
