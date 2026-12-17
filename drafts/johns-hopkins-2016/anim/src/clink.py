"""clink: clinical scenes and props for the plate look, for films about a decision, a test, a drug or an organ other
than the heart's own anatomy; and the pericardium and cardiac tumours.

Every function returns svg text (no <svg> tag, no text, no style, no filter); colours come from atlas.PAL and the plate
classes only. Unless a docstring says otherwise the picture's left is the PATIENT'S RIGHT (the patient faces you) and
light comes from the upper left. Each docstring gives the view, the viewBox, every id, every invisible flow path
(f-...), every variant that can be morphed (dicts of path data with identical commands) and the useful points.
Props that take (x, y, s) are drawn in page units at that place and size: nothing is wrapped in a transform, so a film
can move, turn and scale their parts directly. SHEET at the end lists every drawing and every state.

  1 people and places   torso() body() infant() pregnant() icu_bed() family_tree() team()
  2 imaging             tte() tee() echo() ct_scanner() ct_slice() mri() cine_sax() vq() carm() angio() cxr()
                        bronchoscope() bronch_view() cpet()
  3 laboratory, ward    culture_bottles() blood_tube() urine_bag() iv_bag() syringe() pills() vial() nose() wash()
                        skin_prep() cocci() rods() fungus() field() red_cell() abo() tooth() calendar() follow_up()
                        kidneys() nephron() brain()
  4 lungs and airways   lungs() pa_tree() airway_bleed() contusion() dial()
  5 pericardium         heart4() peri() peri_front() traces()
  6 cardiac tumours     myxoma() sarcoma() paraganglioma() emboli()
  7 decision furniture  scale() traffic_light() fork() stopwatch() shield() magnifier() stethoscope() clipboard()
                        bars() survival() bell()
"""
import math, re, random
from atlas import (PAL, RED, BLUE, MIX, _id, tube, cut, vol, cel, artery, gloss, ground, wall3, leaf, ring, tr,
                   STITCH, PATCH, LEAF, lab)
from parts import antibody

# ------------------------------------------------------------------------------------------------ small tools
def C(kind, i=1):
    """A colour of the kit's palette: C("art") base, C("art", 0) light, 2 dark, 3 outline, 4 lumen."""
    return PAL[kind][i]

SCREEN = C("ven", 4)          # the ground of every screen and film picture (echo, CT, MR, angiogram, monitor): deep blue
PAPER = C("graft", 1)         # paper, labels, white plastic
INK = C("steel", 4)           # the darkest neutral line

def _n(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s

def smooth(pts, closed=True, k=1 / 6):
    """A smooth curve through the points: "M" and one "C" for every further point (and "Z" when closed), so two point
    lists of the same length always give paths that morph into each other. A point (x, y, 0) is a sharp corner."""
    P = [(p[0], p[1]) for p in pts]; T = [(p[2] if len(p) > 2 else 1) for p in pts]; n = len(P)
    def tan(i):
        if closed: a, b = P[(i - 1) % n], P[(i + 1) % n]
        else: a, b = P[max(i - 1, 0)], P[min(i + 1, n - 1)]
        return ((b[0] - a[0]) * k * T[i], (b[1] - a[1]) * k * T[i])
    d = f"M{_n(P[0][0])} {_n(P[0][1])}"
    for i in range(n if closed else n - 1):
        j = (i + 1) % n; t0, t1 = tan(i), tan(j)
        d += f" C{_n(P[i][0] + t0[0])} {_n(P[i][1] + t0[1])} {_n(P[j][0] - t1[0])} {_n(P[j][1] - t1[1])} {_n(P[j][0])} {_n(P[j][1])}"
    return d + (" Z" if closed else "")

def poly(pts, closed=False):
    """Straight lines through the points."""
    return "M" + " L".join(f"{_n(x)} {_n(y)}" for x, y in pts) + (" Z" if closed else "")

def bez(pts):
    """A raw path from points: the first is "M", then every three are one "C"."""
    d = f"M{_n(pts[0][0])} {_n(pts[0][1])}"
    for i in range(1, len(pts) - 2, 3):
        d += " C" + " ".join(f"{_n(x)} {_n(y)}" for x, y in pts[i:i + 3])
    return d

def ell(cx, cy, rx, ry=None, rot=0):
    """An ellipse as four curves (morphs into any other ell or atlas.ring)."""
    ry = rx if ry is None else ry; k = 0.5523; c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    def p(x, y): return f"{_n(cx + x * c - y * s)} {_n(cy + x * s + y * c)}"
    return (f"M{p(rx, 0)} C{p(rx, -k * ry)} {p(k * rx, -ry)} {p(0, -ry)} C{p(-k * rx, -ry)} {p(-rx, -k * ry)} {p(-rx, 0)}"
            f" C{p(-rx, k * ry)} {p(-k * rx, ry)} {p(0, ry)} C{p(k * rx, ry)} {p(rx, k * ry)} {p(rx, 0)} Z")

def lump(cx, cy, r, n=9, rough=.16, seed=1, sx=1.0, sy=1.0, rot=0):
    """A lobulated mass (a tumour, a clot, a vegetation): n lobes round (cx, cy). Two lumps with the same n morph."""
    rnd = random.Random(seed); pts = []; c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for i in range(2 * n):
        a = math.pi * i / n; rr = r * (1 + rough * rnd.uniform(.3, 1)) if i % 2 == 0 else r * (1 - rough * rnd.uniform(.5, 1.2))
        x, y = rr * math.cos(a) * sx, rr * math.sin(a) * sy
        pts.append((cx + x * c - y * s, cy + x * s + y * c))
    return smooth(pts)

def flowp(ident, d):
    """An invisible path for flow()."""
    return f'<path id="{ident}" d="{d}" fill="none" stroke="none"/>'

def G(ident, body, extra=""):
    return f'<g id="{ident}"{(" " + extra) if extra else ""}>{body}</g>'

def line(d, col, w=3, extra="", ident=""):
    i = f' id="{ident}"' if ident else ""
    return f'<path{i} d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{(" " + extra) if extra else ""}/>'

def band(d, kind, w, ident="", cap="round"):
    """A flat band with its own-colour outline (a strap, a thin tube, a nerve): lighter than tube()."""
    li, ba, dk, ol, _ = PAL[kind]; i = f' id="{ident}"' if ident else ""
    s = f'fill="none" stroke-linecap="{cap}" stroke-linejoin="round"'
    return (f'<g{i}><path d="{d}" {s} stroke="{ol}" stroke-width="{w + 4}"/><path class="body" d="{d}" {s} stroke="{ba}" stroke-width="{w}"/>'
            f'<path d="{d}" {s} stroke="{li}" stroke-width="{max(1.2, w * .3):.1f}" transform="translate({-w * .16:.1f} {-w * .18:.1f})" opacity=".85"/></g>')

def flat(d, kind, ident="", i=1, sw=3, o=3, extra=""):
    """A flat shape in a palette colour with its own-colour outline."""
    t = f' id="{ident}"' if ident else ""
    return f'<path{t} d="{d}" fill="{PAL[kind][i]}" stroke="{PAL[kind][o]}" stroke-width="{sw}" stroke-linejoin="round"{(" " + extra) if extra else ""}/>'

def xf(x=0, y=0, s=1.0, rot=0, flip=False):
    """A function that takes a point of a design to the page: scaled by s, turned by rot degrees, mirrored, moved to (x, y)."""
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot)); m = -1 if flip else 1
    return lambda px, py: (x + s * (m * px * c - py * sn), y + s * (m * px * sn + py * c))

def tp(pts, T):
    """Points taken through T (a third element, the corner flag, is kept)."""
    return [T(p[0], p[1]) + tuple(p[2:]) for p in pts]

def clip(d):
    """A clip path of the shape d: returns (defs, attribute)."""
    k = _id(); return f'<clipPath id="{k}"><path d="{d}"/></clipPath>', f'clip-path="url(#{k})"'

def speckle(col, n=14, size=24, r=1.6, seed=3, o=.8):
    """A fill of fine dots (texture of an echo, a scintigram, cancellous bone): returns (defs, fill attribute value)."""
    k = _id(); rnd = random.Random(seed)
    dots = "".join(f'<circle cx="{rnd.uniform(0, size):.1f}" cy="{rnd.uniform(0, size):.1f}" r="{r * rnd.uniform(.6, 1.3):.1f}"/>' for _ in range(n))
    return (f'<pattern id="{k}" width="{size}" height="{size}" patternUnits="userSpaceOnUse"><g fill="{col}" opacity="{o}">{dots}</g></pattern>', f"url(#{k})")

def lingrad(stops, x1=0, y1=0, x2=0, y2=1):
    """A linear gradient: stops are (offset, colour, opacity). Returns (defs, fill attribute value)."""
    k = _id()
    return (f'<linearGradient id="{k}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops) + '</linearGradient>', f"url(#{k})")

def resample(pts, n, closed=True, start=0.0):
    """n points spread evenly along the polygon pts (by length), beginning at fraction `start` of its length."""
    P = list(pts) + ([pts[0]] if closed else []); L = [0.0]
    for a, b in zip(P, P[1:]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    out = []
    for i in range(n):
        t = ((start + i / (n if closed else n - 1)) % 1.0 if closed else i / (n - 1)) * L[-1]
        j = max(k for k in range(len(L) - 1) if L[k] <= t + 1e-9); f = (t - L[j]) / (L[j + 1] - L[j] or 1)
        out.append((P[j][0] + (P[j + 1][0] - P[j][0]) * f, P[j][1] + (P[j + 1][1] - P[j][1]) * f))
    return out

def hull(pts):
    """The convex hull of points, clockwise on the page."""
    P = sorted(set((round(x, 2), round(y, 2)) for x, y in pts))
    def half(seq):
        h = []
        for p in seq:
            while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0: h.pop()
            h.append(p)
        return h
    lo, up = half(P), half(P[::-1]); return (lo[:-1] + up[:-1])

def grow(pts, dist):
    """A closed polygon pushed outwards by dist (a number, or a function of the point's index fraction 0..1)."""
    n = len(pts); out = []
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    sg = 1 if area > 0 else -1
    for i in range(n):
        a, b = pts[i - 1], pts[(i + 1) % n]; tx, ty = b[0] - a[0], b[1] - a[1]; L = math.hypot(tx, ty) or 1
        d = dist(i / n) if callable(dist) else dist
        out.append((pts[i][0] + sg * ty / L * d, pts[i][1] - sg * tx / L * d))
    return out

def stroke_outline(pts, w):
    """The outline of a tapering branch: pts is its centre line, w its width (a number, or a function of 0..1 along it).
    Returns the closed list of points (down one side, back up the other): two branches with as many points morph."""
    n = len(pts); L, R = [], []
    for i in range(n):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, n - 1)]; tx, ty = b[0] - a[0], b[1] - a[1]; l = math.hypot(tx, ty) or 1
        h = (w(i / (n - 1)) if callable(w) else w) / 2
        L.append((pts[i][0] - ty / l * h, pts[i][1] + tx / l * h)); R.append((pts[i][0] + ty / l * h, pts[i][1] - tx / l * h))
    return L + R[::-1]

# ------------------------------------------------------------------------------------------------ 5. the heart in four-chamber section
# Designed about the crux of the heart (0, 0), long axis straight down, the patient's left on the right; then turned so the
# apex points down and to the patient's left, as the heart lies in the chest.
H4_AT, H4_ROT, H4_S = (462, 420), -13, 0.94
def h4T(at=H4_AT, rot=H4_ROT, s=H4_S, flip=False):
    """The function that takes a point of the four-chamber design (crux at 0 0, apex at about 40 430) to the page."""
    return xf(at[0], at[1], s, rot, flip)

_VENT = [(-196, -14), (-216, 56), (-216, 136), (-192, 226), (-144, 308), (-84, 370), (-30, 420), (22, 448), (84, 440), (150, 398), (204, 322),
         (236, 226), (244, 130), (232, 50), (204, -12), (110, -20), (0, -16), (-110, -20)]
_LV = [(20, -4, 0), (150, -4, 0), (182, 60), (196, 140), (190, 226), (162, 308), (116, 370), (66, 402), (38, 380), (28, 300), (30, 200), (30, 100), (24, 30)]
_RV = [(-170, -2, 0), (-24, 10, 0), (-20, 80), (-18, 180), (-16, 280), (-14, 350), (-22, 392), (-70, 356), (-128, 296), (-172, 220), (-198, 136), (-200, 56)]
_ATR = [(-200, -6), (-232, -60), (-244, -130), (-226, -200), (-176, -246), (-110, -262), (-44, -252), (0, -232), (50, -250), (118, -256), (182, -236),
        (222, -184), (232, -118), (222, -54), (206, -8), (100, 10), (0, 14), (-100, 10)]
_RA = [(-170, -6, 0), (-212, -62), (-228, -130), (-212, -192), (-168, -232), (-108, -248), (-48, -238), (-12, -214), (-10, -174), (-3, -142), (-3, -90), (-11, -56), (-17, -24), (-24, 6, 0)]
_LA = [(20, -8, 0), (13, -26), (9, -56), (2, -90), (2, -142), (8, -174), (10, -212), (48, -236), (116, -242), (174, -224), (208, -180), (218, -118), (208, -58), (150, -8, 0)]

def _mv(pts, f):
    return [f(i, p) for i, p in enumerate(pts)]
def _h4_points(state="normal"):
    v, lv, rv, at, ra, la = [list(x) for x in (_VENT, _LV, _RV, _ATR, _RA, _LA)]
    sh = lambda pts, idx, du, dv=0: _mv(pts, lambda i, p: (p[0] + du, p[1] + dv) + tuple(p[2:]) if i in idx else p)
    if state == "tamponade":          # the thin right atrium and right ventricle are pushed in; every chamber is small
        ra = _mv(ra, lambda i, p: {1: (-160, -58), 2: (-112, -126), 3: (-150, -196), 4: (-150, -230)}.get(i, p))
        at = _mv(at, lambda i, p: {1: (-178, -56), 2: (-130, -126), 3: (-168, -204), 4: (-160, -246)}.get(i, p))
        rv = _mv(rv, lambda i, p: {11: (-168, 58), 10: (-134, 140), 9: (-122, 218), 8: (-98, 290)}.get(i, p))
        v = _mv(v, lambda i, p: {1: (-186, 56), 2: (-152, 140), 3: (-140, 226), 4: (-114, 304), 5: (-72, 366)}.get(i, p))
    elif state == "restrictive":      # thick stiff ventricular walls, small cavities, both atria large
        lv = _mv(lv, lambda i, p: {2: (170, 60), 3: (180, 140), 4: (174, 222), 5: (150, 300), 6: (108, 356), 7: (68, 386), 8: (48, 366), 9: (42, 296), 10: (44, 200), 11: (42, 100)}.get(i, p))
        rv = _mv(rv, lambda i, p: {2: (-28, 80), 3: (-30, 180), 4: (-28, 280), 5: (-26, 340), 6: (-34, 372), 7: (-74, 340), 8: (-124, 284), 9: (-164, 214), 10: (-186, 136), 11: (-190, 56)}.get(i, p))
        big = lambda i, p: ((p[0] * (1.2 if abs(p[0]) > 30 else 1), -20 + (p[1] + 20) * 1.12) + tuple(p[2:])) if p[1] < -20 else p
        at, ra, la = _mv(at, big), _mv(ra, big), _mv(la, big)
    elif state in ("septL", "septR"):  # the septum pushed towards the left (septL) or the right (septR) ventricle
        du = 20 if state == "septL" else -18
        lv = _mv(lv, lambda i, p: {8: (p[0] + du * .4, p[1]), 9: (p[0] + du, p[1]), 10: (p[0] + du * 1.2, p[1]), 11: (p[0] + du, p[1]), 12: (p[0] + du * .4, p[1])}.get(i, p))
        rv = _mv(rv, lambda i, p: {2: (p[0] + du * .5, p[1]), 3: (p[0] + du * 1.2, p[1]), 4: (p[0] + du, p[1]), 5: (p[0] + du * .5, p[1])}.get(i, p))
    return dict(vent=v, lv=lv, rv=rv, atr=at, ra=ra, la=la)

def _h4_shapes(state="normal"):
    """Point lists (design units) of the six shapes: the two cut faces as bands, the four pools of blood."""
    p = _h4_points(state); v, lv, rv, at, ra, la = p["vent"], p["lv"], p["rv"], p["atr"], p["ra"], p["la"]
    vent = v[:15] + lv[1:] + [lv[0], (2, -15)] + rv[1:] + [rv[0]]
    atr = at[:15] + la[::-1] + [(0, 8)] + ra[::-1]
    up = lambda pts, idx, dv: [((q[0], q[1] + dv) + tuple(q[2:])) if i in idx else q for i, q in enumerate(pts)]
    return dict(vent=vent, atr=atr, lv=up(lv, (0, 1), -22), rv=up(rv, (0, 1), -24), la=up(la, (0, len(la) - 1), 16), ra=up(ra, (0, len(ra) - 1), 16))

def h4_d(state="normal", T=None):
    """The six shapes of the four-chamber heart in one state, as path data: keys vent atr (cut faces) lv rv la ra (blood).
    States: normal, tamponade, restrictive, septL, septR. Every state has the same commands, so they morph."""
    T = T or h4T(); return {k: smooth(tp(p, T)) for k, p in _h4_shapes(state).items()}
def h4_to(state, T=None):
    """What to morph to bring heart4() to a state: {selector: d}. In a film:
    [to(sel, attr={"d": d}, dur=1.2) for sel, d in clink.h4_to("tamponade").items()]"""
    d = h4_d(state, T); return {"#vent path": d["vent"], "#atr path": d["atr"], "#lv": d["lv"], "#rv": d["rv"], "#la": d["la"], "#ra": d["ra"]}

# leaflets, chords (design units): open in diastole, closed in systole
_VALVE = dict(
    open=dict(mva=[(20, -4), (24, 30), (40, 66), (58, 92)], mvp=[(150, -4), (150, 24), (138, 48), (122, 66)],
              tvs=[(-24, 10), (-26, 36), (-38, 62), (-52, 84)], tva=[(-170, -2), (-168, 32), (-150, 66), (-128, 92)],
              ch1=[(126, 200), (58, 92)], ch2=[(126, 200), (122, 66)], ch3=[(-112, 204), (-128, 92)], ch4=[(-20, 124), (-52, 84)],
              ch5=[(128, 204), (46, 76)], ch6=[(130, 204), (134, 52)], ch7=[(-114, 206), (-142, 76)], ch8=[(-20, 108), (-44, 70)]),
    closed=dict(mva=[(20, -4), (44, 0), (70, 12), (92, 30)], mvp=[(150, -4), (134, 2), (114, 14), (97, 30)],
                tvs=[(-24, 10), (-44, 14), (-64, 24), (-82, 38)], tva=[(-170, -2), (-146, 4), (-112, 20), (-87, 38)],
                ch1=[(126, 200), (92, 30)], ch2=[(126, 200), (97, 30)], ch3=[(-112, 204), (-87, 38)], ch4=[(-20, 124), (-82, 38)],
                ch5=[(128, 204), (72, 14)], ch6=[(130, 204), (114, 16)], ch7=[(-114, 206), (-110, 22)], ch8=[(-20, 108), (-64, 26)]))
_CH = ["ch%d" % i for i in range(1, 9)]
def h4_valves(state="open", T=None):
    """The leaflets and chords in "open" (diastole) or "closed" (systole): {selector: d} to morph, as h4_to()."""
    T = T or h4T(); V = _VALVE[state]; o = {}
    for k in ("mva", "mvp", "tvs", "tva"): o[f"#{k} path"] = bez(tp(V[k], T))
    for k in _CH: o[f"#{k}"] = poly(tp(V[k], T))
    return o

H4 = {k: (lambda T: (lambda u, v: tuple(round(c) for c in T(u, v))))(h4T())(*p) for k, p in dict(
    crux=(0, 0), apex=(40, 430), lv=(110, 200), rv=(-100, 170), la=(110, -120), ra=(-115, -120), fossa=(0, -110), septum=(6, 200), mv=(88, 30), tv=(-88, 36),
    lv_wall=(222, 150), rv_wall=(-208, 130), ra_wall=(-236, -120), la_wall=(226, -110), la_roof=(116, -250), ra_roof=(-110, -256),
    groove_r=(-206, -8), groove_l=(214, -6), pm=(150, 250)).items()}
"""Points of heart4() on the page (default placing): where a label's leader should touch."""

def heart4(state="normal", valves="open", pv=True, shadow=True, T=None, pre=""):
    """The heart cut through all four chambers, seen from the front: the right heart on the left of the picture, the apex down and
    to the patient's left. viewBox about "150 100 660 820" (alone) - peri() and the tumours use "70 70 840 900".
    Ids: #atr (cut atrial walls and septum with the thin fossa ovalis) #vent (cut ventricular muscle and septum) #ra #la #rv #lv
    (cavities: dye them) #mva #mvp (anterior, posterior mitral leaflet) #tvs #tva (septal, anterior tricuspid leaflet) #ch1..#ch4
    (chords) #pml #pmr (papillary muscles) #modband #pvs (pulmonary veins) #fatR #fatL (fat of the atrioventricular grooves with
    #rca, #lcx, #cs cut across).
    state: normal, tamponade, restrictive, septL, septR (morph with h4_to(state)); valves: open, closed (morph with h4_valves()).
    Points: clink.H4 (crux apex lv rv la ra fossa septum mv tv lv_wall rv_wall ra_wall la_wall la_roof ra_roof groove_r groove_l pm).
    pre: svg drawn behind the heart (a sac, a tumour outside the wall)."""
    T = T or h4T(); d = h4_d(state, T); V = h4_valves(valves, T); P = lambda u, v: T(u, v); k = abs(T(1, 0)[0] - T(0, 0)[0]) or .94
    sc = math.hypot(T(1, 0)[0] - T(0, 0)[0], T(1, 0)[1] - T(0, 0)[1])
    pt = lambda u, v: "{} {}".format(*map(_n, T(u, v)))
    o = ground(*T(30, 478), 250 * sc) if shadow else ""
    o += pre
    if pv:
        o += G("pvs", tube(poly([P(196, -206), P(262, -262)]), 34 * sc, "art") + cut(*P(262, -262), 34 * sc, -40 + H4_ROT, "art")
               + tube(poly([P(172, -232), P(200, -300)]), 30 * sc, "art") + cut(*P(200, -300), 30 * sc, -68 + H4_ROT, "art")
               + tube(poly([P(40, -236), P(22, -304)]), 30 * sc, "art") + cut(*P(22, -304), 30 * sc, -105 + H4_ROT, "art"))
    o += f'<path id="ra" d="{d["ra"]}" fill="{BLUE}"/><path id="la" d="{d["la"]}" fill="{RED}"/><path id="rv" d="{d["rv"]}" fill="{BLUE}"/><path id="lv" d="{d["lv"]}" fill="{RED}"/>'
    # fat of the atrioventricular grooves with the coronary vessels cut across
    dot = lambda i, u, v, r, kind: f'<circle id="{i}" cx="{_n(P(u, v)[0])}" cy="{_n(P(u, v)[1])}" r="{r * sc:.1f}" fill="{C(kind)}" stroke="{C(kind, 3)}" stroke-width="2.5"/>'
    o += G("fatR", vol(smooth(tp([(-200, -44), (-226, -34), (-236, -8), (-228, 22), (-206, 14), (-192, -12)], T)), "fat", sw=2.5) + dot("rca", -219, -9, 8, "art"))
    o += G("fatL", vol(smooth(tp([(208, -48), (236, -36), (250, -6), (244, 26), (218, 16), (200, -12)], T)), "fat", sw=2.5) + dot("lcx", 229, -20, 7.5, "art") + dot("cs", 234, 4, 9.5, "ven"))
    o += cel(d["atr"], "wall", "atr", hatch=True) + cel(d["vent"], "muscle", "vent", hatch=True)
    # trabeculae of the right ventricle, the moderator band, papillary muscles
    o += "".join(f'<path d="M{pt(a, b)} Q{pt(a + 12, b - 12)} {pt(a + 26, b - 4)}" fill="none" stroke="{C("mus", 2)}" stroke-width="{4.5 * sc:.1f}" stroke-linecap="round" opacity=".8"/>' for a, b in ((-146, 272), (-112, 312), (-76, 344)))
    o += f'<path id="modband" d="{bez(tp([(-16, 300), (-44, 306), (-84, 292), (-120, 268)], T))}" fill="none" stroke="{C("mus", 2)}" stroke-width="{10 * sc:.1f}" stroke-linecap="round"/>'
    o += G("pmr", f'<path class="muscle-dark" d="{smooth(tp([(-112, 202), (-120, 232), (-152, 262), (-140, 286), (-112, 276), (-102, 236)], T))}"/>')
    o += G("pml", f'<path class="muscle-dark" d="{smooth(tp([(126, 198), (116, 232), (130, 290), (160, 314), (184, 262), (146, 228)], T))}"/>')
    for i in _CH: o += f'<path id="{i}" class="chord" fill="none" style="stroke-width:{2.4 * sc:.1f}" d="{V["#" + i]}"/>'
    for i in ("mva", "mvp", "tvs", "tva"): o += leaf(i, V[f"#{i} path"], 7 * sc)
    return o

# ------------------------------------------------------------------------------------------------ 5. the pericardium
SEROUS, BLOODY, PUS = C("fat", 0), C("art", 0), C("fat", 1)        # fills for "#fluid"
_PERI = dict(normal=(8, 7), small=(40, 7), large=(92, 8), thick=(4, 30))        # state: (width of the space, thickness of the sac)
_PN = 40
def _hull_pts():
    pts = [(p[0], p[1]) for p in _VENT[:15] + _ATR[:15]] + [(-236, -8), (250, -6), (244, 26), (-228, 22)]
    H = hull(pts)
    j = min(range(len(H)), key=lambda i: (abs(H[i][0] - 0) + (H[i][1] + 300)))       # begin at the roof, above the atrial septum
    H = H[j:] + H[:j]
    for _ in range(3):                      # cut the corners: a sac has none
        H = [q for a, b in zip(H, H[1:] + H[:1]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))]
    return resample(H, _PN)
def _peri_pts(state, extra=0.0):
    """The line in the middle of the sac's wall (design units), n points from the roof clockwise."""
    gap, th = _PERI[state]
    w = lambda f: (gap * (.32 + .8 * math.sin(math.pi * f) ** .7) if gap > 12 else gap) + th / 2 + extra
    return grow(_hull_pts(), w)
def peri_d(state="normal", T=None):
    """Path data of the pericardium in one state (normal, small, large, thick): keys sac (the line in the middle of its wall),
    phrR, phrL (the phrenic nerves that run down its two sides), and w (the thickness of the wall)."""
    T = T or h4T(); gap, th = _PERI[state]; n = _PN
    out = _peri_pts(state, th / 2 + 9)
    R = [out[i % n] for i in range(int(n * .90), int(n * .60), -1)]; L = [out[i] for i in range(int(n * .10), int(n * .43))]
    R = [(R[0][0] - 22, R[0][1] - 96), (R[0][0] - 12, R[0][1] - 44)] + R; L = [(L[0][0] + 6, L[0][1] - 100), (L[0][0] + 10, L[0][1] - 46)] + L
    return dict(sac=smooth(tp(_peri_pts(state), T)), phrR=smooth(tp(R, T), closed=False), phrL=smooth(tp(L, T), closed=False), w=th)
def peri_to(state, T=None):
    """What to change to bring peri() to a state: {selector: attr}. In a film:
    [to(sel, attr=a, dur=1.6) for sel, a in clink.peri_to("large").items()]  (add h4_to("tamponade") for the squeezed heart)."""
    d = peri_d(state, T); w = d["w"] * (T or h4T())(1, 0)[0] / (T or h4T())(1, 0)[0]; s = H4_S if T is None else 1
    return {"#fluid": {"d": d["sac"]}, "#sac .o": {"d": d["sac"], "stroke-width": round(d["w"] * s + 6, 1)}, "#sac .b": {"d": d["sac"], "stroke-width": round(d["w"] * s, 1)},
            "#sac .h": {"d": d["sac"], "stroke-width": round(max(1.5, d["w"] * s * .25), 1)}, "#phrR path": {"d": d["phrR"]}, "#phrL path": {"d": d["phrL"]}}

def peri(state="normal", heart=None, fluid=SEROUS, valves="open", nerves=True, calc=False, mets=False, fibrin=False, kind="tis", T=None):
    """The pericardium round the heart in four-chamber section (heart4: the right heart on the left of the picture, apex down
    and to the patient's left). viewBox "70 70 840 900" (large effusions reach y 960).
    state: "normal" (a thin sac with a film of fluid), "small", "large" (effusions), "thick" (a rigid shell against the heart).
    heart: the state of heart4() inside (default normal; "tamponade" = right atrium and right ventricle pushed in; septL/septR
    for the bouncing septum of constriction; "restrictive" for stiff walls with a normal sac).
    Ids: #sac (the fibrous sac: paths .o outline .b body .h highlight) #fluid (the space: dye it with SEROUS, BLOODY or PUS)
    #phrR #phrL (right and left phrenic nerves, outside the sac) and every id of heart4().
    calc=True adds #calc (plates of calcium in the shell: use with "thick"); mets=True adds #mets (tumour nodules on the sac);
    fibrin=True adds #fibrin (shaggy red strands in the space: an inflamed, rough pericardium; kind="art" makes the sac red).
    Morph a state with peri_to(state); the heart with h4_to(); the valves with h4_valves().
    Points: PERI (space_apex space_r space_l sac_r sac_l phr_r phr_l tap: where a needle enters from below)."""
    T = T or h4T(); d = peri_d(state, T); sc = math.hypot(T(1, 0)[0] - T(0, 0)[0], T(1, 0)[1] - T(0, 0)[1]); th = d["w"] * sc
    li, ba, dk, ol, _ = PAL[kind]; S = 'fill="none" stroke-linejoin="round"'
    sac = (f'<path id="fluid" d="{d["sac"]}" fill="{fluid}"/>'
           f'<g id="sac"><path class="o" d="{d["sac"]}" {S} stroke="{ol}" stroke-width="{th + 6:.1f}"/><path class="b" d="{d["sac"]}" {S} stroke="{ba}" stroke-width="{th:.1f}"/>'
           f'<path class="h" d="{d["sac"]}" {S} stroke="{li}" stroke-width="{max(1.5, th * .25):.1f}" transform="translate(-2 -2)"/></g>')
    n = _PN; mid = _peri_pts(state)
    if calc:
        rnd = random.Random(5); pl = ""
        for f0, ln in ((.10, 3), (.22, 4), (.36, 3), (.47, 4), (.60, 3), (.72, 4), (.86, 3)):
            i0 = int(f0 * n); seg = [mid[(i0 + j) % n] for j in range(ln)]
            wv = lambda t: (d["w"] * (.5 + .22 * math.sin(math.pi * t)) + rnd.uniform(-2, 2))
            pl += flat(smooth(tp(stroke_outline(seg, wv), T)), "bone", i=0, sw=2.5)
        sac += G("calc", pl)
    if mets:
        inn = _peri_pts(state, -d["w"] / 2 - 4); rnd = random.Random(8); nod = ""
        for f0 in (.13, .2, .31, .38, .52, .58, .69, .8, .88):
            x, y = T(*inn[int(f0 * n)]); nod += vol(lump(x, y, rnd.uniform(10, 19) * sc, 4, .08, int(f0 * 100), sx=1.15, rot=rnd.uniform(0, 180)), "mix", sw=2.5)
        sac += G("mets", nod)
    if fibrin:
        inn = _peri_pts(state, -d["w"] / 2); hp = _hull_pts(); rnd = random.Random(11); st = ""
        for i in range(n * 3):
            f = i / (n * 3); a = inn[int(f * n) % n]; b = inn[(int(f * n) + 1) % n]; t = (f * n) % 1; hx = hp[int(f * n) % n]
            px, py = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; L = rnd.uniform(.25, .7)
            qx, qy = px + (hx[0] - px) * L + rnd.uniform(-5, 5), py + (hx[1] - py) * L + rnd.uniform(-5, 5)
            st += f"M{_n(T(px, py)[0])} {_n(T(px, py)[1])} L{_n(T(qx, qy)[0])} {_n(T(qx, qy)[1])} "
        sac += G("fibrin", line(st, C("art", 2), 3.2 * sc, 'opacity=".85"'))
    ner = (band(d["phrR"], "gold", 6 * sc, "phrR") + band(d["phrL"], "gold", 6 * sc, "phrL")) if nerves else ""
    gy = {"large": 500, "small": 486}.get(state, 474)
    return ground(*T(34, gy), 270 * sc) + heart4(heart or "normal", valves, T=T, pre=sac + ner, shadow=False)

PERI = {k: tuple(round(c) for c in h4T()(*p)) for k, p in dict(space_apex=(60, 500), space_r=(-270, 150), space_l=(292, 150), sac_r=(-296, 60), sac_l=(318, 60),
                                                             phr_r=(-262, -150), phr_l=(262, -150), tap=(-150, 560)).items()}
"""Points of peri("large") on the page."""


def press_d(kind, x, y, w, h, beats=5, pmax=130.0):
    """Path data of press(): (left trace, right trace, line over the left peaks, line over the right peaks). Every kind has the same commands."""
    g = {"constriction": ((22, 4, (118, 116, 98, 100, 117)), (22, 4, (40, 41, 54, 53, 41))), "restriction": ((28, 7, (118, 116, 101, 103, 117)), (15, 2, (53, 52, 40, 41, 52))),
         "normal": ((9, 2, (120, 119, 114, 115, 119)), (4, 1, (25, 25, 27, 27, 25)))}[kind]
    T = w / beats; Y = lambda p: y + h - p / pmax * h; out = []
    for E, dp, P in g:
        d = f"M{x:.1f} {Y(E):.1f}"; pk = []
        for i in range(beats):
            p = P[i % len(P)]; q = lambda u, v, i=i: f"{x + (i + u) * T:.1f} {Y(v):.1f}"
            d += (f" C{q(.03, E)} {q(.05, p * .6)} {q(.08, p * .9)} C{q(.11, p * 1.03)} {q(.2, p * 1.03)} {q(.26, p * .88)} C{q(.3, p * .7)} {q(.33, dp + (E - dp) * .4)} {q(.38, dp)}"
                  f" C{q(.41, dp)} {q(.43, E)} {q(.52, E)} L{q(1, E)}")
            pk.append(f"{x + (i + .155) * T:.1f} {Y(p) - 16:.1f}")
        out += [d, "M" + " L".join(pk)]
    return out[0], out[2], out[1], out[3]
def press(ident="pr", x=80, y=120, w=420, h=300, kind="constriction", beats=5, insp=(2, 3), pmax=130.0, cls=""):
    """The left (red) and right (blue) ventricular pressures recorded together over five beats, two of them in inspiration (a pale band).
    kind: "constriction" (equal diastolic plateaus; in inspiration the left peak falls while the right one rises: discordant),
    "restriction" (the left diastolic pressure above the right; both peaks fall together: concordant), "normal".
    Ids: #<id>-lv #<id>-rv (the traces: drw() them; morph to press_d(another kind)) #<id>-in (the band of inspiration with its word)
    #<id>-el #<id>-er (dashed lines over the peaks, hidden: show them to make the two directions plain). It fills x..x+w, y-60..y+h."""
    dl, dr, el, er = press_d(kind, x, y, w, h, beats, pmax); T = w / beats
    o = (f'<g id="{ident}-in"><rect x="{x + insp[0] * T:.0f}" y="{y - 26}" width="{(insp[1] - insp[0] + 1) * T:.0f}" height="{h + 26}" rx="10" fill="#CFE3F5" opacity=".75"/>'
         f'<text class="{cls}" x="{x + (insp[0] + insp[1] + 1) * T / 2:.0f}" y="{y - 36}" text-anchor="middle">inspiration</text></g>')
    o += f'<path d="M{x} {y - 10} L{x} {y + h} L{x + w} {y + h}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    o += f'<path id="{ident}-lv" d="{dl}" fill="none" stroke="{PAL["art"][1]}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>'
    o += f'<path id="{ident}-rv" d="{dr}" fill="none" stroke="{PAL["ven"][2]}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>'
    o += f'<path id="{ident}-el" d="{el}" fill="none" stroke="{PAL["art"][3]}" stroke-width="4" stroke-dasharray="10 8" opacity="0"/>'
    return o + f'<path id="{ident}-er" d="{er}" fill="none" stroke="{PAL["ven"][4]}" stroke-width="4" stroke-dasharray="10 8" opacity="0"/>'

SHEET = [("peri()", lambda: peri(), "70 70 840 900"), ("large, bloody, tamponade, mets", lambda: peri("large", heart="tamponade", fluid=BLOODY, mets=True), "70 70 840 900"),
         ("fibrin", lambda: peri(fibrin=True, kind="art"), "70 70 840 900"), ("thick, calc", lambda: peri("thick", calc=True), "70 70 840 900"),
         ("restrictive heart", lambda: peri(heart="restrictive"), "70 70 840 900"),
         ("press: constriction | restriction", lambda: press("a", 60, 140, 400, 300).replace('opacity="0"', 'opacity="1"') + press("b", 540, 140, 400, 300, "restriction").replace('opacity="0"', 'opacity="1"'), "0 0 1000 560")]
