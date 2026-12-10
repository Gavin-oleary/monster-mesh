"""Wave 2 try a3: flameskull from the 4e art (solid three-quarter skull). Drops the bright flame halo and white
background by flood from the border (bright pixels), keeps the darker skull. Writes gen/w02_flameskull_<eng>_a3
and a preview _batches/w02/gen/_flameskull_a3_preview.png.
Usage: prep_w02_a3.py [vmin]"""
import colorsys, json, sys
from collections import deque
from pathlib import Path
from PIL import Image, ImageFilter
ROOT = Path(r'Z:\creatures-monsters\_pipeline'); SRC = Path(r'Z:\creatures-monsters'); GEN = ROOT / '_batches' / 'w02' / 'gen'
VMIN = float(sys.argv[1]) if len(sys.argv) > 1 else 0.62


def flood_drop(im, test):
    im = im.convert('RGBA'); px = im.load(); w, h = im.size

    def hit(x, y):
        r, g, b, _ = px[x, y]; hh, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        return test(hh * 360, s, v)
    gone = bytearray(w * h); q = deque()
    border = [(x, y) for x in range(w) for y in (0, h - 1)] + [(x, y) for y in range(h) for x in (0, w - 1)]
    for x, y in border:
        if not gone[y * w + x] and hit(x, y): gone[y * w + x] = 1; q.append((x, y))
    while q:
        x, y = q.popleft()
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < w and 0 <= ny < h and not gone[ny * w + nx] and hit(nx, ny):
                gone[ny * w + nx] = 1; q.append((nx, ny))
    a = Image.new('L', im.size, 0); ap = a.load()
    for y in range(h):
        for x in range(w): ap[x, y] = 0 if gone[y * w + x] else 255
    a = a.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(3))
    # keep only the largest opaque blob (the skull); flame fragments go
    ap = a.load(); lab = [0] * (w * h); best, bestn, n = 0, 0, 0
    for y0 in range(h):
        for x0 in range(w):
            if ap[x0, y0] > 127 and not lab[y0 * w + x0]:
                n += 1; cnt = 0; q = deque([(x0, y0)]); lab[y0 * w + x0] = n
                while q:
                    x, y = q.popleft(); cnt += 1
                    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        if 0 <= nx < w and 0 <= ny < h and ap[nx, ny] > 127 and not lab[ny * w + nx]:
                            lab[ny * w + nx] = n; q.append((nx, ny))
                if cnt > bestn: best, bestn = n, cnt
    for y in range(h):
        for x in range(w):
            if lab[y * w + x] != best: ap[x, y] = 0
    a = a.filter(ImageFilter.GaussianBlur(1.2))
    im.putalpha(a); bb = a.point(lambda t: 255 if t > 40 else 0).getbbox()
    return im.crop((max(0, bb[0] - 20), max(0, bb[1] - 20), min(w, bb[2] + 20), min(h, bb[3] + 20)))


src = SRC / 'Flameskull' / 'Flameskull 4e.jpg'
im = flood_drop(Image.open(src), lambda h, s, v: v > VMIN)
s = min(im.size)
if s < 900:
    k = 900 / s; im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
prev = Image.new('RGBA', im.size, (255, 0, 255, 255)); prev.alpha_composite(im); prev.convert('RGB').save(GEN / '_flameskull_a3_preview.png')
for eng in ('t2hi3d', 'pixal'):
    d = GEN / f'w02_flameskull_{eng}_a3'; d.mkdir(parents=True, exist_ok=True)
    im.save(d / 'ref.png')
    base = {'engine': 'trellis2', 'refine': 'hi3d', 'refine_res': 1024} if eng == 't2hi3d' else {'engine': 'pixal3d'}
    (d / 'spec.json').write_text(json.dumps(dict(base, pivot='base', seed=1, faces=400000, texture=4096, size_cm=30, measure='length')), encoding='ascii')
    (d / 'source.txt').write_text(str(src), encoding='utf-8'); print(d.name, im.size)
