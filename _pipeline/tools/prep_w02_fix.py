"""Wave 2 try a2: cleaner references for the creatures whose a1 mesh picked up non-body pixels.
flameskull: drop the green flames (keep the skull; flames become VFX). earth-elemental: drop pale dust/splash (low saturation).
displacer-beast: drop the white inside the tentacle loops (global near-white). bulette: BG3 render (grey studio bg) instead of the dusty 3e art.
Writes _batches/w02/gen/w02_<slug>_<eng>_a2/{ref.png,spec.json,source.txt}."""
import colorsys, json, shutil, subprocess, sys
from pathlib import Path
from PIL import Image, ImageFilter
ROOT = Path(r'Z:\creatures-monsters\_pipeline'); SRC = Path(r'Z:\creatures-monsters'); GEN = ROOT / '_batches' / 'w02' / 'gen'

def drop(im, test, blur=1.2, flood=False):
    """Make pixels transparent where test(hue_deg, sat, val) holds. flood=True: only those connected to the
    existing transparent area / image border (so matching pixels inside the body survive)."""
    im = im.convert('RGBA'); px = im.load(); w, h = im.size
    a = Image.new('L', im.size, 0); ap = a.load()
    def hit(x, y):
        r, g, b, al = px[x, y]; hh, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        return al < 16 or test(hh * 360, s, v)
    if flood:
        from collections import deque
        gone = bytearray(w * h); q = deque()
        for x in range(w):
            for y in range(h):
                if (x in (0, w - 1) or y in (0, h - 1) or px[x, y][3] < 16) and hit(x, y): gone[y * w + x] = 1; q.append((x, y))
        while q:
            x, y = q.popleft()
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if 0 <= nx < w and 0 <= ny < h and not gone[ny * w + nx] and hit(nx, ny): gone[ny * w + nx] = 1; q.append((nx, ny))
        for y in range(h):
            for x in range(w): ap[x, y] = 0 if gone[y * w + x] else px[x, y][3]
    else:
        for y in range(h):
            for x in range(w): ap[x, y] = 0 if hit(x, y) else px[x, y][3]
    a = a.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(blur))
    im.putalpha(a); bb = a.point(lambda t: 255 if t > 40 else 0).getbbox()
    return im.crop((max(0, bb[0] - 20), max(0, bb[1] - 20), min(w, bb[2] + 20), min(h, bb[3] + 20)))

def job(slug, eng, im, measure, cm, src):
    d = GEN / f'w02_{slug}_{eng}_a2'; d.mkdir(parents=True, exist_ok=True)
    s = min(im.size)
    if s < 900: k = 900 / s; im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    im.save(d / 'ref.png')
    base = {'engine': 'trellis2', 'refine': 'hi3d', 'refine_res': 1024} if eng == 't2hi3d' else {'engine': 'pixal3d'}
    (d / 'spec.json').write_text(json.dumps(dict(base, pivot='base', seed=1, faces=400000, texture=4096, size_cm=cm, measure=measure)), encoding='ascii')
    (d / 'source.txt').write_text(str(src), encoding='utf-8'); print(d.name, im.size)

only = set(sys.argv[1:])
if not only or 'flameskull' in only:
    src = SRC / 'Flameskull' / 'Flameskull - 5e.png'
    # green/cyan flame: hue 70-200 with any real saturation
    im = drop(Image.open(src), lambda h, s, v: 75 <= h <= 200 and s > 0.30, flood=True)
    for e in ('t2hi3d', 'pixal'): job('flameskull', e, im, 'length', 30, src)
if not only or 'earth-elemental' in only:
    src = SRC / 'Earth elemental' / 'Earth elemental 5e.jpg'
    tmp = GEN / '_ee_keyed.png'; subprocess.run([sys.executable, str(ROOT / 'tools' / 'key_white_bg.py'), str(src), str(tmp)], check=True)
    im = drop(Image.open(tmp), lambda h, s, v: s < 0.25 and v > 0.5, flood=True)   # pale dust and splash
    for e in ('t2hi3d', 'pixal'): job('earth-elemental', e, im, 'height', 366, src)
if not only or 'displacer-beast' in only:
    src = SRC / 'Displacer beast' / 'Monster Manual 5e - Displacer Beast - p81.jpg'
    im = drop(Image.open(src), lambda h, s, v: s < 0.12 and v > 0.86, blur=0.8)
    for e in ('t2hi3d', 'pixal'): job('displacer-beast', e, im, 'length', 274, src)
if not only or 'bulette' in only:
    src = SRC / 'Bulette' / 'BGIIITBH bulette.jpg'
    im = Image.open(src).convert('RGB')   # grey studio background: the Spark BiRefNet pass removes it
    for e in ('t2hi3d', 'pixal'): job('bulette', e, im, 'length', 366, src)
