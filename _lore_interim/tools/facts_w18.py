# Curated, paraphrased lore facts for Phase 4 wave 18 (IotR miniature photos).
# Same shape as facts_w17.py. Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w18\w18_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"dimetrodon": {
  "name": "Dimetrodon", "index_id": "dimetrodon-creature", "wiki": ["Dimetrodon"],
  "fluff": [],
  "facts": [
    ("appearance", "Alligator-like reptile with a tall neural-spine sail running the length of its back.", "wiki-Dimetrodon", "Description"),
    ("behaviour", "Hunts in shallows and on shores like a crocodile and suns itself on rocks; highly territorial.", "wiki-Dimetrodon", "Behavior"),
    ("scale", "Medium beast; modelled about 10 ft (300 cm) long nose to tail (provisional).", "wiki-Dimetrodon", "Description (size only)"),
    ("combat", "Attacks with powerful jaws rather than claws.", "wiki-Dimetrodon", "Combat"),
    ("habitat", "Dinosaur lands such as the jungles of Chult.", "wiki-Dimetrodon", "Habitats"),
  ],
  "conflicts": [],
},
"giant-crab": {
  "name": "Giant Crab", "index_id": "giant-crab-creature", "wiki": ["Giant_crab"],
  "fluff": [],
  "facts": [
    ("appearance", "Large chitinous shell in reds, browns or greys; some have eyes on stalks.", "wiki-Giant_crab", "Description"),
    ("behaviour", "Amphibious; lives equally well on land and in water.", "wiki-Giant_crab", "Biology"),
    ("scale", "Medium beast; modelled about 4 ft (120 cm) across the shell and legs (provisional).", "wiki-Giant_crab", "Description (size only)"),
    ("combat", "Sneaks up on prey, then seizes and dismembers it with large pincers.", "wiki-Giant_crab", "Combat"),
    ("habitat", "Coasts and beaches, where females bury eggs in the sand.", "wiki-Giant_crab", "Biology"),
  ],
  "conflicts": [],
},
"giant-sea-horse": {
  "name": "Giant Sea Horse", "index_id": "giant-sea-horse-creature", "wiki": ["Giant_sea_horse"],
  "fluff": [],
  "facts": [
    ("appearance", "Large, flamboyantly coloured sea horse with a long body and curled tail.", "wiki-Giant_sea_horse", "Description"),
    ("behaviour", "Shy herbivore that avoids surface dwellers; favoured mount of sea elves and tritons.", "wiki-Giant_sea_horse", "Behavior"),
    ("scale", "Large beast; modelled about 10 ft (300 cm) long (provisional).", "wiki-Giant_sea_horse", "Description (size only)"),
    ("combat", "Defends itself by headbutting; trained ones also strike with the tail.", "wiki-Giant_sea_horse", "Combat"),
    ("habitat", "Most oceans except the coldest, e.g. around the Moonshae Isles.", "wiki-Giant_sea_horse", "Habitats"),
  ],
  "conflicts": [],
},
"giant-venomous-snake": {
  "name": "Giant Venomous Snake", "index_id": "giant-venomous-snake-creature", "wiki": ["Giant_poisonous_snake"],
  "fluff": [],
  "facts": [
    ("appearance", "Larger, deadlier version of an ordinary venomous snake, as long as or longer than a human.", "wiki-Giant_poisonous_snake", "Intro"),
    ("behaviour", "Roams in groups of up to six, biting with venom and swallowing prey whole.", "wiki-Giant_poisonous_snake", "Behavior"),
    ("scale", "Medium beast; modelled about 10 ft (300 cm) long (provisional).", "wiki-Giant_poisonous_snake", "Intro (size only)"),
    ("combat", "Injects venom through hollow fangs; some species also constrict small creatures.", "wiki-Giant_poisonous_snake", "Behavior"),
    ("habitat", "Warm jungles and wilds across Faerun.", "wiki-Giant_poisonous_snake", "Habitat"),
  ],
  "conflicts": [],
},
"hellwasp": {
  "name": "Hellwasp", "index_id": "hellwasp-creature", "wiki": ["Hellwasp"],
  "fluff": [],
  "facts": [
    ("appearance", "Large insect with a tough carapace, sword-like talons on its legs and a big stinger; thin metallic wings that drone.", "wiki-Hellwasp", "Description"),
    ("behaviour", "Aggressive, ruthless hive fiends, unswervingly loyal to their queen; telepathic.", "wiki-Hellwasp", "Personality"),
    ("scale", "Large fiend; modelled about 8 ft (240 cm) long (provisional).", "wiki-Hellwasp", "Description (size only)"),
    ("combat", "Fights deftly in the air with talons; the sting injects a fiery paralytic poison. Slow on land.", "wiki-Hellwasp", "Abilities"),
    ("habitat", "Hives in the Nine Hells.", "wiki-Hellwasp", "Description"),
  ],
  "conflicts": [],
},
"kelubar": {
  "name": "Kelubar Demodand", "index_id": "kelubar-creature", "wiki": ["Kelubar"],
  "fluff": [],
  "facts": [
    ("appearance", "Squat, very broad humanoid with thick lower body, huge hands, a wide oval head and bat-like wings.", "wiki-Kelubar", "Description"),
    ("appearance", "Knobbed black leathery skin glistening with noxious pale green slime.", "wiki-Kelubar", "Description"),
    ("scale", "Large fiend; modelled about 7 ft (213 cm) tall (provisional).", "wiki-Kelubar", "Description (size only)"),
    ("behaviour", "Sedentary bullies that prefer parley and send lesser demodands to fight for them.", "wiki-Kelubar", "Personality"),
    ("habitat", "Carceri.", "wiki-Kelubar", "Personality"),
  ],
  "conflicts": [],
},
"awakened-tree": {
  "name": "Awakened Tree", "index_id": "awakened-tree-creature", "wiki": ["Awakened_tree"],
  "fluff": [],
  "facts": [
    ("appearance", "An ordinary tree of its kind given intelligence, usually by the awaken spell; motionless it looks like any tree.", "wiki-Awakened_tree", "Abilities"),
    ("behaviour", "Speaks the language of its creator.", "wiki-Awakened_tree", "Abilities"),
    ("scale", "Huge plant; modelled about 20 ft (600 cm) tall (provisional).", "wiki-Awakened_tree", "Abilities (size only)"),
    ("combat", "Slams foes; resists bludgeoning and piercing, vulnerable to fire.", "wiki-Awakened_tree", "Combat"),
    ("habitat", "Gardens and wilds tended by druids or other casters.", "wiki-Awakened_tree", "History"),
  ],
  "conflicts": [],
},
"monodrone": {
  "name": "Monodrone", "index_id": "monodrone-creature", "wiki": ["Monodrone"],
  "fluff": [],
  "facts": [
    ("appearance", "Simple spherical construct with one eye, two mechanical arms, two legs and small working wings.", "wiki-Monodrone", "Description"),
    ("behaviour", "Barely intelligent; can do one task at a time and obeys the modron hierarchy absolutely.", "wiki-Monodrone", "Personality"),
    ("scale", "Medium construct; modelled about 3 ft (91 cm) tall (provisional).", "wiki-Monodrone", "Description (size only)"),
    ("combat", "Competent with weapons such as a dagger or javelin.", "wiki-Monodrone", "Combat"),
    ("habitat", "Mechanus.", "wiki-Monodrone", "Description"),
  ],
  "conflicts": [],
},
}
