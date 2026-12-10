# Curated, paraphrased lore facts for Phase 4 wave 7 (Barlgura, Nalfeshnee, Pit fiend, Balor, Stirge, Aboleth, Yochlol).
# Same shape as facts_w03.py. Each fact: (category, text, source_id, locator). Paraphrased; nothing copied verbatim.
# Wiki raw pages: Z:\creatures-monsters\_lore_interim\wiki_raw\<Page>.json (fetched 2026-12-09 via SAGE).
# The third fact of every creature is its scale fact (overrides cite <slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-09"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w07\w07_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"barlgura": {
  "name": "Barlgura", "index_id": "barlgura-creature", "wiki": ["Barlgura"],
  "fluff": [("MM", "Barlgura"), ("XMM", "Barlgura")],
  "facts": [
    ("appearance", "Ape-like demon resembling an orangutan: broad shoulders, long arms, short legs, matted reddish-brown fur over bluish-grey skin.", "wiki-Barlgura", "Description"),
    ("appearance", "Two tusks jut from the jaw; six clawed digits on each hand and foot; red eyes.", "wiki-Barlgura", "Description"),
    ("scale", "Usually stands 5 to 6 ft (modelled at 183 cm), rarely near 8 ft; about 650 lb.", "wiki-Barlgura", "Description"),
    ("behaviour", "Can stand upright but usually shambles on all fours; leaps and pummels with fists; can turn invisible.", "wiki-Barlgura", "Description + Combat"),
    ("habitat", "The Abyss.", "5et-fluff-MM", "Barlgura"),
  ],
  "conflicts": [],
},
"nalfeshnee": {
  "name": "Nalfeshnee", "index_id": "nalfeshnee-creature", "wiki": ["Nalfeshnee"],
  "fluff": [("MM", "Nalfeshnee"), ("XMM", "Nalfeshnee")],
  "facts": [
    ("appearance", "Corpulent bipedal demon mixing boar and ape features, with tusks and glowing red eyes.", "wiki-Nalfeshnee", "Description"),
    ("appearance", "Tiny feathered wings, far too small for its body, that still let it fly.", "wiki-Nalfeshnee", "Description"),
    ("scale", "At least 10 ft and usually over 20 ft (610 cm) tall, about 8,000 lb.", "wiki-Nalfeshnee", "Description"),
    ("behaviour", "Waddles rather than walks; bites and claws; uses a horror nimbus and teleports.", "wiki-Nalfeshnee", "Description + Combat"),
    ("habitat", "The Abyss, where it judges and sorts souls.", "5et-fluff-MM", "Nalfeshnee"),
  ],
  "conflicts": [],
},
"pit-fiend": {
  "name": "Pit Fiend", "index_id": "pit-fiend-creature", "wiki": ["Pit_fiend"],
  "fluff": [("MM", "Pit Fiend"), ("XMM", "Pit Fiend")],
  "facts": [
    ("appearance", "Hulking scaled red humanoid devil with huge bat-like wings it often wraps around itself.", "wiki-Pit_fiend", "Description"),
    ("appearance", "Huge venom-dripping fangs and a prehensile whip-like tail; often carries a mace.", "wiki-Pit_fiend", "Description"),
    ("scale", "About 12 ft (366 cm) tall and 800 lb.", "wiki-Pit_fiend", "Description"),
    ("behaviour", "Commands lesser devils; fights with bite, claws, mace and tail; casts fireballs.", "wiki-Pit_fiend", "Combat"),
    ("habitat", "The Nine Hells.", "5et-fluff-MM", "Pit Fiend"),
  ],
  "conflicts": [],
},
"balor": {
  "name": "Balor", "index_id": "balor-creature", "wiki": ["Balor"],
  "fluff": [("MM", "Balor"), ("XMM", "Balor")],
  "facts": [
    ("appearance", "Imposing humanoid demon with deep red skin wreathed in flames and massive bat-like wings.", "wiki-Balor", "Description"),
    ("appearance", "Fangs and claws; carries a lightning sword and a many-tailed flame whip.", "wiki-Balor", "Description"),
    ("scale", "About 12 ft (366 cm) tall and 4,500 lb.", "wiki-Balor", "Description"),
    ("behaviour", "Pulls foes close with its whip and strikes with its sword; explodes when slain.", "wiki-Balor", "Combat"),
    ("habitat", "The Abyss, as generals of demon hosts.", "5et-fluff-MM", "Balor"),
  ],
  "conflicts": [],
},
"stirge": {
  "name": "Stirge", "index_id": "stirge-creature", "wiki": ["Stirge"],
  "fluff": [("MM", "Stirge"), ("XMM", "Stirge")],
  "facts": [
    ("appearance", "Cross between a bat and a giant mosquito: furry rust-red body, membranous wings, long needle proboscis.", "wiki-Stirge", "Description"),
    ("appearance", "Four eight-jointed legs ending in pincers; yellowish eyes.", "wiki-Stirge", "Description"),
    ("scale", "Body about 1 ft long with a 2 ft (61 cm) wingspan.", "wiki-Stirge", "Description"),
    ("behaviour", "Flies in flocks, latches on with its legs and drains blood until sated.", "wiki-Stirge", "Behavior"),
    ("habitat", "Caves, ruins and swamps; roosts in dark places.", "5et-fluff-MM", "Stirge"),
  ],
  "conflicts": [],
},
"aboleth": {
  "name": "Aboleth", "index_id": "aboleth-creature", "wiki": ["Aboleth"],
  "fluff": [("MM", "Aboleth"), ("XMM", "Aboleth")],
  "facts": [
    ("appearance", "Huge fish-like amphibian, sea-green above and orange-pink below, with three stacked eyes on a triangular head.", "wiki-Aboleth", "Description"),
    ("appearance", "Four long tentacles behind the head and shorter tendrils under it; coated in grey mucus.", "wiki-Aboleth", "Description"),
    ("scale", "Often about 20 ft (610 cm) long and 6,500 lb; ancient ones reach 40 ft.", "wiki-Aboleth", "Description"),
    ("behaviour", "Enslaves minds telepathically; lashes with tentacles whose slime transforms skin.", "wiki-Aboleth", "Combat"),
    ("habitat", "Underground lakes and seas of the Underdark.", "5et-fluff-MM", "Aboleth"),
  ],
  "conflicts": [],
},
"yochlol": {
  "name": "Yochlol", "index_id": "yochlol-creature", "wiki": ["Yochlol"],
  "fluff": [("MM", "Yochlol"), ("XMM", "Yochlol")],
  "facts": [
    ("appearance", "Natural form is a pillar of yellow melting ooze like a living candle, with one scarlet eye.", "wiki-Yochlol", "Description"),
    ("appearance", "Eight writhing tentacles around the body; can also take drow, spider or mist forms.", "wiki-Yochlol", "Description"),
    ("scale", "Natural form 6 to 7 ft (213 cm) tall, about 250 lb.", "wiki-Yochlol", "Description"),
    ("behaviour", "Handmaiden of Lolth; poisons with slam attacks, shapechanges and turns to mist.", "wiki-Yochlol", "Description + Combat"),
    ("habitat", "The Demonweb Pits; sent among the drow.", "5et-fluff-MM", "Yochlol"),
  ],
  "conflicts": [],
},
}
