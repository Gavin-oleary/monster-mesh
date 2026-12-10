"""Wave review sheet: per creature, the Unreal close-up then walk / first attack / death frames from the motion proof.
w01_motion_review_sheet.py <root> <lineup_dir> <out.jpg> slug:Asset ..."""
import sys, os, json
from PIL import Image, ImageDraw
root, lineup, out = sys.argv[1:4]; items = [a.split(':') for a in sys.argv[4:]]
px = 300; cols = 4; lab = 170
S = Image.new('RGB', (lab + px * cols, px * len(items) + 30), (28, 28, 30)); g = ImageDraw.Draw(S)
for j, h in enumerate(['Unreal (staging)', 'walk', 'first attack', 'death']): g.text((lab + j * px + 8, 8), h, fill=(220, 220, 220))
for r, (slug, asset) in enumerate(items):
    y = 30 + r * px; d = os.path.join(root, 'creatures', slug, '07_rig', 'base', 'motion_proof_v001')
    man = json.load(open(os.path.join(d, 'clip_manifest.json')))
    atk = next((c['id'] for c in man['clips'] if c['id'].startswith('attack_')), None)
    g.text((8, y + px // 2 - 10), slug, fill=(235, 235, 235)); g.text((8, y + px // 2 + 8), f"{len(man['clips'])} clips", fill=(170, 170, 170))
    ue = os.path.join(lineup, slug + '.png')
    if os.path.exists(ue):
        im = Image.open(ue).convert('RGB'); w, h = im.size; s = min(w, h); im = im.crop(((w - s) // 2, (h - s) // 2, (w + s) // 2, (h + s) // 2))
        S.paste(im.resize((px, px)), (lab, y))
    for j, (cid, k) in enumerate([('move_walk', 1), (atk, 1), ('death', 2)]):
        p = os.path.join(d, 'review', f'{cid}_{k}.png')
        if cid and os.path.exists(p): S.paste(Image.open(p).convert('RGB').resize((px, px)), (lab + (j + 1) * px, y))
S.save(out, quality=86); print('SHEET', out)
