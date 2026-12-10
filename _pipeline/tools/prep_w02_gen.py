"""Wave 2: build Spark job folders (ref.png + spec.json) under _batches/w02/gen/<job>/ from the chosen source art.
White backgrounds are keyed out (key_white_bg); small images are upscaled so the short side is >= 900 px."""
import json, subprocess, sys
from pathlib import Path
from PIL import Image
ROOT = Path(r'Z:\creatures-monsters\_pipeline'); SRC = Path(r'Z:\creatures-monsters'); OUT = ROOT / '_batches' / 'w02' / 'gen'
PY = sys.executable
T2 = {'engine': 'trellis2', 'refine': 'hi3d', 'refine_res': 1024, 'pivot': 'base', 'seed': 1, 'faces': 400000, 'texture': 4096}
PX = {'engine': 'pixal3d', 'pivot': 'base', 'seed': 1, 'faces': 400000, 'texture': 4096}
# slug, folder, file, key white bg?, measure, cm, engines
JOBS = [
    ('fire-giant', 'Fire giant', 'FireGiant-5e.jpg', True, 'height', 549, ['t2hi3d', 'pixal']),
    ('bronze-dragon', 'Bronze dragon', 'Monster Manual 5e - Dragon, Bronze - p107.jpg', True, 'length', 1500, ['t2hi3d', 'pixal']),
    ('bulette', 'Bulette', 'Bulette - Todd Lockwood.jpg', True, 'length', 366, ['t2hi3d', 'pixal']),
    ('displacer-beast', 'Displacer beast', 'Monster Manual 5e - Displacer Beast - p81.jpg', True, 'length', 305, ['t2hi3d', 'pixal']),
    ('manticore', 'Manticore', 'Monster Manual 5e - Manticore - p213.jpg', True, 'length', 457, ['t2hi3d', 'pixal']),
    ('earth-elemental', 'Earth elemental', 'Earth elemental 5e.jpg', True, 'height', 366, ['t2hi3d', 'pixal']),
    ('flameskull', 'Flameskull', 'Flameskull - 5e.png', False, 'height', 30, ['t2hi3d', 'pixal']),
]
only = set(sys.argv[1:])
for slug, folder, fn, key, measure, cm, engines in JOBS:
    if only and slug not in only: continue
    src = SRC / folder / fn
    for eng in engines:
        job = f'w02_{slug}_{eng}_a1'; d = OUT / job; d.mkdir(parents=True, exist_ok=True); ref = d / 'ref.png'
        if key:
            subprocess.run([PY, str(ROOT / 'tools' / 'key_white_bg.py'), str(src), str(ref)], check=True)
        else:
            Image.open(src).convert('RGBA').save(ref)
        im = Image.open(ref); s = min(im.size)
        if s < 900:
            k = 900 / s; im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); im.save(ref)
        spec = dict(T2 if eng == 't2hi3d' else PX, size_cm=cm, measure=measure)
        (d / 'spec.json').write_text(json.dumps(spec), encoding='ascii')
        (d / 'source.txt').write_text(str(src), encoding='utf-8')
        print(job, Image.open(ref).size)
