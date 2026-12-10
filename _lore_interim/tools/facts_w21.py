# Curated, paraphrased lore facts for Phase 4 wave 21 (tier B). Same shape as facts_w20.py.
# Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w21\w21_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

def C(name, slug, wiki, facts):
    return slug, {"name": name, "index_id": f"{slug}-creature", "wiki": [wiki], "fluff": [],
                  "facts": [(k, t, f"wiki-{wiki}", sec) for k, t, sec in facts], "conflicts": []}

CREATURES = dict([
 C("Constrictor Snake", "constrictor-snake", "Constrictor_snake", [
  ("appearance", "Like an ordinary snake but much larger, with large scales, inward-curving fangs and powerful muscles.", "Description"),
  ("behaviour", "Ambush predator that drops from above or creeps up on sleeping prey.", "Combat"),
  ("scale", "Large beast; modelled about 10 ft (300 cm) long (provisional).", "Description (size only)"),
  ("combat", "Bites to anchor its prey, then coils around it and squeezes.", "Combat"),
  ("habitat", "Jungles, swamps and forests.", "Description")]),
 C("Duodrone", "duodrone", "Duodrone", [
  ("appearance", "Block-shaped modron with two spindly arms, two spindly legs, small wings, a central eye and a large mouth.", "Description"),
  ("behaviour", "Obeys the modron hierarchy absolutely; rogue duodrones are hunted down.", "Personality"),
  ("scale", "Medium construct; modelled about 4 ft (122 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Fights with fists or javelins when ordered.", "Combat"),
  ("habitat", "Mechanus.", "Description")]),
 C("Farastu Demodand", "farastu", "Farastu", [
  ("appearance", "Slender, emaciated demodand with long limbs, long-nailed hands and a large oblong head full of teeth.", "Description"),
  ("appearance", "Coated in black, tar-like ooze that constantly drips to the ground.", "Description"),
  ("scale", "Medium fiend; modelled about 6 ft (183 cm) tall (provisional).", "Description (size only)"),
  ("behaviour", "Hateful and resentful of its low rank among demodands.", "Personality"),
  ("habitat", "Carceri.", "Personality")]),
 C("Grell", "grell", "Grell", [
  ("appearance", "Sightless floating brain with a hooked beak and a mass of tentacles.", "Intro"),
  ("appearance", "Wrinkled damp hide from pale pink-grey to purple-pink, darker with age.", "Anatomy"),
  ("scale", "Medium aberration; modelled about 5 ft (150 cm) from brain to tentacle tips (provisional).", "Anatomy (size only)"),
  ("behaviour", "Ambush hunter from the Far Realm that floats silently above prey.", "Anatomy"),
  ("habitat", "The Underdark.", "Anatomy")]),
 C("Salamander", "salamander", "Salamander", [
  ("appearance", "Serpentine fire creature with a humanoid torso, head and arms, and spines on head, arms and back.", "Description"),
  ("behaviour", "Greedy and cruel; skilled metalsmiths living in feudal societies.", "Personality"),
  ("scale", "Large elemental; modelled about 13 ft (400 cm) long (provisional).", "Description (size only)"),
  ("combat", "Wields spears and constricts foes with its tail; its skin burns at a touch.", "Combat"),
  ("habitat", "The Elemental Plane of Fire.", "Society")]),
 C("Mule", "mule", "Mule", [
  ("appearance", "Cross between a horse and a donkey, bred as a pack animal; the reference carries packs.", "Intro"),
  ("behaviour", "Sure-footed, hardy and longer-lived than a horse; faster and smarter than a donkey.", "Abilities"),
  ("scale", "Medium beast; modelled about 6.5 ft (200 cm) long (provisional).", "Intro (size only)"),
  ("combat", "Kicks with its hooves when threatened.", "Abilities"),
  ("habitat", "Farms, roads and towns across the Realms.", "History")]),
])
