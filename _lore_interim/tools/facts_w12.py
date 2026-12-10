# Curated, paraphrased lore facts for Phase 4 wave 12 (Merrow, Shambling mound, Animated armor, Kruthik, Elephant).
# Same shape as facts_w11.py. Each fact: (category, text, source_id, locator). Paraphrased; nothing copied verbatim.
# Wiki raw pages: Z:\creatures-monsters\_lore_interim\wiki_raw\<Page>.json (fetched 2026-12-10 via SAGE, tools/fetch_wiki.sh).
# The third fact of every creature is its scale fact (overrides cite <slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w12\w12_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"merrow": {
  "name": "Merrow", "index_id": "merrow-creature", "wiki": ["Merrow"],
  "fluff": [("MM", "Merrow"), ("XMM", "Merrow")],
  "facts": [
    ("appearance", "A monstrous, merfolk-like creature from the Abyss: humanoid upper body with claws and a fanged maw over a long fish tail.", "wiki-Merrow", "Intro"),
    ("appearance", "Usually carries a barbed harpoon on a line.", "wiki-Merrow", "Combat"),
    ("scale", "Large monstrosity; modelled about 10 ft (300 cm) long including the tail (provisional).", "wiki-Merrow", "Intro (size only)"),
    ("behaviour", "Fights with harpoon, claws and bite; sent by Demogorgon to terrorise coastal waters.", "wiki-Merrow", "Society/Combat"),
    ("habitat", "Undersea caves marked with corpses tied to kelp.", "wiki-Merrow", "Society"),
  ],
  "conflicts": [],
},
"shambling-mound": {
  "name": "Shambling Mound", "index_id": "shambling-mound-creature", "wiki": ["Shambling_mound"],
  "fluff": [("MM", "Shambling Mound"), ("XMM", "Shambling Mound")],
  "facts": [
    ("appearance", "A moving, roughly man-shaped heap of rotting vegetation.", "wiki-Shambling_mound", "Description"),
    ("appearance", "Reference shows a hunched mass of leaves and vines with thick vine legs.", "5et-fluff-MM", "Shambling Mound"),
    ("scale", "Large plant; modelled about 8 ft (244 cm) tall (provisional).", "wiki-Shambling_mound", "Description (size only)"),
    ("behaviour", "Slow ambusher that engulfs prey; lightning makes it stronger.", "5et-fluff-MM", "Shambling Mound"),
    ("habitat", "Temperate marshes and swamps, sometimes sewers.", "wiki-Shambling_mound", "Habitats"),
  ],
  "conflicts": [],
},
"animated-armor": {
  "name": "Animated Armor", "index_id": "animated-armor-creature", "wiki": ["Animated_armor"],
  "fluff": [("MM", "Animated Armor"), ("XMM", "Animated Armor")],
  "facts": [
    ("appearance", "An empty suit of plate armour moved by magic.", "wiki-Animated_armor", "Intro"),
    ("appearance", "Can stand still indefinitely and pass for armour on display.", "wiki-Animated_armor", "Behavior"),
    ("scale", "Medium construct; human-sized, about 6 ft (183 cm) tall.", "wiki-Animated_armor", "Intro (size only)"),
    ("behaviour", "Attacks directly with weapons or slams; no complex tactics.", "wiki-Animated_armor", "Combat"),
    ("habitat", "Guards strongholds, temples and tombs.", "wiki-Animated_armor", "History"),
  ],
  "conflicts": [],
},
"kruthik": {
  "name": "Adult Kruthik", "index_id": "kruthik-creature", "wiki": ["Kruthik"],
  "fluff": [],
  "facts": [
    ("appearance", "Vaguely dog-like reptile covered in silvery chitin plates; reptilian head mostly serrated mandibles.", "wiki-Kruthik", "Description"),
    ("appearance", "Six limbs of bone and chitin; front and rear limbs end in long scythes.", "wiki-Kruthik", "Description"),
    ("scale", "Medium monstrosity (adult); modelled about 5 ft (152 cm) long (provisional).", "wiki-Kruthik", "Description (size only)"),
    ("behaviour", "Hunts in packs; adults throw toxic spikes before closing to melee.", "wiki-Kruthik", "Combat"),
    ("habitat", "Burrowed hives with hatcheries, defended fiercely.", "wiki-Kruthik", "Behavior"),
  ],
  "conflicts": [],
},
"elephant": {
  "name": "Elephant", "index_id": "elephant-creature", "wiki": ["Elephant"],
  "fluff": [("MM", "Elephant"), ("XMM", "Elephant")],
  "facts": [
    ("appearance", "Large grey-brown beast with ivory tusks and a trunk.", "wiki-Elephant", "Description"),
    ("appearance", "Varieties range from larger wild elephants to smaller trainable ones; mammoths are cousins.", "wiki-Elephant", "Varieties"),
    ("scale", "Huge beast; modelled about 18 ft (550 cm) long trunk to tail (provisional).", "wiki-Elephant", "Description (size only)"),
    ("behaviour", "Charges and tramples when it attacks; lives alone or in herds of six to thirty.", "wiki-Elephant", "Behavior/Combat"),
    ("habitat", "Warm grasslands and jungles; used as mounts and beasts of burden.", "wiki-Elephant", "Varieties"),
  ],
  "conflicts": [],
},
}
