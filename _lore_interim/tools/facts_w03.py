# Curated, paraphrased lore facts for Phase 4 wave 3 (Owlbear, Basilisk, Umber hulk, Gargoyle, Rust monster, Hill giant,
# Stone golem, Giant spider). Same shape as facts_w02.py. Each fact: (category, text, source_id, locator).
# Paraphrased; nothing copied verbatim. Wiki raw pages: Z:\creatures-monsters\_lore_interim\wiki_raw\<Page>.json (fetched 2026-12-09 via SAGE).
# The third fact of every creature is its scale fact (overrides cite <slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-09"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w03\w03_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"owlbear": {
  "name": "Owlbear", "index_id": "owlbear-creature", "wiki": ["Owlbear"],
  "fluff": [("MM", "Owlbear"), ("XMM", "Owlbear")],
  "facts": [
    ("appearance", "Bear body under a shaggy coat of bristly fur and feathers, yellowish brown to brownish black; feathers dominate around the head.", "wiki-Owlbear", "Description"),
    ("appearance", "Owl head with big round red-rimmed eyes and a hooked or serrated beak in yellow to dull ivory; heavy talon-like claws.", "wiki-Owlbear", "Description"),
    ("scale", "A grown male stands about 8 ft (244 cm) and weighs 1,300-1,500 lb; males are a little larger and darker than females.", "wiki-Owlbear", "Description + infobox"),
    ("behaviour", "Fights with claws and beak: grabs prey, crushes it in a bear hug and tears at it with the beak; screeches when wounded.", "wiki-Owlbear", "Combat"),
    ("behaviour", "Extremely aggressive, attacks almost anything that moves; poor tree climber because of its weight.", "wiki-Owlbear", "Behavior + Combat"),
    ("habitat", "Temperate forests; lairs in tangled woods, shallow caves, hollow trees and ruins littered with bones.", "wiki-Owlbear", "Ecology"),
  ],
  "conflicts": [],
},
"basilisk": {
  "name": "Basilisk", "index_id": "basilisk-creature", "wiki": ["Basilisk"],
  "fluff": [("MM", "Basilisk"), ("XMM", "Basilisk")],
  "facts": [
    ("appearance", "Eight-legged reptile that crawls low; dark grey to dark orange, commonly dull brown with a yellowish underbelly.", "wiki-Basilisk", "Description"),
    ("appearance", "A single row of bony spines along the back, sometimes a curved nose horn; eyes glow pale green.", "wiki-Basilisk", "Description"),
    ("scale", "About 6 ft long plus a 5-7 ft tail (about 366 cm in all); weighs around 300 lb.", "wiki-Basilisk", "Description + infobox"),
    ("behaviour", "Slow metabolism: sluggish and clumsy, relies on its petrifying gaze and waits in its den for prey.", "wiki-Basilisk", "Behavior"),
    ("habitat", "Burrows and caves almost anywhere, including the Underdark; dens marked by 'statues' of petrified victims.", "wiki-Basilisk", "Ecology"),
  ],
  "conflicts": [("leg count", [("Eight legs.", "wiki-Basilisk"), ("The chosen 5e art shows six visible legs.", "5et-fluff-MM")],
                 {"status": "decided", "by": "Claude (provisional)", "date": "2026-12-09",
                  "decision": "Model follows the chosen 5e art; family many_legged handles any leg count."})],
},
"umber-hulk": {
  "name": "Umber Hulk", "index_id": "umber-hulk-creature", "wiki": ["Umber_hulk"],
  "fluff": [("MM", "Umber Hulk"), ("XMM", "Umber Hulk")],
  "facts": [
    ("appearance", "Looks like a cross between a gorilla and a beetle; bulky body covered in chitin plates.", "wiki-Umber_hulk", "Description"),
    ("appearance", "Huge pair of mandibles (about 8 in each) over a mouth of rows of triangular teeth; compound eyes on the sides of the head plus small ape-like eyes.", "wiki-Umber_hulk", "Description"),
    ("scale", "Stands 8-9 ft tall (about 259 cm) and weighs 800-1,750 lb.", "wiki-Umber_hulk", "Description"),
    ("behaviour", "Burrows through rock and ambushes from tunnels near corridors; its gaze confuses those who meet it.", "wiki-Umber_hulk", "Combat"),
    ("behaviour", "Smarter than it lets on; mostly solitary, sometimes a mother with young.", "wiki-Umber_hulk", "Behavior + Ecology"),
  ],
  "conflicts": [],
},
"gargoyle": {
  "name": "Gargoyle", "index_id": "gargoyle-creature", "wiki": ["Gargoyle"],
  "fluff": [("MM", "Gargoyle"), ("XMM", "Gargoyle")],
  "facts": [
    ("appearance", "Looks like a winged statue of a demon-like humanoid, with a rough, thick, stone-like hide.", "wiki-Gargoyle", "Description + Behavior"),
    ("appearance", "Horned head, clawed hands and feet, bat-like wings; often crouched like a carved roof figure.", "5et-fluff-MM", "Gargoyle"),
    ("scale", "Medium; modelled crouching-capable at about 6 ft (183 cm) standing height (provisional, no source number).", "wiki-Gargoyle", "infobox (size only)"),
    ("behaviour", "Stays perfectly still to pass as a statue, then strikes by surprise or swoops from a height; cruel to captives.", "wiki-Gargoyle", "Behavior"),
    ("habitat", "Lairs underground or in ruins in small groups; also guards gates in the Abyss.", "wiki-Gargoyle", "Ecology"),
  ],
  "conflicts": [],
},
"rust-monster": {
  "name": "Rust Monster", "index_id": "rust-monster-creature", "wiki": ["Rust_monster"],
  "fluff": [("MM", "Rust Monster"), ("XMM", "Rust Monster")],
  "facts": [
    ("appearance", "Squat, humped body on four insect-like legs; thick lumpy hide, yellowish tan below and rust-red above.", "wiki-Rust_monster", "Description"),
    ("appearance", "Tail ends in a double paddle; two long antennae sprout from the head, one under each eye.", "wiki-Rust_monster", "Description"),
    ("scale", "About the size of a small pony; modelled at 5 ft (152 cm) body length (provisional).", "wiki-Rust_monster", "Description"),
    ("behaviour", "Touches metal with its antennae and turns it to rust, which it eats; bite is weak and rarely used.", "wiki-Rust_monster", "Combat + Ecology"),
    ("behaviour", "Docile unless it smells metal (from about 90 ft); goes for the biggest piece first.", "wiki-Rust_monster", "Behavior"),
  ],
  "conflicts": [],
},
"hill-giant": {
  "name": "Hill Giant", "index_id": "hill-giant-creature", "wiki": ["Hill_giant"],
  "fluff": [("MM", "Hill Giant"), ("XMM", "Hill Giant")],
  "facts": [
    ("appearance", "Ruddy brown to tanned skin, brown to black hair, eyes with red rims; crude hides and furs.", "wiki-Hill_giant", "Description"),
    ("appearance", "Basically humanoid but pot-bellied and slouching; carries a club or tree trunk.", "5et-fluff-MM", "Hill Giant"),
    ("scale", "Stands about 16 ft (488 cm), males up to about 17 ft; weighs around 4,500 lb.", "wiki-Hill_giant", "Description"),
    ("behaviour", "Throws boulders from high ground, then wades in with a club; clumsy but strong.", "wiki-Hill_giant", "Combat"),
    ("society", "Selfish, gluttonous bullies whose whole culture centres on food; forage, hunt and raid.", "wiki-Hill_giant", "Behavior + Ecology"),
  ],
  "conflicts": [],
},
"stone-golem": {
  "name": "Stone Golem", "index_id": "stone-golem-creature", "wiki": ["Stone_golem"],
  "fluff": [("MM", "Stone Golem"), ("XMM", "Stone Golem")],
  "facts": [
    ("appearance", "Bipedal humanoid statue carved from a single block of hard stone, styled to suit its maker.", "wiki-Stone_golem", "Description + Creation"),
    ("appearance", "Almost never carries weapons or armour.", "wiki-Stone_golem", "Description"),
    ("scale", "About 9 ft tall (274 cm) and about 2,000 lb.", "wiki-Stone_golem", "Description"),
    ("behaviour", "Fights only with its fists and brute strength; can slow foes with magic.", "wiki-Stone_golem", "Combat"),
    ("behaviour", "Emotionless and obedient; can wait dormant as a statue until hostile action wakes it.", "wiki-Stone_golem", "Behavior"),
  ],
  "conflicts": [],
},
"giant-spider": {
  "name": "Giant Spider", "index_id": "giant-spider-creature", "wiki": ["Giant_spider"],
  "fluff": [("MM", "Giant Spider"), ("XMM", "Giant Spider")],
  "facts": [
    ("appearance", "A spider grown to Large size; colours and markings vary widely between kinds.", "wiki-Giant_spider", "Description"),
    ("appearance", "Eight long jointed legs, a bulbous abdomen and venomous fangs.", "5et-fluff-MM", "Giant Spider"),
    ("scale", "Large; modelled at about 300 cm across the leg span (provisional, no source number).", "wiki-Giant_spider", "infobox (size only)"),
    ("behaviour", "Spins webs that trap prey, bites with poison; many kinds walk on walls and ceilings.", "wiki-Giant_spider", "Combat"),
    ("society", "Often found serving drow and the spider goddess Lolth.", "wiki-Giant_spider", "Description"),
  ],
  "conflicts": [],
},
}
