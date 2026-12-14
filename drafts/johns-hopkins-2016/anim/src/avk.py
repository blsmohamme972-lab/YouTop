"""The aortic valve and root, surgical prostheses and transcatheter valves, for the plate look.
Built from the primitives of atlas.py. Every function returns svg text (no <svg> element) and says its viewBox.

How a film changes a drawing: every shape that can change exists as path data with identical commands in each of its
states. A function named *_d(...) returns {selector: path data} for one state; steps(to, that) turns it into the film's
steps, e.g.  *avk.steps(to, avk.top_d("open"), "o", dur=.8)."""
import math
from atlas import _id, tube, cut, vol, cel, artery, gloss, ground, leaf, PAL, RED, BLUE, STITCH

# ---------------------------------------------------------------- small geometry
def _f(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s
def _P(c, r, a):
    return (c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a)))
def _M(p): return f"M{_f(p[0])} {_f(p[1])}"
def _L(p): return f"L{_f(p[0])} {_f(p[1])}"
def _C(a, b, c): return f"C{_f(a[0])} {_f(a[1])} {_f(b[0])} {_f(b[1])} {_f(c[0])} {_f(c[1])}"
def _add(p, q, k=1.0): return (p[0] + q[0] * k, p[1] + q[1] * k)
def _sub(p, q): return (p[0] - q[0], p[1] - q[1])
def _mix(p, q, t): return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
def _unit(v):
    n = math.hypot(v[0], v[1]) or 1.0
    return (v[0] / n, v[1] / n)
def _spline(pts, t=1 / 6):
    """Smooth curve through pts: the cubic segments (c1, c2, p) after the first point."""
    out = []; n = len(pts)
    for i in range(n - 1):
        p0 = pts[i - 1] if i else pts[i]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[i + 2] if i + 2 < n else pts[i + 1]
        out.append((_add(p1, _sub(p2, p0), t), _add(p2, _sub(p3, p1), -t), p2))
    return out
def _curve(pts, t=1 / 6, start=True):
    return (_M(pts[0]) if start else "") + "".join(_C(*s) for s in _spline(pts, t))
def _circle(c, r):
    """A circle of four curves (morphs into any other)."""
    k = 0.5523 * r; x, y = c
    return (f"M{_f(x + r)} {_f(y)} C{_f(x + r)} {_f(y + k)} {_f(x + k)} {_f(y + r)} {_f(x)} {_f(y + r)} C{_f(x - k)} {_f(y + r)} {_f(x - r)} {_f(y + k)} {_f(x - r)} {_f(y)} "
            f"C{_f(x - r)} {_f(y - k)} {_f(x - k)} {_f(y - r)} {_f(x)} {_f(y - r)} C{_f(x + k)} {_f(y - r)} {_f(x + r)} {_f(y - k)} {_f(x + r)} {_f(y)} Z")

def steps(to, variants, cue=None, dur=0.9, at=None, ease="power2.inOut", note=None):
    """The film's steps that take a drawing to one of its states. `to` is sb.to; `variants` is what a *_d() function
    returns: {selector: path data} (a value may also be a dict of GSAP properties, e.g. {"x": 0, "y": 40}).
    The first step carries the cue, the note and the delay `at`; the others run with it."""
    out = []
    for i, (sel, v) in enumerate(variants.items()):
        kw = dict(dur=dur, ease=ease)
        if i == 0:
            if note: kw["note"] = note
            if at is not None: kw["at"] = at
        if isinstance(v, dict): kw.update(v)
        else: kw["attr"] = {"d": v}
        out.append(to(sel, cue if i == 0 else None, **kw))
    return out

# ---------------------------------------------------------------- 1. the aortic valve from above
A_, T_, B_, FAT, ST, GR = PAL["art"], PAL["tis"], PAL["bone"], PAL["fat"], PAL["steel"], PAL["graft"]
LUMEN = A_[4]                    # the dark of a lumen looked into
TOP_C, TOP_R = (500, 470), 300   # centre of valve_top() and the radius of its sinuses (inner face of the wall)
VIEWS = {"surgeon": dict(r=330, n=90, l=210), "echo": dict(r=270, l=30, n=150)}     # where each cusp's middle lies (degrees, clockwise from 3 o'clock)

def _spans(view="surgeon", kind="normal"):
    """The arc of each cusp, clockwise in degrees from 3 o'clock: {"r": (a, b), "l": ..., "n": ...}."""
    v = VIEWS[view]
    if kind != "bicuspid":
        return {k: (v[k] - 60, v[k] + 60) for k in "rln"}
    n = v["n"]; s = {"n": (n - 80, n + 80)}                    # right and left cusps fused: the raphe lies opposite the non-coronary cusp
    if (v["r"] - n) % 360 < 180: s["r"] = (n + 80, n + 180); s["l"] = (n + 180, n + 280)
    else: s["l"] = (n + 80, n + 180); s["r"] = (n + 180, n + 280)
    return s

def _lobe(c, a, b, rc, rs, n=6, q=.8):
    return [_P(c, rc + (rs - rc) * math.sin(math.pi * k / n) ** q, a + (b - a) * k / n) for k in range(n + 1)]

def _order(sp):
    return sorted(sp, key=lambda k: sp[k][0] % 360)

def _wall_top(c, R, sp, grow=1.0):
    ks = _order(sp); d = ""
    for i, k in enumerate(ks):
        a, b = sp[k]; pts = _lobe(c, a, b, R * .80 * grow, R * grow)
        d += _curve(pts, start=(i == 0))
    return d + " Z"

# how far each cusp's free edge stands from the centre (as a fraction of R) and how much it bows towards its wall
EDGE = {"closed": (.012, 0, 0), "open": (.60, .30, .13), "half": (.34, .12, .07), "slit": (.13, .03, .02), "leak": (.11, -.03, .02), "wide": (.22, -.03, .05)}

def _cusp_top(c, R, a, b, edge, grow=1.0, fuse=0):
    """One cusp seen from above: its hinge along the wall from commissure a to commissure b, then its free edge back.
    fuse: -1 the edge is tied to the centre line at a (a raphe there), +1 at b."""
    rho, bow, bow2 = edge; mid = (a + b) / 2
    rc, rh = R * .795 * grow, R * .74 * grow
    hinge = _lobe(c, a, b, rc, rh, q=1.0); A, Bp = hinge[0], hinge[-1]
    ax = _P((0, 0), 1, mid); tn = (-ax[1], ax[0])               # the cusp's axis and the tangent across it (towards b)
    Mi = _add(c, ax, R * rho); e = 9; h = 11
    m1, m2 = _add(Mi, tn, e), _add(Mi, tn, -e)
    def half(P, m, s, tie):
        ch = _sub(m, P); n = _unit((ch[1] * s, -ch[0] * s))      # normal of the chord, pointing away from the centre
        if n[0] * ax[0] + n[1] * ax[1] < 0: n = (-n[0], -n[1])
        if tie: return _add(P, ch, 1 / 3), _add(P, ch, 2 / 3)
        return _add(_add(P, ch, .30), n, R * bow), _add(_add(P, ch, .72), n, R * bow2 + R * bow * .55)
    d = _curve(hinge, t=1 / 6)
    c1, c2 = half(Bp, m1, 1, fuse > 0); d += _C(c1, c2, m1)
    d += _C(_add(m1, ax, -h), _add(m2, ax, -h), m2)
    c2, c1 = half(A, m2, -1, fuse < 0); d += _C(c1, c2, A)
    return d + " Z"

def top_d(state="closed", kind="normal", view="surgeon", c=TOP_C, R=TOP_R, ident="av", root="normal", prolapse=None):
    """Path data of valve_top() in one state: {"#av-r path": d, "#av-l path": d, "#av-n path": d, "#av-wall path": d, "#av-lumen": d}.
    state: "closed"; "open" (systole, a rounded triangle); "half" (stiff cusps, a moderate opening); "slit" (calcific stenosis: a
    small star that hardly changes); "leak" (the cusps do not meet: a central triangular gap); "wide" (a larger central gap).
    kind "bicuspid": the right and left cusps move as one, so "open" is a fish mouth and "slit" a narrow one.
    root "dilated": the wall, the sinuses and the annulus one fifth larger (use it with "leak": annulo-aortic ectasia).
    prolapse="r" (or "l", "n"): that cusp's edge sags away from the two others (an eccentric crescent gap)."""
    sp = _spans(view, kind); g = 1.2 if root == "dilated" else 1.0; out = {}
    for k in "rln":
        a, b = sp[k]; e = EDGE[state]; fuse = 0
        if kind == "bicuspid" and k != "n":
            other = sp["l" if k == "r" else "r"]
            fuse = 1 if abs((b - other[0]) % 360) < 1 else -1
            e = dict(closed=e, open=(.34, .22, .10), half=(.22, .12, .06), slit=(.10, .04, .03), leak=(.09, 0, .02), wide=(.16, 0, .04))[state]
        elif kind == "bicuspid":
            e = dict(closed=e, open=(.36, .20, .12), half=(.22, .11, .07), slit=(.10, .04, .03), leak=(.09, 0, .02), wide=(.16, 0, .04))[state]
        if prolapse == k: e = (.20, .10, .07)
        out[f"#{ident}-{k} path"] = _cusp_top(c, R, a, b, e, g, fuse)
    out[f"#{ident}-wall path"] = _wall_top(c, R, sp, g)
    out[f"#{ident}-lumen"] = _circle(c, R * .76 * g)
    return out

def top_pt(name, view="surgeon", kind="normal", c=TOP_C, R=TOP_R):
    """A point of valve_top() for a label's leader: "r", "l", "n" (the middle of each cusp), "rs", "ls", "ns" (its sinus),
    "ro", "lo" (the coronary openings), "rl", "rn", "ln" (the commissures), "rca", "lca" (the cut ends of the arteries), "c" (centre)."""
    sp = _spans(view, kind); mid = {k: (sp[k][0] + sp[k][1]) / 2 for k in sp}
    if name == "c": return c
    if name in "rln": return tuple(round(v) for v in _P(c, R * .42, mid[name]))
    if name in ("rs", "ls", "ns"): return tuple(round(v) for v in _P(c, R * .87, mid[name[0]] + 24))
    if name in ("ro", "lo"): return tuple(round(v) for v in _P(c, R * .87, mid[name[0]]))
    if name in ("rca", "lca"): return tuple(round(v) for v in _cor_top(c, R, sp, name[0], view)[-1])
    a, b = name
    for x, y in ((a, b), (b, a)):
        if abs((sp[x][1] - sp[y][0]) % 360) < 1: return tuple(round(v) for v in _P(c, R * .80, sp[x][1]))
    raise KeyError(name)

def _cor_top(c, R, sp, k, view):
    """Centre line of a coronary artery leaving its sinus: (p0, c1, c2, p3)."""
    mid = (sp[k][0] + sp[k][1]) / 2; ax = _P((0, 0), 1, mid)
    turn = {"surgeon": {"r": 60, "l": 36}, "echo": {"r": -62, "l": -24}}[view][k]
    p0 = _P(c, R * 1.0, mid); L = R * .66; to = _P((0, 0), 1, mid + turn)
    p3 = _add(_add(p0, ax, L * .55), to, L * .62)
    return p0, _add(p0, ax, L * .42), _add(p3, to, -L * .34), p3

def _wall3(d, kind, fill, ident, w=24, over=""):
    li, ba, dk, ol, _ = PAL[kind]; i = f' id="{ident}"' if ident else ""
    return (f'<g{i}><path d="{d}" fill="{fill}" stroke="{ol}" stroke-width="{w + 7}" stroke-linejoin="round"/><path d="{d}" fill="{fill}" stroke="{ba}" stroke-width="{w}" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="{fill}" stroke="{li}" stroke-width="{w * .3:.1f}" stroke-linejoin="round" transform="translate({-w * .16:.1f} {-w * .12:.1f})"/>'
            + (f'<path d="{d}" fill="{over}" stroke="none"/>' if over else "") + '</g>')

def valve_top(state="closed", kind="normal", view="surgeon", c=TOP_C, R=TOP_R, ident="av", cor=True, root="normal", prolapse=None, extras=()):
    """The aortic valve seen from above, from the aorta: the cut aortic wall with its three sinuses, the cusps, both coronary openings.
    viewBox about "40 90 920 780" (for the default centre TOP_C and radius TOP_R).
    view "surgeon" (default): what the surgeon sees through the opened aorta from the patient's right: the non-coronary cusp nearest
    (below), the left coronary cusp upper left, the right coronary cusp upper right; the patient's head is to the left.
    view "echo": as on a short-axis echo or a CT slice (and as atlas.root_top): the right coronary cusp in front (above), the
    non-coronary cusp lower left, the left coronary cusp lower right; the patient's left is on the right of the picture.
    kind: "normal"; "stenosis" (calcific: stiff grey cusps, nodules of calcium #av-calc); "bicuspid" (right and left cusps fused, a
    raphe #av-raphe; the non-coronary cusp is the larger half); "bicuspid-stenosis".
    state, root, prolapse: see top_d(), which also gives every other state for a morph.
    Ids (with ident "av"): #av-wall (aortic wall and the floor of the sinuses) #av-lumen (the dark way down to the ventricle, seen where
    the cusps part) #av-r #av-l #av-n (the cusps: morph "#av-r path") #av-ro #av-lo (coronary openings) #av-rca #av-lca (the arteries).
    extras, each drawn only if named: "veg" #av-veg (a vegetation on the edge of the non-coronary cusp), "perf" #av-perf (a hole in the
    right cusp), "area" #av-area (the root's cross-section as a flat tint, for a measured area; morph it with the wall's path)."""
    base = kind.replace("-stenosis", "") if kind != "stenosis" else "normal"; sten = "stenosis" in kind
    sp = _spans(view, base); D = top_d(state, base, view, c, R, ident, root, prolapse)
    g = _id(); s = _id(); o = ""
    if cor:
        for k, w in (("r", 40), ("l", 48)):
            p0, c1, c2, p3 = _cor_top(c, R, sp, k, view); d = _M(_mix(p0, c, .06)) + _C(c1, c2, p3)
            ang = math.degrees(math.atan2(p3[1] - c2[1], p3[0] - c2[0]))
            o += f'<g id="{ident}-{k}ca">' + tube(d, w, "art") + cut(p3[0], p3[1], w, ang, "art") + '</g>'
    # the wall; inside it the floor of the sinuses, deeper (darker) towards the hinge of each cusp
    o += (f'<defs><radialGradient id="{s}" gradientUnits="userSpaceOnUse" cx="{c[0]}" cy="{c[1]}" r="{R * 1.2:.0f}"><stop offset=".55" stop-color="{A_[3]}" stop-opacity=".5"/>'
          f'<stop offset=".72" stop-color="{A_[2]}" stop-opacity=".22"/><stop offset=".86" stop-color="{A_[1]}" stop-opacity="0"/></radialGradient>'
          f'<radialGradient id="{g}" gradientUnits="userSpaceOnUse" cx="{c[0] - R * .08:.0f}" cy="{c[1] - R * .1:.0f}" r="{R * .86:.0f}"><stop offset="0" stop-color="{T_[0]}"/>'
          f'<stop offset=".5" stop-color="{T_[1]}"/><stop offset="1" stop-color="{T_[2]}"/></radialGradient></defs>')
    o += _wall3(D[f"#{ident}-wall path"], "art", PAL["atr"][0], ident + "-wall", 26, f"url(#{s})")
    if cor:
        for k in "rl":
            mid = (sp[k][0] + sp[k][1]) / 2; x, y = _P(c, R * .885, mid)
            o += (f'<g id="{ident}-{k}o" transform="rotate({mid + 90:.0f} {x:.0f} {y:.0f})"><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{R * (.1 if k == "l" else .085):.0f}" ry="{R * .05:.0f}" fill="{LUMEN}" stroke="{A_[3]}" stroke-width="3"/>'
                  f'<path d="M{x - R * .07:.0f} {y + R * .062:.0f} Q{x:.0f} {y + R * .085:.0f} {x + R * .07:.0f} {y + R * .062:.0f}" fill="none" stroke="{PAL["atr"][0]}" stroke-width="3" stroke-linecap="round" opacity=".9"/></g>')
    o += f'<path id="{ident}-lumen" d="{D[f"#{ident}-lumen"]}" fill="{LUMEN}"/>'
    fill = f"url(#{g})"
    for k in _order(sp):
        d = D[f"#{ident}-{k} path"]
        o += (f'<g id="{ident}-{k}"><path class="body" d="{d}" fill="{fill}" stroke="{T_[3]}" stroke-width="3.5" stroke-linejoin="round"/></g>')
    return o

def beat_steps(state="open", kind="normal", cue=None, until=None, dur=.4, view="surgeon", ident="av", root="normal", note=None, **kw):
    """The steps that make valve_top() open to `state` and close again, beat after beat, from a cue (or the start) until another."""
    from sb import loop
    k = dict(kw)
    if until: k["until"] = until
    out = [loop(sel, cue, attr={"d": d}, dur=dur, **k) for sel, d in top_d(state, kind, view, ident=ident, root=root).items() if "wall" not in sel and "lumen" not in sel]
    if note and out: out[0]["note"] = note
    return out


SHEET = [
    ("valve_top closed (surgeon)", lambda: valve_top(), "40 90 920 780"),
    ("valve_top open", lambda: valve_top("open"), "40 90 920 780"),
]
