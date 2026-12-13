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
    return [(f"#{ident} .dk", {"stroke": dk}), (f"#{ident} .body", {"stroke": ba}), (f"#{ident} .hi", {"stroke": li}), (f"#{ident} g > path:first-child", {"stroke": ol}),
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
HYPO = "M492 505 C480 440 474 370 492 300 C510 176 624 100 716 168 C766 212 760 330 756 480"     # the native aorta of a hypoplastic left heart
HYPO_W = [(0, 20), (.3, 22), (.42, 30), (.62, 36), (.7, 58), (1, 64)]
ASC = "M492 505 C480 440 476 380 494 322"                                      # the thread of native ascending aorta beside the neo-aorta
PT = "M590 520 C594 440 612 376 652 318"                                       # pulmonary trunk
DUCT = "M662 300 C684 262 712 238 742 228"
BT = "M548 122 C500 152 448 232 436 300"                                       # modified Blalock-Taussig shunt, innominate artery to right pulmonary artery
SANO = "M632 574 C640 500 672 420 660 332"                                     # right ventricle to pulmonary artery conduit
ECC = "M300 668 C294 560 270 450 278 349"                                      # extracardiac conduit, inferior vena cava to right pulmonary artery
RA = dict(n="M336 332 C262 318 190 380 180 482 C172 584 232 654 322 654 C362 642 372 500 362 400 Z",
          glenn="M340 360 C270 344 196 392 184 486 C174 584 232 654 322 654 C362 642 372 500 362 410 Z",
          ecc="M346 366 C312 356 282 400 276 486 C270 580 284 640 334 648 C366 640 374 500 364 412 Z",
          ap="M424 316 C300 286 172 350 158 482 C146 602 226 668 326 664 C366 650 380 500 372 400 Z",
          fail="M426 314 C268 262 116 336 104 496 C92 654 208 726 332 702 C374 682 386 500 376 400 Z",
          conv="M346 366 C306 352 268 398 262 486 C256 582 276 644 334 650 C366 640 374 500 364 412 Z")
LADS = dict(native="M648 492 C672 582 676 722 628 872", neo="M704 512 C736 600 734 722 690 820")
P_SINGLE = dict(svc=(300, 200), ivc=(300, 720), ra=(250, 500), rpa=(200, 326), lpa=(800, 318), neo=(530, 330), arch=(620, 156), asc=(482, 420),
                patch=(600, 196), bt=(476, 196), sano=(656, 440), glenn=(300, 304), ecc=(284, 500), fen=(324, 520), vent=(540, 700), desc=(757, 400))
STATES["single"] = ("hlhs", "bt", "sano", "glenn", "lt", "ecc", "ap", "fail", "conv")
VB["single"] = "100 30 820 900"
def _single(state, ao=None):
    neo = (ao or ("native" if state in ("ap", "fail", "conv") else "neo")) == "neo"
    ak = "mix" if state in ("hlhs", "bt", "sano", "glenn") else "art"; pk = "mix" if state in ("hlhs", "bt", "sano") else "ven"
    S = _Stage(); S.add("", DEFS + ground(520, 912, 280)); c = _id()
    gl = "glenn lt ecc conv"; no = "hlhs bt sano ap fail"
    if neo:
        nk = "M566 172 L542 100 M542 106 C500 84 430 78 372 76 M540 108 L536 46 M632 146 L630 50 M694 156 L716 62"
        S.add("neck", tube(nk, 26, ak) + cut(372, 76, 26, 0, ak) + cut(536, 46, 26, 86, ak) + cut(630, 50, 26, 90, ak) + cut(716, 62, 26, 102, ak))
        S.add("hypo", vt(HYPO, HYPO_W, ak), "hlhs")
        S.add("asc", vt(ASC, 20, ak), "bt sano glenn lt ecc ap fail conv")
        S.add("ao", vt(NEO, NEO_W, ak), "bt sano glenn lt ecc ap fail conv")
        S.val("ao.k", dyev("ao", ak) + dyev("ao2", ak) + dyev("asc", ak) + dye("neck", ak))
    else:
        S.add("neck", tube(NECK, 32, ak) + cut(480, 66, 32, 80, ak) + cut(590, 54, 32, 90, ak) + cut(690, 70, 32, 98, ak))
        S.add("ao", tube(AO_N, 84, ak))
        S.val("ao.k", dye("ao", ak) + dye("ao2", ak) + dye("neck", ak))
    S.add("svcg", tube("M300 86 L300 316", 74, "ven") + cut(300, 86, 74, 90, "ven"), gl)
    S.add("pab", tube(PAB, 42, pk) + cut(152, 332, 42, 0, pk) + cut(872, 338, 42, 0, pk)); S.val("pab.k", dye("pab", pk))
    S.add("lvn", tube("M740 432 L868 414 M746 492 L870 496", 28, "art") + cut(868, 414, 28, -8) + cut(870, 496, 28, 2))
    S.add("rvn", tube("M250 440 L140 428 M250 506 L138 506", 28, "art") + cut(140, 428, 28, 6) + cut(138, 506, 28, 0))
    S.add("laa", vol("M690 424 C716 384 790 388 804 440 C810 484 772 508 730 504 C700 500 678 462 690 424 Z", "atr"))
    S.add("svc", tube("M300 86 L300 380", 74, "ven") + cut(300, 86, 74, 90, "ven"), no)
    S.add("svc2", tube("M300 342 L300 392", 74, "ven") + stitch("M266 347 C284 350 318 349 336 346"), "lt")
    S.add("ivc", tube("M300 770 L300 600", 74, "ven") + cut(300, 770, 74, 90, "ven"))
    rk = {"hlhs": "n", "bt": "n", "sano": "n", "lt": "n"}.get(state, state)
    S.add("ra", vol(RA[rk], "atr")); S.val("ra.d", [("#ra path", {"attr": {"d": RA[rk]}})])
    S.add("svcs", vol("M268 372 C270 346 330 346 332 372 C330 384 270 384 268 372 Z", "ven", sw=3) + stitch("M276 362 C290 354 310 354 324 362", every=10, ln=8), "glenn ecc conv")
    if neo:
        S.add("ao2", f'<clipPath id="{c}"><rect x="430" y="270" width="250" height="300"/></clipPath><g clip-path="url(#{c})">' + vt(NEO, NEO_W, ak) + '</g>', "bt sano glenn lt ecc ap fail conv")
        S.add("patch", patch(strip(NEO, NEO_W, -.5, .12, .2, .8), "", "tis"), "bt sano glenn lt ecc ap fail conv")
        S.add("duct", vt(DUCT, [(0, 44), (1, 38)], "mix"), "hlhs")
        S.add("pt", vt(PT, [(0, 100), (.12, 108), (.3, 88), (1, 84)], "mix", cap="round"), "hlhs")
    else:
        S.add("ao2", f'<clipPath id="{c}"><rect x="370" y="216" width="200" height="330"/></clipPath><g clip-path="url(#{c})">' + tube(AO_N, 84, ak) + '</g>')
    S.add("vent", vol(VENT_X, "mus", lx=.34, ly=.2) + gloss("M372 520 C352 580 360 660 420 740", 14, .3))
    S.add("raa", vol("M338 384 C380 352 452 384 472 442 C474 474 440 490 400 484 C368 480 340 472 332 452 Z", "atr"), "hlhs bt sano glenn lt ecc")
    lad = LADS["neo" if neo else "native"]
    S.add("cor", f'<path d="M452 482 C400 484 350 524 330 604" fill="none" stroke="#B0584C" stroke-width="26" stroke-linecap="round" opacity=".28"/>'
          + artery(lad, 11, "art", "lad") + artery("M456 482 C402 484 352 524 330 602 C324 642 332 682 352 712", 11, "art", "rca") + artery("M372 546 C430 580 470 640 486 700", 8, "art", "am"))
    if neo:
        S.add("bt", tube(BT, 17, "graft") + ribs(BT, 17, 8) + stitch(oval(546, 122, 12, 9, -30), every=8, ln=6) + stitch("M420 298 C430 294 442 294 452 297", every=8, ln=7), "bt")
        S.add("sano", tube(SANO, 25, "graft") + ribs(SANO, 25, 9) + stitch(oval(632, 578, 21, 12, -8), every=9, ln=7) + stitch("M644 334 C654 328 668 328 678 334", every=8, ln=7), "sano")
    S.add("gst", stitch("M262 303 C282 299 318 297 338 296"), gl)
    S.add("ecc", tube(ECC, 64, "graft") + ribs(ECC, 64, 11) + stitch("M266 668 C286 674 314 674 334 668") + stitch("M246 350 C266 347 290 345 311 344"), "ecc conv")
    S.add("fen", f'<path d="{oval(324, 520, 9, 15, 0)}" fill="{PAL["ven"][4]}" stroke="{PAL["graft"][3]}" stroke-width="3"/>' + stitch(oval(324, 520, 14, 20, 0), every=9, ln=6, seam=False), "ecc")
    F = {"f-svc": "M300 90 L300 372", "f-ivc": "M300 766 L300 640", "f-ao": NEO if neo else AO_N, "f-cor": "M494 322 C476 380 480 440 492 505",
         "f-bt": "M566 178 L546 122 C500 152 448 232 436 316", "f-sano": "M620 640 C628 560 672 440 656 320",
         "f-pr": "M436 318 C340 316 240 324 156 332", "f-pl": "M436 318 C520 304 600 308 650 318 C720 302 800 312 868 338",
         "f-gr": "M300 90 L300 300 C286 326 220 326 156 332", "f-gl": "M300 90 L300 296 C330 322 520 300 650 318 C720 302 800 312 868 338",
         "f-er": "M300 766 L300 668 C294 560 270 450 276 360 C262 328 210 328 156 332", "f-el": "M300 766 L300 668 C294 560 270 450 282 356 C320 316 520 300 650 318 C720 302 800 312 868 338",
         "f-fen": "M296 540 C316 520 340 516 372 526", "f-pvr": "M140 466 C200 470 250 472 300 486", "f-pvl": "M868 456 C810 462 770 466 730 470",
         "f-duct": "M590 520 C594 440 612 376 652 318 C684 262 712 238 742 228 C764 250 760 330 756 480"}
    S.add("", "".join(flowp(k, v) for k, v in F.items()))
    return S
BUILD["single"] = _single
def single(state="bt", also=(), ao=None):
    """x"""
    return _draw("single", state, also, ao=ao)


# ---------------------------------------------------------------- SHEET
SHEET = [(f"single {k}", (lambda k=k: single(k)), VB["single"]) for k in STATES["single"][:4]] + [
    ("vt test", lambda: tube("M200 100 C200 300 300 500 500 500 L800 500", 60, "art") + vt("M200 300 C200 500 300 700 500 700 L800 700", [(0, 60), (.4, 60), (.5, 24), (.6, 60), (1, 90)], "art", "x"), "100 30 820 900"),
]
