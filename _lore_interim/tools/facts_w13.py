# Curated, paraphrased lore facts for Phase 4 wave 13 (Helmed horror, Homunculus, Remorhaz).
# Same shape as facts_w11.py. Each fact: (category, text, source_id, locator). Paraphrased; nothing copied verbatim.
# Wiki raw pages: Z:\creatures-monsters\_lore_interim\wiki_raw\<Page>.json (fetched 2026-12-10 via SAGE, tools/fetch_wiki.sh).
# The third fact of every creature is its scale fact (overrides cite <slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w13\w13_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"helmed-horror": {
  "name": "Helmed Horror", "index_id": "helmed-horror-creature", "wiki": ["Helmed_horror"],
  "fluff": [("MM", "Helmed Horror"), ("XMM", "Helmed Horror")],
  "facts": [
    ("appearance", "An empty suit of plate armour with magical light flickering between the joints; visor nearly always down.", "wiki-Helmed_horror", "Description"),
    ("appearance", "Often carries a greatsword or blade and shield; reference shows spiked black-and-red plate.", "wiki-Helmed_horror", "Description"),
    ("scale", "Medium construct; modelled about 6 ft (183 cm) tall (provisional).", "wiki-Helmed_horror", "Description (size only)"),
    ("behaviour", "Fights intelligently, can fly and imbue its weapon with elemental power; follows its commands relentlessly.", "wiki-Helmed_horror", "Abilities/Combat"),
    ("habitat", "Guards specific places, often outliving its creator.", "wiki-Helmed_horror", "Society"),
  ],
  "conflicts": [],
},
"homunculus": {
  "name": "Homunculus", "index_id": "homunculus-creature", "wiki": ["Homunculus"],
  "fluff": [("MM", "Homunculus"), ("XMM", "Homunculus")],
  "facts": [
    ("appearance", "A tiny winged construct with leathery bat-like wings, big ears and a long tail.", "5et-fluff-MM", "Homunculus"),
    ("appearance", "Body sculpted from clay, ash and mandrake root.", "wiki-Homunculus", "Creation"),
    ("scale", "Tiny construct, about squirrel-sized; modelled about 1.5 ft (46 cm) tall (provisional).", "wiki-Homunculus", "Description"),
    ("behaviour", "Loyal telepathic spy for its creator; bites with a sleep-inducing poison.", "wiki-Homunculus", "Abilities/Combat"),
    ("habitat", "Wizards' and artificers' workshops.", "wiki-Homunculus", "Ecology"),
  ],
  "conflicts": [],
},
"remorhaz": {
  "name": "Remorhaz", "index_id": "remorhaz-creature", "wiki": ["Remorhaz"],
  "fluff": [("MM", "Remorhaz"), ("XMM", "Remorhaz")],
  "facts": [
    ("appearance", "Ice-blue, many-legged insect-like body with flightless leathery wing fins and dagger teeth.", "wiki-Remorhaz", "Description"),
    ("appearance", "Its back glows red-hot with inner fire.", "wiki-Remorhaz", "Description"),
    ("scale", "Huge monstrosity; modelled about 35 ft (1067 cm) long (provisional).", "wiki-Remorhaz", "Description (size only)"),
    ("behaviour", "Bursts from snow or ice to ambush; bites and swallows prey whole.", "wiki-Remorhaz", "Combat"),
    ("habitat", "Arctic wastes; sometimes kept as guardians by frost giants.", "wiki-Remorhaz", "Ecology"),
  ],
  "conflicts": [],
},
}
