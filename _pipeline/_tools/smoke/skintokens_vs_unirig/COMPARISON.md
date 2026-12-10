# SkinTokens vs UniRig: A/B on 4 finished creature meshes

2026-12-07, Claude.
- **SkinTokens** (commit 273b691, `--use_transfer`, its own predicted skeleton) ran on ACOLYTE (RTX 5080, WSL Ubuntu-22.04), with TRELLIS Studio idle (1.6 GB of GPU memory in use beforehand).
- **UniRig** rigs are the pilot's TRELLIS Studio outputs (`07_rig/<variant>/studio_unirig_a1/`).
- **Review:** `_tools/scripts/rig_review.py` (Blender 5.3 headless, Workbench x-ray). It took the 8 longest linear chains, rotated each chain's base bone 45°, and rendered side and three-quarter views, at rest and posed.

Files:
- `compare_<creature>.png`: top row UniRig, bottom row SkinTokens; columns are rest side, pose side, rest 3/4, pose 3/4.
- `<creature>_<method>_{rest,pose}_{side,34}.png`
- `<creature>_<method>_review.json`
- `comparison.json`

| Creature | Method | Bones | Unweighted deform bones | Max infl. | Mean infl. | Verts w/o weights | Runtime | Peak VRAM (Δ over idle) |
|---|---|---|---|---|---|---|---|---|
| Griffon base v003 | UniRig | 31 | 0 | 4 | 2.58 | 0 | (Studio pilot) | — |
| Griffon base v003 | SkinTokens | 37 | 0 | 4 | 3.83 | 0 | 36.4 s | 5.8 GB (+4.2 GB) |
| Hook horror bare v016 | UniRig | 42 | 0 | 4 | 2.65 | 0 | (Studio pilot) | — |
| Hook horror bare v016 | SkinTokens | 21 | 0 | 4 | 3.68 | 0 | 37.1 s | 5.4 GB (+3.8 GB) |
| Troll base v002 | UniRig | 28 | 0 | 4 | 2.90 | 0 | (Studio pilot) | — |
| Troll base v002 | SkinTokens | 48 | 0 | 4 | 3.50 | 0 | 45.8 s | 6.2 GB (+4.6 GB) |
| Guard drake base v003 | UniRig | 30 | 0 | 4 | 2.41 | 0 | (Studio pilot) | — |
| Guard drake base v003 | SkinTokens | 43 | 0 | 4 | 3.90 | 0 | 38.4 s | 6.2 GB (+4.5 GB) |

**What both methods share**
- Every rig has every vertex weighted, no unweighted bones, and at most 4 influences, so both are UE-ready on the stats.
- Bones are named `bone_N` in both, so an `author_motion` skeleton map or the family template is still needed for role names.
- Runtime is about 40 s per mesh, peaking around 6 GB of the 16 GB card, so it fits next to an idle Studio. That is well under the README's "≥14 GB" figure.
- The long green spikes in the overlays are the glTF importer guessing tail directions for leaf bones. They are a render artefact, not real bones.

## Visual judgement (from the pose renders)
- **Griffon:** **SkinTokens is better.**
  - It predicted real wing chains: the posed wing lifts as one surface and stays attached.
  - UniRig's 8 longest chains include no wing chain, and its posed wings don't move. The wings appear to be weighted to the spine or shoulder.
  - SkinTokens' front talons and tail also bend cleanly.
- **Hook horror:** **UniRig is better.**
  - SkinTokens used only 21 bones. Its arms and hooks bend, but with coarse single-bone sections.
  - UniRig's 42 bones give finer chains along the hooks and neck, and its pose reads more natural.
- **Troll:** **UniRig is better.**
  - SkinTokens has more bones (48), but its posed legs drag the loincloth into a stretched sheet between the thighs (weight bleed from the legs into the cloth), and the hips collapse.
  - UniRig's leg swing keeps the cloth with the pelvis.
- **Guard drake:** **about equal.**
  - Both give clean tail curls and leg swings.
  - SkinTokens has denser spine and tail chains (43 bones vs 30) and smoother long-tail bends. UniRig's neck and head pose is slightly tidier.

**Recommendation**
- Keep both. Neither wins outright.
- Default to UniRig for bipeds and humanoids with cloth.
- Try SkinTokens first for **winged creatures**, where UniRig missed the wings entirely, and for long-tailed quadrupeds.
- In both cases, the next step from the standard still applies: transfer the weights onto the family template skeleton (`_tools/family_skeletons/`), so names and roles are stable for `author_motion` and retargeting.
- Also worth testing: SkinTokens `--use_skeleton` with the fitted winged template, which skins directly to our bones. Not run yet.
