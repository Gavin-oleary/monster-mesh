"""Build Spark job folders (ref.png + spec.json + source.txt) for a wave from a small JSON plan.

python prep_wave_gen.py PLAN.json [slug ...]
PLAN = {"wave": "w03", "try": "a1", "jobs": [{"slug", "folder", "file", "key": true, "measure", "cm", "engines": ["t2hi3d", "pixal"]}]}
key: near-white background flood-keyed from the border (key_white_bg.py), then only the largest opaque blob is kept
(drops captions, sketches, specks). Small images are upscaled to a short side of >= 900 px.
Writes _batches/<wave>/gen/<wave>_<slug>_<eng>_<try>/ ."""
import json, subprocess, sys
from collections import deque
from pathlib import Path
from PIL import Image, ImageFilter
ROOT = Path(r'Z:\creatures-monsters\_pipeline'); SRC = Path(r'Z:\creatures-monsters'); PY = sys.executable
T2 = {'engine': 'trellis2', 'refine': 'hi3d', 'refine_res': 1024, 'pivot': 'base', 'seed': 1, 'faces': 400000, 'texture': 4096}
PX = {'engine': 'pixal3d', 'pivot': 'base', 'seed': 1, 'faces': 400000, 'texture': 4096}


def drop(im, test, flood):
    """Transparent where test(sat, val) holds; flood=True only for pixels connected to the transparent area."""
    import colorsys
    px = im.load(); w, h = im.size
    def hit(x, y):
        r, g, b, a = px[x, y]
        if a < 16: return True
        _, s_, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255); return test(s_, v)
    gone = bytearray(w * h)
    if flood:
        q = deque()
        for y in range(h):
            for x in range(w):
                if px[x, y][3] < 16: gone[y * w + x] = 1; q.append((x, y))
        while q:
            x, y = q.popleft()
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if 0 <= nx < w and 0 <= ny < h and not gone[ny * w + nx] and hit(nx, ny): gone[ny * w + nx] = 1; q.append((nx, ny))
    else:
        for y in range(h):
            for x in range(w): gone[y * w + x] = 1 if hit(x, y) else 0
    a = im.getchannel('A')
    for y in range(h):
        for x in range(w):
            if gone[y * w + x]: a.putpixel((x, y), 0)
    im.putalpha(a.filter(ImageFilter.MinFilter(3))); return im


def largest_blob(im):
    a = im.getchannel('A').point(lambda t: 255 if t > 40 else 0); w, h = a.size; ap = a.load()
    lab = bytearray(w * h); best, bestn, cur = None, 0, []
    for y0 in range(h):
        for x0 in range(w):
            if ap[x0, y0] and not lab[y0 * w + x0]:
                lab[y0 * w + x0] = 1; q = deque([(x0, y0)]); cur = []
                while q:
                    x, y = q.popleft(); cur.append(y * w + x)
                    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        if 0 <= nx < w and 0 <= ny < h and ap[nx, ny] and not lab[ny * w + nx]: lab[ny * w + nx] = 1; q.append((nx, ny))
                if len(cur) > bestn: best, bestn = cur, len(cur)
    keep = bytearray(w * h)
    for i in best or []: keep[i] = 1
    m = Image.frombytes('L', (w, h), bytes(255 if k else 0 for k in keep)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    al = Image.composite(im.getchannel('A'), Image.new('L', im.size, 0), m); im.putalpha(al)
    bb = al.point(lambda t: 255 if t > 40 else 0).getbbox()
    return im.crop((max(0, bb[0] - 20), max(0, bb[1] - 20), min(w, bb[2] + 20), min(h, bb[3] + 20)))


plan = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')); only = set(sys.argv[2:])
wave, tr = plan['wave'], plan.get('try', 'a1'); OUT = ROOT / '_batches' / wave / 'gen'
for j in plan['jobs']:
    if only and j['slug'] not in only: continue
    src = SRC / j['folder'] / j['file']
    tmp = OUT / f"_{j['slug']}_keyed.png"; OUT.mkdir(parents=True, exist_ok=True)
    s0 = Image.open(src); has_alpha = s0.mode in ('RGBA', 'LA', 'P') and s0.convert('RGBA').getchannel('A').getextrema()[0] < 16
    if j.get('key', True):
        if has_alpha: im = s0.convert('RGBA')   # already cut out: keep its alpha
        else:
            subprocess.run([PY, str(ROOT / 'tools' / 'key_white_bg.py'), str(src), str(tmp)], check=True)
            im = Image.open(tmp).convert('RGBA')
        if j.get('drop') == 'white': im = drop(im, lambda s_, v: s_ < 0.12 and v > 0.86, False)   # enclosed white (wing / tail loops)
        if j.get('drop') == 'pale': im = drop(im, lambda s_, v: s_ < 0.15 and v > 0.7, True)     # pale splash / ground wash
        im = largest_blob(im)
    else:
        im = Image.open(src).convert('RGBA')
    s = min(im.size)
    if s < 900:
        k = 900 / s; im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    prev = Image.new('RGBA', im.size, (255, 0, 255, 255)); prev.alpha_composite(im); prev.convert('RGB').save(OUT / f"_{j['slug']}_preview.jpg")
    for eng in j.get('engines', ['t2hi3d', 'pixal']):
        d = OUT / f"{wave}_{j['slug']}_{eng}_{tr}"; d.mkdir(parents=True, exist_ok=True)
        im.save(d / 'ref.png')
        spec = dict(T2 if eng == 't2hi3d' else PX, size_cm=j['cm'], measure=j['measure'])
        (d / 'spec.json').write_text(json.dumps(spec), encoding='ascii'); (d / 'source.txt').write_text(str(src), encoding='utf-8')
        print(d.name, im.size)
