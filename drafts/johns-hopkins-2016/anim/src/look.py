"""Shows a drawing of the kit alone, at full size, as the player draws it: look at it before animating it.
    python3 look.py "<python expression giving svg>" "<viewBox>" out.png [--grid] [--width 1080] [--dark]
    python3 look.py "ext('tga')" "100 30 820 900" /tmp/ext.png
    python3 look.py "aortak.aorta(kind='typeB') + lab('l', 800, 300, 'entry tear', (650, 330))" "0 0 1000 1000" /tmp/a.png --grid
The expression sees everything of sb, atlas and parts, and every other module of this folder by its name.
--grid rules the drawing's own units over it (read coordinates for labels, flow paths and camera boxes from it)."""
import sys, os, subprocess, tempfile, importlib, glob
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
REPO = os.path.abspath(os.path.join(S, '..', '..', '..', '..'))
def render(svg, out, *flags):
    with tempfile.NamedTemporaryFile('w', suffix='.svg', delete=False, encoding='utf-8') as f: f.write(svg)
    env = dict(os.environ, PATH=os.environ.get('PATH', '') + ':/opt/node22/bin')
    try: subprocess.run(['node', os.path.join(REPO, 'tools', 'anim', 'look.js'), f.name, out, *flags], check=True, env=env)
    finally: os.unlink(f.name)
if __name__ == '__main__':
    if len(sys.argv) < 4: sys.exit(__doc__)
    ns = {}
    exec('from sb import *\nfrom atlas import *\nfrom parts import *', ns)
    for p in glob.glob(os.path.join(S, '*.py')):
        m = os.path.basename(p)[:-3]
        if m not in ('run', 'show', 'look', 'sheet'):
            try: ns[m] = importlib.import_module(m)
            except Exception as e: print('note: module %s did not load: %s' % (m, e))
    body = eval(sys.argv[1], ns)
    svg = body if body.lstrip().startswith('<svg') else ns['SVG'](sys.argv[2], body)
    render(svg, sys.argv[3], *sys.argv[4:]); print(sys.argv[3])
