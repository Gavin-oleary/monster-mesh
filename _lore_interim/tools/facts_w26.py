# Curated, paraphrased lore facts for Phase 4 wave 26 (tier B). Same shape as facts_w21.py.
# Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w26\w26_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

def C(name, slug, wiki, facts):
    return slug, {"name": name, "index_id": f"{slug}-creature", "wiki": [wiki], "fluff": [],
                  "facts": [(k, t, f"wiki-{wiki}", sec) for k, t, sec in facts], "conflicts": []}

CREATURES = dict([
 C("Flail Snail", "flail-snail", "Flail_snail", [
  ("appearance", "Giant snail with four to six (usually five) tentacles that sway constantly, faster when it is agitated.", "Description"),
  ("appearance", "Shell shimmers with a magical, multicoloured sheen.", "Description"),
  ("scale", "Large elemental; modelled about 10 ft (300 cm) long (provisional).", "Description (size only)"),
  ("combat", "Lashes foes with its mace-tipped tentacles; its shell can flash and deflect spells.", "Description"),
  ("behaviour", "Slow and docile unless threatened.", "Description")]),
 C("Gauth", "gauth", "Gauth", [
  ("appearance", "Floating beholder-kin with six eyestalks, four feeding tendrils below, and a central eye ringed by many small eyes.", "Description"),
  ("appearance", "Usually brown mottled with purple and grey.", "Description"),
  ("scale", "Medium aberration; modelled about 5 ft (150 cm) across including stalks (provisional).", "Description (size only)"),
  ("behaviour", "Feeds on magic, draining it from items.", "Description"),
  ("combat", "Fires eye rays and bites.", "Description")]),
 C("Giant Fire Beetle", "giant-fire-beetle", "Giant_fire_beetle", [
  ("appearance", "Smallest of the giant beetles, with glowing glands that shed light.", "Description"),
  ("behaviour", "Its glowing glands keep shining for days after it dies and are used as light sources.", "Description"),
  ("scale", "Small beast; modelled about 2 ft (60 cm) long (provisional).", "Description (size only)"),
  ("combat", "Bites with its mandibles.", "Description"),
  ("habitat", "Caves and the Underdark.", "Description")]),
 C("Hippogriff", "hippogriff", "Hippogriff", [
  ("appearance", "Body of a horse with the wings and head of a hawk or eagle; taloned forelegs and hoofed hind legs.", "Description"),
  ("behaviour", "Can be trained as a flying mount.", "Description"),
  ("scale", "Large monstrosity; modelled about 10 ft (300 cm) long (provisional).", "Description (size only)"),
  ("combat", "Attacks with beak and claws.", "Description"),
  ("habitat", "Hills and mountains.", "Description")]),
 C("Intellect Devourer", "intellect-devourer", "Intellect_devourer", [
  ("appearance", "Walking brain on four double-jointed bony legs with three-taloned feet.", "Description"),
  ("appearance", "Brain matter protected by a crusty coat or clear membrane.", "Description"),
  ("scale", "Tiny aberration; modelled about 2 ft (60 cm) long (provisional).", "Description (size only)"),
  ("behaviour", "Moves and attacks with shocking speed and makes warbling sounds.", "Description"),
  ("behaviour", "Created by mind flayers to devour minds and take over bodies.", "Description")]),
 C("Gray Render", "gray-render", "Gray_render", [
  ("appearance", "Hulking, dense-muscled biped that hunches over with very long arms dragging on the ground.", "Description"),
  ("appearance", "Shoulders about 4 ft across.", "Description"),
  ("scale", "Large monstrosity; about 9 ft (274 cm) tall even when hunched.", "Description"),
  ("behaviour", "Bonds with another creature and protects it fiercely.", "Description"),
  ("combat", "Rends with claws and a powerful bite.", "Description")]),
 C("Giant Lynx", "giant-lynx", "Giant_lynx", [
  ("appearance", "Muscular cat with thick fur, tufted ears and cheeks, and very large paws.", "Description"),
  ("behaviour", "Large paws let it move easily over snow.", "Description"),
  ("scale", "Large beast; modelled about 6 ft (180 cm) long (provisional).", "Description (size only)"),
  ("combat", "Pounces with claws and bite.", "Description"),
  ("habitat", "Cold forests and mountains.", "Description")]),
])