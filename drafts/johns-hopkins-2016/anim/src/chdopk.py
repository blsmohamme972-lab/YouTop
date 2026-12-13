"""Congenital heart operations and the surgeon's views that go with them (plate look, built on atlas.py).

Every function returns svg text for sb.SVG(viewBox, body). Nothing here holds text: the film adds labels with atlas.lab().
The patient's left is on the right of the picture in every view from the front; the surgeon's views say their own bearings.

How a film uses a drawing that has several states (an operation step by step, a lesion and its repair):

    svg = SVG(chdopk.VB["single"], chdopk.single("glenn", also=("ecc",)))      # drawn as "glenn"; the layers of "ecc" are there, hidden
    steps = chdopk.go("single", "glenn", "ecc", cue="f", note="...")           # show / hide / morph steps from one state to the other

`also` names every other state the scene will visit. Layers that are not part of the first state carry visibility="hidden";
a `show` step reveals them (so they need not be listed in D(..., hidden=[...])). go() returns ordinary sb steps: the first
takes the cue and the note, the rest follow it. Write your own steps from the ids in each docstring whenever you want
another order or timing. Flow paths (ids f-...) are invisible and always present: flow("#f-svc", color=SAT["blue"]).
"""
import math, re
from atlas import (tube, cut, vol, cel, artery, gloss, ground, wall3, leaf, PAL, DEFS, RED, BLUE, MIX, STITCH, PATCH,
                   LEAF, BOX, _id, ring, VENT_X)

SAT = {"red": "#D9584A", "blue": "#5B6EBA", "mix": "#8E5C80", "air": "#7FB6C9", "current": "#E6B94F"}     # colours for flow(): oxygenated, deoxygenated, mixed

# ---------------------------------------------------------------- geometry
_NUM = re.compile(r"-?\d+\.?\d*")
def _segs(d):
    """An absolute path of M, L, C, Q as a list of subpaths, each a list of cubic segments (p0, p1, p2, p3)."""
    out, cur, p = [], None, None
    for cmd, body in re.findall(r"([MLCQZ])([^MLCQZ]*)", d):
        n = [float(v) for v in _NUM.findall(body)]
        if cmd == "M":
            cur = []; out.append(cur); p = (n[0], n[1])
            for i in range(2, len(n), 2): q = (n[i], n[i + 1]); cur.append((p, _mix(p, q, 1 / 3), _mix(p, q, 2 / 3), q)); p = q
        elif cmd == "L":
            for i in range(0, len(n), 2): q = (n[i], n[i + 1]); cur.append((p, _mix(p, q, 1 / 3), _mix(p, q, 2 / 3), q)); p = q
        elif cmd == "C":
            for i in range(0, len(n), 6): a, b, q = (n[i], n[i + 1]), (n[i + 2], n[i + 3]), (n[i + 4], n[i + 5]); cur.append((p, a, b, q)); p = q
        elif cmd == "Q":
            for i in range(0, len(n), 4): c, q = (n[i], n[i + 1]), (n[i + 2], n[i + 3]); cur.append((p, _mix(p, c, 2 / 3), _mix(q, c, 2 / 3), q)); p = q
    return out
def _mix(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
def _bez(s, t):
    p0, p1, p2, p3 = s; u = 1 - t
    x = u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0]
    y = u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]
    dx = 3 * u * u * (p1[0] - p0[0]) + 6 * u * t * (p2[0] - p1[0]) + 3 * t * t * (p3[0] - p2[0])
    dy = 3 * u * u * (p1[1] - p0[1]) + 6 * u * t * (p2[1] - p1[1]) + 3 * t * t * (p3[1] - p2[1])
    return x, y, dx, dy
def _walk(d, n=7, sub=0):
    """Stations along one subpath of d: n per segment (and its end). Each is (x, y, tx, ty, s): point, unit tangent, s from 0 to 1 by length."""
    pts = []
    S = _segs(d)[sub]
    for k, s in enumerate(S):
        for i in range(n + (1 if k == len(S) - 1 else 0)):
            x, y, dx, dy = _bez(s, i / n); h = math.hypot(dx, dy) or 1
            if h < 1e-6 and pts: dx, dy, h = pts[-1][2], pts[-1][3], 1
            pts.append([x, y, dx / h, dy / h, 0])
    L = 0
    for i in range(1, len(pts)): L += math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); pts[i][4] = L
    for p in pts: p[4] /= (L or 1)
    return pts
def at(d, f, sub=0):
    """The point at fraction f (0 to 1, by length) of a path, and the direction there in degrees: (x, y, angle)."""
    P = _walk(d, 24, sub)
    for a, b in zip(P, P[1:]):
        if b[4] >= f:
            k = (f - a[4]) / ((b[4] - a[4]) or 1); return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])))
    return (P[-1][0], P[-1][1], math.degrees(math.atan2(P[-1][3], P[-1][2])))
def _wfun(w):
    """Width along a tube: a number, or stops [(s, width), ...] eased between."""
    if isinstance(w, (int, float)): return lambda s: w
    st = sorted(w)
    def f(s):
        if s <= st[0][0]: return st[0][1]
        for (a, wa), (b, wb) in zip(st, st[1:]):
            if s <= b:
                k = (s - a) / ((b - a) or 1); k = k * k * (3 - 2 * k); return wa + (wb - wa) * k
        return st[-1][1]
    return f
def _spline(P, closed=False):
    """A smooth path (Catmull-Rom as cubics) through points; returns the commands after the first point."""
    o = ""; n = len(P)
    for i in range(n - 1 if not closed else n):
        p0 = P[i - 1] if (i > 0 or closed) else P[i]; p1 = P[i]; p2 = P[(i + 1) % n]; p3 = P[(i + 2) % n] if (i + 2 < n or closed) else P[(i + 1) % n]
        o += f" C{p1[0] + (p2[0] - p0[0]) / 6:.0f} {p1[1] + (p2[1] - p0[1]) / 6:.0f} {p2[0] - (p3[0] - p1[0]) / 6:.0f} {p2[1] - (p3[1] - p1[1]) / 6:.0f} {p2[0]:.0f} {p2[1]:.0f}"
    return o
def _band(P, wf, k=1.0, f=0.0, add=0.0, cap="butt"):
    """The outline of a strip along stations P: k of the width, moved towards the light by f of the width, add units wider."""
    L, R = [], []
    for x, y, tx, ty, s in P:
        w = wf(s); h = (w * k + add) / 2; cx, cy = x - w * f * .9, y - w * f
        L.append((cx + ty * h, cy - tx * h)); R.append((cx - ty * h, cy + tx * h))
    R.reverse()
    d = f"M{L[0][0]:.0f} {L[0][1]:.0f}" + _spline(L)
    if cap == "round":
        x, y, tx, ty, s = P[-1]; w = wf(s); h = (w * k + add) / 2; cx, cy = x - w * f * .9, y - w * f
        d += f" C{L[-1][0] + tx * h * 1.33:.0f} {L[-1][1] + ty * h * 1.33:.0f} {R[0][0] + tx * h * 1.33:.0f} {R[0][1] + ty * h * 1.33:.0f} {R[0][0]:.0f} {R[0][1]:.0f}"
    else: d += f" L{R[0][0]:.0f} {R[0][1]:.0f}"
    d += _spline(R)
    if cap == "round":
        x, y, tx, ty, s = P[0]; w = wf(s); h = (w * k + add) / 2
        d += f" C{R[-1][0] - tx * h * 1.33:.0f} {R[-1][1] - ty * h * 1.33:.0f} {L[0][0] - tx * h * 1.33:.0f} {L[0][1] - ty * h * 1.33:.0f} {L[0][0]:.0f} {L[0][1]:.0f}"
    return d + " Z"

_VT = ((1, 0, 6), (1, 0, 0), (.8, .075, 0), (.52, .115, 0), (.3, .16, 0), (.075, .205, 0))       # outline, dark edge, body, two lights, a glint
def vt_d(d, w, cap="butt", n=7):
    """The six outlines of vt(d, w): morph "#id .v0" ... "#id .v5" to them (vt_to does it)."""
    P = _walk(d, n); wf = _wfun(w); E = P if cap == "round" else _ext(P, wf)
    return [_band(E if i > 1 else P, wf, k, f, a, cap) for i, (k, f, a) in enumerate(_VT)]
def vt(d, w, kind="art", ident="", cap="butt", n=7, o=1):
    """A vessel whose width changes along its length (a root that bulges, a coarctation, a tapering trachea), lit like atlas.tube.
    d: its centre line (one subpath of M, L, C, Q); w: a width or stops [(s, width), ...] with s from 0 to 1 along it.
    Classes inside: .dk .body .hi (dye them with fill, see dye()); shapes .v0 to .v5 (morph with vt_to(ident, d, w))."""
    li, ba, dk, ol, _ = PAL[kind]; c = _id(); i = f' id="{ident}"' if ident else ""; D = vt_d(d, w, cap, n)
    return (f'<g{i}><path class="ol v0" d="{D[0]}" fill="{ol}"/><mask id="{c}" {BOX}><path class="v1" d="{D[1]}" fill="#fff"/></mask><g mask="url(#{c})">'
            f'<path class="dk v1" d="{D[1]}" fill="{dk}"/><path class="body v2" d="{D[2]}" fill="{ba}"/>'
            f'<path class="hi v3" d="{D[3]}" fill="{li}" opacity=".5"/><path class="hi v4" d="{D[4]}" fill="{li}" opacity=".85"/>'
            f'<path class="sp v5" d="{D[5]}" fill="#fff" opacity=".5"/></g></g>')
def over(svg, x, y, w, h):
    """A second copy of a vessel, shown only inside a box, to lay it in front of what it crosses (leaves no seam)."""
    m = _id()
    return f'<mask id="{m}" {BOX}><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff"/></mask><g mask="url(#{m})">{svg}</g>'

def _ext(P, wf, e=.6):
    """Stations with one more before the start and after the end, so that inner stripes run past the cut ends."""
    a, b = P[0], P[-1]; wa, wb = wf(0) * e, wf(1) * e
    return [[a[0] - a[2] * wa, a[1] - a[3] * wa, a[2], a[3], 0]] + P + [[b[0] + b[2] * wb, b[1] + b[3] * wb, b[2], b[3], 1]]
def strip(d, w, a, b, s0=0, s1=1, n=9, taper=.12):
    """The outline of a patch lying on a vt(d, w) vessel: between the offsets a and b across it (-.5 and .5 are its two
    edges; negative is on the right of the direction of travel) and from s0 to s1 along it, with pointed ends."""
    P = [p for p in _walk(d, n) if s0 <= p[4] <= s1]; wf = _wfun(w); L, R = [], []
    for x, y, tx, ty, s in P:
        k = min(1, (s - s0) / taper, (s1 - s) / taper) if taper else 1; k = math.sin(max(k, 0) * math.pi / 2); m = (a + b) / 2
        wd = wf(s); oa, ob = (m + (a - m) * k) * wd, (m + (b - m) * k) * wd
        L.append((x + ty * oa, y - tx * oa)); R.append((x + ty * ob, y - tx * ob))
    R.reverse()
    return f"M{L[0][0]:.0f} {L[0][1]:.0f}" + _spline(L) + _spline([L[-1]] + R) + " Z"
def oval(cx, cy, rx, ry, rot=0):
    """An ellipse as a path of four curves (every oval morphs into every other)."""
    k = .5523; c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    T = lambda x, y: f"{cx + x * c - y * s:.0f} {cy + x * s + y * c:.0f}"
    return (f"M{T(rx, 0)} C{T(rx, -k * ry)} {T(k * rx, -ry)} {T(0, -ry)} C{T(-k * rx, -ry)} {T(-rx, -k * ry)} {T(-rx, 0)}"
            f" C{T(-rx, k * ry)} {T(-k * rx, ry)} {T(0, ry)} C{T(k * rx, ry)} {T(rx, k * ry)} {T(rx, 0)} Z")
INK = "#3A3D42"
def stitch(d, ident="", every=13, ln=9, w=2.3, col=INK, seam=True, lean=.45):
    """A suture line along the path d: a fine seam (.th) and short slanted stitches across it (.tk). Show it, or draw ".th"."""
    tk = ""
    for sub in range(len(_segs(d))):
        P = _walk(d, 24, sub); L = 0; nxt = every / 2
        for p, q in zip(P, P[1:]):
            L += math.hypot(q[0] - p[0], q[1] - p[1])
            if L >= nxt:
                nxt += every; x, y, tx, ty = q[0], q[1], q[2], q[3]; nx, ny = ty + tx * lean, -tx + ty * lean; h = math.hypot(nx, ny); nx, ny = nx / h * ln / 2, ny / h * ln / 2
                tk += f"M{x - nx:.1f} {y - ny:.1f} L{x + nx:.1f} {y + ny:.1f} "
    i = f' id="{ident}"' if ident else ""
    return (f'<g{i}>' + (f'<path class="th" d="{d}" fill="none" stroke="{col}" stroke-width="{w * .55:.1f}" opacity=".55"/>' if seam else "")
            + f'<path class="tk" d="{tk}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/></g>')
def ribs(d, w, every=9, k=.8, col="#8F8A80", o=.55):
    """The rings of a ringed PTFE graft: fine lines across the tube drawn along d with width w."""
    r = ""; wf = _wfun(w); P = _walk(d, 24); L = 0; nxt = every
    for p, q in zip(P, P[1:]):
        L += math.hypot(q[0] - p[0], q[1] - p[1])
        if L >= nxt:
            nxt += every; x, y, tx, ty = q[0], q[1], q[2], q[3]; h = wf(q[4]) * k / 2
            r += f"M{x + ty * h:.1f} {y - tx * h:.1f} Q{x + tx * h * .22:.1f} {y + ty * h * .22:.1f} {x - ty * h:.1f} {y + tx * h:.1f} "
    return f'<path d="{r}" fill="none" stroke="{col}" stroke-width="1.7" opacity="{o}"/>'
def patch(d, ident="", kind="tis", every=13, sew=True):
    """A patch (pericardium, homograft, PTFE): a pale shape with its suture line. kind: tis (tissue), graft (PTFE), neu (Dacron)."""
    li, ba, dk, ol, _ = PAL[kind]; g = _id(); i = f' id="{ident}"' if ident else ""
    return (f'<g{i}><defs><linearGradient id="{g}" x1=".1" y1="0" x2=".9" y2="1"><stop offset="0" stop-color="{li}"/><stop offset="1" stop-color="{ba}"/></linearGradient></defs>'
            f'<path class="body" d="{d}" fill="url(#{g})" stroke="{ol}" stroke-width="2.5" stroke-linejoin="round"/>' + (stitch(d, every=every, seam=False) if sew else "") + '</g>')
def flowp(ident, d):
    """An invisible path for flow()."""
    return f'<path id="{ident}" d="{d}" fill="none" stroke="none"/>'
def _g(ident, svg, hidden=False):
    return f'<g id="{ident}"' + (' visibility="hidden"' if hidden else "") + f'>{svg}</g>'

# ---------------------------------------------------------------- states and the steps between them
class _Stage:
    """Layers in drawing order, each with the states it belongs to, and the values (shape, colour) of what changes."""
    def __init__(s): s.L = []; s.V = {}
    def add(s, ident, svg, on=None): s.L.append((ident, svg, None if on is None else set(on.split()))); return s
    def val(s, key, pairs): s.V[key] = pairs       # pairs: [(selector, {gsap props}), ...]
    def body(s, state, also=()):
        keep = {state, *also}; o = ""
        for ident, svg, on in s.L:
            if on is None: o += _g(ident, svg) if ident else svg
            elif on & keep: o += _g(ident, svg, state not in on)
        return o
BUILD = {}       # name -> function(state, **kw) -> _Stage
VB = {}          # name -> viewBox
def _draw(name, state, also=(), **kw):
    if isinstance(also, str): also = (also,)
    return BUILD[name](state, **kw).body(state, also)
def go(name, a, b, cue=None, note=None, dur=1.1, **kw):
    """The steps that take drawing `name` from state a to state b (both must be in the svg: pass also=(b,) to the drawing).
    Returns sb steps: hides, then shape and colour changes, then shows. cue and note go on the first step."""
    import sb
    A, B = BUILD[name](a, **kw), BUILD[name](b, **kw); st = []
    for ident, svg, on in A.L:
        if on is not None and a in on and b not in on: st.append(sb.hide("#" + ident, dur=min(.5, dur)))
    for key, pairs in B.V.items():
        if A.V.get(key) != pairs: st += [sb.to(sel, dur=dur, **props) for sel, props in pairs]
    for ident, svg, on in B.L:
        if on is not None and b in on and a not in on: st.append(sb.show("#" + ident, dur=min(.7, dur), at=round(dur * .35, 2)))
    if st:
        first = dict(st[0]); st[0] = {}
        if cue: st[0]["cue"] = cue
        st[0].update(first)
        if note: st[0]["note"] = note
    return st
def states(name):
    """The states of a drawing, in the order a film would usually visit them."""
    return list(STATES[name])
STATES = {}
def dye(ident, kind):
    """(selector, props) pairs that recolour an atlas.tube layer to another palette kind (art, ven, mix ...)."""
    li, ba, dk, ol, lu = PAL[kind]
    return [(f"#{ident} .dk", {"stroke": dk}), (f"#{ident} .body", {"stroke": ba}), (f"#{ident} .hi", {"stroke": li}), (f"#{ident} g > path:first-child:not(.dk)", {"stroke": ol}),
            (f"#{ident} ellipse:first-child", {"fill": li, "stroke": ol}), (f"#{ident} ellipse:last-child", {"fill": lu})]
def dyev(ident, kind):
    """The same for a vt() vessel."""
    li, ba, dk, ol, lu = PAL[kind]
    return [(f"#{ident} .ol", {"fill": ol}), (f"#{ident} .dk", {"fill": dk}), (f"#{ident} .body", {"fill": ba}), (f"#{ident} .hi", {"fill": li})]
def vt_to(ident, d, w, cap="butt", n=7):
    """(selector, props) pairs that morph a vt() vessel to another centre line and width."""
    return [(f"#{ident} .v{i}", {"attr": {"d": D}}) for i, D in enumerate(vt_d(d, w, cap, n))]
def steps(pairs, cue=None, note=None, dur=1.1, **kw):
    """(selector, props) pairs (from dye, dyev, vt_to, or a variant table) as sb steps."""
    import sb
    st = [sb.to(sel, dur=dur, **props, **kw) for sel, props in pairs]
    if st and (cue or note):
        first = dict(st[0]); st[0] = {}
        if cue: st[0]["cue"] = cue
        st[0].update(first)
        if note: st[0]["note"] = note
    return st


# ---------------------------------------------------------------- 1. the single ventricle, whole heart from the front
from atlas import AO_N, NECK
PAB = "M152 332 C300 312 520 300 650 318 C720 302 800 312 872 338"            # both branch pulmonary arteries, right lung to left lung
NEO = "M590 520 C580 440 536 380 526 300 C514 190 620 120 706 176 C764 216 760 330 756 480"      # the reconstructed (neo) aorta, root to descending
NEO_W = [(0, 96), (.06, 108), (.16, 86), (.45, 80), (.7, 70), (1, 64)]
HYPO = "M492 505 C480 440 474 370 492 300 C510 176 624 100 716 168 C748 194 756 226 757 262"     # the thread-like native aorta and arch of a hypoplastic left heart
HYPO_W = [(0, 20), (.35, 22), (.5, 30), (.8, 36), (1, 44)]
DARCH = "M590 520 C594 440 612 376 652 318 C688 256 754 232 758 312 C760 370 757 420 756 480"    # pulmonary trunk, duct and descending aorta of the same heart
DARCH_W = [(0, 100), (.07, 108), (.2, 86), (.4, 80), (.55, 56), (.7, 62), (1, 64)]
ASC = "M492 505 C480 440 476 380 494 322"                                      # the native ascending aorta left beside the neo-aorta (it feeds the coronaries)
BT = "M548 122 C500 152 448 232 436 300"                                       # modified Blalock-Taussig shunt, innominate artery to right pulmonary artery
SANO = "M632 574 C640 500 672 420 660 332"                                     # right ventricle to pulmonary artery (Sano) conduit
ECC = "M300 668 C282 570 236 450 252 350"                                      # extracardiac conduit, inferior vena cava to right pulmonary artery
TUN = "M300 668 C262 600 250 480 276 392"                                      # the lateral tunnel inside the right atrium
RA = dict(n="M336 332 C262 318 190 380 180 482 C172 584 232 654 322 654 C362 642 372 500 362 400 Z",
          glenn="M340 360 C270 344 196 392 184 486 C174 584 232 654 322 654 C362 642 372 500 362 410 Z",
          ecc="M350 366 C318 352 292 400 288 486 C284 580 294 640 336 648 C366 640 374 500 364 412 Z",
          ap="M424 326 C330 318 176 350 158 482 C146 602 226 668 326 664 C366 650 384 500 404 380 Z",
          fail="M426 326 C300 296 116 336 104 496 C92 654 208 726 332 702 C374 682 388 500 406 380 Z")
RA["conv"] = "M392 396 C330 346 292 400 288 486 C284 580 294 640 336 648 C366 640 378 500 384 440 Z"; RA["lt"] = RA["n"]
LADS = dict(native="M648 492 C672 582 676 722 628 872", neo="M704 512 C736 600 734 722 690 820")
P_SINGLE = dict(svc=(300, 200), ivc=(300, 724), ra=(330, 540), rpa=(196, 328), lpa=(810, 320), ao=(530, 330), arch=(630, 150), asc=(480, 420), desc=(757, 400),
                patch=(600, 200), bt=(478, 190), sano=(656, 440), glenn=(300, 300), ecc=(262, 510), fen=(293, 520), tunnel=(262, 520), vent=(540, 700),
                apc=(380, 324), thr=(176, 580), rvn=(150, 466), lvn=(850, 456))
STATES["single"] = ("hlhs", "bt", "sano", "glenn", "lt", "ecc", "ap", "fail", "conv")
VB["single"] = "100 30 820 900"
def _single(state, ao=None):
    neo = state in ("hlhs", "bt", "sano") or (ao or ("native" if state in ("ap", "fail", "conv") else "neo")) == "neo"
    ak = "mix" if state in ("hlhs", "bt", "sano", "glenn") else "art"; pk = "mix" if state in ("hlhs", "bt", "sano") else "ven"
    S = _Stage(); S.add("", DEFS + ground(520, 912, 280))
    gl = "glenn lt ecc conv"; rep = "bt sano glenn lt ecc ap fail conv"
    if neo:
        S.add("neck", tube("M546 110 C500 86 430 78 372 76", 24, ak) + cut(372, 76, 24, 0, ak) + tube("M566 172 L544 104 L538 46 M632 146 L630 50 M694 156 L716 62", 26, ak)
              + cut(538, 46, 26, 86, ak) + cut(630, 50, 26, 90, ak) + cut(716, 62, 26, 102, ak))
    else:
        S.add("neck", tube(NECK, 32, ak) + cut(480, 66, 32, 80, ak) + cut(590, 54, 32, 90, ak) + cut(690, 70, 32, 98, ak))
    S.add("svcg", tube("M300 86 L300 316", 74, "ven") + cut(300, 86, 74, 90, "ven"), gl)
    pab = lambda: tube(PAB, 42, pk) + cut(152, 332, 42, 0, pk) + cut(872, 338, 42, 0, pk)
    S.add("pab", pab()); S.val("pab.k", dye("pab", pk) + dye("lpa2", pk))
    if neo:
        S.add("hypo", vt(HYPO, HYPO_W, ak), "hlhs")
        S.add("asc", vt(ASC, 20, ak), rep)
        S.add("ao", vt(NEO, NEO_W, ak), rep)
        S.add("pt", vt(DARCH, DARCH_W, "mix"), "hlhs")
        S.val("ao.k", dyev("ao", ak) + dyev("asc", ak) + dye("neck", ak))
    else:
        S.add("ao", tube(AO_N, 84, ak)); S.val("ao.k", dye("ao", ak) + dye("neck", ak))
    S.add("lpa2", over(pab(), 706, 262, 200, 120))
    if neo: S.add("patch", patch(strip(NEO, NEO_W, -.5, -.1, .23, .82), "", "tis", every=12), rep)
    else: S.add("ptstump", tube("M598 520 C598 490 602 470 608 452", 62, "ven", cap="round") + stitch("M582 446 C596 436 620 438 634 450", every=10, ln=8))
    S.add("lvn", tube("M740 432 L868 414 M746 492 L870 496", 28, "art") + cut(868, 414, 28, -8) + cut(870, 496, 28, 2))
    S.add("rvn", tube("M250 440 L140 428 M250 506 L138 506", 28, "art") + cut(140, 428, 28, 6) + cut(138, 506, 28, 0))
    S.add("laa", vol("M690 424 C716 384 790 388 804 440 C810 484 772 508 730 504 C700 500 678 462 690 424 Z", "atr"))
    S.add("svc", tube("M300 86 L300 380", 74, "ven") + cut(300, 86, 74, 90, "ven"), "hlhs bt sano ap fail")
    S.add("svc2", tube("M300 340 L300 396", 74, "ven") + stitch("M264 347 C284 350 318 349 337 345"), "lt")
    S.add("ivc", tube("M300 770 L300 600", 74, "ven") + cut(300, 770, 74, 90, "ven"))
    rk = state if state in RA else "n"
    S.add("ra", vol(RA[rk], "atr")); S.val("ra.d", [("#ra path", {"attr": {"d": RA[rk]}})])
    S.add("svcs", vol("M268 374 C270 348 330 348 332 374 C330 386 270 386 268 374 Z", "ven", sw=3) + stitch("M276 364 C290 356 310 356 324 364", every=10, ln=8), "glenn ecc conv")
    S.add("apc", stitch("M340 327 C366 325 396 324 422 326", every=11), "ap fail")
    S.add("vent", vol(VENT_X, "mus", lx=.34, ly=.2) + gloss("M372 520 C352 580 360 660 420 740", 14, .3))
    S.add("raa", vol("M338 384 C380 352 452 384 472 442 C474 474 440 490 400 484 C368 480 340 472 332 452 Z", "atr"), "hlhs bt sano glenn lt ecc")
    S.add("cor", '<path d="M452 482 C400 484 350 524 330 604" fill="none" stroke="#B0584C" stroke-width="26" stroke-linecap="round" opacity=".28"/>'
          + artery(LADS["neo" if neo else "native"], 11, "art", "lad") + artery("M456 482 C402 484 352 524 330 602 C324 642 332 682 352 712", 11, "art", "rca") + artery("M372 546 C430 580 470 640 486 700", 8, "art", "am"))
    if neo:
        S.add("bt", tube(BT, 17, "graft") + ribs(BT, 17, 8) + stitch("M538 112 L556 132", every=7, ln=7, seam=False) + stitch("M422 298 C430 295 442 295 450 297", every=8, ln=7), "bt")
        S.add("sano", tube(SANO, 25, "graft") + ribs(SANO, 25, 9) + stitch(oval(632, 578, 20, 11, -8), every=9, ln=7) + stitch("M645 335 C654 329 668 329 677 335", every=8, ln=7), "sano")
    S.add("gst", stitch("M262 303 C282 299 318 297 338 296"), gl)
    # the lateral tunnel, seen through a window cut in the free wall of the right atrium
    k = _id(); WIN = "M236 430 C242 392 310 388 326 424 C340 476 338 560 322 612 C302 642 246 634 234 598 C220 540 220 482 236 430 Z"
    S.add("tunnel", f'<clipPath id="{k}"><path d="{WIN}"/></clipPath><path d="{WIN}" fill="{PAL["atr"][4]}"/><g clip-path="url(#{k})">' + tube(TUN, 74, "graft") + ribs(TUN, 74, 11)
          + stitch("M330 650 C298 590 290 480 312 400", every=12) + f'<path id="tfen" d="{oval(303, 520, 7, 12, 8)}" fill="{PAL["atr"][4]}" stroke="{PAL["graft"][3]}" stroke-width="2.5"/></g>'
          + f'<path d="{WIN}" fill="none" stroke="{PAL["atr"][3]}" stroke-width="7"/><path d="{WIN}" fill="none" stroke="{PAL["atr"][0]}" stroke-width="2.5" transform="translate(-1.5 -1.5)"/>', "lt")
    S.add("ecc", tube(ECC, 64, "graft") + ribs(ECC, 64, 11) + stitch("M266 668 C286 675 314 675 334 668") + stitch("M219 349 C240 346 262 345 285 344"), "ecc conv")
    S.add("fen", f'<path d="{oval(292, 520, 8, 14, 6)}" fill="{PAL["ven"][4]}" stroke="{PAL["graft"][3]}" stroke-width="3"/>' + stitch(oval(292, 520, 12, 18, 6), every=8, ln=5, w=1.8, seam=False), "ecc")
    S.add("thr", vol("M140 560 C146 520 196 522 210 560 C222 604 196 648 166 634 C146 622 136 592 140 560 Z", "liver", sw=3), "fail")
    S.add("plasty", stitch("M356 400 C342 470 340 560 350 636", every=12), "conv")
    ice = lambda d: f'<path d="{d}" fill="none" stroke="{PAL["ven"][3]}" stroke-width="9" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{PAL["steel"][0]}" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 9"/>'
    S.add("maze", ice("M318 392 C304 450 304 560 318 640") + ice("M310 540 C326 534 340 528 352 520") + ice("M322 392 C344 396 366 410 380 432"), "conv")
    S.add("lead", '<path d="M150 884 C230 850 300 720 330 596" fill="none" stroke="#4E545B" stroke-width="6" stroke-linecap="round"/><path d="M150 884 C230 850 300 720 330 596" fill="none" stroke="#CBD0D5" stroke-width="2.5" stroke-linecap="round"/>'
          '<circle cx="330" cy="592" r="9" fill="#CBD0D5" stroke="#4E545B" stroke-width="3"/>', "conv")
    F = {"f-svc": "M300 90 L300 372", "f-ivc": "M300 766 L300 640", "f-ao": NEO if neo else AO_N, "f-cor": "M494 322 C476 380 480 440 492 505",
         "f-duct": DARCH, "f-bt": "M566 178 L546 122 C500 152 448 232 436 316", "f-sano": "M620 640 C628 560 672 440 656 320",
         "f-pr": "M436 318 C340 316 240 324 156 332", "f-pl": "M436 318 C520 304 600 308 650 318 C720 302 800 312 868 338",
         "f-gr": "M300 90 L300 300 C286 326 220 326 156 332", "f-gl": "M300 90 L300 296 C330 322 520 300 650 318 C720 302 800 312 868 338",
         "f-er": "M300 766 L300 668 C282 570 236 450 250 356 C236 330 200 328 156 332", "f-el": "M300 766 L300 668 C282 570 236 450 254 352 C300 318 520 300 650 318 C720 302 800 312 868 338",
         "f-tr": "M300 766 L300 668 C262 600 250 480 276 392 C292 356 290 336 262 328 C230 326 200 328 156 332",
         "f-tl": "M300 766 L300 668 C262 600 250 480 276 392 C300 340 520 300 650 318 C720 302 800 312 868 338",
         "f-apr": "M300 766 L300 640 C236 560 250 420 340 352 C330 326 240 326 156 332", "f-apl": "M300 90 L300 380 C330 400 360 360 390 322 C470 304 560 306 650 318 C720 302 800 312 868 338",
         "f-swirl": "M300 640 C180 640 130 520 200 430 C260 360 360 400 340 490 C326 550 250 570 232 506 C222 462 270 436 296 472",
         "f-fen": "M262 540 C290 524 320 518 352 524", "f-tfen": "M276 540 C296 526 312 520 330 520",
         "f-pvr": "M140 466 C200 470 250 472 300 486", "f-pvl": "M868 456 C810 462 770 466 730 470"}
    S.add("", "".join(flowp(i, d) for i, d in F.items()))
    return S
BUILD["single"] = _single
def single(state="bt", also=(), ao=None):
    """The single-ventricle pathway on the whole heart, seen from the front (patient's left on the right). viewBox VB["single"] = "100 30 820 900".
    state: "hlhs" (unoperated hypoplastic left heart: a thread of aorta #hypo, a big pulmonary trunk running through the duct into the
    descending aorta #pt); "bt" (Norwood: neo-aorta #ao made of the pulmonary root and the arch, homograft #patch on the arch, the native
    aorta #asc left beside it, and a modified Blalock-Taussig shunt #bt from the innominate artery to the right pulmonary artery);
    "sano" (the same with a right ventricle to pulmonary artery conduit #sano); "glenn" (superior vena cava #svcg sewn to the right
    pulmonary artery, suture line #gst, oversewn stump #svcs on the atrium, no shunt); "lt" (lateral tunnel Fontan: #tunnel, a window in
    the atrial wall showing the PTFE baffle from the inferior vena cava, its fenestration #tfen, and #svc2 the cardiac end of the cava
    joined to the under side of the artery); "ecc" (extracardiac conduit #ecc from the inferior vena cava to the right pulmonary artery,
    fenestration #fen into the atrium); "ap" (old atriopulmonary Fontan in tricuspid atresia: the right atrium sewn to the pulmonary
    artery at #apc, native aorta, oversewn pulmonary stump #ptstump); "fail" (the same failing: a huge right atrium, clot #thr);
    "conv" (Fontan conversion: Glenn, #ecc, the atrium reduced along #plasty, cryoablation lines #maze, an atrial pacing lead #lead).
    ao: "neo" (Norwood aorta) or "native" (tricuspid atresia); by default neo, native for ap, fail and conv. Pass the same ao to go().
    Always there: #neck #pab (branch pulmonary arteries) #lpa2 (their left end again, in front of the aorta) #ao #lvn #rvn (pulmonary
    veins) #laa #ivc #ra #vent #cor (with #lad #rca #am) and, where the state has them, #svc #raa.
    Colour follows saturation: the aorta and its branches are "mix" until the Fontan and "art" after it, the pulmonary arteries "mix"
    with a shunt and "ven" after the Glenn; go() dyes them. The atrium changes shape (table RA: n, glenn, ecc, ap, fail, conv; morph
    "#ra path").
    Flows: #f-svc #f-ivc (cavae to the atrium) #f-ao (ventricle to the body) #f-cor (back down the native aorta to the coronaries)
    #f-duct (hlhs: trunk, duct, descending aorta) #f-bt (aorta, innominate, shunt) #f-sano (ventricle, conduit) #f-pr #f-pl (from the
    shunt to the right and left lung) #f-gr #f-gl (Glenn: cava to right and left lung) #f-er #f-el (extracardiac conduit to each lung)
    #f-tr #f-tl (lateral tunnel to each lung) #f-apr #f-apl (atriopulmonary: atrium to each lung) #f-swirl (blood turning slowly in
    the huge atrium) #f-fen #f-tfen (through the fenestration into the atrium) #f-pvr #f-pvl (pulmonary veins to the heart).
    Points for labels: P_SINGLE. Example: single("glenn", also=("ecc",)) then go("single", "glenn", "ecc", cue="f")."""
    return _draw("single", state, also, ao=ao)

# ---------------------------------------------------------------- 2. transposition: the arterial switch
def _mouth(x, y, rx, ry, rot, kind, valve=True):
    """The open end of a divided root seen a little from above: rim, the far wall inside, and the valve at the bottom."""
    li, ba, dk, ol, lu = PAL[kind]
    o = f'<path d="{oval(x, y, rx, ry, rot)}" fill="{dk}" stroke="{ol}" stroke-width="3"/><path d="{oval(x, y + ry * .22, rx * .84, ry * .7, rot)}" fill="{lu}"/>'
    if valve:
        cx, cy = x, y + ry * .3; a, b = rx * .62, ry * .46
        o += (f'<path d="{oval(cx, cy, a, b, rot)}" fill="#F1E6CB" stroke="#8C7A46" stroke-width="2"/>'
              f'<path d="M{cx:.0f} {cy:.0f} L{cx:.0f} {cy - b:.0f} M{cx:.0f} {cy:.0f} L{cx - a * .82:.0f} {cy + b * .55:.0f} M{cx:.0f} {cy:.0f} L{cx + a * .82:.0f} {cy + b * .55:.0f}" fill="none" stroke="#8C7A46" stroke-width="2"/>')
    return o
def _dyea(ident, kind):
    li, ba, dk, ol, lu = PAL[kind]
    return [(f"#{ident} path:first-child", {"stroke": ol}), (f"#{ident} .body", {"stroke": ba}), (f"#{ident} path:last-child", {"stroke": li})]
def _ctx(S, raa="M338 384 C380 352 452 384 472 442 C474 474 440 490 400 484 C368 480 340 472 332 452 Z", ra=None, svc=True):
    """The parts of the whole heart that most plates share: veins, atria, ventricles (ids as atlas.ext)."""
    S.add("lvn", tube("M740 432 L868 414 M746 492 L870 496", 28, "art") + cut(868, 414, 28, -8) + cut(870, 496, 28, 2))
    S.add("rvn", tube("M250 440 L140 428 M250 506 L138 506", 28, "art") + cut(140, 428, 28, 6) + cut(138, 506, 28, 0))
    S.add("laa", vol("M690 424 C716 384 790 388 804 440 C810 484 772 508 730 504 C700 500 678 462 690 424 Z", "atr"))
    if svc: S.add("svc", tube("M300 86 L300 380", 74, "ven") + cut(300, 86, 74, 90, "ven"))
    S.add("ivc", tube("M300 770 L300 600", 74, "ven") + cut(300, 770, 74, 90, "ven"))
    S.add("ra", vol(ra or RA["n"], "atr"))
    S.add("vent", vol(VENT_X, "mus", lx=.34, ly=.2) + gloss("M372 520 C352 580 360 660 420 740", 14, .3))
    if raa: S.add("raa", vol(raa, "atr"))
R1 = "M508 524 C506 480 500 440 494 404"; R1_W = [(0, 120), (.4, 128), (1, 100)]            # the anterior root (the aortic root of transposition; the neo-pulmonary root after the switch)
R2 = "M640 524 C642 470 646 420 648 384"; R2_W = [(0, 120), (.4, 130), (1, 100)]            # the posterior root (pulmonary; the neo-aortic root after the switch)
R2_LATE = [(0, 150), (.45, 204), (1, 104)]                                                 # the neo-aortic root dilated years later
DAO = dict(joined="M495 412 C490 350 480 300 486 250 C500 140 650 112 728 192 C764 240 760 330 756 480",
           lifted="M484 350 C482 320 480 290 486 250 C500 140 650 112 728 192 C764 240 760 330 756 480",
           neo="M648 392 C646 330 600 300 592 250 C584 160 660 120 728 192 C764 240 760 330 756 480")
DAO_W = [(0, 100), (.1, 88), (.5, 84), (1, 70)]
RCA_P = dict(on="M458 396 C440 400 430 420 430 440 C430 456 434 468 440 478", free="M432 366 C420 390 420 420 426 442 C428 458 434 468 440 478",
             moved="M606 446 C570 452 520 458 490 462 C468 466 452 472 440 478")
LCA_P = dict(on="M530 392 C556 398 580 440 610 462 C636 478 656 482 676 482", free="M572 366 C594 388 606 430 626 456 C644 474 660 480 676 482",
             moved="M672 442 C676 450 680 458 680 466 C680 474 678 478 676 482", kink="M672 442 C716 438 728 472 696 468 C682 466 676 472 676 482")
BTN = dict(on=((458, 396), (530, 392)), free=((432, 366), (572, 366)), moved=((606, 446), (672, 442)))     # right and left coronary buttons
PAB1 = "M152 334 C270 324 400 316 500 322 C600 304 760 304 872 338"                         # branch pulmonary arteries after the Lecompte manoeuvre
P_SWITCH = dict(r1=(500, 450), r2=(648, 430), dao=(486, 250), arch=(600, 150), rpa=(200, 328), lpa=(800, 312), btn_r=(606, 446), btn_l=(672, 442), lad=(696, 640),
                rca=(340, 580), npa=(496, 376), bif=(500, 322), isch=(690, 700), svc=(300, 200))
STATES["switch"] = ("tga", "cut", "buttons", "moved", "lecompte", "done", "kink", "late")
VB["switch"] = "100 30 820 900"
def _switch(state):
    pre = state in ("tga", "cut", "buttons", "moved"); S = _Stage(); S.add("", DEFS + ground(520, 912, 280))
    ak = "ven" if pre else "art"; ck = "mix" if pre else "art"
    PRE, POST = "tga cut buttons moved", "lecompte done kink late"; OPEN = "cut buttons moved"
    S.add("neck", tube(NECK, 30, ak) + cut(480, 66, 30, 80, ak) + cut(590, 54, 30, 90, ak) + cut(690, 70, 30, 98, ak))
    pab0 = lambda: tube(PAB, 50, "art") + cut(152, 332, 50, 0, "art") + cut(872, 338, 50, 0, "art")
    S.add("dpa0", pab0(), PRE)
    S.add("pstub", vt("M646 396 C648 370 650 346 650 324", [(0, 100), (1, 92)], "art"), "tga")
    S.add("dpac0", f'<path d="{oval(650, 338, 44, 13, 0)}" fill="{PAL["art"][4]}" stroke="{PAL["art"][3]}" stroke-width="3"/>', OPEN)
    S.add("r2", vt(R2, R2_LATE if state == "late" else R2_W, "art")); S.val("r2.d", vt_to("r2", R2, R2_LATE if state == "late" else R2_W))
    S.add("r2m", _mouth(648, 384, 50, 18, 2, "art"), OPEN)
    bs = "on" if state in ("tga", "cut") else "free" if state == "buttons" else "moved"
    S.add("rcap", artery(RCA_P[bs], 11, ck)); S.val("rcap.d", [("#rcap path", {"attr": {"d": RCA_P[bs]}})])
    S.add("r1", vt(R1, R1_W, "ven"))
    S.add("r1m", _mouth(494, 404, 50, 18, -6, "ven"), "cut buttons moved lecompte")
    S.add("notch", "".join(f'<path d="M{x - 15} {y - 6} C{x - 14} {y + 20} {x + 14} {y + 20} {x + 15} {y - 6} Z" fill="{PAL["ven"][4]}" stroke="{PAL["ven"][3]}" stroke-width="2.5"/>' for x, y in BTN["on"]), "buttons moved lecompte")
    dk = "joined" if state == "tga" else "lifted" if pre else "neo"
    S.add("dao", vt(DAO[dk], DAO_W, ak)); S.val("dao.d", vt_to("dao", DAO[dk], DAO_W)); S.val("dao.k", dyev("dao", ak) + dye("neck", ak))
    S.add("daoc", cut(484, 350, 100, 86, "ven"), OPEN)
    S.add("lpa0f", over(pab0(), 706, 262, 200, 120), PRE)
    S.add("dpa1", vt("M494 404 C496 380 498 356 500 330", [(0, 100), (1, 96)], "ven") + tube(PAB1, 50, "ven") + cut(152, 334, 50, 0, "ven") + cut(872, 338, 50, 0, "ven"), POST)
    _ctx(S, raa="M338 388 C372 362 420 380 432 432 C434 468 412 486 388 484 C362 480 340 472 332 452 Z")
    S.add("isch", f'<path d="M650 492 C710 496 762 512 772 544 C788 640 734 790 652 872 C610 880 590 770 604 650 C612 580 628 530 650 492 Z" fill="{PAL["ven"][2]}" opacity=".42"/>', "kink")
    S.add("cor", '<path d="M440 480 C398 486 350 524 330 604" fill="none" stroke="#B0584C" stroke-width="26" stroke-linecap="round" opacity=".28"/>'
          + artery("M676 482 C700 572 700 722 656 868", 11, ck, "lad") + artery("M676 482 C700 498 730 510 762 514", 9, ck, "cx")
          + artery("M440 478 C400 486 352 524 330 602 C324 642 332 682 352 712", 11, ck, "rca") + artery("M372 546 C430 580 470 640 486 700", 8, ck, "am"))
    lk = "kink" if state == "kink" else bs
    S.add("lcap", artery(LCA_P[lk], 11, ck)); S.val("lcap.d", [("#lcap path", {"attr": {"d": LCA_P[lk]}})])
    S.val("cor.k", _dyea("lad", ck) + _dyea("cx", ck) + _dyea("rca", ck) + _dyea("am", ck) + _dyea("rcap", ck) + _dyea("lcap", ck))
    for i, name in enumerate(("btnr", "btnl")):
        x0, y0 = BTN["on"][i]; x, y = BTN[bs][i]; t = f' transform="translate({x - x0} {y - y0})"' if (x, y) != (x0, y0) else ""
        S.add(name, f'<g{t}><circle cx="{x0}" cy="{y0}" r="18" fill="{PAL["ven"][1]}" stroke="{PAL["ven"][3]}" stroke-width="3"/><circle cx="{x0 - 4}" cy="{y0 - 5}" r="9" fill="{PAL["ven"][0]}" opacity=".7"/>'
              f'<circle cx="{x0}" cy="{y0}" r="6.5" fill="{PAL["ven"][4]}"/></g>', "cut buttons moved lecompte done kink late")
        S.val(name + ".p", [(f"#{name} > g", {"x": x - x0, "y": y - y0})])
    S.add("bst", stitch(oval(606, 446, 21, 21), every=8, ln=6, w=1.9, seam=False) + stitch(oval(672, 442, 21, 21), every=8, ln=6, w=1.9, seam=False), "moved lecompte done kink late")
    S.add("aost", stitch("M599 392 C620 403 676 403 697 392", every=10, ln=8), POST)
    S.add("npa", patch("M442 404 C460 416 528 416 546 402 L550 352 C530 362 470 364 450 354 Z", "", "tis", every=11), "done kink late")
    F = {"f-rvao": "M520 640 C510 560 500 470 494 404 C486 330 480 290 486 250 C500 140 650 112 728 192 C764 240 760 330 756 480",
         "f-lvpa": "M660 640 C650 560 644 470 648 384 L650 322", "f-pr0": "M650 322 C520 304 300 316 156 332", "f-pl0": "M650 322 C720 302 800 312 868 338",
         "f-lvao": "M660 640 C650 560 644 470 648 380 C646 330 600 300 592 250 C584 160 660 120 728 192 C764 240 760 330 756 480",
         "f-rvpa": "M520 640 C510 560 500 470 494 404 L500 324", "f-pr1": "M500 324 C400 316 270 324 156 334", "f-pl1": "M500 324 C600 304 760 304 868 338",
         "f-lca": "M672 442 C676 450 680 458 676 482 C700 572 700 722 656 868", "f-rca": "M606 446 C570 452 520 458 440 478 C400 486 352 524 330 602"}
    S.add("", "".join(flowp(i, d) for i, d in F.items()))
    return S
BUILD["switch"] = _switch
def switch(state="tga", also=()):
    """The arterial switch for transposition, on the whole heart seen from the front and a little from above. viewBox VB["switch"].
    Colour follows the blood: before, the anterior aorta is blue (from the right ventricle) and the pulmonary artery behind it red.
    States, in order: "tga" (unoperated); "cut" (both great arteries divided: open roots #r1m (anterior, aortic) and #r2m (posterior,
    pulmonary) with their valves, the distal aorta #dao lifted with its cut end #daoc, the pulmonary bifurcation #dpa0 behind it with
    its opening #dpac0); "buttons" (the coronary buttons #btnr #btnl cut out of the anterior root, leaving notches #notch, and lifted
    free on their arteries #rcap #lcap); "moved" (buttons sewn into the posterior root, the neo-aorta, sutures #bst); "lecompte"
    (the pulmonary bifurcation now in front, #dpa1, and the distal aorta brought down behind it onto the neo-aortic root, suture
    #aost; aorta dyed red, pulmonary arteries blue); "done" (neo-pulmonary root rebuilt with a pericardial patch #npa that fills the
    button defects and joins it to the bifurcation); "kink" (as done, the left coronary artery #lcap folded at its button and the
    myocardium it feeds dusky, #isch); "late" (as done, the neo-aortic root #r2 dilated).
    Always there: #neck #r1 #r2 (roots) #dao #rcap #lcap (first part of each coronary) #cor (#lad #cx #rca #am) #svc #ivc #ra #raa
    #vent #laa #lvn #rvn. Shapes that morph: DAO (joined, lifted, neo; vt_to("dao", ...)), RCA_P and LCA_P (on, free, moved, kink;
    "#rcap path", "#lcap path"), the buttons move with x and y (table BTN), R2_W to R2_LATE (vt_to("r2", R2, R2_LATE)).
    Flows: before #f-rvao (right ventricle to aorta) #f-lvpa #f-pr0 #f-pl0 (left ventricle to the lungs); after #f-lvao (left
    ventricle, neo-aorta, body) #f-rvpa #f-pr1 #f-pl1 (right ventricle to the lungs) #f-lca #f-rca (the moved coronaries).
    Points for labels: P_SWITCH. Example: switch("cut", also=("buttons", "moved")); go("switch", "cut", "buttons", cue="b")."""
    return _draw("switch", state, also)

# ---------------------------------------------------------------- SHEET
SHEET = ([(f"single {k}", (lambda k=k: single(k)), VB["single"]) for k in STATES["single"]]
         + [(f"switch {k}", (lambda k=k: switch(k)), VB["switch"]) for k in STATES["switch"]])
