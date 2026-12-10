# Curated, paraphrased lore facts for Phase 4 wave 17 (Amnizu, Canoloth, Arcanaloth, Braxat).
# Same shape as facts_w16.py. Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w17\w17_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"amnizu": {
  "name": "Amnizu", "index_id": "amnizu-creature", "wiki": ["Amnizu"],
  "fluff": [],
  "facts": [
    ("appearance", "Green, gruesome devil with a squat body, stubby limbs and black, silver-trimmed leathery wings.", "wiki-Amnizu", "Description"),
    ("appearance", "Large elongated bald head with piggy eyes and a pug nose; the reference shows ornate robes and a staff.", "wiki-Amnizu", "Description"),
    ("scale", "Medium fiend; modelled about 6 ft (183 cm) tall (provisional).", "wiki-Amnizu", "Description (size only)"),
    ("behaviour", "Ruthless, aloof devil officers who scheme constantly for advancement.", "wiki-Amnizu", "Personality"),
    ("habitat", "The Nine Hells, especially the layer of Stygia.", "wiki-Amnizu", "Personality"),
  ],
  "conflicts": [],
},
"canoloth": {
  "name": "Canoloth", "index_id": "canoloth-creature", "wiki": ["Canoloth"],
  "fluff": [],
  "facts": [
    ("appearance", "Eyeless, hulking dog-like yugoloth between mastiff and bulldog, with insect-like chitin plates.", "wiki-Canoloth", "Description"),
    ("appearance", "Two rows of teeth and a thick, barbed, slimy tongue lolling from the maw.", "wiki-Canoloth", "Description"),
    ("scale", "Large fiend; modelled about 10 ft (300 cm) long (provisional).", "wiki-Canoloth", "Description (size only)"),
    ("behaviour", "Loyal, lazy guard beasts that hunt by smell and sound.", "wiki-Canoloth", "Personality"),
    ("habitat", "Serves other yugoloths on the Lower Planes.", "wiki-Canoloth", "Personality"),
  ],
  "conflicts": [],
},
"arcanaloth": {
  "name": "Arcanaloth", "index_id": "arcanaloth-creature", "wiki": ["Arcanaloth"],
  "fluff": [("MM", "Arcanaloth"), ("XMM", "Arcanaloth")],
  "facts": [
    ("appearance", "Humanoid body with the head of a fanged jackal and a pair of ivory horns.", "wiki-Arcanaloth", "Description"),
    ("appearance", "Well groomed, in immaculate robes, often with a disgruntled expression.", "wiki-Arcanaloth", "Description"),
    ("scale", "Medium fiend; modelled about 6 ft (183 cm) tall (provisional).", "wiki-Arcanaloth", "Description (size only)"),
    ("behaviour", "Scholarly, mercenary negotiators and spellcasters.", "wiki-Arcanaloth", "Description"),
    ("habitat", "The Lower Planes and wherever contracts take them.", "5et-fluff-MM", "Arcanaloth"),
  ],
  "conflicts": [],
},
"braxat": {
  "name": "Braxat", "index_id": "braxat-creature", "wiki": ["Braxat"],
  "fluff": [],
  "facts": [
    ("appearance", "Huge armour-plated humanoid giant with spiked hide and a reptilian tail.", "wiki-Braxat", "Description"),
    ("appearance", "The reference shows it wielding a spiked club.", "wiki-Braxat", "Description"),
    ("scale", "Huge giant; modelled about 10 ft (305 cm) tall (provisional).", "wiki-Braxat", "Description (size only)"),
    ("behaviour", "Psionic predator that breathes a cloud of poison.", "wiki-Braxat", "Description"),
    ("habitat", "Wild wastes; spread across worlds via spelljamming.", "wiki-Braxat", "Description"),
  ],
  "conflicts": [],
},
}
