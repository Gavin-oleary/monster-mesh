---
format: asot.creature_variants
schema_version: 0.1.0
status: provisional (PD-07, PD-08)
written: 2026-12-06
---
# Variant kinds

Rule (Gavin, 2026-12-06): when editions or sources disagree about a creature's look, **build each look as a variant of the same race**, never as a separate creature. Variants also cover colours, gear, size and alternate forms.

## Kinds
| Kind | What differs | What is shared | Stages it runs | Example |
|---|---|---|---|---|
| `base` | the reference build; exactly one per creature | | all | Hook horror `bare` |
| `look` | the body mesh itself (different anatomy or silhouette) | skeleton family, clips, master material | ref_gapfill, references, mesh_source, mesh_finish, rig (re-skin to the same skeleton), motion_proof (spot check), export, unreal_stage | a horned vs hornless troll |
| `attachment` | extra meshes on sockets (crests, plumes, armour, gear, extra heads) | body mesh, skeleton, textures, clips | references, mesh_source + mesh_finish for the attachment only, unreal_stage | Hook horror `feathered` (crest + hook plumes) |
| `material` | material instance and base colour only | everything else | references (one colour sheet), unreal_stage | red / blue / green guard drake |
| `scale` | uniform scale factor, maybe play rate | everything | unreal_stage (size + speed check) | young / elder, "fell" trolls |
| `form` | a different body plan or state | maybe nothing; may use another family | all, as for base | undead form, shapechanger hybrid |
Cheapest kind wins: if a look can be an attachment or a material, it is.

## Data
- `creature.json -> variants[]`: `id`, `kind`, `label`, `default`, `variant_of`, `statblocks` (which pinned statblocks may spawn it), `asset_key`, `changes`, `provenance`. Validator: exactly one `base`, exactly one `default`, `variant_of` must exist, statblocks must be in `identity.statblocks`.
- **One asset_key per variant**: `creature.<slug>.<variant>` (e.g. `creature.hook_horror.feathered`), so ASOT's closed AssemblyCatalog maps each to its own Blueprint (`BP_HookHorror_Feathered`). Material and scale variants are child Blueprints with different defaults; no extra meshes.
- **Which variant a statblock spawns** (audit Q7, open): provisional default PD-08 is the bible's `default` variant (the pinned statblock's own edition look); the DM may pick another per placement through the layout JSON's `asset_key`.
- Pipeline state is kept per variant (`00_brief/state/<variant>.json`). Species stages (intake, bible_draft, look_canon) are recorded once on the base variant and shared; the runner refuses to record them on another variant.

## Count impact
Most of the 1,501 creature models will have only `base`. Material and scale variants cost almost nothing. Look, attachment and form variants add modelling work and should be counted at `look_canon`, where Gavin approves the variant list.
