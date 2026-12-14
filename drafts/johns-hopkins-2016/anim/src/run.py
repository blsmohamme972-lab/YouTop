"""python3 run.py <n> : builds lesson n from l/<n>.py (-> ../jh-q<n>.json), previews it, and makes compact
sheets of the key moments in $YOUTOP_SHEETS (default /tmp/youtop-sheets). Needs YOUTOP_IMAGES (the image library)
and YOUTOP_EXPORT (a folder made by tools/content/publish.py --export)."""
import sys, os, json, subprocess, runpy
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
REPO = os.path.abspath(os.path.join(S, '..', '..', '..', '..'))
EXPORT = os.environ.get('YOUTOP_EXPORT', '/tmp/youtop-export')
SHEETS = os.environ.get('YOUTOP_SHEETS', '/tmp/youtop-sheets')
key, _, num = sys.argv[1].rpartition(':'); key = key or 'jh'; n = int(num)
os.environ['YOUTOP_ANIM_BOOK'] = key
import sb; sb.BOOK = key; BID, PAT, _ = sb.BOOKS[key]; lid = PAT % n
runpy.run_path(os.path.join(S, 'l', '%d.py' % n) if key == 'jh' else os.path.join(S, 'l', key, '%d.py' % n))
tag = str(n) if key == 'jh' else '%s-%d' % (key, n)
env = dict(os.environ)
r = subprocess.run([sys.executable, 'tools/anim/anim.py', 'preview', 'drafts/%s/anim/%s.json' % (BID, lid), '--published', EXPORT], cwd=REPO, env=env, capture_output=True, text=True)
out = r.stdout + r.stderr
keep = [l for l in out.splitlines() if not l.strip().startswith('/home') and 'Look at these' not in l]
print('\n'.join(keep))
b = REPO + '/drafts/%s/anim/build/' % BID + lid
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
sheet(plain, '%s/%s-p.png' % (SHEETS, tag), 4, crop=(120, 900), w=400)
if os.environ.get('YOUTOP_COMPACT'):
    for i in range(0, len(art), 12): sheet(art[i:i + 12], '%s/%s-c%d.png' % (SHEETS, tag, i // 12 + 1), 4, crop=(150, 800), w=400)
else:
    for i in range(0, len(art), 6):
        sheet(art[i:i + 6], '%s/%s-a%d.png' % (SHEETS, tag, i // 6 + 1), 3, crop=(150, 800))
