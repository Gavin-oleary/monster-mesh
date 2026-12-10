# Curated, paraphrased lore facts for Phase 4 wave 27 (tier B). Same shape as facts_w21.py.
# Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w27\w27_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

def C(name, slug, wiki, facts):
    return slug, {"name": name, "index_id": f"{slug}-creature", "wiki": [wiki], "fluff": [],
                  "facts": [(k, t, f"wiki-{wiki}", sec) for k, t, sec in facts], "conflicts": []}

CREATURES = dict([
 C("Gibbering Mouther", "gibbering-mouther", "Gibbering_mouther", [
  ("appearance", "Large blob made entirely of mouths and eyes; with them closed it looks like a lump of earth.", "Description"),
  ("behaviour", "Babbles constantly, maddening those who hear it.", "Description"),
  ("scale", "Medium aberration; modelled about 5 ft (150 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Bites with many mouths and spits blinding spittle.", "Description"),
  ("habitat", "The Underdark.", "Description")]),
 C("Gynosphinx", "gynosphinx", "Gynosphinx", [
  ("appearance", "Winged lion-bodied sphinx with a woman's head.", "Intro"),
  ("behaviour", "The female sphinx subrace; a keeper of secrets and riddles.", "Intro"),
  ("scale", "Large monstrosity; modelled about 10 ft (300 cm) long (provisional).", "Intro (size only)"),
  ("combat", "Claws and casts spells.", "Intro"),
  ("habitat", "Ancient ruins and lairs guarding knowledge.", "Intro")]),
 C("Giant Frog", "giant-frog", "Giant_frog", [
  ("appearance", "Matches a normal frog in every way except its size.", "Description"),
  ("combat", "Grabs prey with a long tongue and swallows it.", "Description"),
  ("scale", "Medium beast; modelled about 4 ft (120 cm) long (provisional).", "Description (size only)"),
  ("behaviour", "Ambush hunter in water and marsh.", "Description"),
  ("habitat", "Swamps, marshes and lakes.", "Description")]),
 C("Mindwitness", "mindwitness", "Mindwitness", [
  ("appearance", "Beholder-like orb with a large central eye and ten eyestalks on top.", "Description"),
  ("appearance", "Lamprey-like mouth ringed by four large octopus-like tentacles.", "Description"),
  ("scale", "Large aberration; modelled about 6 ft (183 cm) long including tentacles (provisional).", "Description (size only)"),
  ("behaviour", "A beholder transformed by mind flayers into a telepathic relay.", "Description"),
  ("habitat", "Mind flayer colonies in the Underdark.", "Description")]),
])