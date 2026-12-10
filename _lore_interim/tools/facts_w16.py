# Curated, paraphrased lore facts for Phase 4 wave 16 (Aurochs, Bearded devil, Barghest, Blue slaad).
# Same shape as facts_w15.py. Each fact: (category, text, source_id, locator). Paraphrased; nothing copied verbatim.
# Wiki raw pages fetched 2026-12-10 via SAGE (tools/fetch_wiki.sh). Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w16\w16_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"aurochs": {
  "name": "Aurochs", "index_id": "aurochs-creature", "wiki": ["Aurochs"],
  "fluff": [],
  "facts": [
    ("appearance", "A powerful wild bull; the reference shows a shaggy brown hide and long curved horns.", "wiki-Aurochs", "Description"),
    ("appearance", "Heavy shoulders and a thick mane over the neck and chest (reference art).", "wiki-Aurochs", "Description"),
    ("scale", "Large beast; modelled about 10 ft (300 cm) long (provisional).", "wiki-Aurochs", "Description (size only)"),
    ("behaviour", "Ridden as a war mount by some orc tribes.", "wiki-Aurochs", "Description"),
    ("habitat", "Wild grasslands; revered by followers of the orc god Bahgtru.", "wiki-Aurochs", "Description"),
  ],
  "conflicts": [],
},
"barbazu": {
  "name": "Bearded Devil", "index_id": "barbazu-creature", "wiki": ["Bearded_devil"],
  "fluff": [("MM", "Bearded Devil"), ("XMM", "Bearded Devil")],
  "facts": [
    ("appearance", "Muscular, often green-skinned devil with a wiry, maggot-ridden beard, pointed ears and a long tail.", "wiki-Bearded_devil", "Description"),
    ("appearance", "Moist scaly skin, clawed hands and feet; almost always carries a huge saw-toothed glaive.", "wiki-Bearded_devil", "Description"),
    ("scale", "Medium fiend; modelled about 6 ft (183 cm) tall (provisional).", "wiki-Bearded_devil", "Description (size only)"),
    ("behaviour", "Volatile and cruel; attacks at the slightest provocation and can whip itself into a frenzy.", "wiki-Bearded_devil", "Description"),
    ("habitat", "The Nine Hells, as shock troops.", "5et-fluff-MM", "Bearded Devil"),
  ],
  "conflicts": [],
},
"barghest": {
  "name": "Barghest", "index_id": "barghest-creature", "wiki": ["Barghest"],
  "fluff": [],
  "facts": [
    ("appearance", "True form is a goblin-wolf hybrid with monstrous jaws and razor claws.", "wiki-Barghest", "Description"),
    ("appearance", "Skin darkens from yellow through bluish-red to blue with age; eyes glow orange when excited.", "wiki-Barghest", "Description"),
    ("scale", "Large fiend; modelled about 8 ft (244 cm) long (provisional).", "wiki-Barghest", "Description (size only)"),
    ("behaviour", "Shapeshifts into a goblin or a wolf; rules goblinoids through fear.", "wiki-Barghest", "Description"),
    ("habitat", "Among goblin tribes on the Material Plane.", "wiki-Barghest", "Description"),
  ],
  "conflicts": [],
},
"blue-slaad": {
  "name": "Blue Slaad", "index_id": "blue-slaad-creature", "wiki": ["Blue_slaad"],
  "fluff": [("MM", "Blue Slaad"), ("XMM", "Blue Slaad")],
  "facts": [
    ("appearance", "Huge frog-like humanoid with blue hide and long hooked claws.", "5et-fluff-MM", "Blue Slaad"),
    ("appearance", "Hunched, heavy-armed body; the reference shows a mottled blue back.", "wiki-Blue_slaad", "Description"),
    ("scale", "Large aberration; modelled about 8 ft (244 cm) tall (provisional).", "wiki-Blue_slaad", "Description (size only)"),
    ("behaviour", "Savage hunters whose claws can infect victims with chaos phage.", "5et-fluff-MM", "Blue Slaad"),
    ("habitat", "The chaotic plane of Limbo.", "5et-fluff-MM", "Blue Slaad"),
  ],
  "conflicts": [],
},
}
