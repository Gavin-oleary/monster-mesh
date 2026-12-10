import json, shutil
B = 'Z:/creatures-monsters/_pipeline/_batches/'
chg = {'w03': {'owlbear': {'rig': '07_rig/base/skintokens_a1/owlbear_skintokens.glb', 'motion_tag': 'motion_proof_qs_st_v001', 'export_ver': 'v002'}},
       'w02': {'manticore': {'motion_tag': 'motion_proof_qs_v001', 'export_ver': 'v002'}}}
for w, m in chg.items():
    p = B + w + '.wave.json'; shutil.copy(p, p + '.bak_qs')
    d = json.load(open(p, encoding='utf-8-sig'))
    for c in d['creatures']:
        if c['slug'] in m: c.update(m[c['slug']]); print(w, c)
    open(p, 'w', encoding='utf-8').write(json.dumps(d, indent=2))
