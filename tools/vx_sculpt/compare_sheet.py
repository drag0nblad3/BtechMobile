"""Reference beside model at the same height, for checking a sculpt.

python3 tools/vx_sculpt/compare_sheet.py out.png ref.jpg render.png [render2.png ...]
Each picture is trimmed to its content, scaled to one height and laid side by
side, with faint horizontal guides every tenth of the height so features can be
compared level for level (knee, hip, shoulder, head).
"""
import sys

from PIL import Image, ImageChops, ImageDraw

H = 900


def trim(img):
    rgb = img.convert("RGB")
    bg = Image.new("RGB", rgb.size, rgb.getpixel((0, 0)))
    box = ImageChops.difference(rgb, bg).point(lambda v: 255 if v > 24 else 0).getbbox()
    return rgb.crop(box) if box else rgb


def sheet(out, paths):
    tiles = []
    for p in paths:
        t = trim(Image.open(p))
        tiles.append(t.resize((max(1, int(t.width * H / t.height)), H)))
    pad = 40
    w = sum(t.width for t in tiles) + pad * (len(tiles) + 1)
    img = Image.new("RGB", (w, H + 2 * pad), "white")
    x = pad
    for t in tiles:
        img.paste(t, (x, pad))
        x += t.width + pad
    d = ImageDraw.Draw(img)
    for k in range(11):
        y = pad + int(H * k / 10)
        d.line([(0, y), (w, y)], fill=(255, 120, 120), width=1)
    img.save(out)


if __name__ == "__main__":
    sheet(sys.argv[1], sys.argv[2:])
