# Curated, paraphrased lore facts for Phase 4 wave 28 (tier B). Same shape as facts_w21.py.
# Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w31\w31_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

def C(name, slug, wiki, facts):
    return slug, {"name": name, "index_id": f"{slug}-creature", "wiki": [wiki], "fluff": [],
                  "facts": [(k, t, f"wiki-{wiki}", sec) for k, t, sec in facts], "conflicts": []}

CREATURES = dict([
 C("Wastrilith", "wastrilith", "Wastrilith", [
  ("appearance", "Segmented eel-like demon with a humanoid upper body, clawed arms, bulging unblinking eyes and pin-like fangs.", "Description"),
  ("behaviour", "Fouls and corrupts the water around it.", "Description"),
  ("scale", "Huge fiend; modelled about 20 ft (600 cm) long (provisional).", "Description (size only)"),
  ("combat", "Bites and claws; grabs prey with its tail.", "Description"),
  ("habitat", "Abyssal waters.", "Description")]),
 C("Wereboar", "wereboar", "Wereboar", [
  ("appearance", "Hulking boar-headed humanoid in hybrid form, with tusks, coarse dark hide and a heavy maul.", "Description"),
  ("behaviour", "Ill-tempered lycanthrope that charges into battle.", "Description"),
  ("scale", "Medium monstrosity in hybrid form; modelled about 7 ft (213 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Maul and goring tusks.", "Description"),
  ("habitat", "Forests and wild lands.", "Description")]),
 C("Yagnoloth", "yagnoloth", "Yagnoloth", [
  ("appearance", "Red-scaled humanoid yugoloth with a small skeletal head, bat-wing ears and one huge knotted left arm.", "Description"),
  ("behaviour", "Negotiator and battlefield commander for yugoloth armies.", "Description"),
  ("scale", "Large fiend; modelled about 10 ft (305 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Crushing blows with the giant arm and an electrified touch.", "Description"),
  ("habitat", "Gehenna and the Lower Planes.", "Description")]),
 C("Yuan-ti Abomination", "yuan-ti-abomination", "Yuan-ti_abomination", [
  ("appearance", "Towering yuan-ti with a snake head, scaled humanoid arms and a massive serpent lower body.", "Description"),
  ("behaviour", "The purest and most powerful of the yuan-ti castes; rules temples.", "Description"),
  ("scale", "Large monstrosity; modelled about 15 ft (450 cm) long (provisional).", "Description (size only)"),
  ("combat", "Scimitar, constriction and a poisonous bite.", "Description"),
  ("habitat", "Jungle temples and ruined cities.", "Description")]),
 C("Yuan-ti Broodguard", "yuan-ti-broodguard", "Yuan-ti_broodguard", [
  ("appearance", "Emaciated scaled humanoid with no hair, small bloodshot eyes, a flicking forked tongue and black claws.", "Description"),
  ("behaviour", "Mindless guardian created from a captive by yuan-ti ritual.", "Description"),
  ("scale", "Medium monstrosity; modelled about 6 ft (183 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Bites and claws.", "Description"),
  ("habitat", "Yuan-ti temples and nurseries.", "Description")]),
])
