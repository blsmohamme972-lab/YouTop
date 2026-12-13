#!/usr/bin/env python3
"""Lays a grid over a picture, so the places of things on it can be read off as the numbers a storyboard
wants (0 to 1 across, 0 to 1 down): for a figure scene's marks (pointer, ring, box, arrow, spot, zoom, trace,
area, flow) and its crop.

    python3 tools/anim/grid.py <picture or lib:path> <out.png> [--crop x,y,w,h] [--fine]

Look at the out.png (Read it): a line every tenth, numbered along the top and the left; --fine adds a faint
line every twentieth. With --crop the grid is laid over that part only, still numbered in the whole picture's
numbers.
"""
import argparse, os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("picture"); p.add_argument("out")
    p.add_argument("--crop"); p.add_argument("--fine", action="store_true")
    a = p.parse_args()
    src = a.picture
    if src.startswith("lib:"):
        lib = os.environ.get("YOUTOP_IMAGES")
        if not lib:
            sys.exit("set YOUTOP_IMAGES to the folder of the image library")
        src = str(Path(lib) / src[4:])
    im = Image.open(src).convert("RGB")
    x0, y0, w, h = (float(v) for v in a.crop.split(",")) if a.crop else (0.0, 0.0, 1.0, 1.0)
    W, H = im.size
    im = im.crop((round(x0 * W), round(y0 * H), round((x0 + w) * W), round((y0 + h) * H)))
    k = 1400 / im.width
    im = im.resize((1400, round(im.height * k)), Image.LANCZOS).convert("RGBA")
    over = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(over)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
    except OSError:
        font = ImageFont.load_default()
    step = 0.05 if a.fine else 0.1
    n = 0
    while n * step <= 1.0001:
        v = n * step
        major = abs(v * 10 - round(v * 10)) < 1e-6
        col = (20, 90, 220, 170 if major else 70)
        if x0 - 1e-6 <= v <= x0 + w + 1e-6:
            X = (v - x0) / w * im.width
            d.line([(X, 0), (X, im.height)], fill=col, width=2 if major else 1)
            if major:
                d.rectangle([X + 2, 2, X + 48, 28], fill=(255, 255, 255, 215)); d.text((X + 5, 3), f"{v:.1f}", fill=(20, 60, 180, 255), font=font)
        if y0 - 1e-6 <= v <= y0 + h + 1e-6:
            Y = (v - y0) / h * im.height
            d.line([(0, Y), (im.width, Y)], fill=col, width=2 if major else 1)
            if major:
                d.rectangle([2, Y + 2, 48, Y + 28], fill=(255, 255, 255, 215)); d.text((5, Y + 3), f"{v:.1f}", fill=(20, 60, 180, 255), font=font)
        n += 1
    Image.alpha_composite(im, over).convert("RGB").save(a.out)
    print(a.out, im.size)


if __name__ == "__main__":
    main()
