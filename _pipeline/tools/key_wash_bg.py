"""Key a light painted wash background (low saturation, bright, connected to the image border).
python key_wash_bg.py IN OUT.png [--v 0.6] [--s 0.35]  -> RGBA png with largest blob kept, holes filled; also OUT_preview.jpg"""
import sys, argparse
import numpy as np
from PIL import Image
from scipy import ndimage
ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--v', type=float, default=0.6); ap.add_argument('--s', type=float, default=0.35)
a = ap.parse_args()
im = np.asarray(Image.open(a.src).convert('RGB')).astype(float) / 255
mx = im.max(2); mn = im.min(2); s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
cand = ndimage.binary_opening((mx > a.v) & (s < a.s), iterations=1)
lab, n = ndimage.label(cand)
border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
big = set(i for i, sz in enumerate(ndimage.sum(cand, lab, range(1, n + 1)), 1) if sz > 0.004 * cand.size)
fg = ~np.isin(lab, list(border | big))
fg = ndimage.binary_opening(fg, iterations=2)
lab2, n2 = ndimage.label(fg); sizes = ndimage.sum(fg, lab2, range(1, n2 + 1))
keep = lab2 == (np.argmax(sizes) + 1)
print('fg_frac', round(float(keep.mean()), 3))
out = np.dstack([(im * 255).astype(np.uint8), (keep * 255).astype(np.uint8)])
img = Image.fromarray(out, 'RGBA'); img.save(a.out)
prev = Image.new('RGB', img.size, (255, 0, 255)); prev.paste(img, (0, 0), img); prev.save(a.out[:-4] + '_preview.jpg')
