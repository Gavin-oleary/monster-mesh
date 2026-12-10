from pathlib import Path
p = Path(r'Z:\creatures-monsters\_pipeline\tools\record_w0710_looks.py'); t = p.read_text(encoding='utf-8')
old_d = [l for l in t.splitlines() if l.startswith(" 'drider':")][0]
new_d = " 'drider':      ('base', 'G', 'v003', 'v003', PX.format(0) + ', --close voxel --voxel-div 700 to merge a detached leg (MF-1)', '02_generation/jobs/base/spark_pixal_a2/model.glb', 'MM 5e art, shadow removed; route G', ['04_mesh/finished/base/v002 (look shown to Gavin; 2 shells)', '04_mesh/finished/base/v001 (fused shadow)'], 'w08'),"
old_o = [l for l in t.splitlines() if l.startswith(" 'ochre-jelly':")][0]
new_o = " 'ochre-jelly': ('base', 'G', 'v003', 'v003', PX.format(0) + ', --keep-largest drops the shadow slab (MF-1)', '02_generation/jobs/base/spark_pixal_a1/model.glb', 'MM 5e art keyed; route G', ['04_mesh/finished/base/v001 (look shown to Gavin; shadow slab, 2 shells)'], 'w09'),"
t = t.replace(old_d, new_d).replace(old_o, new_o); p.write_text(t, encoding='utf-8'); print('ok')
