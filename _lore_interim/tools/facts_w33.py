# Curated, paraphrased lore facts for Phase 4 wave 28 (tier B). Same shape as facts_w21.py.
# Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w33\w33_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

def C(name, slug, wiki, facts):
    return slug, {"name": name, "index_id": f"{slug}-creature", "wiki": [wiki], "fluff": [],
                  "facts": [(k, t, f"wiki-{wiki}", sec) for k, t, sec in facts], "conflicts": []}

CREATURES = dict([
 C("Sea Spawn", "sea-spawn", "Sea_spawn", [
  ("appearance", "Warped humanoid crossed with sea creatures: barnacle-crusted skin, fins, spines and fish-like features.", "Description"),
  ("behaviour", "Transformed servant of sea powers, haunting coasts.", "Description"),
  ("scale", "Medium monstrosity; modelled about 6 ft (183 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Fists, bite and piscine mutations.", "Description"),
  ("habitat", "Coasts and the sea.", "Description")]),
 C("Deinonychus", "deinonychus", "Deinonychus", [
  ("appearance", "Feathered bipedal predatory dinosaur with a long stiff tail and large sickle claws on its feet.", "Description"),
  ("behaviour", "Pack hunter.", "Description"),
  ("scale", "Medium beast; modelled about 10 ft (300 cm) long (provisional).", "Description (size only)"),
  ("combat", "Pounces, then bites and slashes with its claws.", "Description"),
  ("habitat", "Jungles and lost worlds such as Chult.", "Description")]),
 C("Maurezhi", "maurezhi", "Maurezhi", [
  ("appearance", "Ghoul-like demon with an emaciated, hunched form and pale grey leathery skin.", "Description"),
  ("behaviour", "Erratic devourer that steals the forms of those it eats.", "Description"),
  ("scale", "Medium fiend; modelled about 6 ft (183 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Paralysing claws and bite.", "Description"),
  ("habitat", "The Abyss.", "Description")]),
 C("Venom Troll", "venom-troll", "Venom_troll", [
  ("appearance", "Bloated green troll with lank black hair, its skin oozing poison.", "Description"),
  ("behaviour", "Rare, dangerous troll.", "Description"),
  ("scale", "Large giant; modelled about 8 ft (244 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Poisonous claws and bite; regenerates.", "Description"),
  ("habitat", "Swamps and wilderness.", "Description")]),
])
