import json
P = ["PD-03", "PD-04", "PD-07"]
def c(slug, label, fam, stance, meas, cm, surf):
    return slug, {"family": fam, "stance": stance, "route": "G", "primary_measure": meas,
                  "measures": {meas: {"cm": cm, "fact_id": f"{slug}.lore.03"}}, "canon_edition": "5e/5.5e",
                  "variants": [{"id": "base", "kind": "base", "label": label, "default": True}],
                  "materials": [{"part": "body", "surface": surf, "shading": "default_lit"}], "provisional": P}
rows = [
    c("constrictor-snake", "Constrictor snake", "serpentine", "serpentine", "length", 300, "scales"),
    c("duodrone", "Duodrone", "biped_monster", "upright_biped", "height", 122, "other"),
    c("farastu", "Farastu demodand", "biped_monster", "hunched_biped", "height", 183, "skin"),
    c("grell", "Grell", "hover", "flyer", "length", 150, "skin"),
    c("salamander", "Salamander", "serpentine", "serpentine", "length", 400, "scales"),
    c("mule", "Mule", "quadruped", "quadruped", "length", 200, "fur"),
]
out = {"format": "asot.creature_overrides", "schema_version": "0.1.0",
       "note": "Phase 4 wave 21 provisional overrides (Claude, 2026-12-10); facts from _lore_interim/w21. Tier B: 5e art and IotR minis (bases keyed off).",
       "notes": {s: f"{d['variants'][0]['label']}, {d['measures'][d['primary_measure']]['cm']} cm {d['primary_measure']}." for s, d in rows},
       "creatures": dict(rows)}
json.dump(out, open(r"Z:\creatures-monsters\_pipeline\_inputs\w21\w21_overrides.json", "w", encoding="utf-8"), indent=1)
print("ok", len(rows))

