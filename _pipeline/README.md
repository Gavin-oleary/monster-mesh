# Creature pipeline (`Z:\creatures-monsters\_pipeline`)

Phase 1.5 foundations, 2026-12-06. Plan: `/mnt/project-files/plan/creature-pipeline-plan.md`; audit: `/mnt/project-files/plan/pipeline-audit.md`.

## Layout
```
00_governance/   stage_contracts.creature.json, creature_bible.schema.json, qa_criteria.json,
                 skeleton_biped_monster.json, MATERIAL_TEXTURE_STANDARD.md, MESH_FINISH_CHAIN.md,
                 SKELETON_ANIMATION_STANDARD.md, SCALE_AND_FACING.md, VARIANTS.md, BACKUP_PLAN.md,
                 PROVISIONAL_DEFAULTS.md
tools/           creature_pipeline.py (runner), creature_validators.py, validate_bible.py, draft_bible.py,
                 setup_package.py, mesh_finish.py (Blender), backup_creature_pipeline.ps1, tests/
_inputs/         statblock pins, interim lore, pilot overrides (family, measures, variants)
creatures/<slug>/  00_brief (creature.json, state, intake, bible), 01_references, 02_generation, 04_mesh,
                 05_materials, 07_rig, 08_review, 09_exports, 90_legacy
_tests/          crown_s02 mesh_finish test, backup dry run
```

## Use (SAGE, PowerShell; the character runner's Python)
```powershell
$py = 'C:\Users\olear\miniconda3\python.exe'
& $py tools\creature_pipeline.py --creature hook-horror --variant bare progress
& $py tools\creature_pipeline.py --creature hook-horror --variant bare record request.json   # {"stage":..., "artifacts":{role: path}}
& $py tools\creature_pipeline.py --creature hook-horror --variant bare validate mesh_finish
& $py tools\creature_pipeline.py --creature hook-horror --variant bare review mesh_finish scale approved --reviewer Gavin --evidence "..."
& $py tools\creature_pipeline.py --creature hook-horror --variant bare approve mesh_finish --reviewer Gavin --evidence "..."
& $py tools\creature_pipeline.py --creature hook-horror --variant bare qa mesh_finish mesh_report=<path>   # dry-run checks
& $py -m unittest discover -s tools\tests -v
```
The runner imports `Z:\characters\production\tools\character_pipeline\pipeline.py` unchanged (that runner hard-codes its stage table, so the creature runner swaps the table in its own process). Same state, fingerprints, stale rules and approvals as the character pipeline.

## Status
All five pilot creatures have packages with `intake` and `bible_draft` approved (validation gates, PD-14). Each now waits at **look_canon**, the first Gavin gate. Hook horror is first (vertical slice).
