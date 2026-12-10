# Show keyed PNGs over magenta so leftover background is visible (Claude 2026-12-10).
# usage: _alpha_sheet.py OUT.jpg a.png b.png ...
import sys
from PIL import Image
out, files = sys.argv[1], sys.argv[2:]
H = 360
tiles = []
for f in files:
    im = Image.open(f).convert('RGBA')
    im = im.resize((max(1, int(im.width * H / im.height)), H))
    bg = Image.new('RGBA', im.size, (200, 0, 200, 255))
    bg.alpha_composite(im)
    tiles.append(bg.convert('RGB'))
W = sum(t.width for t in tiles) + 8 * len(tiles)
m = Image.new('RGB', (W, H), (30, 30, 30))
x = 0
for t in tiles:
    m.paste(t, (x, 0)); x += t.width + 8
m.thumbnail((1600, 1600))
m.save(out, quality=70)
print('OK', m.size)
