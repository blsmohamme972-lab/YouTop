"""The mitral and tricuspid valves for the plate look: anatomy, disease, repair, replacement, endocarditis.

Three plates, each with states that morph into one another (same path commands in every state):
  mitral()     the surgeon's view of the mitral valve from the opened left atrium, with its neighbours
  lax()        the left heart cut in its long axis (aorta upper left, left atrium upper right, apex down)
  tricuspid()  the tricuspid valve from the opened right atrium
and two prostheses seen face on: bioprosthesis(), mechanical().
Every function returns an svg body (no <svg> tag). Colours come from atlas.PAL and the plate classes."""
import math, random
from atlas import PAL, tube, cut, vol, cel, artery, gloss, ground, wall3, leaf, lab, RED, BLUE, _id

# ------------------------------------------------------------------ small tools
def _n(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s

def _sp(pts, closed=True, k=1 / 6):
    """A smooth curve through pts (Catmull-Rom as cubic Beziers). A point may carry a third item "c": a sharp corner.
    The same number of points always gives the same commands, so two curves of n points morph into one another."""
    n = len(pts); P = [(p[0], p[1]) for p in pts]; cor = [len(p) > 2 for p in pts]
    def tan(i):
        if cor[i]: return (0, 0)
        a = P[(i - 1) % n] if (closed or i > 0) else P[i]
        b = P[(i + 1) % n] if (closed or i < n - 1) else P[i]
        return ((b[0] - a[0]) * k, (b[1] - a[1]) * k)
    d = f"M{_n(P[0][0])} {_n(P[0][1])}"
    for i in range(n if closed else n - 1):
        j = (i + 1) % n; t0, t1 = tan(i), tan(j)
        d += f" C{_n(P[i][0] + t0[0])} {_n(P[i][1] + t0[1])} {_n(P[j][0] - t1[0])} {_n(P[j][1] - t1[1])} {_n(P[j][0])} {_n(P[j][1])}"
    return d + (" Z" if closed else "")

def _lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
def _c(kind, i): return PAL[kind][i]
def _blob(cx, cy, r, n=9, seed=1, j=.22, sx=1.0, sy=1.0, rot=0.0):
    """A lumpy closed outline (a vegetation, a clot, a lobule of fat, a lump of calcium)."""
    rnd = random.Random(seed); pts = []
    for i in range(n):
        a = 2 * math.pi * i / n + rot; k = 1 + rnd.uniform(-j, j)
        pts.append((cx + r * k * sx * math.cos(a), cy + r * k * sy * math.sin(a)))
    return _sp(pts)

# ------------------------------------------------------------------ the mitral valve seen from the left atrium
MC = (500, 520)                 # centre of the mitral orifice
G0 = (265, 165, 215)            # the annulus in systole: half the transverse diameter, the anterior and the posterior depth
GOPEN = (263, 172, 226)         # diastole: rounder
GDIL = (292, 170, 286)          # dilated: the posterior two thirds give way, the anterior third (between the trigones) does not
GBAR = (300, 196, 270)          # Barlow: large and round

def _ann(g, phi):
    """The point of the hinge line at angle phi (degrees; 90 = middle of the anterior annulus, 270 = middle of the posterior)."""
    c, s = math.cos(math.radians(phi)), math.sin(math.radians(phi)); ry = g[1] if s > 0 else g[2]
    return (MC[0] + g[0] * c, MC[1] - ry * s)
def _nin(g, phi):
    c, s = math.cos(math.radians(phi)), math.sin(math.radians(phi)); ry = g[1] if s > 0 else g[2]
    nx, ny = ry * c, -g[0] * s; L = math.hypot(nx, ny)
    return (-nx / L, -ny / L)
def _edge(g, phi, h):
    """A point h units inside the hinge line (h < 0: outside it)."""
    (x, y), (nx, ny) = _ann(g, phi), _nin(g, phi)
    return (x + h * nx, y + h * ny)
def _hc(phi):
    """How far the closed posterior leaflet reaches in from its hinge: the line of coaptation of a normal valve."""
    u = (phi - 165) / 210
    return 40 + 44 * math.sin(math.pi * u) ** .8

PHI_K = (165, 375)              # where the line of coaptation ends: the anterolateral and the posteromedial commissure
PHI_I = (237, 301)              # the two indentations of the posterior leaflet (P1 | P2 | P3)
T_A = [0, .09, .18, .27, .352, .43, .505, .58, .657, .74, .82, .91, 1]       # along the anterior free edge, from the posteromedial end
A_ANN = [152, 132, 112, 97.3, 82.7, 68, 48, 28]                              # the hinge of the anterior leaflet, left to right

def _mv(g=G0, p=((1,) * 6, (1,) * 7, (1,) * 6), oa=0.0, cf=1.0, kc=1.0, nd=0.0, tuck=5.0, soft=False):
    """Path data of every part of the valve for one state.
    g: annulus; p: for each posterior scallop, how far each point of its free edge reaches (1 = to the line of coaptation,
    less = short of it, more = over it); oa: how far the anterior edge is from the line (0 = on it, 1 = fully open; a number
    or a function of t); cf: moves the line itself (more than 1 = towards the aorta); kc: the commissures; nd: how deeply the
    indentations are cut; soft: round corners (an open valve)."""
    oaf = oa if callable(oa) else (lambda t: oa)
    K = [_edge(g, PHI_K[0], 40 * kc), _edge(g, PHI_K[1], 40 * kc)]                       # commissural points: AC, PC
    # the anterior free edge, from PC (t = 0) to AC (t = 1)
    A = []
    for t in T_A:
        phi = 375 - 210 * t
        C = _edge(g, phi, _hc(phi) * cf - tuck * math.sin(math.pi * t))
        psi = 28 + 124 * t
        O = _edge(g, psi, 24 + 56 * math.sin(math.pi * t) ** .8)
        if t in (0, 1): A.append(K[1] if t == 0 else K[0])
        else: A.append(_lerp(C, O, oaf(t)))
    ann_a = [_ann(g, f) for f in A_ANN]
    out = {}
    cflag = () if soft else ("c",)
    out["ant"] = _sp([ann_a[0] + ("c",)] + ann_a[1:-1] + [ann_a[-1] + ("c",)] + [A[0] + ("c",)] + A[1:-1] + [A[-1] + ("c",)])
    out["z-a3"] = _sp([ann_a[5], ann_a[6], ann_a[7] + ("c",), A[0] + ("c",), A[1], A[2], A[3], A[4] + ("c",)])
    out["z-a2"] = _sp([ann_a[2] + ("c",), ann_a[3], ann_a[4], ann_a[5] + ("c",), A[4] + ("c",), A[5], A[6], A[7], A[8] + ("c",)])
    out["z-a1"] = _sp([ann_a[0] + ("c",), ann_a[1], ann_a[2] + ("c",), A[8] + ("c",), A[9], A[10], A[11], A[12] + ("c",)])
    out["coapt"] = _sp(A, closed=False)
    # the posterior scallops
    def scallop(f0, f1, mult, k0=None, k1=None):
        na = 5; ne = len(mult)
        hinge = [_ann(g, f0 + (f1 - f0) * i / (na - 1)) for i in range(na)]
        ed = []
        for i, m in enumerate(mult):
            f = f0 + (f1 - f0) * i / (ne - 1)
            ed.append(_edge(g, f, _hc(f) * cf * m))
        if k0: ed[0] = k0
        if k1: ed[-1] = k1
        pts = [hinge[0] + ("c",)] + hinge[1:-1] + [hinge[-1] + ("c",)] + [ed[-1] + (cflag if not k1 else ("c",))] + ed[1:-1][::-1] + [ed[0] + (cflag if not k0 else ("c",))]
        return _sp(pts), ed
    n1 = [1, 1, 1, 1, 1 - nd * .3, 1 - nd]; n2 = [1 - nd, 1 - nd * .3, 1, 1, 1, 1 - nd * .3, 1 - nd]; n3 = n1[::-1]
    out["p1"], e1 = scallop(176, PHI_I[0], [a * b for a, b in zip(p[0], n1)], k0=K[0])
    out["p2"], e2 = scallop(PHI_I[0], PHI_I[1], [a * b for a, b in zip(p[1], n2)])
    out["p3"], e3 = scallop(PHI_I[1], 364, [a * b for a, b in zip(p[2], n3)], k1=K[1])
    out["z-p1"], out["z-p2"], out["z-p3"] = out["p1"], out["p2"], out["p3"]
    out["ac"] = _sp([_ann(g, 178) + ("c",), _ann(g, 165), _ann(g, 150) + ("c",), K[0]])
    out["pc"] = _sp([_ann(g, 30) + ("c",), _ann(g, 15), _ann(g, 2) + ("c",), K[1]])
    ring = [_ann(g, f) for f in range(0, 360, 20)]
    out["ann"] = _sp(ring)
    out["floor"] = _sp([_edge(g, f, -3) for f in range(0, 360, 20)])
    out["_A"], out["_P"], out["_K"] = A, (e1, e2, e3), K
    return out

_o = lambda t: 1.0
MV_P = {            # the states of the valve; MV (below) holds their path data
    "closed": dict(),
    "open": dict(g=GOPEN, p=((.5, .46, .44, .44, .44, .44), (.44,) * 7, (.44, .44, .44, .44, .46, .5)), oa=1.0, kc=.8, nd=.45, soft=True),
}
MV = {k: _mv(**v) for k, v in MV_P.items()}
MV_IDS = ("ant", "p1", "p2", "p3", "ac", "pc", "z-a1", "z-a2", "z-a3", "z-p1", "z-p2", "z-p3")

def _leaflet(d, ident, lx=.3, ly=.25):
    return vol(d, "tis", ident, lx=lx, ly=ly, sw=3)

def _depth(st):
    """What is seen through the open valve: the dark ventricle, the two papillary muscles and the fans of chordae."""
    g = _id(); o = f'<g id="mv-depth"><defs><radialGradient id="{g}" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="{_c("mus", 4)}"/><stop offset="1" stop-color="{_c("liver", 4)}"/></radialGradient></defs>'
    o += f'<path id="mv-floor" d="{st["floor"]}" fill="url(#{g})"/>'
    op = MV["open"]; A, (e1, e2, e3), K = op["_A"], op["_P"], op["_K"]
    ch = ""
    def fan(tip, pts):
        s = ""
        for (x, y) in pts:
            dx, dy = x - tip[0], y - tip[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
            bx, by = tip[0] + dx * .62, tip[1] + dy * .62
            for w in (-9, 9):
                ex, ey = x + ux * 16 - uy * w, y + uy * 16 + ux * w
                s += f"M{_n(bx)} {_n(by)} L{_n(ex)} {_n(ey)} "
            s += f"M{_n(tip[0])} {_n(tip[1])} L{_n(bx)} {_n(by)} "
        return s
    pmL, pmR = (392, 588), (608, 588)
    ch += fan(pmL, [A[8], A[9], A[10], A[11], K[0], e1[1], e1[2], e1[3], e1[4], e2[1], e2[2]])
    ch += fan(pmR, [A[4], A[3], A[2], A[1], K[1], e3[4], e3[3], e3[2], e3[1], e2[5], e2[4]])
    for i, (x, y) in (("pm-al", pmL), ("pm-pm", pmR)):
        o += f'<g id="{i}" opacity=".9">' + vol(_sp([(x - 34, y + 8), (x - 22, y - 20), (x - 2, y - 12), (x + 16, y - 24), (x + 34, y + 2), (x + 22, y + 34), (x - 14, y + 36)]), "mus", sw=2.5) + '</g>'
    o += f'<path id="mv-chords" d="{ch}" fill="none" stroke="{_c("tis", 0)}" stroke-width="2.6" stroke-linecap="round" opacity=".92"/></g>'
    return o

def mitral(state="closed"):
    """The mitral valve as the surgeon sees it from the opened left atrium. viewBox about "30 40 940 880"."""
    st = MV[state]; o = ""
    o += _depth(st)
    o += f'<path id="mv-ann" d="{st["ann"]}" fill="none" stroke="{_c("atr", 3)}" stroke-width="9"/>'
    o += _leaflet(st["ant"], "ant", .4, .25)
    o += _leaflet(st["p1"], "p1", .3, .3) + _leaflet(st["p3"], "p3", .4, .2) + _leaflet(st["p2"], "p2", .35, .2)
    o += _leaflet(st["ac"], "ac") + _leaflet(st["pc"], "pc")
    return o

SHEET = [("mitral closed", lambda: mitral("closed"), "30 40 940 880"), ("mitral open", lambda: mitral("open"), "30 40 940 880")]
