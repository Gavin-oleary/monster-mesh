# Curated, paraphrased lore facts for Phase 4 wave 28 (tier B). Same shape as facts_w21.py.
# Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w28\w28_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

def C(name, slug, wiki, facts):
    return slug, {"name": name, "index_id": f"{slug}-creature", "wiki": [wiki], "fluff": [],
                  "facts": [(k, t, f"wiki-{wiki}", sec) for k, t, sec in facts], "conflicts": []}

CREATURES = dict([
 C("Hydroloth", "hydroloth", "Hydroloth", [
  ("appearance", "Squat toad-like humanoid yugoloth with warty yellow mucus-covered skin marked with ancient symbols.", "Description"),
  ("appearance", "Bulbous frog eyes, clawed webbed hands and feet, and gliding flaps under the arms; usually crouches.", "Description"),
  ("scale", "Medium fiend; modelled about 5 ft (152 cm) tall (provisional).", "Description (size only)"),
  ("behaviour", "Mercenary yugoloth that serves whoever pays.", "Description"),
  ("habitat", "The River Styx and the Lower Planes.", "Description")]),
 C("Marut", "marut", "Marut", [
  ("appearance", "Massive humanoid statue of onyx and mechanical parts, clad in golden armour and carrying nothing.", "Description"),
  ("behaviour", "Taciturn, with a voice like an avalanche; enforces contracts.", "Description"),
  ("scale", "Large construct; modelled about 10 ft (300 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Strikes with its fists.", "Description"),
  ("habitat", "Mechanus and the Hall of Concordance.", "Description")]),
 C("Gray Slaad", "gray-slaad", "Gray_slaad", [
  ("appearance", "Small, lean frog-like humanoid with long clawed fingers and grey skin.", "Description"),
  ("behaviour", "Swift and serves death slaadi.", "Description"),
  ("scale", "Medium aberration; modelled about 6 ft (183 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Claws, bites and wields a greatsword; can shapechange.", "Description"),
  ("habitat", "Limbo.", "Description")]),
 C("Green Slaad", "green-slaad", "Green_slaad", [
  ("appearance", "Gangly frog-like biped with pale mottled green skin, a high forehead, wide mouth and short claws.", "Description"),
  ("behaviour", "Can take other humanoid forms.", "Description"),
  ("scale", "Large aberration; modelled about 8 ft (244 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Claws, bites and casts spells; the reference carries a skull staff.", "Description"),
  ("habitat", "Limbo.", "Description")]),
 C("Quasit", "quasit", "Quasit", [
  ("appearance", "Tiny humanoid demon with warty green skin, spiky horns, a barbed tail and long clawed fingers and toes.", "Description"),
  ("behaviour", "Often serves as a familiar.", "Description"),
  ("scale", "Tiny fiend; modelled about 2 ft (61 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Poisonous claws; can turn invisible and change shape.", "Description"),
  ("habitat", "The Abyss.", "Description")]),
 C("Red Abishai", "red-abishai", "Red_abishai", [
  ("appearance", "Red-scaled, winged devil resembling a red dragon in humanoid form.", "Intro"),
  ("behaviour", "Most powerful of the abishai; believes itself chosen by Tiamat.", "Intro"),
  ("scale", "Large fiend; modelled about 8 ft (244 cm) tall (provisional).", "Intro (size only)"),
  ("combat", "Has a supernatural affinity for fire.", "Intro"),
  ("habitat", "Avernus, serving Tiamat.", "Intro")]),
])