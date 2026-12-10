---
format: asot.creature_provisional_defaults
schema_version: 0.1.0
written: 2026-12-06
status: every entry is provisional until Gavin confirms or changes it. Bibles list the PD ids they rely on in `provisional`.
---
# Provisional defaults (for Gavin to confirm or change)

Work went ahead on these so nothing waits. Changing one is cheap now: most are a number in `qa_criteria.json` or a line in a bible.

| id | Default | Answers | Change by |
|---|---|---|---|
| PD-01 | Design for **24 animated creatures in view** at once (ASOT's hard cap is 64 bodies). The slice measures 24 Hook horrors on SAGE; budget is +4 ms GPU (UE-7) | Open: max on screen | UE-7 value + budgets |
| PD-02 | Master materials `M_Creature_Master / Skin / Masked / Eye`; BC + Normal (DirectX) + ORM packing | Material standard | MATERIAL_TEXTURE_STANDARD.md |
| PD-03 | Triangle and texture budgets per size class as in the plan (Nanite Medium 300k / 4K ... Gargantuan 1M), classic-LOD LOD0 30k at Medium | D11 (after pilot) | `qa_criteria.json -> budgets` |
| PD-04 | Size tolerance 5% on the bible's primary measure; height is wrong for quadrupeds, serpents and flyers | Scale | bible `tolerance_pct` |
| PD-05 | Size-category defaults when lore has no figure: T 60, S 120, M 180, L 340, H 680, G 1,200 cm | Scale | `draft_bible.py` |
| PD-06 | Collision capsule radius = 5e space x 0.223 (player's 34 cm on 5 ft) | ASOT collision per size | `draft_bible.py` |
| PD-07 | Six variant kinds; one asset_key per variant `creature.<slug>.<variant>`; cheapest kind wins | Variants | VARIANTS.md |
| PD-08 | A statblock spawns the bible's **default** variant (its own edition's look); the DM picks another per placement via the layout `asset_key` | Audit Q7 | VARIANTS.md |
| PD-09 | `cast` clip only when the statblock has spellcasting or innate magic; otherwise listed as not required with the reason | Clip list | `draft_bible.py` |
| PD-10 | Feathered or furred creatures (Griffon) use the classic-LOD path until the slice shows masked cards work on skinned Nanite | Nanite caveats | bible `render_path` |
| PD-11 | One `biped_monster` skeleton with mannequin bone names; `root` carries root motion; AnimBP uses **Root Motion from Montages Only**; mesh asset faces +Y, actor faces +X | Skeleton + AnimBP | SKELETON_ANIMATION_STANDARD.md |
| PD-12 | De-light band 0.67-1.5 and BC range 15-245 are warnings, not blockers, during the pilot | Texture QA | `qa_criteria.json` |
| PD-13 | Silhouette match >= 0.85 IoU against approved views is a warning until the check is built | Mesh QA | `qa_criteria.json` |
| PD-14 | Validation-only gates (intake, bible_draft, ref_gapfill, route_select, mesh_source, rig, export) are auto-approved by the pipeline when validation passes. **Your five gates are unchanged** | Gate load | `setup_package.py` |
| PD-15 | Nightly additive backup of about 111 GB (creature pipeline, character pipeline, Rodin models, staging project config + own content, Spark outputs) to the NAS. **Script is ready but not scheduled** | Audit Q5 | BACKUP_PLAN.md |
| PD-16 | Staging stays `X:\UE_Projects\ASOT_YP_Rebuild`, `/Game/ASOT/Creatures/<Slug>/`; creature folders are self-contained so the editor's Migrate tool can move them; who moves them into ASOT stays open | Audit Q6, D8/D19 | |
| PD-17 | Tier E creatures (incl. the Animated Stove) wait as proxies; no text-to-image model is installed | Audit Q8 | |
| PD-18 | When the knowledge base arrives it replaces lore **text** by fact id; a look you already approved is reopened only by you | Audit Q9 | |
| PD-19 | Creatures are cooked into your client build (no download on demand) | Audit Q10 | |
| PD-20 | Until you name your own reject reasons, the gate checklists use the "human" items in `qa_criteria.json` (silhouette, surface detail, materials, scale, facing) | Audit Q12 | `qa_criteria.json` |
| PD-21 | Packages live in `Z:\creatures-monsters\_pipeline\creatures\<slug>\` | D4 | |
