"""Key a near-white background out of source art (flood fill from the border only, so light areas inside the creature stay).
key_white_bg.py in.png out.png [threshold=232]"""
import sys
from PIL import Image, ImageFilter
from collections import deque
src, dst = sys.argv[1], sys.argv[2]; thr = int(sys.argv[3]) if len(sys.argv) > 3 else 232
im = Image.open(src).convert('RGB'); w, h = im.size; px = im.load()
bg = bytearray(w * h); q = deque()
def light(x, y): r, g, b = px[x, y]; return min(r, g, b) >= thr
for x in range(w):
    for y in (0, h - 1):
        if light(x, y): q.append((x, y)); bg[y * w + x] = 1
for y in range(h):
    for x in (0, w - 1):
        if light(x, y) and not bg[y * w + x]: q.append((x, y)); bg[y * w + x] = 1
while q:
    x, y = q.popleft()
    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if 0 <= nx < w and 0 <= ny < h and not bg[ny * w + nx] and light(nx, ny): bg[ny * w + nx] = 1; q.append((nx, ny))
mask = Image.frombytes('L', (w, h), bytes(255 - 255 * b for b in bg)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
out = im.convert('RGBA'); out.putalpha(mask)
bbox = mask.point(lambda v: 255 if v > 20 else 0).getbbox(); pad = 20
if bbox: out = out.crop((max(0, bbox[0] - pad), max(0, bbox[1] - pad), min(w, bbox[2] + pad), min(h, bbox[3] + pad)))
out.save(dst); print('KEYED', dst, out.size, 'bg_frac', round(sum(bg) / (w * h), 3))
