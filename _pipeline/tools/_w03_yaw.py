import json, shutil
from pathlib import Path
p = Path(r'Z:\creatures-monsters\_pipeline\_batches\w03.wave.json')
shutil.copy(p, str(p) + '.bak_v1')
w = json.loads(p.read_text())
# Facing fix from lineup_v001 head-bone direction (Claude 2026-12-09): mesh_yaw = -90 - atan2(dy, dx), rounded to 5 deg
YAW = {'basilisk': 75, 'gargoyle': 115, 'rust-monster': 0, 'hill-giant': 45}
for c in w['creatures']:
    if c['slug'] in YAW: c['mesh_yaw'] = YAW[c['slug']]
p.write_text(json.dumps(w, indent=1))
print([(c['slug'], c.get('mesh_yaw')) for c in w['creatures']])
