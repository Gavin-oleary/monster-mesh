"""Survey reference images for a list of creature folders: one labelled contact sheet per creature.
python ref_survey.py <out_dir> "Fire giant" "Bulette" ...   (folders under Z:\\creatures-monsters)"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
SRC = Path(r'Z:\creatures-monsters'); out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
T = 300
for name in sys.argv[2:]:
    files = [f for f in sorted((SRC / name).iterdir()) if f.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp')]
    cells = []
    for f in files:
        try:
            im = Image.open(f); w, h = im.size; bg = Image.new('RGB', im.size, (255, 0, 255))
            im = im.convert('RGBA'); bg.paste(im, mask=im.split()[3]); im = bg
        except Exception as e:
            print('skip', f.name, e); continue
        im.thumbnail((T, T)); c = Image.new('RGB', (T, T + 34), (40, 40, 40)); c.paste(im, ((T - im.width) // 2, 0))
        d = ImageDraw.Draw(c); d.text((4, T + 2), f.name[:44], fill=(255, 255, 255)); d.text((4, T + 18), f'{w}x{h}', fill=(255, 255, 0))
        cells.append(c); print(name, '|', f.name, f'{w}x{h}')
    if not cells: continue
    cols = 4; rows = (len(cells) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * T, rows * (T + 34)), (20, 20, 20))
    for i, c in enumerate(cells): sheet.paste(c, ((i % cols) * T, (i // cols) * (T + 34)))
    sheet.save(out / f'{name.replace(" ", "_")}_refs.jpg', quality=85)
