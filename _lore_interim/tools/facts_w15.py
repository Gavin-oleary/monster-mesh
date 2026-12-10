# Curated, paraphrased lore facts for Phase 4 wave 15 (Treant, Cockatrice, Dretch, Imp, Manes, Glabrezu).
# Same shape as facts_w14.py. Each fact: (category, text, source_id, locator). Paraphrased; nothing copied verbatim.
# Wiki raw pages: Z:\creatures-monsters\_lore_interim\wiki_raw\<Page>.json (fetched 2026-12-10 via SAGE, tools/fetch_wiki.sh).
# The third fact of every creature is its scale fact (overrides cite <slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w15\w15_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"treant": {
  "name": "Treant", "index_id": "treant-creature", "wiki": ["Treant"],
  "fluff": [("MM", "Treant"), ("XMM", "Treant")],
  "facts": [
    ("appearance", "A walking tree with a face in its bark, a trunk split into legs and long branches for arms.", "wiki-Treant", "Description"),
    ("appearance", "Wood that looks stone-hard but is full of water-carrying tubes; leafy crown.", "wiki-Treant", "Description"),
    ("scale", "Huge plant; modelled about 18 ft (549 cm) tall (provisional).", "wiki-Treant", "Description (size only)"),
    ("behaviour", "Young treants are restless; old ones stand rooted in long contemplation like ordinary trees.", "wiki-Treant", "Description"),
    ("habitat", "Ancient forests they guard.", "wiki-Treant", "Ecology"),
  ],
  "conflicts": [],
},
"cockatrice": {
  "name": "Cockatrice", "index_id": "cockatrice-creature", "wiki": ["Cockatrice"],
  "fluff": [("MM", "Cockatrice"), ("XMM", "Cockatrice")],
  "facts": [
    ("appearance", "A chicken-like hybrid with bat wings and a scaly lizard tail.", "wiki-Cockatrice", "Description"),
    ("appearance", "Grey wings, yellow beak and feet, golden-brown feathers, yellow-green tail scales.", "wiki-Cockatrice", "Description"),
    ("scale", "Small monstrosity about the size of a large turkey; modelled about 3 ft (91 cm) long (provisional).", "wiki-Cockatrice", "Description (size only)"),
    ("behaviour", "Its bite petrifies; it attacks wildly when threatened.", "5et-fluff-MM", "Cockatrice"),
    ("habitat", "Wild lands and ruins.", "5et-fluff-MM", "Cockatrice"),
  ],
  "conflicts": [],
},
"dretch": {
  "name": "Dretch", "index_id": "dretch-creature", "wiki": ["Dretch"],
  "fluff": [("MM", "Dretch"), ("XMM", "Dretch")],
  "facts": [
    ("appearance", "Squat, round-bodied demon on gaunt limbs; rubbery pale skin with bristles and bulging veins.", "wiki-Dretch", "Description"),
    ("appearance", "Drooping eyes, squashed nose, lop ears and a slack mouth of small fangs; clawed hands.", "wiki-Dretch", "Description"),
    ("scale", "Small fiend; modelled about 4 ft (122 cm) tall (provisional).", "wiki-Dretch", "Description (size only)"),
    ("behaviour", "Lowly demons that fight in mobs and release a fetid cloud.", "5et-fluff-MM", "Dretch"),
    ("habitat", "The Abyss.", "5et-fluff-MM", "Dretch"),
  ],
  "conflicts": [],
},
"imp": {
  "name": "Imp", "index_id": "imp-creature", "wiki": ["Imp"],
  "fluff": [("MM", "Imp"), ("XMM", "Imp")],
  "facts": [
    ("appearance", "A tiny devil, usually dark red, with leathery bat wings and a prehensile tail ending in a stinger.", "wiki-Imp", "Description"),
    ("appearance", "Small twisting white horns and white fangs.", "wiki-Imp", "Description"),
    ("scale", "Tiny fiend; modelled about 2 ft (61 cm) tall (provisional).", "wiki-Imp", "Description (size only)"),
    ("behaviour", "Shapeshifts into animals; serves mortals as a familiar and spy.", "wiki-Imp", "Description"),
    ("habitat", "The Nine Hells, or at a master's side.", "5et-fluff-MM", "Imp"),
  ],
  "conflicts": [],
},
"mane": {
  "name": "Manes", "index_id": "mane-creature", "wiki": ["Manes"],
  "fluff": [("MM", "Manes"), ("XMM", "Manes")],
  "facts": [
    ("appearance", "Pale, bloated, almost hairless demon crawling with maggots.", "wiki-Manes", "Description"),
    ("appearance", "Weeping eyes, jagged teeth and cruel claws.", "wiki-Manes", "Description"),
    ("scale", "Small fiend; modelled about 3 ft (91 cm) tall (provisional).", "wiki-Manes", "Description (size only)"),
    ("behaviour", "Mindless, hateful fodder that attacks any non-demon and forgets any order or weapon.", "wiki-Manes", "Description"),
    ("habitat", "The Abyss, in vast hordes.", "5et-fluff-MM", "Manes"),
  ],
  "conflicts": [],
},
"glabrezu": {
  "name": "Glabrezu", "index_id": "glabrezu-creature", "wiki": ["Glabrezu"],
  "fluff": [("MM", "Glabrezu"), ("XMM", "Glabrezu")],
  "facts": [
    ("appearance", "Broad, muscular demon with two pairs of arms: big pincer arms and small clawed hands from the stomach.", "wiki-Glabrezu", "Description"),
    ("appearance", "Canine head with goat horns and a fanged muzzle; wrinkled russet-to-black skin; purple eyes.", "wiki-Glabrezu", "Description"),
    ("scale", "Large fiend; modelled about 15 ft (457 cm) tall (provisional).", "wiki-Glabrezu", "Description (size only)"),
    ("behaviour", "Cunning tempter that grants wishes to corrupt mortals.", "5et-fluff-MM", "Glabrezu"),
    ("habitat", "The Abyss.", "5et-fluff-MM", "Glabrezu"),
  ],
  "conflicts": [],
},
}
