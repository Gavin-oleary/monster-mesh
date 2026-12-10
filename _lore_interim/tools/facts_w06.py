# Curated, paraphrased lore facts for Phase 4 wave 6 (Cloaker, Guardian naga, Ice troll, Nightmare, Shield guardian, Spectator, Tarrasque, Vrock).
# Same shape as facts_w03.py. Each fact: (category, text, source_id, locator). Paraphrased; nothing copied verbatim.
# Wiki raw pages: Z:\creatures-monsters\_lore_interim\wiki_raw\<Page>.json (fetched 2026-12-09 via SAGE).
# The third fact of every creature is its scale fact (overrides cite <slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-09"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w06\w06_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"cloaker": {
  "name": "Cloaker", "index_id": "cloaker-creature", "wiki": ["Cloaker"],
  "fluff": [("MM", "Cloaker"), ("XMM", "Cloaker")],
  "facts": [
    ("appearance", "At rest it looks like a large dark leather cloak; spread out it resembles a leathery manta ray with a pale underside and eyes.", "wiki-Cloaker", "Description"),
    ("appearance", "Long whip-like tail and two rows of eyes; ivory claws hidden along the cloak edge.", "wiki-Cloaker", "Description"),
    ("scale", "Wingspan about 8 ft; modelled at 8 ft (244 cm) long.", "wiki-Cloaker", "Description"),
    ("behaviour", "Ambush predator that engulfs prey, lashes with its tail and uses a subsonic moan to frighten or weaken.", "wiki-Cloaker", "Combat"),
    ("habitat", "Dark caverns of the Underdark.", "5et-fluff-MM", "Cloaker"),
  ],
  "conflicts": [],
},
"guardian-naga": {
  "name": "Guardian Naga", "index_id": "guardian-naga-creature", "wiki": ["Guardian_naga"],
  "fluff": [("MM", "Guardian Naga"), ("XMM", "Guardian Naga")],
  "facts": [
    ("appearance", "Huge serpent with a human-like face; greenish-gold scales with a silvery triangle pattern down the back.", "wiki-Guardian_naga", "Description"),
    ("appearance", "Frilled hood framing the face; no limbs.", "5et-fluff-MM", "Guardian Naga"),
    ("scale", "Grows up to 20 ft (610 cm) long and up to 500 lb.", "wiki-Guardian_naga", "Description"),
    ("behaviour", "Guards sacred places; spits venom and bites; casts divine spells.", "wiki-Guardian_naga", "Combat"),
    ("habitat", "Temples and holy sites it was set to protect.", "5et-fluff-MM", "Guardian Naga"),
  ],
  "conflicts": [],
},
"ice-troll": {
  "name": "Ice Troll", "index_id": "ice-troll-creature", "wiki": ["Ice_troll"],
  "fluff": [],
  "facts": [
    ("appearance", "Troll with translucent white, frost-rimed skin and long clawed limbs.", "wiki-Ice_troll", "Description"),
    ("appearance", "Lanky, hunched build like other trolls, with icy blue tints.", "wiki-Ice_troll", "Description"),
    ("scale", "About 8 ft (244 cm) tall and around 400 lb.", "wiki-Ice_troll", "Description"),
    ("behaviour", "More cooperative than common trolls; mauls with claws and regenerates unless burned.", "wiki-Ice_troll", "Behavior + Combat"),
    ("habitat", "Frozen northern lands and glaciers.", "wiki-Ice_troll", "Habitats"),
  ],
  "conflicts": [],
},
"nightmare": {
  "name": "Nightmare", "index_id": "nightmare-creature", "wiki": ["Nightmare_creature"],
  "fluff": [("MM", "Nightmare"), ("XMM", "Nightmare")],
  "facts": [
    ("appearance", "Emaciated jet-black horse with a mane, tail and hooves of fire and glowing eyes.", "wiki-Nightmare_creature", "Description"),
    ("appearance", "Fanged mouth; smoke trails behind it.", "wiki-Nightmare_creature", "Description"),
    ("scale", "About 6 ft at the shoulder; modelled at 8 ft (244 cm) nose to tail.", "wiki-Nightmare_creature", "Description"),
    ("behaviour", "Hit-and-run fighter with burning hooves; serves as a steed for fiends.", "wiki-Nightmare_creature", "Combat"),
    ("habitat", "Lower Planes; summoned to the Material Plane as a mount.", "5et-fluff-MM", "Nightmare"),
  ],
  "conflicts": [],
},
"shield-guardian": {
  "name": "Shield Guardian", "index_id": "shield-guardian-creature", "wiki": ["Shield_guardian"],
  "fluff": [("MM", "Shield Guardian"), ("XMM", "Shield Guardian")],
  "facts": [
    ("appearance", "Large construct of wood, stone and metal, a crude armoured stick figure with a blank face.", "wiki-Shield_guardian", "Description"),
    ("appearance", "Heavy fists; a rune-carved body keyed to a matching amulet.", "5et-fluff-MM", "Shield Guardian"),
    ("scale", "About 9 ft (274 cm) tall and over 1,200 lb.", "wiki-Shield_guardian", "Description"),
    ("behaviour", "Protects the amulet wearer, absorbs harm for them and stores one spell.", "wiki-Shield_guardian", "Abilities"),
    ("habitat", "Wherever its amulet holder goes.", "5et-fluff-MM", "Shield Guardian"),
  ],
  "conflicts": [],
},
"spectator": {
  "name": "Spectator", "index_id": "spectator-creature", "wiki": ["Spectator"],
  "fluff": [("MM", "Spectator"), ("XMM", "Spectator")],
  "facts": [
    ("appearance", "Floating spherical body with one large central eye, a toothed mouth and four eyestalks.", "wiki-Spectator", "Description"),
    ("appearance", "Lesser beholder kin; mottled brown and purple hide.", "5et-fluff-MM", "Spectator"),
    ("scale", "Body 3 to 4 ft across, about 250 lb; modelled at 4 ft (122 cm) while hovering.", "wiki-Spectator", "Description"),
    ("behaviour", "Summoned to guard a treasure for up to a century; uses eye rays and reflects spells.", "wiki-Spectator", "Behavior"),
    ("habitat", "The vault or room it was bound to guard.", "5et-fluff-MM", "Spectator"),
  ],
  "conflicts": [],
},
"tarrasque": {
  "name": "Tarrasque", "index_id": "tarrasque-creature", "wiki": ["Tarrasque"],
  "fluff": [("MM", "Tarrasque"), ("XMM", "Tarrasque")],
  "facts": [
    ("appearance", "Colossal scaled reptile on two massive legs with a carapace and spikes along its back and a long tail.", "wiki-Tarrasque", "Description"),
    ("appearance", "Two forward horns on the forehead and a huge toothed maw.", "wiki-Tarrasque", "Description"),
    ("scale", "Gargantuan; modelled at 70 ft (2134 cm) long.", "wiki-Tarrasque", "Description"),
    ("behaviour", "Sleeps for ages, then wakes to devour everything; swallows creatures whole and reflects magic.", "wiki-Tarrasque", "Behavior"),
    ("habitat", "Slumbers deep underground between rampages.", "5et-fluff-MM", "Tarrasque"),
  ],
  "conflicts": [],
},
"vrock": {
  "name": "Vrock", "index_id": "vrock-creature", "wiki": ["Vrock"],
  "fluff": [("MM", "Vrock"), ("XMM", "Vrock")],
  "facts": [
    ("appearance", "Demon like a cross between a vulture and a human, with a long neck and beaked head.", "wiki-Vrock", "Description"),
    ("appearance", "Grey feathered body and broad feathered wings; clawed hands and talons.", "wiki-Vrock", "Description"),
    ("scale", "About 8 ft (244 cm) tall and 500 lb.", "wiki-Vrock", "Description"),
    ("behaviour", "Attacks with beak and talons, releases spores and a stunning screech.", "wiki-Vrock", "Combat"),
    ("habitat", "The Abyss.", "5et-fluff-MM", "Vrock"),
  ],
  "conflicts": [],
},
}
