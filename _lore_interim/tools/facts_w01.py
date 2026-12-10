# Curated, paraphrased lore facts for Phase 4 wave 1 (Ogre, Brown bear, Troglodyte, Xorn, Mimic, Roper, Behir).
# Same shape as facts.py. Each fact: (category, text, source_id, locator). Paraphrased; nothing copied verbatim.
# Wiki raw pages: Z:\creatures-monsters\_lore_interim\wiki_raw\<Page>.json (fetched 2026-12-07 via SAGE).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-07"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w01\w01_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"ogre": {
  "name": "Ogre", "index_id": "ogre-creature", "wiki": ["Ogre"],
  "fluff": [("MM", "Ogre"), ("XMM", "Ogre")],
  "facts": [
    ("appearance", "Hulking giant-kin with a heavily muscled body and an oversized head.", "wiki-Ogre", "Description"),
    ("appearance", "Dresses in animal pelts; may wear a loincloth of a victim's skin and a necklace of leftover bones.", "5et-fluff-MM", "Primitive Wanderers + Gruesome Gluttons"),
    ("appearance", "Some ogres carry marks of the land that spawned them: rocky calluses, mossy growths or frost scars.", "5et-fluff-XMM", "Ogres"),
    ("scale", "Adults stand 9 to 10 ft (274-305 cm); 5e gives close to 1,000 lb, the wiki 600-650 lb.", "5et-fluff-MM", "intro"),
    ("scale", "5.5e frames ogres as 10-foot (305 cm) brutes.", "5et-fluff-XMM", "Ogres"),
    ("behaviour", "Quick tempered; any slight sets off a smashing tantrum that lasts until nothing is left to break.", "5et-fluff-MM", "Furious Tempers"),
    ("behaviour", "Fights with uprooted trees as clubs and stone-tipped javelins; prefers ambush and weight of numbers.", "wiki-Ogre", "Combat"),
    ("behaviour", "Carries a rough sack on raids and stuffs it with loot of any value, from helmets to a live pig.", "5et-fluff-MM", "Greedy Collectors"),
    ("ecology", "Eats almost anything; favours dwarves, halflings and elves, and plays with prey before eating it raw. Black blood.", "5et-fluff-MM", "Gruesome Gluttons"),
    ("habitat", "Arctic, desert, forest, grassland, hill, mountain, swamp, Underdark.", "5et-fluff-XMM", "Habitat"),
    ("habitat", "Lairs on the rural fringes of settled land, sleeping in caves, dens or under trees.", "5et-fluff-MM", "Primitive Wanderers"),
    ("society", "Lowest rank of giant-kin in the ordning; serves hill giants, hags and others as mercenaries or guards for food and loot.", "wiki-Ogre", "Society"),
    ("society", "Speaks a crude Giant patois (Jogishk) with a few Common words; worships Vaprak.", "wiki-Ogre", "Language + Religion"),
    ("variants", "Related kinds: half-ogre, merrow (aquatic), Ice Spire ogre, ogrillon, Zakharan ogre.", "wiki-Ogre", "Subraces"),
    ("history", "5.5e: spawned from earth corrupted by evil gods such as Erythnul, Takhisis and Vaprak.", "5et-fluff-XMM", "Ogres"),
  ],
  "conflicts": [
    ("weight", [("Close to 1,000 lb.", "5et-fluff-MM"), ("600-650 lb.", "wiki-Ogre")]),
  ],
},
"brown-bear": {
  "name": "Brown Bear", "index_id": "brown-bear-creature", "wiki": ["Brown_bear"],
  "fluff": [("XMM", "Brown Bear")],
  "facts": [
    ("appearance", "Large brown-furred bear; grizzlies are a bigger, more aggressive variety of the same animal.", "wiki-Brown_bear", "Description"),
    ("scale", "About 9 ft (274 cm) and 1,800 lb (816 kg) on average; the wiki does not say whether 9 ft is body length or standing height.", "wiki-Brown_bear", "Description"),
    ("behaviour", "Territorial and dangerous omnivore, more so when challenged.", "wiki-Brown_bear", "Behavior"),
    ("habitat", "Forests of the North, burrows and caves near the Delimbiyr, forests and coasts of Rashemen, the Dustwall Mountains.", "wiki-Brown_bear", "Habitats"),
    ("uses", "5.5e animal stat block; can stand in for other large bears or fantastical beasts with cosmetic changes.", "5et-fluff-XMM", "Animals"),
  ],
  "conflicts": [],
  "notes": ["No MM 2014 fluff for Brown Bear; the look is a real-world brown bear. Fab Animals_Warrior_Pack has a rigged, animated bear (route K)."],
},
"troglodyte": {
  "name": "Troglodyte", "index_id": "troglodyte-creature", "wiki": ["Troglodyte"],
  "fluff": [("MM", "Troglodyte"), ("XMM", "Troglodyte")],
  "facts": [
    ("appearance", "Reptilian humanoid like a pale cave lizard: lizard head, spindly but muscular arms, squat legs, long slender tail, rough leathery scales.", "wiki-Troglodyte", "Description"),
    ("appearance", "Grey-brown skin that can shift colour like a chameleon; males have a frill from brow to neck; small black eyes; visible claws and fangs.", "wiki-Troglodyte", "Description"),
    ("appearance", "5.5e: resembles a pale cave lizard and can change scale colour to blend in.", "5et-fluff-XMM", "Troglodyte"),
    ("scale", "Shorter than humans, 5 to 6 ft (152-183 cm), about 150 lb.", "wiki-Troglodyte", "Description + Infobox"),
    ("behaviour", "Ambush hunter: climbs cavern walls or bursts from fissures; gives off a nauseating stench, stronger when angry or afraid.", "5et-fluff-XMM", "Troglodyte"),
    ("behaviour", "Throws javelins then closes with stone axes, claws and teeth; avoids light and fire.", "wiki-Troglodyte", "Combat"),
    ("ecology", "Eats almost anything, bones and giant insects included; smells fear and singles out the most frightened target.", "wiki-Troglodyte", "Abilities"),
    ("habitat", "Shallow Underdark; caves smeared with grime and oily secretions; territory marked with bones, skulls and painted pictographs.", "5et-fluff-MM", "intro"),
    ("society", "Clan tribes led by the strongest; a leader who shows weakness is attacked and eaten. Fights over metal weapons and armour as status.", "5et-fluff-MM", "Simpleminded Brutes"),
    ("society", "Some venerate Laogzed, a bloated demonic toad-lizard.", "5et-fluff-MM", "Devotees of Laogzed"),
  ],
  "conflicts": [
    ("creature type", [("Monstrosity in 5.5e.", "wiki-Troglodyte"), ("Humanoid in 5e and earlier.", "statblock-pins")]),
  ],
},
"xorn": {
  "name": "Xorn", "index_id": "xorn-creature", "wiki": ["Xorn"],
  "fluff": [("MM", "Xorn"), ("XMM", "Xorn")],
  "facts": [
    ("appearance", "Three-way symmetrical body: three arms, three legs and three stone-lidded eyes around a wide pebbly body, with a large toothed mouth on top.", "5et-fluff-XMM", "Xorn"),
    ("appearance", "Arms end in sharp talons; the legs are short and stumpy; the body looks unusually heavy.", "wiki-Xorn", "Description"),
    ("scale", "Young about 3 ft (91 cm) tall, typical about 5 ft (152 cm) tall and wide at 600 lb, the oldest up to 8 ft (244 cm) and 9,000 lb.", "wiki-Xorn", "Description"),
    ("behaviour", "Glides through earth and stone mouth first, leaving no tunnel; can erupt from the floor to attack and sink back when hurt.", "wiki-Xorn", "Abilities + Combat"),
    ("behaviour", "Swings all three arms at foes around it; against one foe it rears on two legs to add its bite.", "wiki-Xorn", "Combat"),
    ("behaviour", "Not hostile by default; bargains for gems, coins or magic metal, and may take them by force if starving.", "5et-fluff-XMM", "Xorn"),
    ("ecology", "Eats gems, crystals and precious metal and cannot digest meat; smells food through rock.", "wiki-Xorn", "Personality"),
    ("habitat", "Underdark and the Elemental Plane of Earth.", "5et-fluff-XMM", "Habitat"),
    ("society", "Peaceful nomadic clans on the Plane of Earth; favoured by Grumbar and some gnome gods.", "wiki-Xorn", "Society"),
    ("variants", "Xaren: smaller, metallic-skinned variant that prefers enchanted metal.", "wiki-Xorn", "Variations"),
  ],
  "conflicts": [],
},
"mimic": {
  "name": "Mimic", "index_id": "mimic-creature", "wiki": ["Mimic"],
  "fluff": [("MM", "Mimic"), ("XMM", "Mimic")],
  "facts": [
    ("appearance", "True form is a blob-like roaming stomach covered with eyes and teeth; natural skin is rough speckled grey like granite.", "5et-fluff-XMM", "Mimic"),
    ("appearance", "Copies objects of about its own size, matching wood, stone or metal texture and colour; in dungeons most often a chest or door.", "5et-fluff-MM", "Imitative Predators"),
    ("appearance", "Wood-grain look comes from a brown pigment fluid pumped through surface capillaries, visible in wounds.", "wiki-Mimic", "Abilities"),
    ("scale", "Keeps its volume when it changes shape, so its disguises are objects of roughly its own size.", "wiki-Mimic", "Description"),
    ("behaviour", "Waits motionless until prey touches it, then sprouts pseudopods, glues the victim with adhesive and bites.", "5et-fluff-MM", "Imitative Predators"),
    ("behaviour", "After a meal it usually moves on, changes form and waits again.", "5et-fluff-XMM", "Mimic"),
    ("ecology", "Solitary; one or two humanoids feed it for weeks; reproduces by splitting.", "wiki-Mimic", "Ecology"),
    ("habitat", "Underdark and urban.", "5et-fluff-XMM", "Habitat"),
    ("society", "A rare clever few speak Common or Undercommon and trade safe passage for food.", "5et-fluff-MM", "Cunning Hunters"),
    ("variants", "Killer mimics (bigger, dumber), common mimics (smaller, can talk), book mimics, colony mimics, frost mimics.", "wiki-Mimic", "Ecology"),
  ],
  "conflicts": [],
  "notes": ["Disguise forms (chest, door, ...) are a gameplay state of one creature, not D5 edition variants. Build the chest form as the base mesh with a reveal (teeth, tongue, pseudopods)."],
},
"roper": {
  "name": "Roper", "index_id": "roper-creature", "wiki": ["Roper"],
  "fluff": [("MM", "Roper"), ("XMM", "Roper")],
  "facts": [
    ("appearance", "Looks like a stalagmite or stalactite with one eye and a mouth of stony teeth; six nubs along the body extrude sticky tendrils.", "5et-fluff-MM", "intro + Weakening Tendrils"),
    ("appearance", "Underside covered in sticky cilia it crawls on.", "5et-fluff-XMM", "Roper"),
    ("scale", "About 9 ft (274 cm) tall and 2,200 lb.", "wiki-Roper", "Infobox"),
    ("behaviour", "Waits for hours with its eye shut, then shoots tendrils that sap strength and reels prey to its mouth with guttural noises.", "5et-fluff-MM", "Underdark Hunters"),
    ("behaviour", "Moves slowly; climbs walls and hangs from ceilings; regrows severed tendrils quickly.", "5et-fluff-XMM", "Roper"),
    ("ecology", "Digests anything except platinum, gems and magic items, which collect in its gizzard; its digestive juice is a prized solvent.", "5et-fluff-MM", "Underdark Hunters"),
    ("ecology", "Mature form of the piercer.", "wiki-Roper", "Larval Form"),
    ("habitat", "Underdark caves and caverns.", "5et-fluff-XMM", "Habitat"),
    ("variants", "Storoper (smaller, rocky) and ghauroper (larger).", "wiki-Roper", "Subspecies"),
  ],
  "conflicts": [
    ("size", [("Large in 5e.", "statblock-pins"), ("Medium in 5.5e per the wiki infobox.", "wiki-Roper")]),
  ],
  "notes": ["No skeleton family fits a tendril stalk; provisional family many_legged with six tendril chains and no walking legs."],
},
"behir": {
  "name": "Behir", "index_id": "behir-creature", "wiki": ["Behir"],
  "fluff": [("MM", "Behir"), ("XMM", "Behir")],
  "facts": [
    ("appearance", "Serpentine body like a cross of centipede and crocodile, with twelve legs; ultramarine to deep blue scales fading to pale blue below.", "5et-fluff-MM", "intro"),
    ("appearance", "Long narrow crocodilian head with curved black horns; three-toed clawed feet; teeth translucent and gem-like.", "wiki-Behir", "Description"),
    ("scale", "Typical adult about 40 ft (1,219 cm) long; keeps growing through life.", "wiki-Behir", "Description"),
    ("behaviour", "Climbs walls on its twelve legs, folds them to slither faster, breathes lightning, constricts and swallows prey whole.", "5et-fluff-MM", "Cavern Predators"),
    ("behaviour", "After swallowing prey it goes dormant in a hiding place to digest.", "5et-fluff-MM", "Cavern Predators"),
    ("ecology", "Carnivore; hunts medium animals and has a taste for dragon eggs.", "5et-fluff-XMM", "Behir"),
    ("habitat", "Underdark caves and ruins; lairs reached only by hard climbs.", "5et-fluff-MM", "Cavern Predators"),
    ("society", "Solitary or mated pairs; hates dragons and drives them from its territory.", "wiki-Behir", "Society"),
    ("variants", "Stormsteed (storm giant mount) and the small Halruaan breeds.", "wiki-Behir", "Variations"),
    ("history", "Made by storm giants from blue dragons as weapons in the giant-dragon war.", "5et-fluff-XMM", "Behir"),
  ],
  "conflicts": [
    ("size category", [("Huge in 5e/5.5e.", "statblock-pins"), ("Gargantuan in 2e, Large in 1e per the wiki infobox.", "wiki-Behir")]),
  ],
},
}
