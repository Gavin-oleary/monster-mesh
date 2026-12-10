"""One high-resolution mesh review page per creature for Gavin's final adjudication (Claude 2026-12-10).
usage: final_mesh_page.py LIST.json OUT_DIR [slug ...]
Page: header (name, status, version, size, stance, tris, note), then two rows of four 560 px tiles:
reference art | 3/4 front | front | side  /  back | top | head close-up | scale vs 180 cm figure."""
import sys, json, glob
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
rows = json.load(open(sys.argv[1], encoding='utf-8')); out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
only = set(sys.argv[3:])
def font(n, bold=True):
    for f in (('C:/Windows/Fonts/segoeuib.ttf' if bold else 'C:/Windows/Fonts/segoeui.ttf'), 'C:/Windows/Fonts/arial.ttf'):
        try: return ImageFont.truetype(f, n)
        except OSError: pass
    return ImageFont.load_default()
F_BIG, F_MID, F_SM = font(64), font(30, False), font(26, False)
W = 2400; PAD = 30; GAP = 20; TW = (W - 2 * PAD - 3 * GAP) // 4; TH = 600
BG = (34, 34, 38); TILE = (62, 62, 68); FG = (236, 236, 236); DIM = (165, 165, 172)
COL = {'Approved by you': (46, 125, 70), 'Held by you': (150, 95, 30), 'Parked by you': (110, 60, 60)}
def tile(p, crop=None):
    t = Image.new('RGB', (TW, TH), TILE)
    try:
        im = Image.open(p).convert('RGBA')
        bb = im.getchannel('A').getbbox()
        if bb: 
            m = int(max(bb[2] - bb[0], bb[3] - bb[1]) * 0.04)
            im = im.crop((max(0, bb[0] - m), max(0, bb[1] - m), min(im.width, bb[2] + m), min(im.height, bb[3] + m)))
        im.thumbnail((TW - 16, TH - 16), Image.LANCZOS)
        base = Image.new('RGBA', im.size, TILE + (255,)); base.alpha_composite(im)
        t.paste(base.convert('RGB'), ((TW - im.width) // 2, (TH - im.height) // 2))
    except Exception:
        ImageDraw.Draw(t).text((20, TH // 2), 'not available', font=F_SM, fill=(220, 120, 120))
    return t
n = 0
for r in rows:
    s = r['slug']
    if only and s not in only: continue
    home = ROOT / 'creatures' / s; fin = home / '04_mesh' / 'finished' / 'base' / r['ver']
    vd = home / '08_review' / 'views' / 'base' / r['ver']
    if not (vd / 'front.png').exists():
        c = sorted(glob.glob(str(home / '08_review' / 'views' / 'base' / 'v*' / 'front.png')))
        vd = Path(c[-1]).parent if c else vd
    ref = (glob.glob(str(home / '02_generation' / 'jobs' / 'base' / (r['job'] or '*') / 'ref.*')) or glob.glob(str(home / '01_references' / '**' / '*.png'), recursive=True) or [''])[0]
    rd = fin / 'renders'
    tiles = [('reference art used', ref), ('3/4 front', rd / 'three_quarter.png'), ('front', rd / 'front.png'), ('side', rd / 'side.png'),
             ('back', rd / 'back.png'), ('top', vd / 'top.png'), ('head close-up', vd / 'head_front.png'), ('scale: grey figure is 180 cm', vd / 'scale_check.png')]
    H = 170 + 2 * (TH + 54) + PAD
    pg = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(pg)
    d.text((PAD, 18), r['name'], font=F_BIG, fill=FG)
    x = PAD + d.textlength(r['name'], font=F_BIG) + 36
    st = r['status']; cw = d.textlength(st, font=F_MID) + 36
    d.rounded_rectangle((x, 34, x + cw, 84), 12, fill=COL.get(st, (55, 85, 140))); d.text((x + 18, 38), st, font=F_MID, fill=(255, 255, 255))
    size = f"{r['measure']} {int(r['cm']) if r['cm'] else '?'} cm" if r['measure'] else ''
    tris = f"{int(r['tris']):,} tris" if r['tris'] else ''
    meta = '   |   '.join(x for x in [f"mesh {r['ver']}", r['job'], size, (r['stance'] or '').replace('_', ' '), tris] if x)
    d.text((PAD, 104), meta, font=F_SM, fill=DIM)
    if r.get('note'): d.text((PAD, 136), 'Note: ' + r['note'][:150], font=F_SM, fill=(240, 200, 120))
    y = 170
    for i, (lab, p) in enumerate(tiles):
        col, row = i % 4, i // 4
        tx = PAD + col * (TW + GAP); ty = y + row * (TH + 54)
        pg.paste(tile(p), (tx, ty)); d.text((tx + 6, ty + TH + 10), lab, font=F_SM, fill=FG)
    pg.save(out / f'{s}.jpg', quality=88, optimize=True); n += 1
print('OK', n)
