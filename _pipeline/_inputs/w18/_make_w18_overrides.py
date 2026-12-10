import json
P = ["PD-03", "PD-04", "PD-07"]
def c(slug, label, fam, stance, meas, cm, surf):
    return slug, {"family": fam, "stance": stance, "route": "G", "primary_measure": meas,
                  "measures": {meas: {"cm": cm, "fact_id": f"{slug}.lore.03"}}, "canon_edition": "5e/5.5e",
                  "variants": [{"id": "base", "kind": "base", "label": label, "default": True}],
                  "materials": [{"part": "body", "surface": surf, "shading": "default_lit"}], "provisional": P}
rows = [
    c("dimetrodon", "Dimetrodon", "quadruped", "quadruped", "length", 300, "scales"),
    c("giant-crab", "Giant crab", "many_legged", "quadruped", "length", 120, "chitin"),
    c("giant-sea-horse", "Giant sea horse", "serpentine", "serpentine", "length", 300, "scales"),
    c("giant-venomous-snake", "Giant venomous snake", "serpentine", "serpentine", "length", 300, "scales"),
    c("hellwasp", "Hellwasp", "hover", "flyer", "length", 240, "chitin"),
    c("kelubar", "Kelubar demodand", "biped_monster", "hunched_biped", "height", 213, "skin"),
    c("awakened-tree", "Awakened tree", "biped_monster", "upright_biped", "height", 600, "wood"),
    c("monodrone", "Monodrone", "biped_monster", "upright_biped", "height", 91, "other"),
]
out = {"format": "asot.creature_overrides", "schema_version": "0.1.0",
       "note": "Phase 4 wave 18 provisional overrides (Claude, 2026-12-10); facts from _lore_interim/w18. Refs are IotR miniature photos with bases keyed off.",
       "notes": {s: f"{d['variants'][0]['label']}, {d['measures'][d['primary_measure']]['cm']} cm {d['primary_measure']}." for s, d in rows},
       "creatures": dict(rows)}
json.dump(out, open(r"Z:\creatures-monsters\_pipeline\_inputs\w18\w18_overrides.json", "w", encoding="utf-8"), indent=1)
print("ok", len(rows))
