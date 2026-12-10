# Curated, paraphrased lore facts for Phase 4 wave 25 (tier B). Same shape as facts_w21.py.
# Wiki raw pages fetched 2026-12-10 via SAGE. Third fact = scale fact (<slug>.lore.03).

FR = "https://forgottenrealms.fandom.com/wiki/"
ET = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
RETRIEVED = "2026-12-10"
PINS_FILE = r"Z:\creatures-monsters\_pipeline\_inputs\w25\w25_statblock_pins.json"

SOURCES = {
    "5et-fluff-MM":  {"kind": "5etools_fluff", "book": "Monster Manual (2014)", "edition": "5e", "file": "fluff-bestiary-mm.json"},
    "5et-fluff-XMM": {"kind": "5etools_fluff", "book": "Monster Manual (2025)", "edition": "5.5e", "file": "fluff-bestiary-xmm.json"},
}

def C(name, slug, wiki, facts):
    return slug, {"name": name, "index_id": f"{slug}-creature", "wiki": [wiki], "fluff": [],
                  "facts": [(k, t, f"wiki-{wiki}", sec) for k, t, sec in facts], "conflicts": []}

CREATURES = dict([
 C("Beholder Zombie", "beholder-zombie", "Beholder_zombie", [
  ("appearance", "Decayed, rotting beholder corpse that barely resembles its living form.", "Description"),
  ("behaviour", "Still hovers, but many of its eye rays no longer work.", "Description"),
  ("scale", "Large undead; modelled about 6 ft (183 cm) tall including eyestalks (provisional).", "Description (size only)"),
  ("combat", "Bites and fires its one working eye ray.", "Combat"),
  ("behaviour", "Mindless servant of whoever animated it.", "Description")]),
 C("Clockwork Horror", "clockwork-horror", "Clockwork_horror", [
  ("appearance", "Mechanical spider with four legs, a crystal eye on the front of its head and two small limbs below.", "Description"),
  ("appearance", "Body cast as one piece of polished metal covered in pulsing runes.", "Description"),
  ("scale", "Small construct; modelled about 4 ft (120 cm) across including legs (provisional).", "Description (size only)"),
  ("behaviour", "Works in a strict hierarchy of horror types.", "Description"),
  ("combat", "Different horror types carry different tools and weapons on their small limbs.", "Description")]),
 C("Death Slaad", "death-slaad", "Death_slaad", [
  ("appearance", "Hulking toad-like humanoid, looks the same as a grey slaad.", "Description"),
  ("behaviour", "Cruel and bent on spreading the slaad plague.", "Personality"),
  ("scale", "Medium aberration; modelled about 8 ft (244 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Claws and bites, and casts spells.", "Personality"),
  ("habitat", "Limbo.", "Personality")]),
 C("Draegloth", "draegloth", "Draegloth", [
  ("appearance", "Four-armed demon-drow hybrid with a dog-like face, black skin under fine white fur, and a pale mane.", "Description"),
  ("appearance", "Two large clawed arms and two smaller elf-like arms.", "Description"),
  ("scale", "Large fiend; modelled about 8 ft (244 cm) tall, from the 7.5-8 ft range.", "Description"),
  ("behaviour", "Born of drow priestesses and demons; serves its mother's house.", "Description"),
  ("habitat", "Drow cities of the Underdark.", "Description")]),
 C("Bodak", "bodak", "Bodak", [
  ("appearance", "Hairless, deathly pale or grey humanoid with a face twisted in mad horror and empty milky oval eyes.", "Description"),
  ("behaviour", "Undead remnant of a worshipper of evil, given over to destruction.", "Description"),
  ("scale", "Medium undead; modelled about 6 ft (183 cm) tall (provisional).", "Description (size only)"),
  ("combat", "Its death gaze withers living creatures.", "Description"),
  ("habitat", "The Abyss and places of great evil.", "Description")]),
])