"""Quick motion-proof contact sheet: rows = clips, columns = the four review frames. motion_sheet.py <proof_dir> <out.jpg> [px]"""
import sys, os, json
from PIL import Image, ImageDraw
d, out = sys.argv[1], sys.argv[2]; px = int(sys.argv[3]) if len(sys.argv) > 3 else 220
man = json.load(open(os.path.join(d, 'clip_manifest.json')))
rows = [c['id'] for c in man['clips']]
S = Image.new('RGB', (px * 4 + 150, px * len(rows)), (30, 30, 30)); g = ImageDraw.Draw(S)
for r, cid in enumerate(rows):
    g.text((6, r * px + px // 2), cid, fill=(230, 230, 230))
    for k in range(4):
        p = os.path.join(d, 'review', f'{cid}_{k}.png')
        if os.path.exists(p): S.paste(Image.open(p).convert('RGB').resize((px, px)), (150 + k * px, r * px))
S.save(out, quality=85); print('SHEET', out, len(rows))
