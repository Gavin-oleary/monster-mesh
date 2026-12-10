# Curated, paraphrased lore facts for Phase 4 wave 28 (tier B). Same shape as facts_w21.py.
# Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w29\w29_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

def C(name, slug, wiki, facts):
    return slug, {"name": name, "index_id": f"{slug}-creature", "wiki": [wiki], "fluff": [],
                  "facts": [(k, t, f"wiki-{wiki}", sec) for k, t, sec in facts], "conflicts": []}

CREATURES = dict([
 C("Marilith", "marilith", "Marilith", [
  ("appearance", "Upper body of a six-armed humanoid woman, lower body a giant green snake; a decorated weapon in each hand, bangles and jewellery.", "Description"),
  ("behaviour", "Domineering, cunning demon general who can coordinate other demons.", "Personality"),
  ("scale", "Large fiend; modelled about 16 ft (500 cm) from head to tail tip (provisional).", "Description (size only)"),
  ("combat", "Many weapon strikes per turn and a constricting tail.", "Combat"),
  ("habitat", "The Abyss.", "Description")]),
 C("Red Slaad", "red-slaad", "Red_slaad", [
  ("appearance", "Neckless toad-like biped with a huge flat head, dull red skin specked grey, large clawed hands and feet.", "Description"),
  ("behaviour", "Short-tempered, surly and not very bright.", "Personality"),
  ("scale", "Large aberration; modelled about 8 ft (244 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Pounces with claws and bite; a stunning croak.", "Combat"),
  ("habitat", "Limbo.", "Description")]),
 C("Stegosaurus", "stegosaurus", "Stegosaurus", [
  ("appearance", "Huge plant-eating dinosaur with two rows of upright bony plates along its back and a spiked tail.", "Description"),
  ("behaviour", "Herbivore that defends itself when threatened.", "Description"),
  ("scale", "Huge beast; modelled about 20 ft (600 cm) long (provisional).", "Description (size only)"),
  ("combat", "Swings its spiked tail.", "Description"),
  ("habitat", "Jungles and lost worlds such as Chult.", "Description")]),
 C("Tlincalli", "tlincalli", "Tlincalli", [
  ("appearance", "Hairless humanoid torso on the six-legged body of a giant scorpion, bony armour plates, insect-like eyes and a stinging tail.", "Description"),
  ("behaviour", "Organised warriors that patrol in squads.", "Combat"),
  ("scale", "Large monstrosity; modelled about 10 ft (300 cm) long (provisional).", "Description (size only)"),
  ("combat", "Spiked chains or bolas, claws and a venomous sting.", "Combat"),
  ("habitat", "Deserts.", "Description")]),
 C("Yeth Hound", "yeth-hound", "Yeth_hound", [
  ("appearance", "Large night-black greyhound with a strangely human-like face, red glowing eyes and short horn-like ears.", "Description"),
  ("behaviour", "Obedient pack hunter that serves evil masters and fears sunlight.", "Personality"),
  ("scale", "Large fey; modelled about 8 ft (240 cm) long (provisional).", "Description (size only)"),
  ("combat", "Bites and a baying that frightens prey.", "Description"),
  ("habitat", "Wilderness at night; dens by day.", "Personality")]),
 C("Tyrannosaurus Rex", "tyrannosaurus", "Tyrannosaurus_rex", [
  ("appearance", "Enormous bipedal predatory dinosaur with a massive head, tiny forelimbs and a heavy tail.", "Description"),
  ("behaviour", "Apex predator that hunts anything it can catch.", "Description"),
  ("scale", "Huge beast; modelled about 40 ft (1200 cm) long (provisional).", "Description (size only)"),
  ("combat", "Bites and swallows; tail sweeps.", "Description"),
  ("habitat", "Jungles and lost worlds such as Chult.", "Description")]),
])
