# Curated, paraphrased lore facts for Phase 4 wave 28 (tier B). Same shape as facts_w21.py.
# Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w30\w30_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

def C(name, slug, wiki, facts):
    return slug, {"name": name, "index_id": f"{slug}-creature", "wiki": [wiki], "fluff": [],
                  "facts": [(k, t, f"wiki-{wiki}", sec) for k, t, sec in facts], "conflicts": []}

CREATURES = dict([
 C("Molydeus", "molydeus", "Molydeus", [
  ("appearance", "Enormous muscular humanoid demon with crimson skin, clawed hands, a wolf or hyena head and a serpent growing from its neck.", "Description"),
  ("behaviour", "Faithful enforcer of its demon lord's will among other demons.", "Personality"),
  ("scale", "Huge fiend; modelled about 12 ft (366 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Wields a rune-carved demonic weapon, usually a greataxe; the serpent head bites.", "Description"),
  ("habitat", "The Abyss.", "Description")]),
 C("Orthon", "orthon", "Orthon", [
  ("appearance", "Hulking humanoid devil with stone-like skin, metal plates bolted into its flesh and rotten tusks.", "Description"),
  ("behaviour", "Lives for battle and the thrill of the hunt; loyal to its archduke.", "Personality"),
  ("scale", "Large fiend; modelled about 9 ft (274 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Infernal dagger and a brass crossbow.", "Description"),
  ("habitat", "The Nine Hells.", "Description")]),
 C("Bone Devil", "osyluth", "Osyluth", [
  ("appearance", "Gaunt, skeletal devil with dry taut skin, a skull-like head and a giant scorpion tail.", "Description"),
  ("behaviour", "Cruel overseer that polices lesser devils.", "Description"),
  ("scale", "Large fiend; modelled about 9 ft (274 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Claws and a venomous sting.", "Description"),
  ("habitat", "The Nine Hells.", "Description")]),
 C("Spined Devil", "spinagon", "Spinagon", [
  ("appearance", "Small gargoyle-like winged devil bristling with spines, with long talons and dull red eyes.", "Description"),
  ("behaviour", "Travels in cackling flocks; serves as a messenger.", "Personality"),
  ("scale", "Small fiend; modelled about 3 ft (91 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Fork, bite and flung flaming spines from its tail.", "Description"),
  ("habitat", "The Nine Hells.", "Description")]),
 C("Retriever", "retriever", "Retriever", [
  ("appearance", "Giant spider-like construct with four blade-tipped forelegs, four walking legs and six eyes peering from its carapace.", "Description"),
  ("behaviour", "Near-mindless hunter built to fetch its quarry for its drow masters.", "Behavior"),
  ("scale", "Large construct; modelled about 16 ft (500 cm) leg span (provisional).", "Description (size only)"),
  ("combat", "Foreleg blades and eye beams.", "Description"),
  ("habitat", "The Abyss and the Underdark.", "Description")]),
])
