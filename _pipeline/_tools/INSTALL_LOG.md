# Creature pipeline: OSS tool install log

2026-12-06. Installed by Claude from SAGE, which was used only as the jump host and to run Blender. No existing environment, image, container or trellis2_pipeline script was modified, and nothing running was stopped.

## Spark (<SPARK_IP>, goleary, GB10 aarch64)

| What | Where | Version | Disk |
|---|---|---|---|
| meshoptimizer source + gltfpack binary | `~/tools/meshoptimizer` (binary `build/gltfpack`) | gltfpack 1.3, git a225a57 (2026-12-04). Built from source with cmake, Release, no BasisU | 6 MB |
| Managed CPython with headers (needed to build the meshoptimizer wheel; the system python has no `Python.h`) | `~/tools/uv-python` (uv binary `~/tools/bin/uv`) | CPython 3.12 (uv) | 91 MB |
| Python venv for mesh work | `~/tools/venv-mesh` | meshoptimizer 0.2.30a0, trimesh 5.2.2, numpy 2.5.5, pygltflib | 63 MB |
| Docker image `qwen-angles:0.1` | Dockerfile `~/tools/qwen-angles/Dockerfile` | base nvcr.io/nvidia/pytorch:26.04-py3; torch 2.12.0a0 (nv26.04), diffusers 0.44.0.dev0 (git main), transformers 5.26.0, peft 0.22.0 | 23.7 GB image, mostly layers shared with the base image |
| Qwen/Qwen-Image-Edit-2511 weights (BF16, Apache-2.0) | `~/models/hf/hub/models--Qwen--Qwen-Image-Edit-2511`, snapshot 6f3ccc0b | 20B | 54 GB |
| fal Multiple-Angles LoRA (Apache-2.0) | `~/models/hf/hub/models--fal--Qwen-Image-Edit-2511-Multiple-Angles-LoRA` | `qwen-image-edit-2511-multiple-angles-lora.safetensors` | 282 MB |

Side effect: `uv python install` added a `python3.12` shim in `~/.local/bin`, which is not on PATH. Nothing else in `~/.local` was changed.

Scripts are in `~/trellis2_pipeline_tools/`, a new folder outside the pipeline:
- `decimate.sh <in.glb> <target_tris> <out.glb> [gltfpack flags]` runs gltfpack with `-si <target/source>` and `-noq` at nice 10, then prints stats.
- `glbstats.py <file.glb>` prints the triangle and vertex counts, whether there are UVs, and the image, texture and material counts.
- `qwen_angles.py <input_image> <out_dir> [views...]` writes the views, `run.json` (runtime and peak CUDA memory per view) and `contact_sheet.png`. A view is `azimuth[/elevation[/distance]]` in the LoRA's wording. The defaults are front, right side, back and front-left quarter, at eye level, medium shot. Settings are 40 steps, true_cfg 4.0 and LoRA scale 0.9, overridable with the env vars STEPS, TRUE_CFG, LORA_SCALE and SEED.
- `qwen_angles.sh <input_image> <out_dir> [views...]` is the on-demand launcher. It runs a throwaway `--rm` container named `qwen-angles` with `nice 10` and `--cpu-shares 256`. It refuses to start (exit 3) if MemAvailable is below `MIN_FREE_GB`, which defaults to 60, or if a qwen-angles container is already running.

## SAGE (Windows)

- Blender 5.3.0 at `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`, the same Blender the character pipeline uses. Its bundled Rigify was enabled only per run with `--factory-startup`, and no user prefs were changed.
- Scripts: `Z:\creatures-monsters\_pipeline\_tools\scripts\rigify_smoke.py` and `rigify_probe.py`.

## Smoke results (`Z:\creatures-monsters\_pipeline\_tools\smoke\`)

### gltfpack decimation (Spark)
- Input: `jobs/out/s01_crown_pixal/model.glb`, 193,650 triangles, 16.2 MB.
- Output: `model_25k.glb` next to it, 24,998 triangles and 33,715 vertices, 11.7 MB. Most of the size is the two textures.
- Runtime: 0.14 s.
- UVs and both textures were kept, with 1 material.
- Blender 5.3 imports both files cleanly: the 25k file has 24,994 triangles after import, UVs and 2 images loaded.
- Copies: `crown_s01_pixal.glb`, `crown_s01_pixal_25k.glb`.

### Rigify (Blender 5.3, headless)
- Metarigs available: human, basic_human, basic_quadruped, horse, wolf, cat, bird, shark.
- Exports are in `rigify\`: for each rig, `<name>_metarig.fbx` plus `<name>_rig_deform.fbx` (the generated rig, deform bones only).
- Full numbers are in `rigify\rigify_report.json`.

| Metarig | Metarig bones | Generated rig bones | Deform bones | Generate time |
|---|---|---|---|---|
| horse | 70 | 454 | 80 | 0.4 s |
| wolf (includes face) | 190 | 823 | 197 | 3.1 s |
| bird | 75 | 357 | 79 | 0.1 s |
| basic_quadruped | 34 | 283 | 46 | 0.1 s |

### Qwen-Image-Edit-2511 + angles LoRA: blocked on memory
- The install and weights are complete. The input is staged at `qwen_angles\input_griffon_5e.png` (from `Griffon\Griffon-5e.png`) and on Spark at `~/trellis2_pipeline_tools/smoke/qwen_angles/`.
- The run did not happen. Spark MemAvailable was 57, 29 and then 26 GB during the session, below the 60 GB rule.
- What was using the memory: a running trellis2-spark batch (`gracious_goldberg`, `stage_trellis2.py generate`, about 20 GB RSS), a llama-server holding 34.5 GB of GPU memory, and other llama servers.
- When free memory is at least 60 GB, run:
  `~/trellis2_pipeline_tools/qwen_angles.sh ~/trellis2_pipeline_tools/smoke/qwen_angles/input_griffon_5e.png ~/trellis2_pipeline_tools/smoke/qwen_angles/out`
  then copy `out/*` here.
- Prompt-vocabulary note: in this LoRA, 45° is "front-right quarter view". "front-left quarter view" is 315°.

### Qwen-Image-Edit-2511 + angles LoRA: retry, 2026-12-06 14:30Z (ran)
- Before the run: MemAvailable was 115 GB. No trellis2 batch was running (`.batch.lock` was free). The llama servers were idle at about 190 MB of GPU memory each. Nothing was stopped or touched.
- Command: `qwen_angles.sh input_griffon_5e.png out` with the defaults (BF16, 40 steps, true_cfg 4.0, LoRA 0.9, seed 0).
- Timing and memory:
  - Model load took 299 s.
  - Per image: front 360 s, right side 371 s, back 387 s, front-left quarter 356 s. That is about 6 minutes an image and about 29 minutes in total.
  - Peak CUDA memory allocated was 58.2 GB. During the run, system MemAvailable fell from 115 GB to 29 GB.
  - After the container exited, MemAvailable was back to 90 GB.
- Outputs are in `smoke\qwen_angles\`: the input, 4 PNGs, `run.json` and `contact_sheet.png`.
- Judgement:
  - Identity is preserved very well in every view: the bald-eagle head, the feather pattern, the striped lion hindquarters, the yellow talons, the curled tail and the rock base.
  - Viewpoint control is weak on this input:
    - "front view" and "front-left quarter view" come out almost identical to the input, which is already a front three-quarter.
    - "right side view" is a believable profile with the head facing right, though it reads partly as a mirror of the source.
    - "back view" is not a true 180° view. It is a rear three-quarter from the left, with the head turned away and the hindquarters and tail visible. That is useful reference, but not an orthographic back.
  - The scene (rock and watercolour backdrop) is kept in every view, so a background-removal pass is needed before 3D.
  - Usable for gap-fill side and rear-quarter references; not yet reliable for strict orthographic turnarounds.
  - Next things to try: a cleaner side-on or cut-out source image, `elevated shot`, LoRA scale 1.0, and the other back azimuths (`back-left quarter view`, `back-right quarter view`).

## SkinTokens (VAST-AI-Research/SkinTokens): README check only, not installed
- Licence MIT. It is described as the successor to UniRig, but it is a separate codebase that does not depend on UniRig.
- Requirements: Python >= 3.11 (uv venv), CUDA >= 12.1, torch 2.7.0 cu128 wheels, and flash-attn built from source (`--no-build-isolation`). It also needs `bpy>=4.2`, open3d, fast-simplification, transformers>=4.57 and diffusers>=0.35. There is no spconv or pytorch3d.
- VRAM: at least 14 GB for inference.
- OS: not stated. The install commands are POSIX.
- Checkpoints come from HF `VAST-AI/SkinTokens` (TokenRig `grpo_1400.ckpt` and the skin VAE), plus the Qwen3-0.6B config. Sizes are not given.
- I/O: takes a GLB and writes a GLB. It predicts the skeleton by default; `--use_skeleton` skins to a given skeleton and `--use_transfer` keeps the texture.
- ACOLYTE fit:
  - The RTX 5080 has 16 GB (1.5 GB in use when checked), so it fits, but not while TRELLIS Studio has models loaded.
  - UniRig there is part of TRELLIS-Studio (Windows-native, `C:\AI\TRELLIS-Studio`).
  - Building flash-attn on native Windows is the main risk. The cleaner route is the existing WSL Ubuntu-22.04 distro, in its own uv venv, with cu128 torch for Blackwell.

---

# Phase 2: 2026-12-07 (SkinTokens, AnyTop, family skeletons, anim inventory)

Same rules as phase 1:
- Only new folders, venvs and containers.
- Nothing on Spark was stopped or starved: the llama servers, trellis2 batches and claude-mem were not touched.
- TRELLIS Studio on ACOLYTE was not stopped.
- The UE project `X:\UE_Projects\ASOT_YP_Rebuild` was only read (header scan of `.uasset` files), never opened or modified.

## ACOLYTE: SkinTokens (WSL Ubuntu-22.04, user root)
| What | Where | Version / notes | Disk |
|---|---|---|---|
| CUDA toolkit 12.8 (WSL only, via NVIDIA keyring apt) | `/usr/local/cuda-12.8` | needed for the flash-attn build | ~7 GB |
| uv | `~/.local/bin/uv` | | |
| SkinTokens repo | `~/tools/SkinTokens` | git 273b691, MIT | |
| venv | `~/tools/SkinTokens/.venv` | Python 3.11 | 9.7 GB |
| Checkpoints (`download.py --model`) | `~/tools/SkinTokens/experiments` | TokenRig grpo_1400 + skin VAE + Qwen3-0.6B config | 1.6 GB |

**Packages in the venv**
- torch 2.7.0+cu128
- flash-attn, built from source (`MAX_JOBS=4`, `TORCH_CUDA_ARCH_LIST=12.0`) and kernel-tested OK on the RTX 5080
- bpy 5.0.1

**Pins added beyond requirements.txt**
- scipy 1.17.1. It was missing: `No module named 'scipy'`.
- diffusers==0.35.2 and transformers==4.57.3. Newer diffusers fails with `cannot import name 'LayerNorm' from diffusers.models.normalization`.

**Scripts**
- `~/tools/skintokens_setup.sh` installs everything (copy in `_tools/scripts/`). Logs: `~/tools/skintokens_setup.log`, `flash_attn_build.log`.
- `~/tools/skintokens_rig.sh <in.glb> <out.glb> [--skeleton]` runs `demo.py --use_transfer` at nice 5. It polls nvidia-smi and writes `<out>.run.json` with seconds and GPU MiB before/peak.
- `~/tools/st_batch.sh` runs the A/B batch: `/mnt/c/AI/_claude/st_in` → `st_out`.

**Results**
- 4 rigs, about 36–46 s each, peaking at 6.2 GB GPU, with Studio idle.
- Copied to `creatures/<slug>/07_rig/<base|bare>/skintokens_a1/`.
- A/B against UniRig: `smoke/skintokens_vs_unirig/COMPARISON.md`.

## Spark: AnyTop
| What | Where | Notes |
|---|---|---|
| Repo | `~/tools/Anytop` | git e780d15 |
| Docker image `anytop:0.1` | `~/tools/anytop-docker/Dockerfile` | see adaptations below |
| Weights + Truebones conditioning (HF `inbar2344/AnyTop`) | `~/models/hf/hub/models--inbar2344--AnyTop` | 116 MB. Symlinks in `save/` and `dataset/` point to `/models/hf`, so they resolve only inside the container. |
| Launcher | `~/trellis2_pipeline_tools/anytop_generate.sh <model> <out_dir> <ObjectType...> [-- args]` | refuses to run below 30 GB MemAvailable; `nice 10`; throwaway `--rm` container `anytop-gen` |

**Adaptations to the NVIDIA aarch64 container** (FROM `nvcr.io/nvidia/pytorch:26.04-py3`, torch 2.12 nv26.04)
- Used the container's torch rather than the repo's conda env.
- `setuptools<81`, then `pip install --no-build-isolation git+https://github.com/inbar-2344/Motion.git`. Otherwise it fails with `ModuleNotFoundError: pkg_resources`.
- `matplotlib<3.10`. Otherwise it fails with `'FigureCanvasAgg' object has no attribute 'tostring_rgb'`.
- `moviepy<2`, `transformers>=4.46,<5`, plus spacy `en_core_web_sm`.

**Smoke test** (`smoke/anytop/`)
- Ran the flying-subset model on Dragon and Eagle, about 115 s in total.
- Each produced a 120-frame BVH at 24 fps, plus an `.npy` and an mp4.
- **Known issue:** AnyTop's own stick-figure mp4s render blank frames. The BVHs are fine; render them in Blender instead.

## SAGE: family skeletons and scripts (Blender 5.3 headless, CPU only)
- `_tools/family_skeletons/`: SK_Family_Quadruped (40 bones) and SK_Family_WingedQuadruped (48 bones), as FBX, .blend and JSON. Also `griffon_fit/`. See the README there.
- `_tools/scripts/`:
  - `build_family_skeletons.py`
  - `fit_winged_template.py`
  - `rig_review.py`
  - `run_ab_reviews.sh`
  - `scan_uasset_anims.py`
  - `skintokens_setup.sh`

## Animation sources
- **Fab scan.** `anim_sources/fab_scan.csv` and `fab_scan_summary.json` come from a read-only header scan of `X:\UE_Projects\ASOT_YP_Rebuild\Content`.
- **Inventory.** The family × motion table is `anim_sources/ANIM_INVENTORY.md`.
- **Quaternius (CC0): blocked.** gdown and direct Drive requests return Google's "Too many users have viewed or downloaded this file recently" page on every file.
  - The folder IDs are in ANIM_INVENTORY.md.
  - Fix: download from a signed-in browser, or retry later.
- **Truebones: not on disk.** Gavin needs to get it from truebones.gumroad.com (account or email needed, so I did not do it).

## Phase 2b: free animation packs (2026-12-07 evening, Gavin authorised free downloads)

**Quaternius**
- Downloaded 8 packs to `anim_sources/quaternius/` (about 174 MB). Each pack has its zip, `extracted/` and `SOURCE_AND_LICENSE.txt`. No account or email was used.
- Sources:
  - OpenGameArt (uploaded by user quaternius): Animated Monster, Animal Pack Vol.2, Animated Fish, Farm Animals, Cute Monsters. All CC0.
  - quaternius.itch.io at $0, using itch's public no-payment download flow: Animated Dinosaurs (CC0), Easy Enemies (CC0), and Bestiary Dungeon Monsters Kit Standard (QAL v1.0, not CC0, no animations).
- Google Drive is still quota-blocked ("Quota exceeded", including `&confirm=t`). Ultimate Animated Animals and Ultimate Monsters were not obtained.
- Catalogue: `quaternius/quaternius_assets.json`, from the new `_tools/scripts/list_anim_assets.py` (Blender headless, read-only import).
- Helper: `itchdl.sh` (in the session scratchpad; not kept).

**Truebones Zoo**
- Not downloaded. The free code TRUEBONESFREE is now invalid and https://truebones.gumroad.com/l/skZMC is $99+.
- No checkout was reached and no email was entered.
