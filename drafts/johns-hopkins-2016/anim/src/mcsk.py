"""Mechanical circulatory support, heart failure, blood and coagulation: plates for the films (plate look, built on atlas.py).

Every function returns svg text for sb.SVG(viewBox, body). Nothing here holds text: the film adds labels with atlas.lab().
In every view from the front the patient's left is on the right of the picture.
"""
import math
from atlas import PAL, RED, BLUE, MIX, tube, cut, vol, cel, artery, gloss, ground, leaf, _id, STITCH, PATCH

INK, PAPER = "#25282D", "#FBF9F4"
SAT = {"red": "#D9584A", "blue": "#5B6EBA", "mix": "#8E5C80", "gold": "#E6B94F", "white": "#FBF9F4"}     # colours for flow()

# ------------------------------------------------------------------------------------------------ geometry
def _p(p): return f"{p[0]:.0f} {p[1]:.0f}"
def sm(pts, closed=True, sharp=(), k=1 / 6):
    """A smooth path through pts (cubic curves); the indices in `sharp` are corners. The same number of points always
    gives the same commands, so every shape made of n points morphs into every other shape of n points."""
    n = len(pts); P = (lambda i: pts[i % n]) if closed else (lambda i: pts[max(0, min(n - 1, i))])
    d = "M" + _p(pts[0])
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = P(i - 1), P(i), P(i + 1), P(i + 2); j = (i + 1) % n if closed else i + 1
        c1 = p1 if i in sharp else (p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k)
        c2 = p2 if j in sharp else (p2[0] - (p3[0] - p1[0]) * k, p2[1] - (p3[1] - p1[1]) * k)
        d += f" C{_p(c1)} {_p(c2)} {_p(p2)}"
    return d + (" Z" if closed else "")
def _area(pts): return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1])) / 2
def off(pts, i, d):
    """Point i of a closed polygon, moved outwards by d."""
    n = len(pts); a, b = pts[(i - 1) % n], pts[(i + 1) % n]
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1; s = 1 if _area(pts) > 0 else -1
    return (pts[i][0] + s * dy / L * d, pts[i][1] - s * dx / L * d)
def mix(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
def _flow(i, d): return f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'

def cav(d, fill, ident, edge="#A9574A"):
    """A cut chamber: blood, a fine edge and the shadow the cut wall throws into it (upper left). Morph "#id path"; dye "#id .b"."""
    m = _id(); return (f'<g id="{ident}"><path class="b" d="{d}" fill="{fill}"/><mask id="{m}"><path d="{d}" fill="#fff"/><path d="{d}" fill="#000" transform="translate(12 14)"/></mask>'
                       f'<path d="{d}" fill="#5A2A33" opacity=".2" mask="url(#{m})"/><path d="{d}" fill="none" stroke="{edge}" stroke-width="2.5" stroke-linejoin="round"/></g>')

# ------------------------------------------------------------------------------------------------ the heart in section
TL, TS, PVL, PVR, AVL, MS, GR, GL = (262, 524), (418, 500), (432, 404), (500, 398), (522, 470), (604, 456), (242, 518), (800, 466)
NORMAL = dict(ml=(770, 462), lv=[(776, 556), (754, 668), (700, 768), (604, 846), (552, 770), (530, 664), (520, 560)], t=(46, 46, 44, 40), ts=(46, 46, 44),
              rv=[(470, 812), (384, 756), (304, 672), (268, 590)], tr=20,
              la=[(590, 384), (628, 320), (716, 304), (784, 350), (794, 420)], ra=[(404, 420), (368, 332), (292, 298), (216, 334), (186, 424), (200, 506)], ta=13,
              mv=((640, 566), (742, 540)), tv=((396, 590), (312, 602)))

def _lf(h, tip, w=13, bow=0):
    """A leaflet seen edge-on, from its hinge h to its free edge."""
    dx, dy = tip[0] - h[0], tip[1] - h[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
    m = lambda t, o: (h[0] + dx * t + nx * o, h[1] + dy * t + ny * o)
    return f"M{_p(m(0, -w / 2))} C{_p(m(.35, bow - w * .5))} {_p(m(.75, bow * .7 - w * .22))} {_p(tip)} C{_p(m(.75, bow * .7 + w * .2))} {_p(m(.35, bow + w * .45))} {_p(m(0, w / 2))} Z"

def model(p):
    """Every shape of the sectioned heart for one set of anchor points: a dict of path data with the same commands for every state."""
    ml = p["ml"]; lv = [AVL, MS, ml] + p["lv"]
    epi = [off(lv, i, t) for i, t in zip((3, 4, 5, 6), p["t"])]; sep = [off(lv, i, t) for i, t in zip((7, 8, 9), p["ts"])]
    rv = [TL, TS, PVL, PVR, sep[2], sep[1], sep[0]] + p["rv"]
    repi = [off(rv, i, p["tr"]) for i in (7, 8, 9, 10)]
    myo = [GR, repi[3], repi[2], repi[1], repi[0], epi[3], epi[2], epi[1], epi[0], GL, ml, MS, AVL, PVR, PVL, TS, TL]
    la = [MS] + p["la"] + [ml]; ra = [TS] + p["ra"] + [TL]; ta = p["ta"]
    law = [(MS[0] - ta, MS[1] + 6)] + [off(la, i, ta) for i in range(1, 6)] + [GL, ml, MS]
    raw = [(TS[0] + ta, TS[1] + 6)] + [off(ra, i, ta) for i in range(1, 7)] + [GR, TL, TS]
    lpool = [MS] + p["la"] + [ml] + lv[3:] + [AVL]; rpool = [TS] + p["ra"] + [TL] + p["rv"][::-1] + sep + [PVR, PVL]
    S = dict(myo=sm(myo, sharp=(0, 9, 10, 11, 12, 13, 14, 15, 16)), lv=sm(lv, sharp=(0, 1, 2)), rv=sm(rv, sharp=(0, 1, 2, 3)),
             la=sm(la, sharp=(0, 6)), ra=sm(ra, sharp=(0, 7)), law=sm(law, sharp=(0, 6, 7, 8)), raw=sm(raw, sharp=(0, 7, 8, 9)),
             lpool=sm(lpool, sharp=(0, 6, 14)), rpool=sm(rpool, sharp=(0, 7, 15, 16)))
    S["mva"] = _lf(MS, p["mv"][0], 14, -10); S["mvp"] = _lf(ml, p["mv"][1], 13, 9)
    S["tvs"] = _lf(TS, p["tv"][0], 12, 8); S["tva"] = _lf(TL, p["tv"][1], 12, -9)
    S["_"] = dict(lv=lv, rv=rv, epi=epi, sep=sep, repi=repi)
    return S

AO = "M760 430 C770 320 740 200 628 150 C540 112 446 170 440 270 C436 340 520 380 563 463"
NK = "M506 150 L492 56 M590 128 L590 40 M668 152 L690 62"
def hf(state=NORMAL):
    """The heart cut in the frontal plane, seen from the front. viewBox "90 20 840 910"."""
    S = model(state); o = ground(520, 912, 290)
    o += tube("M150 286 C300 262 440 254 566 262", 46, "ven", "rpa") + cut(150, 286, 46, -8, "ven")
    o += tube(NK, 28, "art", "neck") + cut(492, 56, 28, 82) + cut(590, 40, 28, 90) + cut(690, 62, 28, 102) + tube(AO, 76, "art", "ao")
    o += tube("M300 40 L300 320", 62, "ven", "svc") + cut(300, 40, 62, 90, "ven") + tube("M226 800 L226 500", 56, "ven", "ivc") + cut(226, 800, 56, 90, "ven")
    o += tube("M560 262 C650 258 740 250 850 236", 46, "ven", "lpa") + cut(850, 236, 46, -6, "ven")
    o += tube("M786 340 L880 318 M790 408 L882 414", 30, "art", "pvs") + cut(880, 318, 30, -13) + cut(882, 414, 30, 4)
    o += cel(S["law"], "wall", "law") + cel(S["raw"], "wall", "raw")
    o += cel(S["myo"], "muscle", "myo", hatch=True)
    o += f'<path id="la" d="{S["la"]}" fill="{RED}"/><path id="lv" d="{S["lv"]}" fill="{RED}"/><path id="ra" d="{S["ra"]}" fill="{BLUE}"/><path id="rv" d="{S["rv"]}" fill="{BLUE}"/>'
    o += cav(S["lpool"], "none", "lpool") + cav(S["rpool"], "none", "rpool", "#6B5A8A")
    o += tube("M466 401 C474 340 510 296 566 262", 60, "ven", "pa")
    o += f'<path id="mva" class="tissue" style="stroke-width:2.5" d="{S["mva"]}"/><path id="mvp" class="tissue" style="stroke-width:2.5" d="{S["mvp"]}"/>'
    o += f'<path id="tvs" class="tissue" style="stroke-width:2.5" d="{S["tvs"]}"/><path id="tva" class="tissue" style="stroke-width:2.5" d="{S["tva"]}"/>'
    return o

SHEET = [("heart, normal", lambda: hf(), "90 20 840 910")]
