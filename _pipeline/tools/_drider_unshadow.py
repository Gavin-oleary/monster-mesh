"""One-off (Claude 2026-12-09): drop the painted grey ground shadow and enclosed white gaps from the keyed drider ref."""
import numpy as np
from PIL import Image
from scipy import ndimage
p = r'Z:\creatures-monsters\Drider\_review\drider_5e_keyed.png'
im = np.asarray(Image.open(p).convert('RGBA')).astype(float)
rgb = im[..., :3] / 255; a = im[..., 3] > 0
mx = rgb.max(2); mn = rgb.min(2); s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
H = a.shape[0]; yy = np.arange(H)[:, None] * np.ones_like(a)
drop = ((mx > 0.82) & (s < 0.12)) | ((yy > 0.78 * H) & (mx > 0.28) & (s < 0.18))
keep = a & ~drop
keep = ndimage.binary_opening(keep, iterations=1)
lab, n = ndimage.label(keep)
if n:
    sizes = ndimage.sum(keep, lab, range(1, n + 1)); keep = lab == (1 + int(np.argmax(sizes)))
out = im.copy(); out[..., 3] = np.where(keep, 255, 0)
Image.fromarray(out.astype(np.uint8)).save(p)
prev = np.where(keep[..., None], im[..., :3], np.array([255, 0, 255]))
Image.fromarray(prev.astype(np.uint8)).save(p.replace('.png', '_preview.jpg'))
print('fg_frac', round(keep.mean(), 3))
