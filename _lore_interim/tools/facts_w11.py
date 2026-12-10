# Curated, paraphrased lore facts for Phase 4 wave 11 (Riding horse, Cloud giant, Stone giant, Grick, Otyugh).
# Same shape as facts_w03.py. Each fact: (category, text, source_id, locator). Paraphrased; nothing copied verbatim.
# Wiki raw pages: Z:\creatures-monsters\_lore_interim\wiki_raw\<Page>.json (fetched 2026-12-10 via SAGE).
# The third fact of every creature is its scale fact (overrides cite <slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w11\w11_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"horse": {
  "name": "Riding Horse", "index_id": "horse-creature", "wiki": ["Horse"],
  "fluff": [],
  "facts": [
    ("appearance", "An ordinary riding horse; the reference shows a brown horse in saddle, saddle cloth and bridle.", "wiki-Horse", "Description"),
    ("appearance", "Horses are bred for different work: light warhorses (coursers), heavy warhorses (destriers), draft and riding horses.", "wiki-Horse", "Description"),
    ("scale", "Large beast; modelled at about 8 ft (244 cm) nose to tail (provisional).", "wiki-Horse", "Description (size only)"),
    ("behaviour", "Mount and pack animal; kicks with its hooves when it must fight.", "wiki-Horse", "Behavior"),
    ("habitat", "Farms, roads and stables throughout Faerun.", "wiki-Horse", "Reputation"),
  ],
  "conflicts": [],
},
"cloud-giant": {
  "name": "Cloud Giant", "index_id": "cloud-giant-creature", "wiki": ["Cloud_giant"],
  "fluff": [("MM", "Cloud Giant"), ("XMM", "Cloud Giant")],
  "facts": [
    ("appearance", "Handsome, well-defined features; skin from milky white to pale sky blue; silvery white or brass hair; iridescent blue eyes.", "wiki-Cloud_giant", "Description"),
    ("appearance", "Dresses in fine cloth and jewellery rather than armour.", "wiki-Cloud_giant", "Description"),
    ("scale", "Huge giant; about 24 ft (732 cm) tall.", "wiki-Cloud_giant", "Description"),
    ("behaviour", "Proud and wealthy; fights with a huge morningstar and hurls rocks.", "5et-fluff-MM", "Cloud Giant"),
    ("habitat", "Mountain peaks and castles in the clouds.", "5et-fluff-MM", "Cloud Giant"),
  ],
  "conflicts": [],
},
"stone-giant": {
  "name": "Stone Giant", "index_id": "stone-giant-creature", "wiki": ["Stone_giant"],
  "fluff": [("MM", "Stone Giant"), ("XMM", "Stone Giant")],
  "facts": [
    ("appearance", "Grey to greyish-brown skin, dark or bluish-grey hair and silver or steel-coloured eyes.", "wiki-Stone_giant", "Description"),
    ("appearance", "Thinner than a fire giant of the same height; clothes the colour of nearby rock.", "wiki-Stone_giant", "Description"),
    ("scale", "Huge giant; about 18 ft (549 cm) tall on average.", "wiki-Stone_giant", "Description"),
    ("behaviour", "Reclusive and artistic; fights with a greatclub and throws boulders.", "5et-fluff-MM", "Stone Giant"),
    ("habitat", "Caves and mountain halls.", "5et-fluff-MM", "Stone Giant"),
  ],
  "conflicts": [],
},
"grick": {
  "name": "Grick", "index_id": "grick-creature", "wiki": ["Grick"],
  "fluff": [("MM", "Grick"), ("XMM", "Grick")],
  "facts": [
    ("appearance", "Worm-like body with a snapping beak ringed by four barbed tentacles and two tiny eyes.", "wiki-Grick", "Description"),
    ("appearance", "Rubbery dark skin (greens to blues) with a pale underbelly.", "wiki-Grick", "Description"),
    ("scale", "Medium monstrosity; about 8 ft (244 cm) long including tentacles.", "wiki-Grick", "Description"),
    ("behaviour", "Always hungry ambusher; strikes with tentacles and beak.", "wiki-Grick", "Behavior"),
    ("habitat", "Caves and rocky underground passages.", "wiki-Grick", "Description"),
  ],
  "conflicts": [],
},
"otyugh": {
  "name": "Otyugh", "index_id": "otyugh-creature", "wiki": ["Otyugh"],
  "fluff": [("MM", "Otyugh"), ("XMM", "Otyugh")],
  "facts": [
    ("appearance", "Bloated oval body on three stumpy elephant-like legs, with a rock-like hide and a gash of a fang-filled mouth.", "wiki-Otyugh", "Description"),
    ("appearance", "Two long thorny tentacles ending in spiked pads; a third stalk on top carries the eyes.", "wiki-Otyugh", "Description"),
    ("scale", "Large aberration; body about 8 ft (244 cm) across.", "wiki-Otyugh", "Description"),
    ("behaviour", "Scavenger that lurks in refuse; grapples with tentacles and bites.", "wiki-Otyugh", "Behavior"),
    ("habitat", "Sewers, middens and dungeon refuse pits.", "5et-fluff-MM", "Otyugh"),
  ],
  "conflicts": [],
},
}
