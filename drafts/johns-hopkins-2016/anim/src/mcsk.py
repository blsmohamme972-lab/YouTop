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
def K(p): return (p[0], p[1], 1)                    # a corner point for sm()
def _seg(pts, i, closed, k):
    n = len(pts); P = (lambda j: pts[j % n]) if closed else (lambda j: pts[max(0, min(n - 1, j))])
    p0, p1, p2, p3 = P(i - 1), P(i), P(i + 1), P(i + 2)
    c1 = p1 if len(p1) > 2 else (p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k)
    c2 = p2 if len(p2) > 2 else (p2[0] - (p3[0] - p1[0]) * k, p2[1] - (p3[1] - p1[1]) * k)
    return p1, c1, c2, p2
def sm(pts, closed=True, k=1 / 6):
    """A smooth path through pts (cubic curves); a point made with K() is a corner. The same number of points always
    gives the same commands, so every shape of n points morphs into every other shape of n points."""
    d = "M" + _p(pts[0])
    for i in range(len(pts) if closed else len(pts) - 1):
        _, c1, c2, p2 = _seg(pts, i, closed, k); d += f" C{_p(c1)} {_p(c2)} {_p(p2)}"
    return d + (" Z" if closed else "")
def on(pts, i, t, closed=True, k=1 / 6):
    """The point at parameter t of segment i of sm(pts)."""
    a, b, c, e = _seg(pts, i, closed, k); u = 1 - t
    return tuple(u ** 3 * a[j] + 3 * u * u * t * b[j] + 3 * u * t * t * c[j] + t ** 3 * e[j] for j in (0, 1))
def _area(pts): return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1])) / 2
def off(pts, i, d):
    """Point i of a closed polygon, moved outwards by d."""
    n = len(pts); a, b = pts[(i - 1) % n], pts[(i + 1) % n]
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1; s = 1 if _area(pts) > 0 else -1
    return (pts[i][0] + s * dy / L * d, pts[i][1] - s * dx / L * d)
def mix(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
def add(a, dx, dy): return (a[0] + dx, a[1] + dy)
def _flow(i, d): return f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
def _frame(A, B):
    """Axes on the segment A to B: (u along it from its middle, v away from it on the left of the way) -> a point."""
    cx, cy = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2; L = math.hypot(B[0] - A[0], B[1] - A[1]); ux, uy = (B[0] - A[0]) / L, (B[1] - A[1]) / L
    return lambda u, v: (cx + u * ux + v * uy, cy + u * uy - v * ux)

def cav(d, ident, edge="#A9574A"):
    """The edge of a cut chamber and the shadow the cut wall throws into it (from the upper left). Morph "#id path"."""
    m = _id(); return (f'<g id="{ident}"><mask id="{m}"><path d="{d}" fill="#fff"/><path d="{d}" fill="#000" transform="translate(12 14)"/></mask>'
                       f'<path d="{d}" fill="#7C3A30" opacity=".2" mask="url(#{m})"/><path d="{d}" fill="none" stroke="{edge}" stroke-width="2.5" stroke-linejoin="round"/></g>')
def band(d, w, kind="art", ident=""):
    """The cut wall of a vessel: a band along d (outline, body, a light line towards the upper left)."""
    li, ba, dk, ol, _ = PAL[kind]; i = f' id="{ident}"' if ident else ""; s = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return (f'<g{i}><path d="{d}" {s} stroke="{ol}" stroke-width="{w + 5}"/><path d="{d}" {s} stroke="{ba}" stroke-width="{w}"/>'
            f'<path d="{d}" {s} stroke="{li}" stroke-width="{w * .3:.1f}" transform="translate({-w * .16:.1f} {-w * .14:.1f})" opacity=".85"/></g>')

# ------------------------------------------------------------------------------------------------ the heart in section
TL, TS, PVL, PVR, AVL, MS, GR, GL = (262, 524), (418, 500), (432, 404), (500, 398), (522, 470), (604, 456), (242, 518), (800, 466)
_AF, _PF = _frame(AVL, MS), _frame(PVL, PVR)
AROOT = [_AF(u, v) for u, v in ((-52, 34), (-36, 70), (-26, 104), (0, 120), (26, 104), (36, 70), (52, 34))]      # lumen of the aortic root, left side up and over
PROOT = [_PF(u, v) for u, v in ((-41, 28), (-31, 56), (-22, 80), (0, 92), (22, 80), (31, 56), (41, 28))]
NORMAL = dict(ml=(770, 462), lv=[(782, 556), (764, 666), (712, 766), (616, 844), (556, 772), (530, 664), (518, 560)], t=(46, 46, 44, 40), ts=(46, 46, 44),
              rv=[(486, 800), (398, 752), (314, 676), (272, 596)], tr=20,
              la=[(588, 380), (626, 306), (716, 288), (788, 338), (796, 416)], ra=[(404, 420), (368, 332), (292, 298), (216, 334), (186, 424), (200, 506)], ta=13,
              mv=((640, 566), (742, 540)), tv=((396, 590), (312, 602)))

def _lf(h, tip, w=13, bow=0):
    """A leaflet seen edge-on, from its hinge h to its free edge."""
    dx, dy = tip[0] - h[0], tip[1] - h[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
    m = lambda t, o: (h[0] + dx * t + nx * o, h[1] + dy * t + ny * o)
    return f"M{_p(m(0, -w / 2))} C{_p(m(.35, bow - w * .5))} {_p(m(.75, bow * .7 - w * .22))} {_p(tip)} C{_p(m(.75, bow * .7 + w * .2))} {_p(m(.35, bow + w * .45))} {_p(m(0, w / 2))} Z"
def _finger(b1, b2, tip):
    """A papillary muscle: from its base b1-b2 on the wall to its tip."""
    return sm([K(b1), mix(mix(b1, b2, .12), tip, .66), tip, mix(mix(b2, b1, .12), tip, .66), K(b2)])
def _bumps(pts, spans, h, closed=True):
    """Trabeculae: small mounds standing on the edge sm(pts) into the cavity. spans: (segment, t0, t1). Two paths: filled mounds, their edges."""
    c = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)); f = e = ""
    for i, t0, t1 in spans:
        a, b = on(pts, i, t0, closed), on(pts, i, t1, closed); m = on(pts, i, (t0 + t1) / 2, closed)
        L = math.hypot(c[0] - m[0], c[1] - m[1]) or 1; q = (m[0] + (c[0] - m[0]) / L * h * 1.5, m[1] + (c[1] - m[1]) / L * h * 1.5)
        o = (m[0] - (c[0] - m[0]) / L * 5, m[1] - (c[1] - m[1]) / L * 5)
        e += f"M{_p(a)} Q{_p(q)} {_p(b)} "; f += f"M{_p(a)} Q{_p(q)} {_p(b)} L{_p(o)} Z "
    return f.strip(), e.strip()

def model(p):
    """Every shape of the sectioned heart for one set of anchor points: a dict of path data with the same commands for every state."""
    ml = p["ml"]; lv = [K(AVL), K(MS), K(ml)] + p["lv"]
    epi = [off(lv, i, t) for i, t in zip((3, 4, 5, 6), p["t"])]; sep = [off(lv, i, t) for i, t in zip((7, 8, 9), p["ts"])]
    rv = [K(TL), K(TS), K(PVL), K(PVR), sep[2], sep[1], sep[0]] + p["rv"]
    repi = [off(rv, i, p["tr"]) for i in (7, 8, 9, 10)]
    myo = [K(GR), repi[3], repi[2], repi[1], repi[0], epi[3], epi[2], epi[1], epi[0]] + [K(q) for q in (GL, ml, MS, AVL, PVR, PVL, TS, TL)]
    la = [K(MS)] + p["la"] + [K(ml)]; ra = [K(TS)] + p["ra"] + [K(TL)]; ta = p["ta"]
    law = [K((MS[0] - ta, MS[1] + 6))] + [off(la, i, ta) for i in range(1, 6)] + [K(GL), K(ml), K(MS)]
    raw = [K((TS[0] + ta, TS[1] + 6))] + [off(ra, i, ta) for i in range(1, 7)] + [K(GR), K(TL), K(TS)]
    lpool = [K(MS)] + p["la"] + [K(ml)] + p["lv"] + [K(AVL)] + AROOT
    rpool = [K(TS)] + p["ra"] + [K(TL)] + p["rv"][::-1] + sep + [K(PVR)] + PROOT[::-1] + [K(PVL)]
    S = dict(myo=sm(myo), lv=sm(lv), rv=sm(rv), la=sm(la), ra=sm(ra), law=sm(law), raw=sm(raw), lpool=sm(lpool), rpool=sm(rpool))
    mva, mvp = p["mv"]; tvs, tva = p["tv"]
    S["mva"] = _lf(MS, mva, 14, -10); S["mvp"] = _lf(ml, mvp, 13, 9); S["tvs"] = _lf(TS, tvs, 12, 8); S["tva"] = _lf(TL, tva, 12, -9)
    L = p["lv"]; R = p["rv"]
    b1, b2 = mix(L[1], L[2], .12), mix(L[1], L[2], .8); t1 = add(mix(b1, b2, .5), -52, -70)
    b3, b4 = mix(L[4], L[3], .2), mix(L[4], L[3], .78); t2 = add(mix(b3, b4, .5), 26, -96)
    b5, b6 = mix(R[2], R[1], .2), mix(R[2], R[1], .78); t3 = add(mix(b5, b6, .5), 40, -62)
    S["pm1"], S["pm2"], S["pm3"] = _finger(b1, b2, t1), _finger(b3, b4, t2), _finger(b5, b6, t3)
    ch = lambda a, b: f"M{_p(a)} L{_p(b)}"
    S["chl"] = " ".join(ch(a, b) for a, b in ((t1, mva), (t1, mvp), (t1, mix(ml, mvp, .7)), (t2, mva), (t2, mvp), (t2, mix(MS, mva, .72))))
    S["chr"] = " ".join(ch(a, b) for a, b in ((t3, tva), (t3, tvs), (t3, mix(TL, tva, .7)), (mix(sep[1], sep[2], .35), tvs)))
    S["band"] = sm([mix(sep[0], sep[1], .35), add(mix(mix(sep[0], sep[1], .35), b6, .5), 6, 22), mix(b5, b6, .8)], closed=False)
    rvp = [K(TL), K(TS), K(PVL), K(PVR), sep[2], sep[1], sep[0]] + p["rv"]
    S["trf"], S["tre"] = _bumps(rvp, [(6, .5, .98), (7, .04, .34), (7, .38, .68), (7, .72, .98), (8, .04, .34), (8, .38, .66), (8, .7, .96), (9, .06, .4), (9, .46, .78)], 13)
    lvp = [K(AVL), K(MS), K(ml)] + p["lv"]
    S["tlf"], S["tle"] = _bumps(lvp, [(4, .5, .82), (4, .86, 1), (5, .04, .3), (5, .34, .62), (5, .66, .94), (6, .0, .26), (6, .3, .56)], 11)
    S["_"] = dict(lv=lv, rv=rv, epi=epi, sep=sep, repi=repi, t1=t1, t2=t2, t3=t3)
    return S

AO = "M760 430 C770 320 740 200 628 150 C540 112 446 170 440 270 C436 330 548 390 563 463"
NK = "M506 150 L492 56 M590 128 L590 40 M668 152 L690 62"
PA = "M466 401 C474 340 510 296 566 262"
AVC = dict(closed=("M-41 0 C-37 40 -16 53 -2 32", "M41 0 C37 40 16 53 2 32"), open=("M-41 0 C-45 26 -42 52 -36 76", "M41 0 C45 26 42 52 36 76"))
def _cusps(F, s, k=1.0):
    import re
    T = lambda d: re.sub(r"(-?\d+) (-?\d+)", lambda m: _p(F(int(m.group(1)) * k, int(m.group(2)) * k)), d)
    return T(AVC[s][0]), T(AVC[s][1])

def hf(state=NORMAL, av="closed", pv="closed"):
    """The heart cut in the frontal plane, seen from the front. viewBox "90 20 840 910"."""
    S = model(state); o = ground(520, 912, 290)
    o += tube("M150 286 C300 262 440 254 566 262", 46, "ven", "rpa") + cut(150, 286, 46, -8, "ven")
    o += tube(NK, 28, "art", "neck") + cut(492, 56, 28, 82) + cut(590, 40, 28, 90) + cut(690, 62, 28, 102) + tube(AO, 76, "art", "ao")
    o += tube("M300 40 L300 320", 62, "ven", "svc") + cut(300, 40, 62, 90, "ven") + tube("M226 800 L226 500", 56, "ven", "ivc") + cut(226, 800, 56, 90, "ven")
    o += tube("M560 262 C650 258 740 250 850 236", 46, "ven", "lpa") + cut(850, 236, 46, -6, "ven")
    o += tube("M786 340 L880 318 M790 408 L882 414", 30, "art", "pvs") + cut(880, 318, 30, -13) + cut(882, 414, 30, 4)
    o += cel(S["law"], "wall", "law") + cel(S["raw"], "wall", "raw")
    o += cel(S["myo"], "muscle", "myo", hatch=True)
    fat = lambda d: f'<path d="{d}" fill="{PAL["fat"][1]}" stroke="{PAL["fat"][3]}" stroke-width="2.5" stroke-linejoin="round"/>'
    ves = lambda x, y, r, k: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAL[k][1]}" stroke="{PAL[k][3]}" stroke-width="2.5"/><circle cx="{x}" cy="{y}" r="{r * .42:.1f}" fill="{PAL[k][4]}"/>'
    o += '<g id="grooves">' + fat(sm([(224, 500), (248, 500), (262, 526), (244, 546), (222, 528)])) + ves(240, 518, 8, "art") + ves(247, 534, 5, "ven")
    o += fat(sm([(782, 450), (808, 448), (822, 470), (806, 492), (784, 480)])) + ves(797, 462, 8, "art") + ves(808, 478, 7, "ven") + '</g>'
    o += tube(PA, 60, "ven", "pa")
    o += f'<path id="la" d="{S["la"]}" fill="{RED}"/><path id="lv" d="{S["lv"]}" fill="{RED}"/><path id="ra" d="{S["ra"]}" fill="{BLUE}"/><path id="rv" d="{S["rv"]}" fill="{BLUE}"/>'
    o += f'<path id="aol" d="{sm([K(AVL)] + AROOT + [K(MS)])}" fill="{RED}"/><path id="pal" d="{sm([K(PVL)] + PROOT + [K(PVR)])}" fill="{BLUE}"/>'
    o += f'<path id="trf" d="{S["trf"]}" class="muscle" style="stroke:none"/><path id="tre" d="{S["tre"]}" fill="none" stroke="#A9574A" stroke-width="2.5" stroke-linecap="round"/>'
    o += f'<path id="tlf" d="{S["tlf"]}" class="muscle" style="stroke:none"/><path id="tle" d="{S["tle"]}" fill="none" stroke="#A9574A" stroke-width="2.5" stroke-linecap="round"/>'
    o += cav(S["lpool"], "lpool") + cav(S["rpool"], "rpool")
    o += band(sm([AVL] + AROOT + [MS], closed=False), 12, "art", "aow") + band(sm([PVL] + PROOT + [PVR], closed=False), 10, "ven", "paw")
    a, b = _cusps(_AF, av); o += '<g id="aov">' + leaf("aovl", a, 5) + leaf("aovr", b, 5) + '</g>'
    a, b = _cusps(_PF, pv, .82); o += '<g id="pv">' + leaf("pvl", a, 4) + leaf("pvr", b, 4) + '</g>'
    o += f'<path id="band" d="{S["band"]}" fill="none" stroke="#8E453A" stroke-width="13" stroke-linecap="round"/><path d="{S["band"]}" fill="none" stroke="#CF8274" stroke-width="8" stroke-linecap="round"/>'
    o += "".join(f'<path id="{i}" class="muscle-dark" d="{S[i]}"/>' for i in ("pm1", "pm2", "pm3"))
    o += f'<path id="chl" class="chord" fill="none" d="{S["chl"]}"/><path id="chr" class="chord" fill="none" d="{S["chr"]}"/>'
    L = 'class="tissue" style="stroke-width:2.5"'
    o += f'<path id="mva" {L} d="{S["mva"]}"/><path id="mvp" {L} d="{S["mvp"]}"/><path id="tvs" {L} d="{S["tvs"]}"/><path id="tva" {L} d="{S["tva"]}"/>'
    return o

SHEET = [("heart, normal", lambda: hf(), "90 20 840 910")]
