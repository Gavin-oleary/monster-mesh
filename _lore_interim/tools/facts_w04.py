# Curated, paraphrased lore facts for Phase 4 wave 4 (Ettercap, Hydra, Winter wolf, Worg, Yeti).
# Same shape as facts_w03.py. Each fact: (category, text, source_id, locator). Paraphrased; nothing copied verbatim.
# Wiki raw pages: Z:\creatures-monsters\_lore_interim\wiki_raw\<Page>.json (fetched 2026-12-09 via SAGE).
# The third fact of every creature is its scale fact (overrides cite <slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-09"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w04\w04_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"ettercap": {
  "name": "Ettercap", "index_id": "ettercap-creature", "wiki": ["Ettercap"],
  "fluff": [("MM", "Ettercap"), ("XMM", "Ettercap")],
  "facts": [
    ("appearance", "Hunched, grey-purple humanoid shape with a swollen pale underbelly.", "wiki-Ettercap", "Description"),
    ("appearance", "Spider-like face with fangs and clustered eyes; hard black chitin claws in place of hands and feet.", "wiki-Ettercap", "Description"),
    ("scale", "An adult stands about 6 ft (183 cm) and weighs around 200 lb.", "wiki-Ettercap", "Description + infobox"),
    ("behaviour", "Cowardly and vicious: prefers to trap foes in sticky webs it spins, then bites with a weakening venom.", "wiki-Ettercap", "Personality + Abilities"),
    ("society", "Solitary; tends giant spiders like livestock or keeps them as loyal pets.", "wiki-Ettercap", "Society"),
  ],
  "conflicts": [],
},
"hydra": {
  "name": "Hydra", "index_id": "hydra-creature", "wiki": ["Hydra"],
  "fluff": [("MM", "Hydra"), ("XMM", "Hydra")],
  "facts": [
    ("appearance", "Huge reptilian body on four legs with many long necks, each ending in a snapping head.", "5et-fluff-MM", "Hydra"),
    ("appearance", "Scaly hide in greens and browns; a heavy tail balances the cluster of necks.", "wiki-Hydra", "infobox art"),
    ("scale", "About 20 ft (610 cm) long and around 4,000 lb.", "wiki-Hydra", "infobox"),
    ("behaviour", "Animal-level intelligence; each severed head grows back as two.", "wiki-Hydra", "Behavior + Combat"),
    ("habitat", "Temperate marshes, also jungles of Chult; nests in a pit beside water lined with sticks and weeds.", "wiki-Hydra", "Ecology + Habitats"),
  ],
  "conflicts": [],
},
"winter-wolf": {
  "name": "Winter Wolf", "index_id": "winter-wolf-creature", "wiki": ["Winter_wolf"],
  "fluff": [("MM", "Winter Wolf"), ("XMM", "Winter Wolf")],
  "facts": [
    ("appearance", "Large wolf with a glistening white or silvery coat.", "wiki-Winter_wolf", "Description"),
    ("appearance", "Eyes silvery or, more often, very pale blue.", "wiki-Winter_wolf", "Description"),
    ("scale", "About 8 ft (244 cm) long, 4.5 ft at the shoulder, around 450 lb.", "wiki-Winter_wolf", "Description + infobox"),
    ("behaviour", "Hides in snow using its fur as camouflage, circles prey and takes turns attacking; breathes gusts of cold and trips foes.", "wiki-Winter_wolf", "Combat"),
    ("society", "Packs of three to five led by the strongest and smartest; cold forests and plains.", "wiki-Winter_wolf", "Society"),
  ],
  "conflicts": [],
},
"worg": {
  "name": "Worg", "index_id": "worg-creature", "wiki": ["Worg"],
  "fluff": [("MM", "Worg"), ("XMM", "Worg")],
  "facts": [
    ("appearance", "Looks like an oversized wolf with a wicked, intelligent gleam in its eyes.", "wiki-Worg", "Description"),
    ("appearance", "Grey or black fur.", "wiki-Worg", "Description"),
    ("scale", "About 3 ft high at the shoulder and 5 ft long; modelled at 7 ft (213 cm) nose to tail (provisional); around 300 lb.", "wiki-Worg", "Description + infobox"),
    ("behaviour", "Hunts like a wolf in packs: stalks for hours, hit-and-run attacks, bites to drag prey down.", "wiki-Worg", "Behavior + Combat"),
    ("society", "Can speak Common and Goblin; often serves goblinoids as mounts.", "wiki-Worg", "Society"),
  ],
  "conflicts": [],
},
"yeti": {
  "name": "Yeti", "index_id": "yeti-creature", "wiki": ["Yeti"],
  "fluff": [("MM", "Yeti"), ("XMM", "Yeti")],
  "facts": [
    ("appearance", "Upright cross between a human and a bear, with heavy white fur that turns brown in short northern summers.", "wiki-Yeti", "Description"),
    ("appearance", "Extra translucent eyelid lets it see through snowstorms; big clawed hands.", "wiki-Yeti", "Description"),
    ("scale", "Stands about 8 ft (244 cm) and weighs around 400 lb.", "wiki-Yeti", "infobox"),
    ("behaviour", "Ambushes from snow or long grass; fights with claws and crushing grip; its gaze can freeze a startled victim.", "wiki-Yeti", "Combat"),
    ("habitat", "Glaciers and high valleys, especially Icewind Dale and the Spine of the World.", "wiki-Yeti", "Habitats"),
  ],
  "conflicts": [],
},
}
