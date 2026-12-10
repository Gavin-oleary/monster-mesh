import json
P = ["PD-03", "PD-04", "PD-07"]
def c(slug, label, fam, stance, meas, cm, surf):
    return slug, {"family": fam, "stance": stance, "route": "G", "primary_measure": meas,
                  "measures": {meas: {"cm": cm, "fact_id": f"{slug}.lore.03"}}, "canon_edition": "5e/5.5e",
                  "variants": [{"id": "base", "kind": "base", "label": label, "default": True}],
                  "materials": [{"part": "body", "surface": surf, "shading": "default_lit"}], "provisional": P}
rows = [
    c("beholder-zombie", "Beholder zombie", "hover", "flyer", "length", 183, "skin"),
    c("clockwork-horror", "Clockwork horror", "many_legged", "quadruped", "length", 120, "metal"),
    c("death-slaad", "Death slaad", "biped_monster", "hunched_biped", "height", 244, "skin"),
    c("draegloth", "Draegloth", "biped_monster", "hunched_biped", "height", 244, "fur"),
    c("bodak", "Bodak", "biped_monster", "upright_biped", "height", 183, "skin"),
]
out = {"format": "asot.creature_overrides", "schema_version": "0.1.0",
       "note": "Phase 4 wave 25 provisional overrides (Claude, 2026-12-10); facts from _lore_interim/w25. Tier B: 5e art and wash bg keyed.",
       "notes": {s: f"{d['variants'][0]['label']}, {d['measures'][d['primary_measure']]['cm']} cm {d['primary_measure']}." for s, d in rows},
       "creatures": dict(rows)}
json.dump(out, open(r"Z:\creatures-monsters\_pipeline\_inputs\w25\w25_overrides.json", "w", encoding="utf-8"), indent=1)
print("ok", len(rows))

