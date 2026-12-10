"""Wave-1 look sheet: one row per candidate = source art | mesh three-quarter | side | back | scale check (180 cm figure).
python w01_look_sheet.py <pipeline root> <out.jpg> slug:ver:job [...]"""
import json, glob, sys
from pathlib import Path
from PIL import Image, ImageDraw
R = Path(sys.argv[1]); out = Path(sys.argv[2])
rows = [a.split(':') for a in sys.argv[3:]]
C = 360; cols = ['ref', 'three_quarter_front', 'side_left', 'back', 'scale_check']
sheet = Image.new('RGB', (C * len(cols), (C + 28) * len(rows)), (34, 34, 36)); d = ImageDraw.Draw(sheet)
for r, (s, ver, job) in enumerate(rows):
    home = R / 'creatures' / s; y = r * (C + 28)
    b = json.loads((home / '00_brief/creature.json').read_text(encoding='utf-8')); pm = b['scale']['primary_measure']
    d.text((6, y + 6), f"{b['identity']['name']}  candidate {ver} ({job})  {pm} {b['scale']['measures'][pm]['cm']} cm", fill=(255, 255, 255))
    for c, k in enumerate(cols):
        p = glob.glob(str(home / f'02_generation/jobs/base/{job}/ref.*'))[0] if k == 'ref' else home / f'08_review/views/base/{ver}/{k}.png'
        im = Image.open(p).convert('RGBA'); bg = Image.new('RGBA', im.size, (70, 70, 74, 255)); bg.alpha_composite(im); im = bg.convert('RGB')
        im.thumbnail((C - 8, C - 8)); sheet.paste(im, (c * C + 4 + (C - 8 - im.width) // 2, y + 26 + (C - 8 - im.height) // 2))
sheet.save(out, quality=88); print('SHEET', out)
