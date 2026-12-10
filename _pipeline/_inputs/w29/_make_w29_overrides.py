import json
P = ["PD-03", "PD-04", "PD-07"]
def c(slug, label, fam, stance, meas, cm, surf):
    return slug, {"family": fam, "stance": stance, "route": "G", "primary_measure": meas,
                  "measures": {meas: {"cm": cm, "fact_id": f"{slug}.lore.03"}}, "canon_edition": "5e/5.5e",
                  "variants": [{"id": "base", "kind": "base", "label": label, "default": True}],
                  "materials": [{"part": "body", "surface": surf, "shading": "default_lit"}], "provisional": P}
rows = [
    c("marilith", "Marilith", "serpentine", "serpentine", "length", 500, "scales"),
    c("red-slaad", "Red slaad", "biped_monster", "hunched_biped", "height", 244, "skin"),
    c("stegosaurus", "Stegosaurus", "quadruped", "quadruped", "length", 600, "scales"),
    c("tlincalli", "Tlincalli", "many_legged", "quadruped", "length", 300, "chitin"),
    c("yeth-hound", "Yeth hound", "quadruped", "quadruped", "length", 240, "fur"),
    c("tyrannosaurus", "Tyrannosaurus rex", "biped_monster", "hunched_biped", "length", 1200, "scales"),
]
out = {"format": "asot.creature_overrides", "schema_version": "0.1.0",
       "note": "Phase 4 wave 29 provisional overrides (Claude, 2026-12-10); facts from _lore_interim/w29. Tier B: 5e art and wash bg keyed.",
       "notes": {s: f"{d['variants'][0]['label']}, {d['measures'][d['primary_measure']]['cm']} cm {d['primary_measure']}." for s, d in rows},
       "creatures": dict(rows)}
json.dump(out, open(r"Z:\creatures-monsters\_pipeline\_inputs\w29\w29_overrides.json", "w", encoding="utf-8"), indent=1)
print("ok", len(rows))

