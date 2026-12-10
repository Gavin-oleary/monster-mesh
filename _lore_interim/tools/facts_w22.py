# Curated, paraphrased lore facts for Phase 4 wave 22 (tier B). Same shape as facts_w21.py.
# Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w22\w22_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

def C(name, slug, wiki, facts):
    return slug, {"name": name, "index_id": f"{slug}-creature", "wiki": [wiki], "fluff": [],
                  "facts": [(k, t, f"wiki-{wiki}", sec) for k, t, sec in facts], "conflicts": []}

CREATURES = dict([
 C("Froghemoth", "froghemoth", "Froghemoth", [
  ("appearance", "Huge frog-like amphibian with four tentacles, a long tongue, and three eyes on a retractable stalk.", "Description"),
  ("appearance", "Yellow belly shading to light green sides and a mottled green back and tentacles.", "Description"),
  ("scale", "Huge monstrosity; modelled about 13 ft (400 cm) tall when standing (provisional).", "Description (size only)"),
  ("behaviour", "Bullywug tribes lure froghemoths to their dens and pay them tribute in food.", "Relations"),
  ("habitat", "Swamps and marshes; young tadhemoths are fully aquatic.", "Description")]),
 C("Couatl", "couatl", "Couatl", [
  ("appearance", "Long feathered serpent with a pair of rainbow-feathered wings.", "Description"),
  ("behaviour", "Benevolent and truthful; finds lying nearly impossible and hates fiends.", "Personality"),
  ("scale", "Medium celestial; modelled about 12 ft (360 cm) long (provisional).", "Description (size only)"),
  ("combat", "Poisonous bite and crushing constriction.", "Abilities"),
  ("behaviour", "Curious scholar that seeks out others of its kind to share what it learns.", "Personality")]),
 C("Aurumvorax", "aurumvorax", "Aurumvorax", [
  ("appearance", "Small eight-legged badger-like beast with long golden fur, silver eyes and coppery claws and teeth.", "Description"),
  ("combat", "Locks its jaws on a foe and rakes with its claws; it does not let go until one of them dies.", "Combat"),
  ("scale", "Small monstrosity; modelled about 5 ft (150 cm) long including tail (provisional).", "Description (size only)"),
  ("behaviour", "Tolerates small animals but warns off larger creatures with a growling bark.", "Behavior"),
  ("habitat", "Dens dug near deposits of gold, which it eats.", "Behavior")]),
 C("Carrion Crawler", "carrion-crawler", "Carrion_crawler", [
  ("appearance", "Large pale yellow-green centipede-like aberration with eight paralysing tentacles beside its head.", "Description"),
  ("appearance", "Two eye stalks and a keen sense of smell for hunting in the dark.", "Description"),
  ("scale", "Large monstrosity; modelled about 10 ft (300 cm) long (provisional).", "Description (size only)"),
  ("behaviour", "Lays eggs in carrion or waste; hatchlings eat one another.", "Behavior"),
  ("habitat", "Caves and tunnels of the Underdark.", "Ecology")]),
 C("Giant Eagle", "giant-eagle", "Giant_eagle", [
  ("appearance", "Huge, keen-eyed bird of prey.", "Description"),
  ("behaviour", "Intelligent and proud; speaks Auran, understands Common and expects respect.", "Behavior"),
  ("scale", "Large beast; modelled with about a 20 ft (610 cm) wingspan (provisional).", "Description (size only)"),
  ("behaviour", "Sometimes allies with good creatures and serves as a mount.", "Ecology"),
  ("habitat", "Mountain ranges across Faerun.", "Habitats")]),
 C("Phoenix", "phoenix", "Phoenix", [
  ("appearance", "Enormous bird with orange, red and violet feathers, blue-violet beak and claws, and glowing ruby eyes.", "Description"),
  ("appearance", "Body made of flame in solid shape that sheds its own light.", "Description"),
  ("scale", "Gargantuan elemental; modelled with about a 40 ft (1200 cm) wingspan (provisional).", "Description (size only)"),
  ("behaviour", "Reclusive, but relentless and destructive when provoked; attacks undead on sight.", "Personality"),
  ("habitat", "The Elemental Plane of Fire.", "Description")]),
])
