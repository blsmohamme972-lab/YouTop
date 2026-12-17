"""A contact sheet of a kit module: every drawing its SHEET names, each rendered as the player draws it.
    python3 sheet.py <module> <out.png> [--cols 3]
The module lists them:  SHEET = [("name shown under it", lambda: svg_body, "viewBox"), ...]"""
import sys, os, importlib, tempfile
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
from look import render
from PIL import Image, ImageDraw, ImageFont
def main():
    mod = importlib.import_module(sys.argv[1]); out = sys.argv[2]
    cols = int(sys.argv[sys.argv.index('--cols') + 1]) if '--cols' in sys.argv else 3
    import sb
    tiles = []
    for name, fn, vb in mod.SHEET:
        f = tempfile.mktemp(suffix='.png'); render(sb.SVG(vb, fn()), f, '--width', '720')
        tiles.append((name, Image.open(f).convert('RGB'))); os.unlink(f)
    W = 720; H = max(t.height for _, t in tiles) + 40; rows = -(-len(tiles) // cols)
    sh = Image.new('RGB', (cols * W, rows * H), (243, 240, 234)); d = ImageDraw.Draw(sh)
    try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22)
    except Exception: font = ImageFont.load_default()
    for i, (name, t) in enumerate(tiles):
        x, y = (i % cols) * W, (i // cols) * H
        sh.paste(t, (x, y)); d.text((x + 16, y + H - 34), name, fill=(40, 40, 40), font=font)
    sh.save(out); print(out, sh.size)
if __name__ == '__main__': main()
