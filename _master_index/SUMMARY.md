---
format: asot.creature_master_index.summary
schema_version: 1.0.0
generated: 2026-12-05
source_root: Z:\creatures-monsters
---
# Master creature index: readiness for 3D generation

One row per model in `FR_Creature_Model_List_2026-11-19.xlsx` (Models sheet): **1,693 rows** (1,501 creature models, 96 named individuals, 52 NPC archetypes, 44 race bodies). Built read-only; no image or manifest was changed. Rebuild with `python3 build_master_index.py` from this folder.

## Files
- `creature_master_index.csv`: flat table, first line carries format + schema_version. Key = `index_id` (model + pipeline; model names repeat across pipelines).
- `creature_master_index.json`: same rows plus a `provenance` object per row naming the source of each field group, and the tier rules.
- `tier_counts.csv`: tier x pipeline.
- `build_master_index.py`: the rules, so thresholds can be changed and re-run.

## Readiness tiers (image readiness for TRELLIS / Pixal3D)
"Usable" = a **kept** image in the folder manifest, present on disk, short side >= 512 px. "Hi-res" = short side >= 768 px. Thresholds are guesses tuned to the tools wanting a clean subject at >= 512 px; nothing here looked at image content.

| Tier | Rule | Meaning | Creature models | All rows |
|---|---|---|---|---|
| A | >= 3 usable AND >= 2 usable share one labelled edition | Can generate now; enough consistent refs to pick a canon look and try multi-view | **121** | 149 |
| B | >= 1 hi-res OR >= 2 usable | Can generate now from one good image (single-view); needs gap-fill views | **499** | 529 |
| C | Has kept/review images, below B | Only small images (<512 px): upscale or gap-fill before 3D | **192** | 197 |
| D | No local images, but the wiki page lists some | Scraper never pulled them: scrape, then re-tier | **114** | 226 |
| E | No images locally or on the wiki | Needs bible text -> concept art from scratch | **575** | 592 |

So **620 of 1,501 creature models (41%) have enough reference to start generating now**, and they cover 1,216 of 2,224 creature statblocks (55%). Named individuals, archetypes and race bodies were never scraped (all D/E except 63 named rows whose model is a species folder; those images are species-level, not the individual).

## Other columns that matter
- **Stats:** all 1,501 creature models have >= 1 statblock (`statblocks`, `stat_sources`, CR, from the xlsx built off the 5etools bestiary). Actual stat values were **not** re-read: D:\AI\Dnd-Engine is not connected to this thread.
- **Size:** 719 creature models have no wiki size; take it from the statblock when the bible is built.
- **Creature type:** mode of `Engine type` in the Statblock pairing sheet; 193 models unclassified.
- **Fab base:** `fab_base_guess` is a name-pattern guess against the 2026-12-05 Fab index (256 specific matches, e.g. Ogre/giants -> Titan, chromatic dragons -> DwarvenCitadel dragon, Horse, Troll, Zombie). Otherwise a type-level note; 465 creature models have no base at all. Unverified until thumbnails are rendered.
- `in_wdmm`: Dungeon of the Mad Mage models (74: 15 A, 16 B, 6 C, 17 D, 20 E).

## Biggest gaps
1. **No turnarounds anywhere.** Only 3 creature models have an image whose filename suggests a side/back/turnaround view. Every A/B creature still needs gap-fill views before multi-view generation; tier A means "enough to choose a look", not "has views".
2. **575 creature models (tier E) have no image at all**, mostly the 539 with no FR wiki page (5etools-only and newer-book creatures: Aerosaur, Hellion, Abhorrent Overlord, Aegisaur...). These need the bible-first path.
3. **114 creature models + ~110 named/NPC/race rows are tier D**: the wiki has art the scraper skipped (umbrella pages, character pages). Cheapest win: one more scrape pass.
4. **Mixed styles:** 91 of 121 tier-A creatures span several editions; a canon edition must be picked per creature (5e is the top edition for 91 of them).
5. **High-use creatures still below B:** Spirit (10 statblocks), Rat, Sphinx (7), Guard drake, Spore servant (6), Hag (5), Cat, Champion, Deer, Ixitxachitl, Nimblewright, Sea zombie, Snake, Star spawn, Stone colossus (4).
6. **Ready refs but no Fab base:** 140 A/B creature models, led by Faerie dragon, Gnoll, Dinosaur, Griffon, Helmed horror, Modron, Animated object, Gray ooze, Hook horror, Basilisk, Behir. These are the best image-to-3D candidates, since nothing on disk can be kitbashed.
7. **Clean, single-subject art is rare by filename:** only 53 creatures have an image whose name looks like a Monster Manual page or miniature photo. Subject isolation (background removal / crop) is a required step for most refs. (Guess; filenames only.)
8. **22 kept images are listed in manifests but missing on disk** (see `kept_missing_on_disk`; likely the case-rename collisions in `_case_renames.csv`).

## Not verified (guesses)
Edition labels are blank for half the kept images, so the edition-consistency test undercounts tier A. View/clean/scene counts come from filename keywords. Fab matches are names only. Image quality, subject count and background were not inspected.
