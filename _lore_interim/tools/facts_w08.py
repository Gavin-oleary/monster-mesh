# Curated, paraphrased lore facts for Phase 4 wave 8 (Chitine, Drider, Scarecrow, Adult red dragon, Adult white dragon, Neh-thalggu).
# Same shape as facts_w03.py. Each fact: (category, text, source_id, locator). Paraphrased; nothing copied verbatim.
# Wiki raw pages: Z:\creatures-monsters\_lore_interim\wiki_raw\<Page>.json (fetched 2026-12-09 via SAGE).
# The third fact of every creature is its scale fact (overrides cite <slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-09"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w08\w08_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"chitine": {
  "name": "Chitine", "index_id": "chitine-creature", "wiki": ["Chitine"],
  "fluff": [],
  "facts": [
    ("appearance", "Small spider-like humanoid with four arms, each with an extra joint, and clawed hands and feet for climbing.", "wiki-Chitine", "Description"),
    ("appearance", "Faceted eyes and mandibles on the face; spins webs from an opening in its belly.", "wiki-Chitine", "Description"),
    ("scale", "About 4 ft (122 cm) tall.", "wiki-Chitine", "Description"),
    ("behaviour", "Climbs walls and fights with several daggers at once; serves the choldrith and Lolth.", "wiki-Chitine", "Description + Society"),
    ("habitat", "Web-filled caverns of the Underdark.", "wiki-Chitine", "Habitats"),
  ],
  "conflicts": [],
},
"drider": {
  "name": "Drider", "index_id": "drider-creature", "wiki": ["Drider"],
  "fluff": [("MM", "Drider"), ("XMM", "Drider")],
  "facts": [
    ("appearance", "Centaur-like: a drow from the waist up joined to the abdomen and eight legs of a giant spider.", "wiki-Drider", "Description"),
    ("appearance", "Dark skin and white hair of a drow; often armoured and carrying a sword or bow.", "5et-fluff-MM", "Drider"),
    ("scale", "Large creature; modelled at 9 ft (274 cm) tall (provisional, no source number).", "wiki-Drider", "Description (size only)"),
    ("behaviour", "Fights with weapons and a poisonous bite; climbs and walks on webs; casts innate drow spells.", "5et-fluff-MM", "Drider"),
    ("habitat", "The Underdark, exiled from drow cities.", "wiki-Drider", "Habitats"),
  ],
  "conflicts": [],
},
"scarecrow": {
  "name": "Scarecrow", "index_id": "scarecrow-creature", "wiki": ["Scarecrow"],
  "fluff": [("MM", "Scarecrow"), ("XMM", "Scarecrow")],
  "facts": [
    ("appearance", "Stuffed sackcloth figure shaped roughly like a person, animated by a bound evil spirit.", "wiki-Scarecrow", "Description"),
    ("appearance", "Ragged clothes, a sack head with a carved face and long clawed fingers.", "5et-fluff-MM", "Scarecrow"),
    ("scale", "Medium construct; modelled at 6 ft (183 cm) tall (provisional).", "wiki-Scarecrow", "Description (size only)"),
    ("behaviour", "Stands motionless until it strikes; its gaze terrifies and its claws slash.", "5et-fluff-MM", "Scarecrow"),
    ("habitat", "Fields and lairs of the hags and witches who make them.", "wiki-Scarecrow", "Description"),
  ],
  "conflicts": [],
},
"red-dragon": {
  "name": "Adult Red Dragon", "index_id": "red-dragon-creature", "wiki": ["Red_dragon"],
  "fluff": [("MM", "Adult Red Dragon"), ("XMM", "Adult Red Dragon")],
  "facts": [
    ("appearance", "Scarlet-scaled chromatic dragon with the widest wingspan of all dragons; scales thicken and darken with age.", "wiki-Red_dragon", "Description"),
    ("appearance", "Swept-back horns and a frilled head; wing trailing edge joins the body behind the hind legs.", "wiki-Red_dragon", "Description"),
    ("scale", "Huge adult; modelled at about 49 ft (1500 cm) nose to tail (provisional).", "wiki-Red_dragon", "Description"),
    ("behaviour", "Arrogant and greedy; breathes fire, attacks with bite, claws and tail.", "5et-fluff-MM", "Adult Red Dragon"),
    ("habitat", "Volcanic mountains and hot peaks.", "5et-fluff-MM", "Adult Red Dragon"),
  ],
  "conflicts": [],
},
"white-dragon": {
  "name": "Adult White Dragon", "index_id": "white-dragon-creature", "wiki": ["White_dragon"],
  "fluff": [("MM", "Adult White Dragon"), ("XMM", "Adult White Dragon")],
  "facts": [
    ("appearance", "Smallest chromatic dragon, white to ice-blue, with a short neck and a spined dewlap under the chin.", "wiki-White_dragon", "Description"),
    ("appearance", "Streamlined head with a high crest; widely spaced barbed toes for ice.", "wiki-White_dragon", "Description"),
    ("scale", "Huge adult; modelled at about 39 ft (1200 cm) nose to tail (provisional).", "wiki-White_dragon", "Description"),
    ("behaviour", "Bestial hunter; breathes freezing cold, climbs ice and swims.", "5et-fluff-MM", "Adult White Dragon"),
    ("habitat", "Arctic mountains, glaciers and frozen seas.", "5et-fluff-MM", "Adult White Dragon"),
  ],
  "conflicts": [],
},
"neh-thalggu": {
  "name": "Neh-thalggu", "index_id": "neh-thalggu-creature", "wiki": ["Neh-thalggu"],
  "fluff": [],
  "facts": [
    ("appearance", "Bloated yellow-orange body on crab-like legs with many short tentacles and four yellow eyes.", "wiki-Neh-thalggu", "Description"),
    ("appearance", "A large toothed maw; lumps on the head hold collected brains.", "wiki-Neh-thalggu", "Description"),
    ("scale", "Juveniles are about 10 ft (300 cm) across; adults larger.", "wiki-Neh-thalggu", "Description"),
    ("behaviour", "Brain collector: hunts sentient creatures to harvest their brains.", "wiki-Neh-thalggu", "Description"),
    ("habitat", "Comes from the Far Realm; lairs in remote ruins.", "wiki-Neh-thalggu", "Description"),
  ],
  "conflicts": [],
},
}
