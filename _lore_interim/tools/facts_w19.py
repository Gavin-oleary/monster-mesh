# Curated, paraphrased lore facts for Phase 4 wave 19 (Deep dragon, Atropal, Bone naga).
# Same shape as facts_w18.py. Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w19\w19_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"deep-dragon": {
  "name": "Adult Deep Dragon", "index_id": "deep-dragon-creature", "wiki": ["Deep_dragon"],
  "fluff": [],
  "facts": [
    ("appearance", "Slender, agile dragon with a snakelike body, narrow wings and thin limbs for crawling through Underdark tunnels.", "wiki-Deep_dragon", "Description"),
    ("appearance", "Smooth scales, amethyst in light and nearly black in the dark; older dragons grow fungus around head and neck.", "wiki-Deep_dragon", "Description"),
    ("scale", "Large dragon (adult); modelled about 30 ft (900 cm) long nose to tail (provisional).", "wiki-Deep_dragon", "Description (size only)"),
    ("behaviour", "Patient, cunning and selfish; prefers to manipulate and bargain rather than risk a fight.", "wiki-Deep_dragon", "Personality"),
    ("habitat", "The Underdark.", "wiki-Deep_dragon", "Description"),
  ],
  "conflicts": [],
},
"atropal": {
  "name": "Atropal", "index_id": "atropal-creature", "wiki": ["Atropal"],
  "fluff": [],
  "facts": [
    ("appearance", "Bloated, grotesque, unfinished undead godling with wet, wrinkled dead skin and an enlarged hairless head.", "wiki-Atropal", "Description"),
    ("appearance", "Skinny arms with tiny clawed hands and useless atrophied legs; it always flies, often trailing an umbilical cord.", "wiki-Atropal", "Description"),
    ("scale", "Huge undead; modelled about 12 ft (366 cm) tall (provisional).", "wiki-Atropal", "Description (size only)"),
    ("behaviour", "Spiteful stillborn godling of death, filled with hatred for the living.", "wiki-Atropal", "Atropal Scions"),
    ("habitat", "Hidden tombs, such as the Tomb of the Nine Gods in Chult.", "wiki-Atropal", "Description"),
  ],
  "conflicts": [],
},
"bone-naga": {
  "name": "Bone Naga", "index_id": "bone-naga-creature", "wiki": ["Bone_naga"],
  "fluff": [],
  "facts": [
    ("appearance", "Skeletal naga with a cold, cruel light in place of eyes.", "wiki-Bone_naga", "Description"),
    ("behaviour", "Loyal to its creator but loathes its servitude; communicates by telepathy.", "wiki-Bone_naga", "Personality"),
    ("scale", "Large undead; modelled about 20 ft (610 cm) long (provisional).", "wiki-Bone_naga", "Description (size only)"),
    ("combat", "Reads minds to find weaknesses, opens with taunts and spells, then bites.", "wiki-Bone_naga", "Combat"),
    ("habitat", "Guards the lairs of the necromancers who made it.", "wiki-Bone_naga", "Personality"),
  ],
  "conflicts": [],
},
}
