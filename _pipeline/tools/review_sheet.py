"""One readable review page per creature, stacked (Claude 2026-12-10).
Each creature gets a labelled band: big name, finished-mesh renders (3/4 front, side, back), the Unreal close-up,
then two motion rows (move + attack) cropped from its motion proof sheet.
usage: review_sheet.py OUT_DIR TITLE slug|mesh_ver|unreal_png|motion_jpg ...
Writes OUT_DIR/<slug>.jpg (one per creature) and OUT_DIR/ALL.jpg (all stacked)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
out_dir = Path(sys.argv[1]); title = sys.argv[2]; specs = sys.argv[3:]
out_dir.mkdir(parents=True, exist_ok=True)
def font(n):
    for f in ('C:/Windows/Fonts/segoeuib.ttf', 'C:/Windows/Fonts/arialbd.ttf'):
        try: return ImageFont.truetype(f, n)
        except OSError: pass
    return ImageFont.load_default()
F_BIG, F_SM = font(56), font(26)
W = 2400; TILE = 560; BG = (38, 38, 42); FG = (235, 235, 235)
def fit(im, w, h):
    im = im.convert('RGB'); im.thumbnail((w, h)); c = Image.new('RGB', (w, h), (70, 70, 76)); c.paste(im, ((w - im.width) // 2, (h - im.height) // 2)); return c
def crop_rows(sheet, rows):
    s = Image.open(sheet).convert('RGB'); rh = 200; lw = 150
    n = s.height // rh
    out = []
    for r in rows:
        if r < n: out.append(s.crop((lw, r * rh, s.width, (r + 1) * rh)))
    return out
bands = []
for spec in specs:
    slug, ver, ue, mo, tag = spec.split('|')
    name = slug.replace('-', ' ').title()
    rd = ROOT / 'creatures' / slug / '04_mesh' / 'finished' / 'base' / ver / 'renders'
    views = [('3/4 front', rd / 'three_quarter.png'), ('side', rd / 'side.png'), ('back', rd / 'back.png'), ('in Unreal', Path(ue))]
    import json; ids = [c['id'] for c in json.load(open(ROOT / 'creatures' / slug / '07_rig' / 'base' / tag / 'clip_manifest.json'))['clips']]
    pick = [next((i for i, c in enumerate(ids) if c.startswith('move')), 1), next((i for i, c in enumerate(ids) if 'attack' in c or c.startswith(('bite', 'claw', 'slam', 'breath', 'lash', 'constrict', 'swallow'))), 2)]
    mrows = crop_rows(mo, pick); mlabs = ['motion: ' + ids[i] for i in pick]
    H = 90 + TILE + 50 + 350 * len(mrows) + 30
    b = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(b)
    d.text((30, 14), name, font=F_BIG, fill=FG)
    d.text((30 + d.textlength(name, font=F_BIG) + 30, 38), f'finished mesh {ver}  |  {title}', font=F_SM, fill=(170, 170, 175))
    x = 30; tw = (W - 60 - 3 * 20) // 4
    for lab, p in views:
        try:
            im = Image.open(p)
            if lab == 'in Unreal': im = im.crop((int(im.width * 0.25), int(im.height * 0.2), int(im.width * 0.75), int(im.height * 0.9)))
            t = fit(im, tw, TILE)
        except Exception: t = Image.new('RGB', (tw, TILE), (70, 30, 30))
        b.paste(t, (x, 90)); d.text((x + 10, 90 + TILE + 8), lab, font=F_SM, fill=FG); x += tw + 20
    y = 90 + TILE + 50
    for lab, row in zip(mlabs, mrows):
        d.text((30, y + 150), lab, font=F_SM, fill=FG)
        r = row.resize((int(row.width * 330 / row.height), 330)); b.paste(r, (330, y)); y += 350
    b.save(out_dir / f'{slug}.jpg', quality=85); bands.append(b)
H = sum(x.height for x in bands) + 12 * len(bands)
all_ = Image.new('RGB', (W, H), (15, 15, 15)); y = 0
for x in bands: all_.paste(x, (0, y)); y += x.height + 12
all_.save(out_dir / 'ALL.jpg', quality=80)
print('OK', len(bands), all_.size)
