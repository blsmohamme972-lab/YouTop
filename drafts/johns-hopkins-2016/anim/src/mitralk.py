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
GDIL = (270, 167, 262)          # dilated: the posterior two thirds give way, the anterior third (between the trigones) does not
GBAR = (282, 185, 256)          # Barlow: large and round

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
    def aedge(tk):
        E = []
        for t in T_A:
            phi = 375 - 210 * t
            C = _edge(g, phi, _hc(phi) * cf - tk * math.sin(math.pi * t) ** .5)
            O = _edge(g, 28 + 124 * t, 24 + 56 * math.sin(math.pi * t) ** .8)
            E.append((K[1] if t == 0 else K[0]) if t in (0, 1) else _lerp(C, O, oaf(t)))
        return E
    AT = aedge(tuck); A = aedge(0)                  # the edge tucked under the posterior leaflet, and the edge as it is seen
    ann_a = [_ann(g, f) for f in A_ANN]
    out = {}
    cflag = () if soft else ("c",)
    out["ant"] = _sp([ann_a[0] + ("c",)] + ann_a[1:-1] + [ann_a[-1] + ("c",)] + [AT[0] + ("c",)] + AT[1:-1] + [AT[-1] + ("c",)])
    out["z-a3"] = _sp([ann_a[5] + ("c",), ann_a[6], ann_a[7] + ("c",), A[0] + ("c",), A[1], A[2], A[3], A[4] + ("c",)])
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
    # what lies round the annulus and moves with it: the cut atrial wall, the circumflex artery, the coronary sinus
    F = list(range(138, 403, 12)); dout = lambda f: 46 + 40 * math.exp(-((f - 168) / 15) ** 2)
    inner = [_edge(g, f, 6) for f in F][::-1]
    band = lambda cutw: _sp([_off(g, F[0], dout(F[0]) - cutw) + ("c",)] + [_off(g, f, dout(f) - cutw) for f in F[1:-1]] + [_off(g, F[-1], dout(F[-1]) - cutw) + ("c",)]
                            + [inner[0] + ("c",)] + inner[1:-1] + [inner[-1] + ("c",)])
    out["rim"], out["wall"] = band(0), band(13)
    out["cx"] = _sp([(296, 238), (258, 300)] + [_off(g, f, 62) for f in (150, 165, 180, 197, 214, 231, 248, 265, 282, 298)] + [_off(g, 313, 63), _off(g, 329, 68)], closed=False)
    out["cxd"] = _sp([_off(g, f, 62) for f in (236, 248, 265, 282, 298)] + [_off(g, 313, 63), _off(g, 329, 68)], closed=False)
    out["cs"] = _sp([_off(g, f, 100) for f in range(172, 373, 20)], closed=False)
    out["_A"], out["_P"], out["_K"], out["_g"] = A, (e1, e2, e3), K, g
    return out

def _off(g, phi, d): return _edge(g, phi, -d)
def _gapf(a, p=1.0): return lambda t: a * math.sin(math.pi * t) ** p
MV_P = {            # the states of the valve seen from the atrium; MV holds their path data
    "closed": dict(nd=.16, soft=True, tuck=17),
    "open": dict(g=GOPEN, p=((.5, .46, .44, .44, .44, .44), (.44,) * 7, (.44, .44, .44, .44, .46, .5)), oa=1.0, kc=.8, nd=.45, soft=True),
    "dilated": dict(g=GDIL, nd=.16, soft=True, oa=_gapf(.2), tuck=0),
    "restricted": dict(g=(268, 166, 236), p=((1, 1, 1, .97, .92, .86), (.86, .8, .74, .7, .66, .62, .58), (.58, .56, .56, .6, .7, 1)), nd=.1, soft=True, oa=_gapf(.04), tuck=0),
    "p2prolapse": dict(p=((1,) * 6, (1, 1.28, 1.46, 1.52, 1.46, 1.28, 1), (1,) * 6), nd=.16, soft=True, tuck=17),
    "p2flail": dict(p=((1,) * 6, (1, .84, .52, .4, .5, .8, 1), (1,) * 6), nd=.16, soft=True, tuck=17),
    "barlow": dict(g=GBAR, p=((1, 1.2, 1.34, 1.22, 1.3, 1.1), (1.1, 1.34, 1.22, 1.42, 1.26, 1.36, 1.1), (1.1, 1.3, 1.2, 1.34, 1.18, 1)), nd=.3, soft=True, kc=1.25,
                   oa=lambda t: -.1 * abs(math.sin(3 * math.pi * t)), tuck=17),
}
MV = {k: _mv(**v) for k, v in MV_P.items()}

MV_MORPH = (("#ant path", "ant"), ("#p1 path", "p1"), ("#p2 path", "p2"), ("#p3 path", "p3"), ("#ac path", "ac"), ("#pc path", "pc"),
            ("#z-a1", "z-a1"), ("#z-a2", "z-a2"), ("#z-a3", "z-a3"), ("#z-p1", "z-p1"), ("#z-p2", "z-p2"), ("#z-p3", "z-p3"), ("#mv-coapt", "coapt"),
            ("#mv-ann", "ann"), ("#mv-floor", "floor"), ("#la-rim path", "rim"), ("#la-wall path", "wall"), ("#cx path", "cx"), ("#cx-d path", "cxd"), ("#cs path", "cs"))
def _morph(to, table, new, old, cue, dur, kw):
    steps = []
    for sel, key in table:
        if old is not None and old.get(key) == new.get(key): continue
        steps.append(to(sel, None if steps else cue, attr={"d": new[key]}, dur=dur, ease="power2.inOut", **kw))
    return steps
def mv_to(to, state, frm=None, cue=None, dur=1.2, **kw):
    """The steps that take mitral() to another state: mv_to(to, "p2prolapse", frm="closed", cue="p"). Pass sb.to as `to`.
    With frm (the state the drawing is in) only the parts that differ are moved."""
    return _morph(to, MV_MORPH, MV[state], MV[frm] if frm else None, cue, dur, kw)

AO, AOR = (500, 200), 122        # the aortic root: centre and radius
COM = (135, 255, 15)             # its commissures (degrees): right/left, left/non-coronary (over the middle of the anterior leaflet), non/right
def _aop(a, r): return (AO[0] + r * math.cos(math.radians(a)), AO[1] - r * math.sin(math.radians(a)))
def _cuspd(i, pull=0.0):
    """One closed aortic cusp seen from above (0 left coronary, 1 non-coronary, 2 right coronary); pull draws its free edge back."""
    a0, a1 = COM[i], COM[(i + 1) % 3] + (360 if i == 1 else 0); R = AOR * .74
    c0, c1 = _aop(a0, AOR * .84), _aop(a1, AOR * .84); m = math.radians((a0 + a1) / 2)
    z = (AO[0] + pull * math.cos(m), AO[1] - pull * math.sin(m))
    q = lambda c, s: ((z[0] + c[0]) / 2 + s * (c[1] - z[1]) * .1, (z[1] + c[1]) / 2 - s * (c[0] - z[0]) * .1)
    q0, q1 = q(c0, 1), q(c1, 1)
    return (f"M{_n(z[0])} {_n(z[1])} Q{_n(q0[0])} {_n(q0[1])} {_n(c0[0])} {_n(c0[1])} A{_n(R)} {_n(R)} 0 0 0 {_n(c1[0])} {_n(c1[1])} "
            f"Q{_n(q1[0])} {_n(q1[1])} {_n(z[0])} {_n(z[1])} Z")
AON = {"normal": _cuspd(1), "caught": _cuspd(1, 36)}      # the non-coronary cusp, free and held back by a stitch: morph "#ao-n path"

def _line(d, kind, w, ident="", cls=""):
    i = f' id="{ident}"' if ident else ""
    return (f'<g{i}><path d="{d}" fill="none" stroke="{_c(kind, 3)}" stroke-width="{w + 4}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path class="body" d="{d}" fill="none" stroke="{_c(kind, 1)}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/></g>')

LAA_OS = (198, 478)
def _around(st, caught=False):
    """Everything round the mitral valve, as on a plate of the base of the heart, turned to the surgeon's view."""
    g = st["_g"]; o = ""
    fat = [(500 + 432 * (1 + .02 * (-1) ** i) * math.cos(2 * math.pi * i / 26), 548 + 392 * (1 + .02 * (-1) ** i) * math.sin(2 * math.pi * i / 26)) for i in range(26)]
    o += vol(_sp(fat), "fat", "mv-fat", lx=.3, ly=.22, sw=3)
    rnd = random.Random(7); lob = ""
    for i in range(24):
        a = math.radians(rnd.uniform(150, 392)); r = rnd.uniform(.74, .93); x, y = 500 + 432 * r * math.cos(a), 548 - 392 * r * math.sin(a)
        lob += f"M{_n(x - 10)} {_n(y + 3)} C{_n(x - 5)} {_n(y - 7)} {_n(x + 6)} {_n(y - 7)} {_n(x + 11)} {_n(y + 3)} "
    o += f'<path d="{lob}" fill="none" stroke="{_c("fat", 3)}" stroke-width="2" stroke-linecap="round" opacity=".45"/>'
    o += tube(st["cs"], 34, "ven", "cs", cap="round")
    o += artery("M296 238 L246 172", 12, "art", "lad") + cut(246, 172, 14, 53) + artery("M233 680 C214 704 196 730 184 750", 9, "art", "om")
    o += artery(st["cx"], 14, "art", "cx") + artery(st["cxd"], 14, "art", "cx-d") + artery("M386 232 C352 226 322 230 296 238", 16, "art", "lm")
    o += artery(f"M{_n(_aop(75, AOR)[0])} {_n(_aop(75, AOR)[1])} C552 66 566 58 584 54", 13, "art", "rca")
    laa = [(210, 476), (158, 488), (104, 464), (70, 406), (84, 372), (62, 328), (84, 284), (112, 250), (150, 236), (186, 252), (206, 300), (214, 356), (226, 412)]
    o += vol(_sp(laa), "atr", "laa", lx=.35, ly=.25)
    o += f'<path d="M96 330 C110 336 120 348 124 362 M98 424 C112 420 126 426 134 438 M132 272 C140 286 142 302 138 316 M168 300 C176 318 178 338 174 356" fill="none" stroke="{_c("atr", 3)}" stroke-width="2.5" stroke-linecap="round" opacity=".6"/>'
    # the fibrous skeleton: the curtain between the aortic root and the anterior leaflet, and the two trigones
    cur = [(316, 322, "c"), (360, 292), (500, 288), (640, 292), (684, 322, "c")] + [_edge(G0, f, 8) for f in (42, 58, 74, 90, 106, 122, 138)]
    o += cel(_sp(cur), "neutral", "curtain")
    o += '<path d="' + " ".join(f"M{x} 318 L{x + (x - 500) * .06:.0f} {_edge(G0, 90 - (x - 500) * .2, 10)[1]:.0f}" for x in range(372, 640, 22)) + f'" fill="none" stroke="{_c("neu", 3)}" stroke-width="1.6" opacity=".5"/>'
    # the aortic root from above: the left coronary cusp on the left, the non-coronary on the right, the right coronary beyond
    R = AOR * .74; c = [_aop(a, AOR * .84) for a in COM]
    tre = f"M{_n(c[0][0])} {_n(c[0][1])} " + " ".join(f"A{_n(R)} {_n(R)} 0 0 0 {_n(c[k][0])} {_n(c[k][1])}" for k in (1, 2, 0)) + " Z"
    o += f'<path d="{tre}" fill="{_c("art", 4)}"/>'
    o += vol(_cuspd(2), "tis", "ao-r", sw=2.5) + vol(_cuspd(0), "tis", "ao-l", sw=2.5) + vol(AON["caught" if caught else "normal"], "tis", "ao-n", sw=2.5)
    o += (f'<g id="ao"><path d="{tre}" fill="none" stroke="{_c("art", 3)}" stroke-width="22" stroke-linejoin="round"/><path d="{tre}" fill="none" stroke="{_c("art", 1)}" stroke-width="16" stroke-linejoin="round"/>'
          f'<path d="{tre}" fill="none" stroke="{_c("art", 0)}" stroke-width="4" stroke-linejoin="round" transform="translate(-3 -3)" opacity=".8"/></g>')
    o += cel(st["rim"], "wall", "la-rim", hatch=True) + vol(st["wall"], "atr", "la-wall", lx=.3, ly=.2, sw=2.5)
    x, y = LAA_OS
    o += (f'<g id="laa-os"><ellipse cx="{x}" cy="{y}" rx="21" ry="31" transform="rotate(12 {x} {y})" fill="{_c("liver", 4)}" stroke="{_c("atr", 3)}" stroke-width="3"/>'
          f'<path d="M{x - 14} {y - 20} C{x - 20} {y - 4} {x - 18} {y + 12} {x - 10} {y + 24}" fill="none" stroke="{_c("atr", 0)}" stroke-width="3" stroke-linecap="round" opacity=".7"/></g>')
    o += vol(_blob(322, 372, 31, 7, 3, .1), "neu", "trig-l", sw=3) + vol(_blob(678, 372, 31, 7, 5, .1), "neu", "trig-r", sw=3)
    ias = [(778, 426), (800, 354), (856, 316), (918, 336), (942, 404), (920, 482), (864, 516), (808, 496)]
    o += vol(_sp(ias), "atr", "ias", lx=.35, ly=.25)
    o += _line("M812 394 C766 374 716 356 682 342 C658 328 644 302 636 270", "gold", 5, "his")
    o += f'<ellipse id="avn" cx="828" cy="402" rx="24" ry="14" transform="rotate(-38 828 402)" fill="{_c("gold", 1)}" stroke="{_c("gold", 3)}" stroke-width="3"/>'
    return o

def _leaflet(d, ident, lx=.3, ly=.25):
    return vol(d, "tis", ident, lx=lx, ly=ly, sw=3)

def _depth(st):
    """What is seen through the open valve: the dark ventricle, the two papillary muscles and the fans of chordae."""
    g = _id(); o = f'<g id="mv-depth"><defs><radialGradient id="{g}" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="{_c("mus", 4)}"/><stop offset="1" stop-color="{_c("liver", 4)}"/></radialGradient></defs>'
    o += f'<path id="mv-floor" d="{st["floor"]}" fill="url(#{g})"/>'
    op = MV["open"]; A, (e1, e2, e3), K = op["_A"], op["_P"], op["_K"]
    def fan(tip, pts):
        s = ""
        for (x, y) in pts:
            dx, dy = x - tip[0], y - tip[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
            bx, by = tip[0] + dx * .62, tip[1] + dy * .62
            for w in (-9, 9): s += f"M{_n(bx)} {_n(by)} L{_n(x + ux * 16 - uy * w)} {_n(y + uy * 16 + ux * w)} "
            s += f"M{_n(tip[0])} {_n(tip[1])} L{_n(bx)} {_n(by)} "
        return s
    pmL, pmR = (392, 588), (608, 588)
    ch = fan(pmL, [A[8], A[9], A[10], A[11], K[0], e1[1], e1[2], e1[3], e1[4], e2[1], e2[2]]) + fan(pmR, [A[4], A[3], A[2], A[1], K[1], e3[4], e3[3], e3[2], e3[1], e2[5], e2[4]])
    for i, (x, y) in (("pm-al", pmL), ("pm-pm", pmR)):
        o += f'<g id="{i}" opacity=".9">' + vol(_sp([(x - 34, y + 8), (x - 22, y - 20), (x - 2, y - 12), (x + 16, y - 24), (x + 34, y + 2), (x + 22, y + 34), (x - 14, y + 36)]), "mus", sw=2.5) + '</g>'
    return o + f'<path id="mv-chords" d="{ch}" fill="none" stroke="{_c("tis", 0)}" stroke-width="2.6" stroke-linecap="round" opacity=".92"/></g>'

def _valve(st):
    o = _depth(st) + f'<path id="mv-ann" d="{st["ann"]}" fill="none" stroke="{_c("atr", 3)}" stroke-width="9"/>'
    o += _leaflet(st["ant"], "ant", .4, .25) + _leaflet(st["p1"], "p1", .3, .3) + _leaflet(st["p3"], "p3", .4, .2) + _leaflet(st["p2"], "p2", .35, .2)
    o += _leaflet(st["ac"], "ac") + _leaflet(st["pc"], "pc")
    for k in ("z-a1", "z-a2", "z-a3", "z-p1", "z-p2", "z-p3"):
        o += f'<path id="{k}" d="{st[k]}" fill="{_c("gold", 0)}" stroke="{_c("gold", 2)}" stroke-width="3" stroke-linejoin="round" opacity="0"/>'
    return o + f'<path id="mv-coapt" d="{st["coapt"]}" fill="none" stroke="{_c("gold", 2)}" stroke-width="7" stroke-linecap="round" opacity="0"/>'

# ------------------------------------------------------------------ lesions and repairs laid over the valve
def _pp(p): return f"{_n(p[0])} {_n(p[1])}"
def _gapd(t0, t1, w):
    up, lo = [], []
    for i in range(7):
        t = t0 + (t1 - t0) * i / 6; phi = 375 - 210 * t; k = math.sin(math.pi * i / 6)
        up.append(_edge(G0, phi, _hc(phi) + w * k)); lo.append(_edge(G0, phi, _hc(phi) - w * .45 * k))
    return _sp([up[0] + ("c",)] + up[1:-1] + [up[-1] + ("c",)] + lo[1:-1][::-1])
GAP = {"shut": _gapd(.3, .7, 0), "central": _gapd(.2, .8, 19), "p2": _gapd(.36, .64, 26), "p3": _gapd(.07, .38, 24), "p1": _gapd(.62, .93, 24)}   # the regurgitant orifice: morph "#mv-gap"
_B = _edge(G0, 269, _hc(269))                 # the middle of the line of coaptation
def _cleftd(w):
    bx, by = _B
    return (f"M498 452 C{_n(493 - w * .3)} 520 {_n(bx - w)} {_n(by - 70)} {_n(bx - w)} {_n(by - 3)} L{_n(bx + w)} {_n(by - 3)} "
            f"C{_n(bx + w)} {_n(by - 70)} {_n(503 + w * .3)} 520 498 452 Z")
CLEFT = {"open": _cleftd(24), "shut": _cleftd(.5)}       # the cleft of the anterior leaflet: morph "#cleft"
def hole(kind, state="p2prolapse"):
    """The gap a resection leaves in P2: kind "tri", "quad", or "shut" (drawn together again along the suture line)."""
    st = MV[state]; g = st["_g"]; e2 = st["_P"][1]; top, bot = _edge(G0, 269, _hc(269)), _edge(G0, 269, 8)
    if kind == "shut": return _sp([top + ("c",), top, top, top, top + ("c",), bot + ("c",), bot + ("c",)])
    c, d = (_edge(g, 290.3, 8), _edge(g, 247.7, 8)) if kind == "quad" else (_edge(g, 269, 12), _edge(g, 269, 12))
    return _sp([e2[1] + ("c",), e2[2], e2[3], e2[4], e2[5] + ("c",), c + ("c",), d + ("c",)])
HOLE = {s: {k: hole(k, s) for k in ("tri", "quad", "shut")} for s in ("p2prolapse", "p2flail")}      # morph "#hole"

def veg(x, y, r=36, ident="veg"):
    """A vegetation: a lumpy mass of three lobes centred on (x, y), for any valve. Id: #<ident>."""
    return (f'<g id="{ident}">' + cel(_blob(x - .38 * r, y + .22 * r, .62 * r, 8, 5, .16), "sysB", dx=-4, dy=-5) + cel(_blob(x + .42 * r, y + .08 * r, .58 * r, 8, 8, .16), "sysB", dx=-4, dy=-5)
            + cel(_blob(x, y - .28 * r, .7 * r, 9, 11, .16), "sysB", dx=-4, dy=-5) + '</g>')

LAYERS = "gap torn billow cleft cleft-sut mac veg perf absc cut-tri cut-quad hole sut-p2 plic neo ring ring-sut band band-sut deep-stitch cx-stitch laa-thr laa-lig"
SUT = 'class="suture" fill="none" stroke-linecap="round" stroke-linejoin="round"'
CUTL = f'fill="none" stroke="{_c("steel", 4)}" stroke-width="3.5" stroke-dasharray="9 7" stroke-linecap="round" stroke-linejoin="round"'

def _mv_layer(name, var, state):
    st = MV[state]; g = st["_g"]; e2 = st["_P"][1]; dark = _c("liver", 4)
    if name == "gap": return f'<path id="mv-gap" d="{GAP[var or "central"]}" fill="{dark}" stroke="{_c("tis", 4)}" stroke-width="2.5" stroke-linejoin="round"/>'
    if name == "torn":
        o = '<g id="torn">'
        for (x, y), (a, b, c2) in zip((e2[2], e2[3], e2[4]), ((-14, 18, -6), (8, -16, 10), (16, 12, 22))):
            d = f"M{_n(x)} {_n(y + 4)} C{_n(x + a)} {_n(y - 20)} {_n(x + b)} {_n(y - 34)} {_n(x + c2)} {_n(y - 56)}"
            o += f'<path d="{d}" fill="none" stroke="{_c("tis", 3)}" stroke-width="5.5" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{_c("tis", 0)}" stroke-width="2.6" stroke-linecap="round"/>'
        return o + '</g>'
    if name == "billow":
        spots = [(_edge(g, 90, 196), 66, 5), (_edge(g, 131, 118), 42, 6), (_edge(g, 50, 118), 42, 9), (_edge(g, 269, 70), 46, 2), (_edge(g, 208, 58), 34, 3), (_edge(g, 330, 58), 34, 4)]
        return '<g id="billow">' + "".join(vol(_blob(p[0], p[1], r, 8, sd, .08, sx=1.25, sy=.9), "tis", sw=1.4, lx=.35, ly=.3) for p, r, sd in spots) + '</g>'
    if name == "cleft": return f'<path id="cleft" d="{CLEFT[var or "open"]}" fill="{dark}" stroke="{_c("tis", 3)}" stroke-width="3" stroke-linejoin="round"/>'
    if name == "cleft-sut":
        return '<g id="cleft-sut">' + "".join(f'<path {SUT} style="stroke-width:4.5" d="M{_n(_B[0] - 13)} {y} L{_n(_B[0] + 15)} {y + 3}"/>' for y in (486, 524, 562, 600, 636)) + '</g>'
    if name == "mac":
        rnd = random.Random(4); F = [204 + 12 * i for i in range(12)]
        outer = [_off(g, f, 20 + rnd.uniform(-7, 8)) for f in F]; inner = [_edge(g, f, 12 + rnd.uniform(-7, 8)) for f in F][::-1]
        nod = "".join(vol(_blob(*_edge(g, f, rnd.uniform(-9, 10)), rnd.uniform(9, 15), 7, i + 3, .25), "bone", sw=2.2) for i, f in enumerate(range(210, 332, 11)))
        fac = " ".join(f"M{_pp(_off(g, f + 5, 12))} L{_pp(_edge(g, f + 8, 6))}" for f in F[:-1])
        return '<g id="mac">' + vol(_sp(outer + inner), "bone", sw=3, lx=.3, ly=.3) + f'<path d="{fac}" fill="none" stroke="{_c("bone", 3)}" stroke-width="2.2" stroke-linecap="round" opacity=".75"/>' + nod + '</g>'
    if name == "veg": return veg(474, 648, 36)
    if name == "perf":
        return f'<g id="perf"><path d="{_blob(556, 468, 27, 9, 3, .16)}" fill="{_c("tis", 2)}" stroke="{_c("tis", 3)}" stroke-width="2.5"/><path d="{_blob(556, 468, 19, 9, 3, .2)}" fill="{dark}" stroke="{_c("tis", 4)}" stroke-width="2"/></g>'
    if name == "absc":
        x, y = _off(g, 322, 14)
        return f'<g id="absc" transform="rotate(-42 {_n(x)} {_n(y)})">' + vol(_blob(x, y, 34, 10, 6, .14, sx=1.5, sy=.8), "mix", sw=3) + vol(_blob(x - 2, y - 1, 20, 9, 8, .16, sx=1.5, sy=.7), "fat", sw=2) + '</g>'
    if name == "cut-tri": return f'<path id="cut-tri" d="M{_pp(e2[1])} L{_pp(_edge(g, 269, 12))} L{_pp(e2[5])}" {CUTL}/>'
    if name == "cut-quad": return f'<path id="cut-quad" d="M{_pp(e2[1])} L{_pp(_edge(g, 247.7, 8))} L{_pp(_edge(g, 290.3, 8))} L{_pp(e2[5])}" {CUTL}/>'
    if name == "hole": return f'<path id="hole" d="{hole(var or "quad", state if state in HOLE else "p2prolapse")}" fill="{dark}" stroke="{_c("tis", 3)}" stroke-width="3" stroke-linejoin="round"/>'
    top, bot = _edge(G0, 269, _hc(269)), _edge(G0, 269, 8)
    if name == "sut-p2":
        o = f'<g id="sut-p2"><path {SUT} style="stroke-width:3" d="M{_pp(top)} L{_pp(bot)}"/>'
        for k in range(1, 5):
            q = _lerp(top, bot, k / 5 - .06); o += f'<path {SUT} style="stroke-width:4.5" d="M{_n(q[0] - 10)} {_n(q[1] - 2)} L{_n(q[0] + 10)} {_n(q[1] + 2)}"/>'
        return o + '</g>'
    if name == "plic":
        o = '<g id="plic">'
        for f in (259, 279):
            o += f'<path {SUT} style="stroke-width:4.5" d="M{_pp(_edge(G0, f - 4, 8))} L{_pp(_off(G0, f - 4, 12))} L{_pp(_off(G0, f + 4, 12))} L{_pp(_edge(G0, f + 4, 8))}"/>'
        return o + '</g>'
    if name == "neo":
        o = '<g id="neo">'
        for gid, sgn in (("neo-p", -1), ("neo-a", 1)):
            o += f'<g id="{gid}">'
            for f in (253, 262, 276, 285):
                k, e = _edge(G0, f, _hc(f) + sgn * 15), _edge(G0, f, _hc(f) - sgn * 5); d = f"M{_pp(k)} L{_pp(e)}"
                o += (f'<path d="{d}" fill="none" stroke="{_c("graft", 3)}" stroke-width="5.5" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{_c("graft", 0)}" stroke-width="3" stroke-linecap="round"/>'
                      f'<circle cx="{_n(k[0])}" cy="{_n(k[1])}" r="5.5" fill="{_c("graft", 0)}" stroke="{_c("graft", 3)}" stroke-width="2"/>')
            o += '</g>'
        return o + '</g>'
    if name == "ring": return tube(_sp([_off(G0, f, 5) for f in range(0, 360, 20)]), 21, "graft", "ring")
    if name == "band": return tube(_sp([_off(G0, f, 5) for f in range(134, 407, 16)], closed=False), 21, "graft", "band", cap="round")
    if name in ("ring-sut", "band-sut"):
        F = range(6, 360, 24) if name == "ring-sut" else range(142, 400, 20)
        return f'<g id="{name}">' + "".join(f'<path {SUT} style="stroke-width:4" d="M{_pp(_edge(G0, f, 9))} L{_pp(_off(G0, f, 19))}"/>' for f in F) + '</g>'
    if name == "deep-stitch":
        return (f'<g id="deep-stitch"><path class="ln-accent" fill="none" stroke-width="4.5" stroke-linecap="round" d="M{_pp(_off(G0, 70, 4))} C596 338 580 312 566 290 C598 300 624 330 {_pp(_off(G0, 57, 4))}"/>'
                '<circle class="accent" cx="566" cy="290" r="6" style="stroke-width:2"/></g>')
    if name == "cx-stitch":
        a, far = _edge(g, 231, 8), _off(g, 231, 84); m = _lerp(a, far, .62); tx, ty = (far[1] - a[1]) / 92 * 13, -(far[0] - a[0]) / 92 * 13
        return (f'<g id="cx-stitch"><path class="ln-accent" fill="none" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" '
                f'd="M{_pp(a)} Q{_n(m[0] + tx)} {_n(m[1] + ty)} {_pp(far)} Q{_n(m[0] - tx)} {_n(m[1] - ty)} {_pp(a)}"/></g>')
    if name == "laa-thr": return vol(_blob(LAA_OS[0] - 3, LAA_OS[1] + 2, 15, 8, 4, .18, sy=1.3), "liver", "laa-thr", sw=2.5)
    if name == "laa-lig":
        return f'<g id="laa-lig"><path {SUT} style="stroke-width:6" d="M150 494 C172 470 206 440 232 408"/><circle cx="150" cy="494" r="7" class="suture" style="fill:{_c("graft", 0)};stroke-width:3"/></g>'
    raise ValueError("mitralk: no layer named " + name)

VB_MV, VB_MV_CLOSE = "40 36 920 924", "170 300 660 520"      # the whole plate; the valve alone
def mitral(state="closed", layers="", around=True, caught=False):
    """The mitral valve as the surgeon sees it from the opened left atrium (see the guide at the end of this file)."""
    st = MV[state]; o = (_around(st, caught) if around else "") + _valve(st)
    for w in layers.split():
        n, _, v = w.partition(":"); o += _mv_layer(n, v, state)
    return o

SHEET = [("mitral: surgeon's view, closed", lambda: mitral(), VB_MV), ("open (diastole)", lambda: mitral("open"), VB_MV)]
