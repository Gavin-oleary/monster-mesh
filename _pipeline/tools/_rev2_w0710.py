from pathlib import Path
p = Path(r'Z:\creatures-monsters\_pipeline\tools\record_w0710_looks.py'); t = p.read_text(encoding='utf-8')
a = "    step(p, 'mesh_source', {'job_records': jr, 'candidate_meshes': str(rawp)"
assert a in t
t = t.replace(a, "    candp = rawp\n    if RV != 'v001': candp = st / 'mesh_source' / var / RV / rawp.name; shutil.copy2(rawp, candp)  # same raw, new artifact path\n    step(p, 'mesh_source', {'job_records': jr, 'candidate_meshes': str(candp)", 1)
p.write_text(t, encoding='utf-8'); print('ok')
