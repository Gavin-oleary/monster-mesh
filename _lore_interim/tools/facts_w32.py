# Curated, paraphrased lore facts for Phase 4 wave 28 (tier B). Same shape as facts_w21.py.
# Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w32\w32_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

def C(name, slug, wiki, facts):
    return slug, {"name": name, "index_id": f"{slug}-creature", "wiki": [wiki], "fluff": [],
                  "facts": [(k, t, f"wiki-{wiki}", sec) for k, t, sec in facts], "conflicts": []}

CREATURES = dict([
 C("Ice Devil", "gelugon", "Gelugon", [
  ("appearance", "Tall insect-like devil with a pale blue-white carapace, bulging eyes, mandibles and a long spiked tail.", "Description"),
  ("behaviour", "Cold, calculating officer of the infernal armies.", "Description"),
  ("scale", "Large fiend; modelled about 12 ft (366 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Freezing spear, claws, bite and tail.", "Description"),
  ("habitat", "Cania and Stygia in the Nine Hells.", "Description")]),
 C("Goristro", "goristro", "Goristro", [
  ("appearance", "Giant minotaur-like demon with curling horns, red-brown hide and brass bands on its arms.", "Description"),
  ("behaviour", "Living siege engine used by demon lords.", "Description"),
  ("scale", "Huge fiend; modelled about 18 ft (549 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Fists, hooves and a goring charge.", "Description"),
  ("habitat", "The Abyss.", "Description")]),
 C("Howler", "howler", "Howler", [
  ("appearance", "Gaunt patchwork quadruped with red tangled fur, a mane of quills and a muzzled simian face; clawed forelegs and hooved hind legs.", "Description"),
  ("behaviour", "Pack hunter whose howling erodes the mind.", "Behavior"),
  ("scale", "Large fiend; modelled about 10 ft (300 cm) long (provisional).", "Description (size only)"),
  ("combat", "Rending bite and a maddening howl.", "Description"),
  ("habitat", "Pandemonium.", "Description")]),
 C("Bone Whelk", "bone-whelk", "Bone_whelk", [
  ("appearance", "Huge slug with eye stalks whose sticky back is covered in a shell of collected bones and skulls.", "Description"),
  ("behaviour", "Scavenger that drags itself over carrion.", "Description"),
  ("scale", "Large monstrosity; modelled about 10 ft (300 cm) long (provisional).", "Description (size only)"),
  ("combat", "Paralysing tail and an adhesive body.", "Abilities"),
  ("habitat", "Avernus.", "Description")]),
 C("Choldrith", "choldrith", "Choldrith", [
  ("appearance", "Bloated white spider-like creature with eight slender legs (the front two used as arms), a chitine face, faceted eyes and mandibles.", "Description"),
  ("behaviour", "Priestess caste that leads chitine communities in worship of Lolth.", "Description"),
  ("scale", "Medium monstrosity; modelled about 7 ft (213 cm) across (provisional).", "Description (size only)"),
  ("combat", "Dagger, web and spells.", "Combat"),
  ("habitat", "The Underdark.", "Description")]),
])
