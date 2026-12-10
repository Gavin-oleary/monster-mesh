# Curated, paraphrased lore facts for Phase 4 wave 23 (tier B). Same shape as facts_w22.py.
# Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w23\w23_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

def C(name, slug, wiki, facts):
    return slug, {"name": name, "index_id": f"{slug}-creature", "wiki": [wiki], "fluff": [],
                  "facts": [(k, t, f"wiki-{wiki}", sec) for k, t, sec in facts], "conflicts": []}

CREATURES = dict([
 C("Chimera", "chimera", "Chimera", [
  ("appearance", "Goat hindquarters, lion forequarters and dragon wings, with three heads: goat, lion and dragon.", "Description"),
  ("combat", "Each head attacks; the dragon head breathes like a dragon of its colour, usually fire.", "Abilities"),
  ("scale", "Large monstrosity; modelled about 10 ft (300 cm) long (provisional).", "Description (size only)"),
  ("appearance", "The dragon head usually resembles a red dragon.", "Description"),
  ("behaviour", "Cruel predator that enjoys tormenting prey.", "Behavior")]),
 C("Young Red Shadow Dragon", "shadow-dragon", "Shadow_dragon", [
  ("appearance", "Dark, translucent-scaled dragon that blends into darkness; horns point backward, spines fringe the neck, and the tail has a swimming fin.", "Description"),
  ("behaviour", "Crafty and devious, as clever as a gold dragon.", "Personality"),
  ("scale", "Large dragon; modelled about 20 ft (610 cm) long, the low end of the 20-30 ft range (provisional).", "Description (size only)"),
  ("appearance", "Often mistaken for a black dragon.", "Description"),
  ("habitat", "The Shadowfell and dark places of the world.", "Description")]),
 C("Psurlon", "psurlon", "Psurlon", [
  ("appearance", "Large-earthworm-like body with two long tubular arms and legs ending in claws, and a toothed circular maw in place of a head.", "Description"),
  ("appearance", "Faint rings mark the whole body; wears belts but rarely clothes (the reference wears a robe).", "Description"),
  ("scale", "Medium aberration; modelled about 6 ft (183 cm) tall (provisional).", "Description (size only)"),
  ("behaviour", "Powerful telepaths that sense vibrations in the dark.", "Abilities"),
  ("habitat", "Underground.", "Abilities")]),
 C("Ankylosaurus", "ankylosaurus", "Ankylosaurus", [
  ("appearance", "Quadruped herbivore covered in thick plate armour.", "Description"),
  ("combat", "Defends itself with its knobbed tail.", "Combat"),
  ("scale", "Huge beast; modelled about 20 ft (600 cm) long (provisional).", "Description (size only)"),
  ("behaviour", "Not a predator, but dangerous when threatened.", "Combat"),
  ("habitat", "Lost lands where dinosaurs survive, such as Chult.", "Ecology")]),
 C("Boar", "boar", "Boar", [
  ("appearance", "Thick brown or grey fur with sharp tusks jutting from beneath the snout.", "Description"),
  ("behaviour", "Not predatory, but ill-tempered and territorial.", "Behavior"),
  ("scale", "Medium beast; modelled about 5 ft (150 cm) long (provisional).", "Description (size only)"),
  ("combat", "Charges and gores with its tusks.", "Description"),
  ("behaviour", "Has a highly developed sense of smell.", "Description")]),
])