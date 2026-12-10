# Curated, paraphrased lore facts for Phase 4 wave 9 (Adult black dragon, Adult green dragon, Flesh golem, Darkmantle, Ochre jelly).
# Same shape as facts_w03.py. Each fact: (category, text, source_id, locator). Paraphrased; nothing copied verbatim.
# Wiki raw pages: Z:\creatures-monsters\_lore_interim\wiki_raw\<Page>.json (fetched 2026-12-09 via SAGE).
# The third fact of every creature is its scale fact (overrides cite <slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-09"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w09\w09_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"black-dragon": {
  "name": "Adult Black Dragon", "index_id": "black-dragon-creature", "wiki": ["Black_dragon"],
  "fluff": [("MM", "Adult Black Dragon"), ("XMM", "Adult Black Dragon")],
  "facts": [
    ("appearance", "Slender, wiry chromatic dragon; horns grow from the sides of the head, curl round and point forward.", "wiki-Black_dragon", "Description"),
    ("appearance", "A large frill on the upper neck; skull-like face as the scales around the horns thin with age.", "wiki-Black_dragon", "Description"),
    ("scale", "Huge adult; modelled at about 39 ft (1200 cm) nose to tail (provisional; the oldest reach 85 ft).", "wiki-Black_dragon", "Description"),
    ("behaviour", "Cruel ambush hunter; breathes a line of acid, swims well and attacks with bite, claws and tail.", "5et-fluff-MM", "Adult Black Dragon"),
    ("habitat", "Swamps, fens and flooded ruins.", "5et-fluff-MM", "Adult Black Dragon"),
  ],
  "conflicts": [],
},
"green-dragon": {
  "name": "Adult Green Dragon", "index_id": "green-dragon-creature", "wiki": ["Green_dragon"],
  "fluff": [("MM", "Adult Green Dragon"), ("XMM", "Adult Green Dragon")],
  "facts": [
    ("appearance", "A large wavy crest runs from the nose along the whole length of the body and can fold flat.", "wiki-Green_dragon", "Description"),
    ("appearance", "Long neck and tail on a compact body; long, slender forked tongue; flexible scales.", "wiki-Green_dragon", "Description"),
    ("scale", "Huge adult; modelled at about 39 ft (1200 cm) nose to tail (provisional).", "wiki-Green_dragon", "Description"),
    ("behaviour", "Deceitful schemer; breathes poison gas and attacks with bite, claws and tail.", "5et-fluff-MM", "Adult Green Dragon"),
    ("habitat", "Old forests.", "5et-fluff-MM", "Adult Green Dragon"),
  ],
  "conflicts": [],
},
"flesh-golem": {
  "name": "Flesh Golem", "index_id": "flesh-golem-creature", "wiki": ["Flesh_golem"],
  "fluff": [("MM", "Flesh Golem"), ("XMM", "Flesh Golem")],
  "facts": [
    ("appearance", "Humanoid stitched and bolted together from the body parts of several corpses.", "wiki-Flesh_golem", "Description"),
    ("appearance", "Usually wears only tattered trousers and carries no weapons; moves stiffly.", "wiki-Flesh_golem", "Description"),
    ("scale", "About 8 ft (244 cm) tall.", "wiki-Flesh_golem", "Description"),
    ("behaviour", "Slams with its fists; may go berserk; lightning heals it and fire makes it falter.", "5et-fluff-MM", "Flesh Golem"),
    ("habitat", "Laboratories and lairs of the necromancers and wizards who build them.", "wiki-Flesh_golem", "Creation"),
  ],
  "conflicts": [],
},
"darkmantle": {
  "name": "Darkmantle", "index_id": "darkmantle-creature", "wiki": ["Darkmantle"],
  "fluff": [("MM", "Darkmantle"), ("XMM", "Darkmantle")],
  "facts": [
    ("appearance", "Squid- or octopus-like, with limestone-coloured skin and a web of skin between the tentacles.", "wiki-Darkmantle", "Description"),
    ("appearance", "Stony dorsal shell; toothed tentacles round a lamprey-like mouth; hangs like a stalactite.", "wiki-Darkmantle", "Description"),
    ("scale", "Small creature; modelled at about 3 ft (91 cm) tall when hanging (provisional).", "wiki-Darkmantle", "Description (size only)"),
    ("behaviour", "Drops from the ceiling onto prey, wraps it and creates magical darkness.", "5et-fluff-MM", "Darkmantle"),
    ("habitat", "Cave ceilings of the Underdark.", "wiki-Darkmantle", "Description"),
  ],
  "conflicts": [],
},
"ochre-jelly": {
  "name": "Ochre Jelly", "index_id": "ochre-jelly-creature", "wiki": ["Ochre_jelly"],
  "fluff": [("MM", "Ochre Jelly"), ("XMM", "Ochre Jelly")],
  "facts": [
    ("appearance", "A giant dark yellow amoeba-like ooze.", "wiki-Ochre_jelly", "Description"),
    ("appearance", "Thin spreading mass that pushes out pseudopods and squeezes through narrow gaps.", "wiki-Ochre_jelly", "Description"),
    ("scale", "Large ooze; modelled at about 10 ft (300 cm) across (provisional; mature jellies reach 15 ft).", "wiki-Ochre_jelly", "Description"),
    ("behaviour", "Creeps along floors, walls and ceilings; strikes with acidic pseudopods and splits when cut.", "wiki-Ochre_jelly", "Combat + Ecology"),
    ("habitat", "Dungeons and caves.", "wiki-Ochre_jelly", "Habitats"),
  ],
  "conflicts": [],
},
}
