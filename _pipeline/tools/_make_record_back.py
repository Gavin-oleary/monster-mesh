"""Make record_wNN_back.py from record_w02_back.py (Claude 2026-12-09)."""
from pathlib import Path
T = Path(r'Z:\creatures-monsters\_pipeline\tools')
src = (T / 'record_w02_back.py').read_text(encoding='utf-8')
W02MAP = "W01 = {'fire-giant': 'FireGiant', 'bronze-dragon': 'AdultBronzeDragon', 'bulette': 'Bulette', 'displacer-beast': 'DisplacerBeast', 'manticore': 'Manticore', 'earth-elemental': 'EarthElemental', 'flameskull': 'Flameskull'}"
W02TAGS = "TAGS = {'bronze-dragon': 'motion_proof_st_v002'}"
assert W02MAP in src and W02TAGS in src
WAVES = {
 'w03': ("{'owlbear': 'Owlbear', 'basilisk': 'Basilisk', 'gargoyle': 'Gargoyle', 'rust-monster': 'RustMonster', 'hill-giant': 'HillGiant', 'stone-golem': 'StoneGolem', 'giant-spider': 'GiantSpider'}", "{'basilisk': 'motion_proof_st_v001'}"),
 'w04': ("{'umber-hulk': 'UmberHulk', 'ettercap': 'Ettercap', 'hydra': 'Hydra', 'winter-wolf': 'WinterWolf', 'worg': 'Worg', 'yeti': 'Yeti'}", "{}"),
}
for w, (m, tags) in WAVES.items():
    t = src.replace(W02MAP, 'W01 = ' + m).replace(W02TAGS, 'TAGS = ' + tags)
    t = t.replace("'_batches' / 'w02'", f"'_batches' / '{w}'").replace('_batches/w02', f'_batches/{w}').replace('record_w02_back', f'record_{w}_back').replace('Wave-2', f'Wave-{int(w[1:])}')
    (T / f'record_{w}_back.py').write_text(t, encoding='utf-8'); print('wrote', w)
