# Curated, paraphrased lore facts for Phase 4 wave 10 (Adult brass dragon, Adult gold dragon, Banderhobb, Devourer, Lemure).
# Same shape as facts_w03.py. Each fact: (category, text, source_id, locator). Paraphrased; nothing copied verbatim.
# Wiki raw pages: Z:\creatures-monsters\_lore_interim\wiki_raw\<Page>.json (fetched 2026-12-09 via SAGE).
# The third fact of every creature is its scale fact (overrides cite <slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-09"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w10\w10_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

CREATURES = {
"brass-dragon": {
  "name": "Adult Brass Dragon", "index_id": "brass-dragon-creature", "wiki": ["Brass_dragon"],
  "fluff": [("MM", "Adult Brass Dragon"), ("XMM", "Adult Brass Dragon")],
  "facts": [
    ("appearance", "Wings joined to the body all the way to the tail tip, so they look triangular from below; widest at the shoulder.", "wiki-Brass_dragon", "Description"),
    ("appearance", "Brass-coloured scales that grow glossier with age; a large curved head plate sweeps up from the eyes and cheeks into two points; two chin horns.", "wiki-Brass_dragon", "Description"),
    ("scale", "Huge adult; modelled at about 39 ft (1200 cm) nose to tail (provisional).", "wiki-Brass_dragon", "Description (size only)"),
    ("behaviour", "The most talkative of true dragons; breathes a line of fire or sleep gas and attacks with bite, claws and tail.", "wiki-Brass_dragon", "Personality"),
    ("habitat", "Hot deserts and dry plains.", "5et-fluff-MM", "Adult Brass Dragon"),
  ],
  "conflicts": [],
},
"gold-dragon": {
  "name": "Adult Gold Dragon", "index_id": "gold-dragon-creature", "wiki": ["Gold_dragon"],
  "fluff": [("MM", "Adult Gold Dragon"), ("XMM", "Adult Gold Dragon")],
  "facts": [
    ("appearance", "Short face with long smooth horns sweeping back from nose and brow, neck frills, and four pairs of whisker-like barbels hanging from mouth and nostrils.", "wiki-Gold_dragon", "Description"),
    ("appearance", "Broad sail-like wings run from the shoulders to the end of a very long tail; flight is a rippling, swimming motion.", "wiki-Gold_dragon", "Description"),
    ("scale", "Huge adult; modelled at about 49 ft (1500 cm) nose to tail (provisional; the oldest reach 120 ft).", "wiki-Gold_dragon", "Description"),
    ("behaviour", "Wise and just; breathes a cone of fire or weakening gas and attacks with bite, claws and tail.", "5et-fluff-MM", "Adult Gold Dragon"),
    ("habitat", "Remote lairs near lakes, waterfalls and grasslands.", "5et-fluff-MM", "Adult Gold Dragon"),
  ],
  "conflicts": [],
},
"banderhobb": {
  "name": "Banderhobb", "index_id": "banderhobb-creature", "wiki": ["Banderhobb"],
  "fluff": [],
  "facts": [
    ("appearance", "Looks like a giant upright toad on an ogre-sized frame, with scrawny limbs ending in long claws.", "wiki-Banderhobb", "Description"),
    ("appearance", "Huge maw with a serpentine tongue and two rows of saw-like fangs; big blank bulbous eyes; flat flapping feet.", "wiki-Banderhobb", "Description"),
    ("scale", "Large creature; modelled at about 9 ft (274 cm) tall (provisional, ogre-sized).", "wiki-Banderhobb", "Description (size only)"),
    ("behaviour", "Moves silently through darkness, grabs victims with its tongue and swallows them whole.", "wiki-Banderhobb", "Description"),
    ("habitat", "Shadowy places; created as servants and kidnappers.", "wiki-Banderhobb", "Description"),
  ],
  "conflicts": [],
},
"devourer": {
  "name": "Devourer", "index_id": "devourer-creature", "wiki": ["Devourer"],
  "fluff": [],
  "facts": [
    ("appearance", "Tall, gaunt skeletal fiend-undead.", "wiki-Devourer", "Description"),
    ("appearance", "A smaller figure is trapped inside its open rib cage.", "wiki-Devourer", "Description"),
    ("scale", "Large creature; modelled at about 8 ft (244 cm) tall (provisional).", "wiki-Devourer", "Description (size only)"),
    ("behaviour", "Traps a dying humanoid in its rib cage, tortures the soul and turns it into undead; blasts foes with green soul energy.", "wiki-Devourer", "Abilities"),
    ("habitat", "The Abyss, Astral and Ethereal planes; sent to the Material Plane by Orcus.", "wiki-Devourer", "Society"),
  ],
  "conflicts": [],
},
"lemure": {
  "name": "Lemure", "index_id": "lemure-creature", "wiki": ["Lemure"],
  "fluff": [("MM", "Lemure"), ("XMM", "Lemure")],
  "facts": [
    ("appearance", "A blob of molten, stinking flesh that oozes along the ground; formless below the waist.", "wiki-Lemure", "Description"),
    ("appearance", "Vaguely humanoid head and torso with melting features fixed in a look of horror.", "wiki-Lemure", "Description"),
    ("scale", "Medium devil; about 5 ft (152 cm) tall.", "wiki-Lemure", "Description"),
    ("behaviour", "Almost mindless; gibbers constantly and fights in hordes with its fists.", "wiki-Lemure", "Behavior"),
    ("habitat", "The Nine Hells.", "5et-fluff-MM", "Lemure"),
  ],
  "conflicts": [],
},
}
