# Curated, paraphrased lore facts for Phase 4 wave 5 (Frost giant, Wolf, Purple worm, Beholder, Iron golem, Clay golem, Hezrou).
# Same shape as facts_w03.py. Each fact: (category, text, source_id, locator). Paraphrased; nothing copied verbatim.
# Wiki raw pages: Z:\creatures-monsters\_lore_interim\wiki_raw\<Page>.json (fetched 2026-12-09 via SAGE).
# The third fact of every creature is its scale fact (overrides cite <slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-09"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w05\w05_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"frost-giant": {
  "name": "Frost Giant", "index_id": "frost-giant-creature", "wiki": ["Frost_giant"],
  "fluff": [("MM", "Frost Giant"), ("XMM", "Frost Giant")],
  "facts": [
    ("appearance", "Huge true giant with skin and hair in shades of blue and white; long beards often crusted with frost.", "wiki-Frost_giant", "Description"),
    ("appearance", "Wears furs and crude iron armour and horned helms; carries greataxes or battleaxes.", "wiki-Frost_giant", "Description + Combat"),
    ("scale", "Stands about 21 ft (640 cm) and weighs around 8,000 lb.", "wiki-Frost_giant", "Description + infobox"),
    ("behaviour", "Ambushes from snowy heights, hurls boulders first, then closes in with axes; values strength and battle prowess.", "wiki-Frost_giant", "Combat + Personality"),
    ("habitat", "Cold mountains, glaciers and frozen northlands.", "5et-fluff-MM", "Frost Giant"),
  ],
  "conflicts": [],
},
"wolf": {
  "name": "Wolf", "index_id": "wolf-creature", "wiki": ["Wolf"],
  "fluff": [("MM", "Wolf"), ("XMM", "Wolf")],
  "facts": [
    ("appearance", "Lean canine predator with a thick grey coat, long muzzle, upright ears and bushy tail.", "5et-fluff-MM", "Wolf"),
    ("appearance", "Coat colour varies from grey to brown and white; the chosen art shows a pale grey wolf.", "wiki-Wolf", "infobox art"),
    ("scale", "Medium beast; modelled at 5 ft (152 cm) nose to tail (provisional, no source number).", "wiki-Wolf", "infobox (size only)"),
    ("behaviour", "Hunts in packs, using keen hearing and smell; knocks prey prone with its bite.", "5et-fluff-MM", "Wolf"),
    ("habitat", "Forests, hills, grasslands and mountains across the Realms.", "wiki-Wolf", "Habitats"),
  ],
  "conflicts": [],
},
"purple-worm": {
  "name": "Purple Worm", "index_id": "purple-worm-creature", "wiki": ["Purple_worm"],
  "fluff": [("MM", "Purple Worm"), ("XMM", "Purple Worm")],
  "facts": [
    ("appearance", "Enormous worm armoured in dark purple chitin plates; a toothed maw at one end and a venomous stinger at the other.", "wiki-Purple_worm", "Description"),
    ("appearance", "Moves by compressing and stretching its segmented body; bursts out of the ground to attack.", "wiki-Purple_worm", "Description + Behavior"),
    ("scale", "80-150 ft long and 5-9 ft thick; in a fight it coils into a mass about 20 ft (610 cm) wide, the coiled pose modelled here.", "wiki-Purple_worm", "Description + Combat"),
    ("behaviour", "Animal intelligence; homes in on loud noise underground; swallows prey whole and stings with its tail.", "wiki-Purple_worm", "Behavior + Combat"),
    ("habitat", "Burrows through rock, carving many of the Underdark's tunnels.", "wiki-Purple_worm", "Habitats"),
  ],
  "conflicts": [],
},
"beholder": {
  "name": "Beholder", "index_id": "beholder-creature", "wiki": ["Beholder"],
  "fluff": [("MM", "Beholder"), ("XMM", "Beholder")],
  "facts": [
    ("appearance", "Floating spherical body with one large central eye and ten smaller eyes on stalks.", "wiki-Beholder", "Description"),
    ("appearance", "A huge gaping maw full of teeth beneath the central eye.", "wiki-Beholder", "Description"),
    ("scale", "Body about 8 ft (244 cm) across.", "wiki-Beholder", "infobox"),
    ("behaviour", "Xenophobic, greedy and quick to attack; fires magical rays from its eyestalks, central eye projects an anti-magic cone.", "wiki-Beholder", "Personality + Combat"),
    ("habitat", "Lairs in caverns and the Underdark, often carved by its own disintegration rays.", "5et-fluff-MM", "Beholder"),
  ],
  "conflicts": [],
},
"iron-golem": {
  "name": "Iron Golem", "index_id": "iron-golem-creature", "wiki": ["Iron_golem"],
  "fluff": [("MM", "Iron Golem"), ("XMM", "Iron Golem")],
  "facts": [
    ("appearance", "Bipedal construct of iron shaped like an armoured guardian, smoother than a stone golem.", "wiki-Iron_golem", "Description"),
    ("appearance", "Often carries a sword built into its body.", "wiki-Iron_golem", "Combat"),
    ("scale", "About 12 ft (366 cm) tall and 5,000 lb.", "wiki-Iron_golem", "Description"),
    ("behaviour", "Obeys its maker absolutely; stands dormant when idle; fights with brute strength and breathes poison gas.", "wiki-Iron_golem", "Behavior + Combat"),
    ("habitat", "Found wherever its maker set it on guard.", "wiki-Iron_golem", "Ecology"),
  ],
  "conflicts": [],
},
"clay-golem": {
  "name": "Clay Golem", "index_id": "clay-golem-creature", "wiki": ["Clay_golem"],
  "fluff": [("MM", "Clay Golem"), ("XMM", "Clay Golem")],
  "facts": [
    ("appearance", "Lumpy humanoid sculpted entirely from clay, usually unclothed apart from a hip garment.", "wiki-Clay_golem", "Description"),
    ("appearance", "Heavy fists, crude face; the chosen 5e art is a hunched figure in ochre clay.", "5et-fluff-MM", "Clay Golem"),
    ("scale", "About 8 ft (244 cm) tall and 600 lb.", "wiki-Clay_golem", "Description"),
    ("behaviour", "Walks slowly and clumsily; emotionless and obedient, strikes with its fists; may go berserk in a long fight.", "wiki-Clay_golem", "Behavior + Combat"),
    ("habitat", "Guards whatever its maker valued, sometimes for centuries.", "wiki-Clay_golem", "Behavior"),
  ],
  "conflicts": [],
},
"hezrou": {
  "name": "Hezrou", "index_id": "hezrou-creature", "wiki": ["Hezrou"],
  "fluff": [("MM", "Hezrou"), ("XMM", "Hezrou")],
  "facts": [
    ("appearance", "Demon like a hulking humanoid toad, with arms and clawed hands instead of forelegs.", "wiki-Hezrou", "Description"),
    ("appearance", "Wide maw of blunt crushing teeth; a row of long spikes down the back.", "wiki-Hezrou", "Description"),
    ("scale", "Stands about 8 ft (244 cm) and weighs around 750 lb.", "wiki-Hezrou", "Description"),
    ("behaviour", "Moves on two feet or on all fours but always fights upright; drives dretch mobs forward; gives off a sickening stench.", "wiki-Hezrou", "Description + Combat"),
    ("habitat", "The Abyss, serving stronger demons.", "wiki-Hezrou", "Personality"),
  ],
  "conflicts": [],
},
}
