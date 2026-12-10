"""Drop a pale ground/snow base from a keyed RGBA ref (Claude 2026-12-09).
python _unbase.py IN.png OUT.png [--frac 0.12] [--v 0.75] [--s 0.12] : in the bottom FRAC of the opaque bbox, pixels brighter than V with
saturation under S are cleared; then only the largest blob is kept. Writes OUT_preview.jpg."""
import argparse
import numpy as np
from PIL import Image
from scipy import ndimage
ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--frac', type=float, default=0.12); ap.add_argument('--v', type=float, default=0.75); ap.add_argument('--s', type=float, default=0.12)
a = ap.parse_args()
im = np.asarray(Image.open(a.src).convert('RGBA')).astype(float)
rgb = im[..., :3] / 255; op = im[..., 3] > 0
mx = rgb.max(2); mn = rgb.min(2); s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
rows = np.where(op.any(1))[0]; y0, y1 = rows[0], rows[-1]; cut = y1 - a.frac * (y1 - y0)
yy = np.arange(op.shape[0])[:, None] * np.ones_like(op)
keep = op & ~((yy > cut) & (mx > a.v) & (s < a.s))
keep = ndimage.binary_opening(keep, iterations=2)
lab, n = ndimage.label(keep)
if n:
    sz = ndimage.sum(keep, lab, range(1, n + 1)); keep = lab == (1 + int(np.argmax(sz)))
out = im.copy(); out[..., 3] = np.where(keep, 255, 0)
Image.fromarray(out.astype(np.uint8)).save(a.out)
prev = np.where(keep[..., None], im[..., :3], np.array([255, 0, 255]))
Image.fromarray(prev.astype(np.uint8)).save(a.out.rsplit('.', 1)[0] + '_preview.jpg')
print('fg_frac', round(keep.mean(), 3))
