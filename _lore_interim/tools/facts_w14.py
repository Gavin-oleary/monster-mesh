# Curated, paraphrased lore facts for Phase 4 wave 14 (Gnoll, Meenlock, Redcap, Azer).
# Same shape as facts_w13.py. Each fact: (category, text, source_id, locator). Paraphrased; nothing copied verbatim.
# Wiki raw pages: Z:\creatures-monsters\_lore_interim\wiki_raw\<Page>.json (fetched 2026-12-10 via SAGE, tools/fetch_wiki.sh).
# The third fact of every creature is its scale fact (overrides cite <slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w14\w14_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"gnoll": {
  "name": "Gnoll", "index_id": "gnoll-creature", "wiki": ["Gnoll"],
  "fluff": [("MM", "Gnoll")],
  "facts": [
    ("appearance", "Tall, lean hyena-headed humanoid with greenish-grey skin under brown, often spotted fur.", "wiki-Gnoll", "Description"),
    ("appearance", "A coarse yellowish to reddish-grey mane that bristles when angry.", "wiki-Gnoll", "Description"),
    ("scale", "Very tall for a Medium creature; modelled about 7 ft (213 cm) tall (provisional).", "wiki-Gnoll", "Description (size only)"),
    ("behaviour", "Quick, ferocious raiders that hunt in packs.", "wiki-Gnoll", "Description"),
    ("habitat", "Roams wild lands in war bands.", "wiki-Gnoll", "Society"),
  ],
  "conflicts": [],
},
"meenlock": {
  "name": "Meenlock", "index_id": "meenlock-creature", "wiki": ["Meenlock"],
  "fluff": [],
  "facts": [
    ("appearance", "Hunched, deformed fey whose long claws drag on the ground; shaggy spine-like hair over a sore-covered hide.", "wiki-Meenlock", "Description"),
    ("appearance", "Pale hairless head with flat nose, small toothy mouth and yellow insect-like eyes.", "wiki-Meenlock", "Description"),
    ("scale", "Small fey, stooped; modelled about 3 ft (91 cm) tall (provisional).", "wiki-Meenlock", "Description (size only)"),
    ("behaviour", "Avoids open fights; stalks and torments victims one at a time, speaking telepathically.", "wiki-Meenlock", "Personality/Combat"),
    ("habitat", "Small broods in hidden underground lairs with disguised entrances.", "wiki-Meenlock", "Personality"),
  ],
  "conflicts": [],
},
"redcap": {
  "name": "Redcap", "index_id": "redcap-creature", "wiki": ["Redcap"],
  "fluff": [],
  "facts": [
    ("appearance", "Wizened, hunch-backed little man with leathery skin and a grin of sharp protruding teeth.", "wiki-Redcap", "Description"),
    ("appearance", "Wears heavy iron boots and a pointed red cap kept soaked in blood; carries a sickle-like blade in the reference.", "wiki-Redcap", "Description"),
    ("scale", "Small fey; modelled about 3 ft (91 cm) tall (provisional).", "wiki-Redcap", "Description (size only)"),
    ("behaviour", "Murderous; charges head-on, its iron boots making it loud and clumsy except in the rush to kill.", "wiki-Redcap", "Personality"),
    ("habitat", "Must re-soak its cap in fresh blood every few days or vanish.", "wiki-Redcap", "Abilities"),
  ],
  "conflicts": [],
},
"azer": {
  "name": "Azer", "index_id": "azer-creature", "wiki": ["Azer"],
  "fluff": [("MM", "Azer")],
  "facts": [
    ("appearance", "Dwarf-like with brass-coloured skin; hair and beard made of fire.", "wiki-Azer", "Description"),
    ("appearance", "Wears kilts or aprons of beaten brass, bronze or copper.", "wiki-Azer", "Description"),
    ("scale", "Medium elemental, dwarf-sized; modelled about 4 ft (122 cm) tall (provisional).", "wiki-Azer", "Description (size only)"),
    ("behaviour", "Body heat burns anything in reach; fights with broad javelins and mallet-like weapons.", "wiki-Azer", "Description/Combat"),
    ("habitat", "Bronze fortresses on the Elemental Plane of Fire; at war with efreet.", "wiki-Azer", "Society"),
  ],
  "conflicts": [],
},
}
