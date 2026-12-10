"""Build one turnaround strip JPG per creature from its latest mesh review renders.

Reads Z:/creatures-monsters/_pipeline/creatures/<slug>/08_review/views/base/vNNN/*.png
(read-only) and writes examples/turnarounds/<slug>.jpg plus examples/README.md.
"""
import re
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

LIVE = Path(sys.argv[1] if len(sys.argv) > 1 else r"Z:/creatures-monsters/_pipeline/creatures")
OUT = Path(__file__).resolve().parent.parent / "examples"
VIEWS = ["front", "three_quarter_front", "side_left", "back", "top"]
CELL = 360
BG = (38, 40, 44)


def latest_version(slug_dir: Path):
    base = slug_dir / "08_review" / "views" / "base"
    vs = sorted((p for p in base.glob("v[0-9][0-9][0-9]") if p.is_dir()), key=lambda p: p.name)
    for v in reversed(vs):
        if all((v / f"{n}.png").exists() for n in VIEWS[:4]):
            return v
    return None


def cell(path: Path) -> Image.Image:
    im = Image.open(path).convert("RGBA")
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    im.thumbnail((CELL - 16, CELL - 16), Image.LANCZOS)
    tile = Image.new("RGB", (CELL, CELL), BG)
    tile.paste(im, ((CELL - im.width) // 2, (CELL - im.height) // 2), im)
    return tile


def build(slug_dir: Path, font) -> str | None:
    v = latest_version(slug_dir)
    if not v:
        return None
    views = [n for n in VIEWS if (v / f"{n}.png").exists()]
    strip = Image.new("RGB", (CELL * len(views), CELL + 28), BG)
    for i, n in enumerate(views):
        strip.paste(cell(v / f"{n}.png"), (i * CELL, 28))
    ImageDraw.Draw(strip).text((10, 6), f"{slug_dir.name}  {v.name}", fill=(220, 220, 220), font=font)
    dst = OUT / "turnarounds" / f"{slug_dir.name}.jpg"
    strip.save(dst, "JPEG", quality=78, optimize=True, progressive=True)
    return v.name


def main() -> None:
    (OUT / "turnarounds").mkdir(parents=True, exist_ok=True)
    try:
        font = ImageFont.truetype("arial.ttf", 16)
    except OSError:
        font = ImageFont.load_default()
    rows = []
    for d in sorted(p for p in LIVE.iterdir() if p.is_dir() and not p.name.startswith(".")):
        try:
            ver = build(d, font)
        except Exception as e:  # keep going; one bad render shouldn't stop the set
            print(f"skip {d.name}: {e}", file=sys.stderr)
            continue
        if ver:
            rows.append((d.name, ver))
    lines = ["# Example turnarounds", "",
             f"Mesh review renders for {len(rows)} creatures (latest finished mesh version each): "
             "front, three-quarter, side, back, top. Flat Workbench light from `render_views.py`, "
             "downscaled to JPG. Rebuild with `python tools/build_examples.py`.", ""]
    lines += [f"### {s} ({v})\n![{s}](turnarounds/{s}.jpg)\n" for s, v in rows]
    (OUT / "README.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"{len(rows)} strips written")


if __name__ == "__main__":
    main()
