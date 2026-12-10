import glob, sys, io, json, struct
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(sys.argv[1])
def glb_images(p):
    b = open(p, 'rb').read(); jl = struct.unpack('<I', b[12:16])[0]; js = json.loads(b[20:20 + jl]); bin0 = 20 + jl + 8
    out = []
    for im in js.get('images', []):
        bv = js['bufferViews'][im['bufferView']]; o = bin0 + bv.get('byteOffset', 0)
        out.append(Image.open(io.BytesIO(b[o:o + bv['byteLength']])).convert('RGB'))
    return out, js
for s in ['ogre', 'troglodyte', 'xorn', 'mimic', 'roper', 'behir']:
    h = R / 'creatures' / s
    ref = np.asarray(Image.open(glob.glob(str(h / '02_generation/jobs/base/spark_t2hi3d_a1/ref.*'))[0]).convert('RGB'), float)
    m = ref.min(axis=2) < 225; rm = ref[m].mean(0)
    ims, js = glb_images(h / '02_generation/jobs/base/spark_t2hi3d_a1/model.glb')
    raw = np.asarray(ims[0], float).reshape(-1, 3); raw = raw[raw.sum(1) > 15].mean(0) if ims else None
    bc = glob.glob(str(h / '04_mesh/finished/base/v001/textures/*BC*'))
    fm = np.asarray(Image.open(bc[0]).convert('RGB'), float).reshape(-1, 3); fm = fm[fm.sum(1) > 15].mean(0)
    print(s, 'ref', rm.round(), 'spark_tex0', None if raw is None else raw.round(), 'finished_BC', fm.round(), len(ims), 'imgs')
