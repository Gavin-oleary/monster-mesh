"""Clear near-grey pixels (v > V, saturation < S) of an RGBA ref, optionally only in the bottom FRAC of the opaque bbox, then keep the largest blob.
python _pale_key.py IN OUT.png [--v 0.6] [--s 0.06] [--bottom 0] -> OUT + OUT_preview.jpg"""
import argparse
import numpy as np
from PIL import Image
from scipy import ndimage
ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--v', type=float, default=0.6); ap.add_argument('--vmax', type=float, default=1.01); ap.add_argument('--s', type=float, default=0.06); ap.add_argument('--bottom', type=float, default=0.0); ap.add_argument('--nofill', action='store_true')
a = ap.parse_args()
im = np.asarray(Image.open(a.src).convert('RGBA')).astype(float) / 255
rgb, al = im[..., :3], im[..., 3] > 0.5
mx = rgb.max(2); mn = rgb.min(2); s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
kill = (mx > a.v) & (mx < a.vmax) & (s < a.s) & al
if a.bottom > 0:
    rows = np.where(al.any(1))[0]; top, bot = rows.min(), rows.max(); cut = int(bot - (bot - top) * a.bottom)
    kill[:cut] = False
keep = al & ~kill
keep = ndimage.binary_opening(keep, iterations=1)
lab, n = ndimage.label(keep)
if n:
    sizes = ndimage.sum(keep, lab, range(1, n + 1)); keep = lab == (1 + int(np.argmax(sizes)))
keep = keep if a.nofill else ndimage.binary_fill_holes(keep)
out = (im * 255).astype(np.uint8); out[..., 3] = np.where(keep, 255, 0)
Image.fromarray(out).save(a.out)
pv = np.where(keep[..., None], out[..., :3], np.array([255, 0, 255], np.uint8)); Image.fromarray(pv.astype(np.uint8)).save(a.out.replace('.png', '_preview.jpg'), quality=80)
print('fg_frac', round(float(keep.mean()), 3), 'killed', int(kill.sum()))
