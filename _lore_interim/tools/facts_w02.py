# Curated, paraphrased lore facts for Phase 4 wave 2 (Fire giant, Adult bronze dragon, Bulette, Displacer beast,
# Manticore, Earth elemental, Flameskull). Same shape as facts.py / facts_w01.py. Each fact: (category, text, source_id, locator).
# Paraphrased; nothing copied verbatim. Wiki raw pages: Z:\creatures-monsters\_lore_interim\wiki_raw\<Page>.json (fetched 2026-12-08 via SAGE).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-08"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w02\w02_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"fire-giant": {
  "name": "Fire Giant", "index_id": "fire-giant-creature", "wiki": ["Fire_giant"],
  "fluff": [("MM", "Fire Giant"), ("XMM", "Fire Giant")],
  "facts": [
    ("appearance", "Very broad, bulky, almost dwarf-like build; coal-black skin, flame-orange or red hair and red eyes.", "wiki-Fire_giant", "Description"),
    ("appearance", "Wears flame-coloured or singed black clothing and armour forged from steel or dragon scales.", "wiki-Fire_giant", "Description"),
    ("appearance", "5.5e: broad frames, skin in rock-like shades, hair like flame.", "5et-fluff-XMM", "Fire Giant"),
    ("scale", "Stands about 18 ft (549 cm); males 18'2\"-19'8\", females 17'5\"-19'0\"; weighs over 7,000 lb.", "wiki-Fire_giant", "Description + infobox"),
    ("behaviour", "Opens a fight by hurling rocks heated in fire or lava, then closes in with large, often flame-enchanted swords.", "wiki-Fire_giant", "Combat"),
    ("behaviour", "Disciplined, trained soldiers and shrewd tacticians rather than wild brutes; prize bravery above all.", "5et-fluff-MM", "Martial Experts"),
    ("habitat", "Fortress-forges in and around volcanoes, lava flows, magma caverns and mountain depths.", "5et-fluff-MM", "Fire Forged"),
    ("society", "Feudal lords who make conquered humanoids serfs and miners; the greatest smiths and engineers among giants.", "5et-fluff-MM", "Feudal Lords + Skilled Artisans"),
    ("society", "Small family groups (huslyder) under a king or queen; speak Giant/Jotunild and Common.", "wiki-Fire_giant", "Society"),
    ("uses", "Iron or dragonskin boots covered with fur or leather against caltrops.", "wiki-Fire_giant", "Combat"),
    ("history", "Descended from Masud, a child of Annam All-Father, who ruled the southern volcanoes of Ostoria.", "wiki-Fire_giant", "History"),
  ],
  "conflicts": [],
},
"bronze-dragon": {
  "name": "Adult Bronze Dragon", "index_id": "bronze-dragon-creature", "wiki": ["Bronze_dragon"],
  "fluff": [("MM", "Adult Bronze Dragon"), ("XMM", "Adult Bronze Dragon")],
  "facts": [
    ("appearance", "Reflective bronze scales; wings often tipped with green; a large frill runs down the upper neck.", "wiki-Bronze_dragon", "Description"),
    ("appearance", "Ribbed, fluted head crest with curving horns, spines on jaw and chin; webbed feet and smooth scales for swimming.", "5et-fluff-MM", "Bronze Dragon"),
    ("appearance", "Pupils fade with age until the eyes look like glowing green orbs; wyrmlings are yellow tinged green.", "5et-fluff-MM", "Bronze Dragon"),
    ("scale", "Adult is Huge in 5e (Ancient is Gargantuan). No length is given in the sources; ASOT uses a provisional 1,500 cm nose-to-tail.", "wiki-Bronze_dragon", "infobox"),
    ("behaviour", "Breathes a line of lightning or a repulsion cone; can change shape into animals or humanoids.", "wiki-Bronze_dragon", "Abilities"),
    ("behaviour", "Opposes tyranny and joins armies fighting for a just cause; often helps humans in disguise.", "5et-fluff-MM", "War Machines"),
    ("habitat", "Coastal caves with underwater entrances; may rebuild a wrecked ship inside the lair as a vault or nest.", "5et-fluff-MM", "A Bronze Dragon's Lair"),
    ("ecology", "Eats fish and aquatic plants; swallows stones and coins as gizzard stones.", "wiki-Bronze_dragon", "Diet"),
    ("society", "The most social dragons; mate for life and often swim and play in groups.", "wiki-Bronze_dragon", "Society"),
    ("history", "Ansur, an adult bronze, slumbered beneath Wyrm's Rock in Baldur's Gate.", "wiki-Bronze_dragon", "Notable Bronze Dragons"),
  ],
  "conflicts": [],
},
"bulette": {
  "name": "Bulette", "index_id": "bulette-creature", "wiki": ["Bulette"],
  "fluff": [("MM", "Bulette"), ("XMM", "Bulette")],
  "facts": [
    ("appearance", "Body covered in thick layered plates; bullet- or shark-shaped head with a huge mouth; stumpy powerful legs.", "wiki-Bulette", "Description"),
    ("appearance", "Blue-brown armour at head and rear, grey-blue to blue-green between; yellow eyes with blue-green pupils.", "wiki-Bulette", "Description"),
    ("scale", "About 9 ft (274 cm) tall and 12 ft (366 cm) long.", "wiki-Bulette", "infobox"),
    ("behaviour", "Tunnels through earth with its claws, senses vibrations and erupts jaws-first under prey.", "5et-fluff-MM", "Underground Hunters"),
    ("behaviour", "Fears nothing and attacks regardless of numbers; treats anything that moves as food.", "5et-fluff-MM", "intro + Wandering Monster"),
    ("habitat", "Temperate hills and plains; roams a hunting range up to thirty miles wide and has no lair.", "5et-fluff-MM", "Wandering Monster"),
    ("ecology", "Swallows prey whole with gear; loves halfling flesh and dislikes dwarves and elves.", "wiki-Bulette", "Diet"),
    ("history", "Sages suspect a mad wizard crossed snapping turtles and armadillos with demon ichor.", "5et-fluff-MM", "Arcane Creation"),
    ("variants", "Dire bulette (much larger) and gohlbrorn (smaller, smarter).", "wiki-Bulette", "Varieties"),
  ],
  "conflicts": [],
},
"displacer-beast": {
  "name": "Displacer Beast", "index_id": "displacer-beast-creature", "wiki": ["Displacer_beast"],
  "fluff": [("MM", "Displacer Beast"), ("XMM", "Displacer Beast")],
  "facts": [
    ("appearance", "Sleek, sometimes gaunt, six-legged panther with blue-black fur and two shoulder tentacles ending in spiky pads.", "5et-fluff-MM", "intro"),
    ("appearance", "Emerald-green eyes that glow with malice, even after death.", "wiki-Displacer_beast", "Description"),
    ("scale", "About 9 ft (274 cm) long and 500 lb; females 8-9 ft; tentacles about 5 ft; pack lords up to 20 ft.", "wiki-Displacer_beast", "Description"),
    ("behaviour", "Bends light so it appears 1-3 ft from where it really is.", "wiki-Displacer_beast", "Abilities"),
    ("behaviour", "Kills for sport as well as food; hunts alone or in prides that set ambushes.", "5et-fluff-MM", "Love of the Kill"),
    ("habitat", "Dense forests, hills and mountains; also the Feywild and Shadowfell.", "5et-fluff-XMM", "Displacer Beast"),
    ("history", "Bred by the Unseelie Court to hunt; escaped and were driven to the Material Plane. Blood enemies of blink dogs.", "5et-fluff-MM", "Unseelie Origins"),
    ("variants", "Pack lord (larger, smarter) and umbral displacer beast (Plane of Shadow).", "wiki-Displacer_beast", "Description"),
  ],
  "conflicts": [],
},
"manticore": {
  "name": "Manticore", "index_id": "manticore-creature", "wiki": ["Manticore"],
  "fluff": [("MM", "Manticore"), ("XMM", "Manticore")],
  "facts": [
    ("appearance", "Lion's body, dragon-like leathery wings, a vaguely humanoid head with a bristling mane down the back.", "5et-fluff-MM", "intro"),
    ("appearance", "Long tail ending in a cluster of spikes it can launch; mouth with rows of shark-like teeth.", "wiki-Manticore", "Description"),
    ("scale", "About 10 ft (305 cm) long and 1,000 lb.", "wiki-Manticore", "infobox"),
    ("behaviour", "Opens with a volley of tail spikes, then lands to claw and bite; stays aloft when outnumbered.", "5et-fluff-MM", "Evil Predators"),
    ("behaviour", "Talks, taunts and bargains with prey; craves human flesh.", "5et-fluff-XMM", "Manticore"),
    ("habitat", "Prefers warm mountains, caves and marshes; lairs in dismal caves.", "wiki-Manticore", "Lairs + Habitats"),
    ("society", "Serves wicked masters as aerial support; rivals chimeras, griffons, perytons and wyverns; fears dragons.", "5et-fluff-MM", "Monstrous Relationships"),
  ],
  "conflicts": [],
},
"earth-elemental": {
  "name": "Earth Elemental", "index_id": "earth-elemental-creature", "wiki": ["Earth_elemental"],
  "fluff": [("MM", "Earth Elemental"), ("XMM", "Earth Elemental")],
  "facts": [
    ("appearance", "Plods like a walking hill; vaguely humanoid with club-like arms of jagged stone and a head of dirt and stone.", "5et-fluff-MM", "Elementals"),
    ("appearance", "Bodies set with chunks of metal, gems, crystals, striations or living plants; each is distinct.", "5et-fluff-XMM", "Earth Elemental"),
    ("scale", "Large in 5e; the wiki gives 4-40 ft across all sizes. ASOT uses a provisional 366 cm height for the Large form.", "wiki-Earth_elemental", "infobox"),
    ("behaviour", "Glides through unworked earth and stone like liquid; tremorsense pinpoints foes on the ground.", "5et-fluff-MM", "Elementals"),
    ("behaviour", "Slams foes with brute strength; a living siege weapon against stone and earth.", "wiki-Earth_elemental", "Combat"),
    ("habitat", "Elemental Plane of Earth; on the Material Plane where conjured or near fault lines and magic ore.", "5et-fluff-XMM", "Earth Elemental"),
    ("history", "The Soul of Frostsilver haunts the Frostsilver Mines near Waterdeep.", "wiki-Earth_elemental", "History"),
  ],
  "conflicts": [],
},
"flameskull": {
  "name": "Flameskull", "index_id": "flameskull-creature", "wiki": ["Flameskull"],
  "fluff": [("MM", "Flameskull"), ("XMM", "Flameskull")],
  "facts": [
    ("appearance", "A floating human skull, jaw included, wreathed in blazing green flame; emerald lights in the eye sockets.", "wiki-Flameskull", "Description"),
    ("appearance", "Some are inscribed with runes; flame colour varies and flares when angry.", "5et-fluff-XMM", "Flameskull"),
    ("scale", "Tiny; about 1 ft (30 cm) long.", "wiki-Flameskull", "infobox"),
    ("behaviour", "Fires rays from its eye sockets and casts the spells it knew in life; laughs madly.", "5et-fluff-MM", "intro + Wreathed in Flame"),
    ("behaviour", "Flies swiftly and silently; reforms after being shattered unless treated with holy water or dispel magic.", "5et-fluff-MM", "Eldritch Rejuvenation"),
    ("uses", "Guards a hoard, chamber or person for its creator, following orders to the letter.", "5et-fluff-MM", "Eternally Bound"),
    ("history", "Nine early priests of Mystra became flameskulls: the Circle of Skulls of Waterdeep.", "wiki-Flameskull", "Creation"),
  ],
  "conflicts": [],
},
}
