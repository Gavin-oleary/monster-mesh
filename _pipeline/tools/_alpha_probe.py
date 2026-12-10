import sys
from pathlib import Path
from PIL import Image
R = Path(r'Z:\creatures-monsters')
for folder in sys.argv[1:]:
    d = R / folder
    for f in sorted(d.iterdir()) if d.exists() else []:
        if f.suffix.lower() not in ('.png', '.jpg', '.jpeg', '.webp', '.gif'): continue
        try:
            im = Image.open(f); a = ''
            if im.mode in ('RGBA', 'LA', 'P'):
                x = im.convert('RGBA').getchannel('A'); h = x.histogram(); a = f'alpha0={sum(h[:10])/sum(h):.2f}'
            print(folder, '|', f.name, im.size, im.mode, a)
        except Exception as e: print(folder, '|', f.name, 'ERR', e)
