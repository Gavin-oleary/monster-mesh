import json
P = ["PD-03", "PD-04", "PD-07"]
def c(slug, label, fam, stance, meas, cm, surf):
    return slug, {"family": fam, "stance": stance, "route": "G", "primary_measure": meas,
                  "measures": {meas: {"cm": cm, "fact_id": f"{slug}.lore.03"}}, "canon_edition": "5e/5.5e",
                  "variants": [{"id": "base", "kind": "base", "label": label, "default": True}],
                  "materials": [{"part": "body", "surface": surf, "shading": "default_lit"}], "provisional": P}
rows = [
    c("flail-snail", "Flail snail", "serpentine", "serpentine", "length", 300, "other"),
    c("gauth", "Gauth", "hover", "flyer", "length", 150, "skin"),
    c("giant-fire-beetle", "Giant fire beetle", "many_legged", "quadruped", "length", 60, "chitin"),
    c("hippogriff", "Hippogriff", "winged_quadruped", "quadruped", "length", 300, "other"),
    c("intellect-devourer", "Intellect devourer", "quadruped", "quadruped", "length", 60, "skin"),
    c("gray-render", "Gray render", "biped_monster", "hunched_biped", "height", 274, "skin"),
    c("giant-lynx", "Giant lynx", "quadruped", "quadruped", "length", 180, "fur"),
]
out = {"format": "asot.creature_overrides", "schema_version": "0.1.0",
       "note": "Phase 4 wave 26 provisional overrides (Claude, 2026-12-10); facts from _lore_interim/w26. Tier B: 5e art and wash bg keyed.",
       "notes": {s: f"{d['variants'][0]['label']}, {d['measures'][d['primary_measure']]['cm']} cm {d['primary_measure']}." for s, d in rows},
       "creatures": dict(rows)}
json.dump(out, open(r"Z:\creatures-monsters\_pipeline\_inputs\w26\w26_overrides.json", "w", encoding="utf-8"), indent=1)
print("ok", len(rows))

