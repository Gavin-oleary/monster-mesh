import json
P = ["PD-03", "PD-04", "PD-07"]
def c(slug, label, fam, stance, meas, cm, surf):
    return slug, {"family": fam, "stance": stance, "route": "G", "primary_measure": meas,
                  "measures": {meas: {"cm": cm, "fact_id": f"{slug}.lore.03"}}, "canon_edition": "5e/5.5e",
                  "variants": [{"id": "base", "kind": "base", "label": label, "default": True}],
                  "materials": [{"part": "body", "surface": surf, "shading": "default_lit"}], "provisional": P}
rows = [
    c("sea-spawn", "Sea spawn", "biped_monster", "upright_biped", "height", 183, "scales"),
    c("deinonychus", "Deinonychus", "biped_monster", "hunched_biped", "length", 300, "fur"),
    c("maurezhi", "Maurezhi", "biped_monster", "hunched_biped", "height", 183, "skin"),
    c("venom-troll", "Venom troll", "biped_monster", "hunched_biped", "height", 244, "skin"),
]
out = {"format": "asot.creature_overrides", "schema_version": "0.1.0",
       "note": "Phase 4 wave 33 provisional overrides (Claude, 2026-12-10); facts from _lore_interim/w33. Tier B: 5e art and wash bg keyed.",
       "notes": {s: f"{d['variants'][0]['label']}, {d['measures'][d['primary_measure']]['cm']} cm {d['primary_measure']}." for s, d in rows},
       "creatures": dict(rows)}
json.dump(out, open(r"Z:\creatures-monsters\_pipeline\_inputs\w33\w33_overrides.json", "w", encoding="utf-8"), indent=1)
print("ok", len(rows))

