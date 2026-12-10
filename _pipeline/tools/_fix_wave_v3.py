import json, shutil
B = 'Z:/creatures-monsters/_pipeline/_batches/'
p = B + 'w03.wave.json'
d = json.load(open(p, encoding='utf-8-sig'))
for c in d['creatures']:
    if c['slug'] == 'hill-giant':
        c['mesh_yaw'] = -45
    print('w03', c['slug'], c.get('mesh_yaw'), c.get('rig'))
open(p, 'w', encoding='utf-8').write(json.dumps(d, indent=2))
p = B + 'w04.wave.json'
shutil.copy(p, p + '.bak_v2')
d = json.load(open(p, encoding='utf-8-sig'))
for c in d['creatures']:
    if c['slug'] == 'umber-hulk':
        c['rig'] = '07_rig/base/skintokens_a1/umber-hulk_skintokens.glb'
        c['motion_tag'] = 'motion_proof_st_v001'
    print('w04', c['slug'], c.get('mesh_yaw'), c.get('rig'), c.get('motion_tag'))
open(p, 'w', encoding='utf-8').write(json.dumps(d, indent=2))
