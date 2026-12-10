# Curated, paraphrased lore facts for Phase 4 wave 20 (Gorgon, Peryton, Time dragon, Quadrone).
# Same shape as facts_w19.py. Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w20\w20_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"gorgon": {
  "name": "Gorgon", "index_id": "gorgon-creature", "wiki": ["Gorgon"],
  "fluff": [],
  "facts": [
    ("appearance", "Large bull covered in dusky metallic scales.", "wiki-Gorgon", "Intro"),
    ("behaviour", "Animal intelligence; attacks intruders on sight and cannot be domesticated.", "wiki-Gorgon", "Behavior"),
    ("scale", "Large monstrosity; modelled about 10 ft (300 cm) long (provisional).", "wiki-Gorgon", "Intro (size only)"),
    ("combat", "Tramples or gores, or breathes a cone of green vapour that turns foes to stone.", "wiki-Gorgon", "Behavior"),
    ("habitat", "Wild lands; cannot swim.", "wiki-Gorgon", "Behavior"),
  ],
  "conflicts": [],
},
"peryton": {
  "name": "Peryton", "index_id": "peryton-creature", "wiki": ["Peryton"],
  "fluff": [],
  "facts": [
    ("appearance", "Giant-eagle body with dark green feathers and a deer-shaped head bearing steel-hard black antlers.", "wiki-Peryton", "Description"),
    ("appearance", "Jagged fangs, razor talons and glowing orange-red eyes.", "wiki-Peryton", "Description"),
    ("scale", "Medium monstrosity; body about 7 ft (213 cm) long and 5 ft tall; modelled 200 cm long (provisional).", "wiki-Peryton", "Description"),
    ("behaviour", "Hunts humanoids, diving from above with antlers and talons.", "wiki-Peryton", "Description"),
    ("habitat", "Mountain heights and cliffs.", "wiki-Peryton", "Description"),
  ],
  "conflicts": [],
},
"time-dragon": {
  "name": "Adult Time Dragon", "index_id": "time-dragon-creature", "wiki": ["Time_dragon"],
  "fluff": [],
  "facts": [
    ("appearance", "Smooth, ridgeless dragon with close silvery scales, a long spike behind the head and a forked tail tip.", "wiki-Time_dragon", "Description"),
    ("appearance", "Hourglass-shaped triangular wings; with age the scales darken and an hourglass mask and black stripes appear.", "wiki-Time_dragon", "Description"),
    ("scale", "Huge dragon (adult); modelled about 40 ft (1200 cm) long (provisional).", "wiki-Time_dragon", "Description (size only)"),
    ("behaviour", "Epoch dragons concerned with the flow of time.", "wiki-Time_dragon", "Description"),
    ("habitat", "Outside normal time; rarely seen on the Material Plane.", "wiki-Time_dragon", "Description"),
  ],
  "conflicts": [],
},
"quadrone": {
  "name": "Quadrone", "index_id": "quadrone-creature", "wiki": ["Quadrone"],
  "fluff": [],
  "facts": [
    ("appearance", "Cube-shaped modron with wings, two arms and two legs; older versions have a second pair of arms instead of wings.", "wiki-Quadrone", "Description"),
    ("behaviour", "Obeys the modron hierarchy absolutely; rogue quadrones are hunted down.", "wiki-Quadrone", "Personality"),
    ("scale", "Medium construct; modelled about 4 ft (122 cm) tall (provisional).", "wiki-Quadrone", "Description (size only)"),
    ("combat", "Sensory organs on all six faces grant truesight; fights with fists and bows.", "wiki-Quadrone", "Biology"),
    ("habitat", "Mechanus.", "wiki-Quadrone", "Description"),
  ],
  "conflicts": [],
},
}
