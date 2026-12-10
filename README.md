# monster-mesh: the ASOT creature pipeline (snapshot)

Private, non-commercial. This repo captures the **text side** of the working creature pipeline as it runs today: code, governance docs, schemas, wave configs and overrides, creature bibles and stage records, lore tooling and the master index. It is a snapshot, not a cleaned-up product. Paths inside the scripts still point at the live machines (`Z:\creatures-monsters`, SAGE, Spark, Acolyte, Studio).

The live pipeline is **not** run from here. `tools/sync_snapshot.ps1` copies text files out of `Z:\creatures-monsters` (read-only on the live tree), then you commit:

```powershell
powershell -ExecutionPolicy Bypass -File tools\sync_snapshot.ps1
git add -A; git commit -m "chore: snapshot $(Get-Date -Format yyyy-MM-dd)"; git push
```

## Examples

**Reference to mesh.** Each row of a review sheet is the source art on the left, then the finished mesh from four angles next to a 180 cm person for scale. This is wave 3:

![wave 3 review sheet](examples/review_sheets/w03_looks.jpg)

**Turnarounds.** A selection from the 169 finished meshes (front, three-quarter, side, back, top):

![owlbear](examples/turnarounds/owlbear.jpg)
![tarrasque](examples/turnarounds/tarrasque.jpg)
![red-dragon](examples/turnarounds/red-dragon.jpg)
![beholder](examples/turnarounds/beholder.jpg)
![purple-worm](examples/turnarounds/purple-worm.jpg)
![umber-hulk](examples/turnarounds/umber-hulk.jpg)
![treant](examples/turnarounds/treant.jpg)
![mimic](examples/turnarounds/mimic.jpg)

More in [`examples/`](examples/README.md): a turnaround strip for every finished mesh (`examples/turnarounds/`, built by `tools/build_examples.py`) and the look review sheets for the pilot and waves 1 to 13 (`examples/review_sheets/`).

## Where things are

| Folder | What it is |
|---|---|
| `_pipeline/00_governance/` | Stage contract (13 stages), bible JSON Schema, QA criteria, skeleton, material/mesh/scale/variant/backup standards, provisional defaults |
| `_pipeline/tools/` | The runner (`creature_pipeline.py`), validators and every stage script; `_*.py` are one-off patches/probes kept for history |
| `_pipeline/tools/unreal/` | Unreal import/stage scripts |
| `_pipeline/_tools/` | Rig tooling (family skeletons, Rigify, SkinTokens/UniRig smoke tests), `INSTALL_LOG.md` for Spark/Sage/Acolyte installs |
| `_pipeline/_batches/` | Wave configs (`wNN.wave.json`), per-wave records, Acolyte/Studio launch scripts |
| `_pipeline/_inputs/` | Statblock pins, interim lore, pilot overrides (family, measures, variants) |
| `_pipeline/_drafts*/` | Auto-drafted bibles |
| `_pipeline/creatures/<slug>/` | Per creature package: `00_brief` (creature.json, bible, intake, state), stage folders `01_references` to `09_exports` with job/run/review JSON. Images and meshes are not included |
| `_pipeline/pilot_run/`, `creature_test/`, `_tests/` | Pilot and test runs |
| `_lore_interim/` | Lore bible per creature, per-wave lore (`wNN/`), lore tooling (`tools/build_lore.py`, `facts_wNN.py`, `fetch_wiki.sh`) |
| `_master_index/` | Master creature index builder and outputs (tiers, counts) |
| `source_data/` | Root manifests (`_manifest_all.csv`, model list xlsx) and each source creature folder's data CSV |

## Stages and the scripts that drive them

All stages go through the runner: `python _pipeline/tools/creature_pipeline.py --creature <slug> [--variant v] {progress|record|validate|qa|review|approve} <stage>`. It reuses the character runner at `Z:\characters\production\tools\character_pipeline\pipeline.py` with the creature stage table swapped in.

| # | Stage | Main scripts | Gate |
|---|---|---|---|
| 1 | `intake` | `setup_package.py`, `make_pins.py`, `_master_index/build_master_index.py` | auto |
| 2 | `bible_draft` | `draft_bible.py`, `validate_bible.py`, `_lore_interim/tools/build_lore.py` + `facts_wNN.py` | auto |
| 3 | `look_canon` | `review_sheet.py`, `contact_sheet.py`, `wNN_look_sheet.py`, `record_wNN_looks.py` | Gavin |
| 4 | `ref_gapfill` | `prep_wave_gen.py`, `probe_pose_views.py`, `render_views.py`, `key_white_bg.py`, `key_wash_bg.py` | |
| 5 | `references` | `ref_survey.py`, `finalize_candidates.ps1`, `record_wNN_back.py` | Gavin |
| 6 | `route_select` | wave config (`_batches/wNN.wave.json`), `batch_runner.py` | |
| 7 | `mesh_source` | `fetch_wave.ps1`, `batch_runner.py` (Studio / Spark TRELLIS jobs) | |
| 8 | `mesh_finish` | `mesh_finish.py` (Blender), `finish_wave.ps1`, `finish_queue.ps1` | Gavin |
| 9 | `rig` | `_tools/scripts/build_family_skeletons.py`, `rig_rigid_object.py`, `rig_hover.py`, `rescale_rig_by_body.py`, `_batches/rig_w*_acolyte.ps1`, `skintokens_setup.sh` | |
| 10 | `motion_proof` | `author_motion.py`, `run_motion_*.ps1`, `motion_sheet.py`, `record_rig_motion.py`, `approve_motion.py` | Gavin |
| 11 | `export` | `export_package.py`, `run_export_*.ps1`, `record_export.py` | |
| 12 | `unreal_stage` | `tools/unreal/`, `record_unreal_stage.py`, `approve_unreal_stage.py` | Gavin |
| 13 | `asot_handoff` | `build_handoff.py` | |

`_pipeline/README.md` and `_pipeline/PHASE1_5_FOUNDATIONS.md` are the original write-ups.

## What is not in here

About 90 GB of generated and source binaries stay on the machines: images and renders (`.png`, `.jpg`, about 34 GB), meshes (`.glb`, `.fbx`, `.obj`, about 36 GB), `.blend` files (about 19 GB), videos, zips and logs. The only images kept are the examples in `examples/` (about 14 MB). Also left out: third-party animation packs (`_tools/anim_sources`, Quaternius etc.), caches, and the source creature images in `Z:\creatures-monsters\<Creature>\`. The NAS backup plan (`00_governance/BACKUP_PLAN.md`) covers the binaries. If we later want meshes versioned, Git LFS is the route, but GitHub's LFS quota is far below 90 GB.
