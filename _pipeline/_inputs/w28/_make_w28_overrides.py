import json
P = ["PD-03", "PD-04", "PD-07"]
def c(slug, label, fam, stance, meas, cm, surf):
    return slug, {"family": fam, "stance": stance, "route": "G", "primary_measure": meas,
                  "measures": {meas: {"cm": cm, "fact_id": f"{slug}.lore.03"}}, "canon_edition": "5e/5.5e",
                  "variants": [{"id": "base", "kind": "base", "label": label, "default": True}],
                  "materials": [{"part": "body", "surface": surf, "shading": "default_lit"}], "provisional": P}
rows = [
    c("hydroloth", "Hydroloth", "biped_monster", "hunched_biped", "height", 152, "skin"),
    c("marut", "Marut", "biped_monster", "upright_biped", "height", 300, "metal"),
    c("gray-slaad", "Gray slaad", "biped_monster", "hunched_biped", "height", 183, "skin"),
    c("green-slaad", "Green slaad", "biped_monster", "hunched_biped", "height", 244, "skin"),
    c("quasit", "Quasit", "biped_monster", "hunched_biped", "height", 61, "skin"),
    c("red-abishai", "Red abishai", "biped_monster", "upright_biped", "height", 244, "scales"),
]
out = {"format": "asot.creature_overrides", "schema_version": "0.1.0",
       "note": "Phase 4 wave 28 provisional overrides (Claude, 2026-12-10); facts from _lore_interim/w28. Tier B: 5e art and wash bg keyed.",
       "notes": {s: f"{d['variants'][0]['label']}, {d['measures'][d['primary_measure']]['cm']} cm {d['primary_measure']}." for s, d in rows},
       "creatures": dict(rows)}
json.dump(out, open(r"Z:\creatures-monsters\_pipeline\_inputs\w28\w28_overrides.json", "w", encoding="utf-8"), indent=1)
print("ok", len(rows))

