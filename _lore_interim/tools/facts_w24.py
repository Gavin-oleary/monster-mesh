# Curated, paraphrased lore facts for Phase 4 wave 24 (tier B). Same shape as facts_w21.py.
# Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w24\w24_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

def C(name, slug, wiki, facts):
    return slug, {"name": name, "index_id": f"{slug}-creature", "wiki": [wiki], "fluff": [],
                  "facts": [(k, t, f"wiki-{wiki}", sec) for k, t, sec in facts], "conflicts": []}

CREATURES = dict([
 C("Chuul", "chuul", "Chuul", [
  ("appearance", "Yellow-green lobster-like aberration with four long legs, two large claws, a hard exoskeleton, a fan tail, and paralysing tentacles around its mouth.", "Description"),
  ("behaviour", "Wants only to be left alone and to eat people.", "Behavior"),
  ("scale", "Large aberration; modelled about 9 ft (270 cm) long (provisional).", "Description (size only)"),
  ("combat", "Grabs with its claws, then paralyses the victim with its mouth tentacles.", "Description"),
  ("habitat", "Lakes, swamps and flooded ruins.", "Description")]),
 C("Blink Dog", "blink-dog", "Blink_dog", [
  ("appearance", "Intelligent canine with yellow-brown fur and large ears.", "Intro"),
  ("behaviour", "Teleports short distances at will (blinks).", "Intro"),
  ("scale", "Medium fey; modelled about 4 ft (120 cm) long (provisional).", "Intro (size only)"),
  ("behaviour", "Keen senses: sees in the dark and tracks by scent.", "Abilities"),
  ("combat", "Bites, then blinks away.", "Intro")]),
 C("Death Dog", "death-dog", "Death_dog", [
  ("appearance", "Ugly two-headed hound like a large wolf, with black or dark grey fur and two mouths full of sharp teeth.", "Description"),
  ("behaviour", "Its double bark is loud and penetrating, and it stinks of death.", "Description"),
  ("scale", "Medium monstrosity; modelled about 6 ft (180 cm) long (provisional).", "Description (size only)"),
  ("behaviour", "Keen smell, hearing and sight.", "Description"),
  ("combat", "Bites with both heads.", "Description")]),
])