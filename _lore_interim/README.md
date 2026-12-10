---
format: asot.creature_lore_interim_readme
schema_version: 0.1.0
generated: 2026-12-06
---
# Interim lore for the pilot creatures (stopgap for D6)

Lore for Troll, Hook horror, Griffon, Guard drake and Animated Stove, gathered from two sources Gavin approved on 2026-12-06 as a stopgap until his knowledge base is ready. **Every fact is `provisional_lore`**, paraphrased (not copied), and carries its source, locator and, for wiki facts, the books the wiki itself cites for that section. The knowledge base can replace facts by id (`troll.lore.07`) or by category without touching the rest of the bible.

## Files
- `<slug>.lore.json`: machine record, format `asot.creature_lore_interim` 0.1.0. Facts by category (appearance, scale, behaviour, habitat, ecology, society, variants, uses, history), conflicts, coverage, gaps, the statblock pins, and the source list with file sha256 or wiki revid.
- `<slug>.lore.md`: readable version of the same.
- `index.json`: fact and conflict counts per creature.
- `tools/`: `build_lore.py`, `facts.py` (the curated facts), `cites.py` (wiki section to book citations), `flat.py` (5etools entry flattener), `scale.py` (coverage check over all 1,501 models).
- `wiki_raw/`: the wiki API responses used (wikitext + revid), also on Z:\creatures-monsters\_lore_interim\wiki_raw.

## Coverage per creature
| Creature | Facts | 5etools | Wiki | Conflicts | Empty categories |
|---|---|---|---|---|---|
| Troll | 20 | MM 4, XMM 5 | 11 | 3 | uses |
| Hook horror | 18 | MM 4, XMM 4 | 10 | 3 (1 decided) | history |
| Griffon | 17 | MM 5, XMM 3 | 9 | 2 | none |
| Guard drake | 10 | MPMM 4 (HotDQ has no fluff) | 6 | 3 | uses, history |
| Animated Stove | 8 | WDMM fluff 1 line + WDMM adventure text 4 | 3 (type-level Animated object page) | 1 | society, uses, history |

Scale (height, weight, wingspan) came from the wiki for Troll (9 ft, 500 lb), Hook horror (9 ft, 400 lb) and Griffon (8 ft long, 25 ft wingspan, 500 lb). Guard drake and Animated Stove have no figures, so they fall back to the 5e size-category default.

## Conflicts (noted; decided ones marked)
- Hook horror clan led by the eldest **female** (5e MM) vs eldest **male** (Dragon #131, 1e era).
- Hook horror plumage: **decided 2026-12-06 (Gavin): build both** as look variants of one race, `bare` (5e chitin) and `feathered` (crest + red hook feathers). Standing rule for other edition look conflicts: model them as physical-expression variants, not separate creatures.
- Troll: usually hunts alone (5.5e) vs clans of 3-12 with a matriarch (older editions).
- Griffon climate: XMM adds arctic and coastal; the 1e-era wiki infobox says temperate/subtropical.
- Creature type drifts by edition for troll, hook horror and griffon (the pinned 5e statblocks win for stats).

## Caveats
- 5etools fluff was taken from the current 5etools-src main branch on 2026-12-06 and pinned by sha256. The statblocks are pinned to the Dnd-Engine snapshot of 2025-11-12, so the two could drift slightly.
- The container cannot reach fandom.com; wiki pages were fetched from SAGE (WSL) through the MediaWiki API at about one request a second.
- No Forgotten Realms page exists for the Animated Stove; it is a unique placed encounter (WDMM Level 14, Arcturiadoom, room 19a).
- Wiki text is CC BY-SA and 5etools text is WotC's; both are paraphrased here for private, non-commercial ASOT use.
- The master index lists Griffon's creature_type as `unknown`; both pinned statblocks say monstrosity.

## Does this scale to all 1,501 creature models?
Mostly yes. Checked with `tools/scale.py` against the master index (exact name + statblock source match, no alias map yet):
- 5etools fluff exists for **1,197 (80%)**; substantive (400+ chars) for **987 (66%)**. Median fluff length 746 characters.
- A paired wiki page exists for **962 (64%)**.
- Both sources: 616. At least one: **1,333 (89%)**. Neither: **168 (11%)**, mostly unique or adventure-only creatures like the stove, which need adventure text or the knowledge base.

What automates: fetching fluff (one download of 98 files), fetching wiki pages from SAGE (about 16 minutes for 962 pages), section-to-citation mapping, provenance, and the JSON/md output. What was manual here: writing the paraphrased facts and spotting conflicts. At scale that step needs an LLM pass per creature (for example on the Spark) using a fixed prompt and the category list, followed by spot checks. Adventure-text search (as done for the stove) handles part of the 168.
