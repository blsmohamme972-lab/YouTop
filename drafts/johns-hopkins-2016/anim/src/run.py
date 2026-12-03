"""python3 run.py <n> : builds lesson n from l/<n>.py (-> ../jh-q<n>.json), previews it, and makes compact
sheets of the key moments in $YOUTOP_SHEETS (default /tmp/youtop-sheets). Needs YOUTOP_IMAGES (the image library)
and YOUTOP_EXPORT (a folder made by tools/content/publish.py --export)."""
import sys, os, json, subprocess, runpy
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
REPO = os.path.abspath(os.path.join(S, '..', '..', '..', '..'))
EXPORT = os.environ.get('YOUTOP_EXPORT', '/tmp/youtop-export')
SHEETS = os.environ.get('YOUTOP_SHEETS', '/tmp/youtop-sheets')
n = int(sys.argv[1]); lid = 'jh-q%04d' % n
runpy.run_path(os.path.join(S, 'l', '%d.py' % n))
env = dict(os.environ)
r = subprocess.run([sys.executable, 'tools/anim/anim.py', 'preview', 'drafts/johns-hopkins-2016/anim/%s.json' % lid, '--published', EXPORT], cwd=REPO, env=env, capture_output=True, text=True)
out = r.stdout + r.stderr
keep = [l for l in out.splitlines() if not l.strip().startswith('/home') and 'Look at these' not in l]
print('\n'.join(keep))
b = REPO + '/drafts/johns-hopkins-2016/anim/build/' + lid
if not os.path.exists(b + '/keys.json'): sys.exit(1)
from PIL import Image
keys = json.load(open(b + '/keys.json'))['keys']
art = [k for k in keys if 'draw' in k['label'] or 'figure' in k['label']]
plain = [k for k in keys if k not in art]
os.makedirs(SHEETS, exist_ok=True)
def sheet(ks, name, per, crop=None, w=None):
    ims = []
    for k in ks:
        im = Image.open(b + '/preview/' + k['file']).convert('RGB')
        if crop: im = im.crop((0, crop[0], im.width, crop[1]))
        if w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        ims.append(im)
    if not ims: return
    W, H = ims[0].size; rows = -(-len(ims) // per)
    sh = Image.new('RGB', (per * W + 8 * (per - 1), rows * H + 8 * (rows - 1)), (70, 70, 70))
    for i, im in enumerate(ims): sh.paste(im, ((i % per) * (W + 8), (i // per) * (H + 8)))
    sh.save(name); print(name, sh.size)
sheet(plain, '%s/%d-p.png' % (SHEETS, n), 4, crop=(120, 900), w=400)
for i in range(0, len(art), 6):
    sheet(art[i:i + 6], '%s/%d-a%d.png' % (SHEETS, n, i // 6 + 1), 3, crop=(150, 800))
