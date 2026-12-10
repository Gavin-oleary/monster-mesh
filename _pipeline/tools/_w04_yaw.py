import json, shutil
from pathlib import Path
p = Path(r'Z:\creatures-monsters\_pipeline\_batches\w04.wave.json')
shutil.copy(p, str(p) + '.bak_v1')
w = json.loads(p.read_text())
# Facing fix from lineup_v001 (Claude 2026-12-09): ettercap + yeti head toward +Y (facing away) -> mesh_yaw 180
YAW = {'ettercap': 180, 'yeti': 180}
for c in w['creatures']:
    if c['slug'] in YAW: c['mesh_yaw'] = YAW[c['slug']]
p.write_text(json.dumps(w, indent=1))
print([(c['slug'], c.get('mesh_yaw')) for c in w['creatures']])
B = Path(r'Z:\creatures-monsters\_pipeline\_batches')
t = (B / 'w03' / 'restage_v2.cmd').read_text()
t = t.replace('findstr /c:STAGE_DONE _batches\\w04\\batch_runner.log', 'findstr /c:RESTAGE_DONE _batches\\W03TMP\\batch_runner_v2.log')
t = t.replace('w03', 'w04').replace('W03TMP', 'w03')
t = t.replace('basilisk 75, gargoyle 115, rust-monster 0, hill-giant 45 mesh_yaw; waits for w04 stage', 'ettercap + yeti mesh_yaw 180; waits for w03 restage')
(B / 'w04' / 'restage_v2.cmd').write_text(t)
print(t)
