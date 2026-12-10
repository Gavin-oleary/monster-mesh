"""python _pick_montage.py OUT.jpg 'Folder|file' ...  -> labelled 3-col montage of chosen refs"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
SRC = Path(r'Z:\creatures-monsters'); T = 360
cells = []
for a in sys.argv[2:]:
    folder, f = a.split('|')
    im = Image.open(SRC / folder / f).convert('RGB'); im.thumbnail((T, T))
    c = Image.new('RGB', (T, T + 18), (40, 40, 40)); c.paste(im, ((T - im.width) // 2, 18))
    ImageDraw.Draw(c).text((4, 2), f'{folder}: {f}'[:60], fill=(255, 255, 255)); cells.append(c)
cols = 3; rows = (len(cells) + cols - 1) // cols
out = Image.new('RGB', (cols * T, rows * (T + 18)), (20, 20, 20))
for i, c in enumerate(cells): out.paste(c, ((i % cols) * T, (i // cols) * (T + 18)))
out.save(sys.argv[1], quality=80); print('OK', out.size)
