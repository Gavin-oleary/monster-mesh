"""Contact sheet: python contact_sheet.py out.jpg title img1 img2 ... (Pillow; grey background, labels, 6 per row)."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
out, title, files = sys.argv[1], sys.argv[2], sys.argv[3:]
W = 420; COLS = min(6, max(1, len(files))); rows = (len(files) + COLS - 1) // COLS; TOP = 48; LAB = 26
try: font = ImageFont.truetype('arial.ttf', 22); small = ImageFont.truetype('arial.ttf', 16)
except Exception: font = small = ImageFont.load_default()
sheet = Image.new('RGB', (W * COLS, TOP + rows * (W + LAB)), (90, 90, 95)); d = ImageDraw.Draw(sheet)
d.text((10, 12), title, fill=(255, 255, 255), font=font)
for i, f in enumerate(files):
    r, c = divmod(i, COLS); x = c * W; y = TOP + r * (W + LAB)
    im = Image.open(f).convert('RGBA'); im.thumbnail((W, W)); bg = Image.new('RGBA', (W, W), (90, 90, 95, 255))
    bg.alpha_composite(im, ((W - im.width) // 2, (W - im.height) // 2)); sheet.paste(bg.convert('RGB'), (x, y + LAB))
    d.text((x + 8, y + 4), os.path.splitext(os.path.basename(f))[0], fill=(225, 225, 225), font=small)
sheet.save(out, quality=88); print(out)
