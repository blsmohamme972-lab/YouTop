"""Coronary arteries, bypass grafts, the chest wall and coronary anomalies, for the plate look.
Built from the primitives of atlas.py. Every function returns svg text (no <svg> element) and says its viewBox."""
import math, re
from atlas import _id, tube, cut, vol, cel, artery, gloss, ground, wall3, leaf, ring, PAL, RED, BLUE, MIX, STITCH, PATCH

# ---------------------------------------------------------------- geometry of paths (M, C, L, absolute)
_NUM = re.compile(r"-?\d+\.?\d*")
def _segs(d):
    out = []; cur = None
    for cmd, body in re.findall(r"([MCL])([^MCLZ]*)", d):
        n = [float(v) for v in _NUM.findall(body)]
        if cmd == "M": cur = (n[0], n[1])
        elif cmd == "L":
            for i in range(0, len(n), 2):
                p = (n[i], n[i + 1]); a = cur
                out.append((a, (a[0] + (p[0] - a[0]) / 3, a[1] + (p[1] - a[1]) / 3), (a[0] + (p[0] - a[0]) * 2 / 3, a[1] + (p[1] - a[1]) * 2 / 3), p)); cur = p
        else:
            for i in range(0, len(n), 6):
                out.append((cur, (n[i], n[i + 1]), (n[i + 2], n[i + 3]), (n[i + 4], n[i + 5]))); cur = (n[i + 4], n[i + 5])
    return out
def _bz(s, t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = s; u = 1 - t
    return (u * u * u * x0 + 3 * u * u * t * x1 + 3 * u * t * t * x2 + t * t * t * x3, u * u * u * y0 + 3 * u * u * t * y1 + 3 * u * t * t * y2 + t * t * t * y3)
def _dbz(s, t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = s; u = 1 - t
    dx = 3 * u * u * (x1 - x0) + 6 * u * t * (x2 - x1) + 3 * t * t * (x3 - x2); dy = 3 * u * u * (y1 - y0) + 6 * u * t * (y2 - y1) + 3 * t * t * (y3 - y2)
    if abs(dx) + abs(dy) < 1e-6: dx, dy = x3 - x0, y3 - y0
    return dx, dy
_TAB = {}
def _table(d, n=24):
    if d not in _TAB:
        S = _segs(d); T = [(0.0, 0, 0.0)]; L = 0.0; prev = S[0][0]
        for i, s in enumerate(S):
            for k in range(1, n + 1):
                p = _bz(s, k / n); L += math.hypot(p[0] - prev[0], p[1] - prev[1]); prev = p; T.append((L, i, k / n))
        _TAB[d] = (S, T, L)
    return _TAB[d]
def _loc(d, f):
    S, T, L = _table(d); g = max(0.0, min(1.0, f)) * L; lo, hi = 0, len(T) - 1
    while hi - lo > 1:
        m = (lo + hi) // 2
        if T[m][0] < g: lo = m
        else: hi = m
    (l0, i0, t0), (l1, i1, t1) = T[lo], T[hi]
    if i0 != i1: t0 = 0.0
    k = 0 if l1 == l0 else (g - l0) / (l1 - l0)
    return S, i1, t0 + (t1 - t0) * k
def at(d, f):
    """The point at fraction f (0 to 1) of the length of path d, and the direction of the path there in degrees: (x, y, angle)."""
    S, i, t = _loc(d, f); x, y = _bz(S[i], t); dx, dy = _dbz(S[i], t)
    return x, y, math.degrees(math.atan2(dy, dx))
def length(d):
    return _table(d)[2]
def _split(s, t):
    p0, p1, p2, p3 = s; L = lambda a, b: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    a, b, c = L(p0, p1), L(p1, p2), L(p2, p3); e, f = L(a, b), L(b, c); g = L(e, f)
    return (p0, a, e, g), (g, f, c, p3)
def _fmt(v, dec=0):
    s = f"{v:.{dec}f}"
    if dec: s = s.rstrip("0").rstrip(".")
    return "0" if s == "-0" else s
def _dpath(segs, dec=0):
    o = f"M{_fmt(segs[0][0][0], dec)} {_fmt(segs[0][0][1], dec)}"
    for s in segs: o += " C" + " ".join(f"{_fmt(p[0], dec)} {_fmt(p[1], dec)}" for p in s[1:])
    return o
def piece(d, f0, f1, dec=0):
    """The part of path d between two fractions of its length, as path data (f0 > f1 gives it reversed): for a flow that starts
    or ends at a stenosis or an anastomosis, or to dye one segment of an artery."""
    if f0 > f1: return rev(piece(d, f1, f0, dec), dec)
    S, i0, t0 = _loc(d, f0); _, i1, t1 = _loc(d, f1)
    if i0 == i1:
        a = _split(S[i0], t1)[0]; out = [_split(a, t0 / t1 if t1 else 0)[1]]
    else:
        out = [_split(S[i0], t0)[1]] + list(S[i0 + 1:i1]) + [_split(S[i1], t1)[0]]
    return _dpath(out, dec)
def rev(d, dec=0):
    """Path d run the other way (for a flow against the usual direction)."""
    return _dpath([(s[3], s[2], s[1], s[0]) for s in reversed(_segs(d))], dec)
def join(*ds):
    """Paths laid end to end as one path (each must start where the one before ends)."""
    return ds[0] + "".join(" " + d[d.index("C"):] for d in ds[1:])

def _smooth(P, dec=1):
    """Cubic curves through the points P (Catmull-Rom), without the leading M."""
    o = ""; n = len(P)
    for i in range(n - 1):
        a = P[max(i - 1, 0)]; b = P[i]; c = P[i + 1]; e = P[min(i + 2, n - 1)]
        o += f" C{_fmt(b[0] + (c[0] - a[0]) / 6, dec)} {_fmt(b[1] + (c[1] - a[1]) / 6, dec)} {_fmt(c[0] - (e[0] - b[0]) / 6, dec)} {_fmt(c[1] - (e[1] - b[1]) / 6, dec)} {_fmt(c[0], dec)} {_fmt(c[1], dec)}"
    return o
def ribbon(d, w0, w1=None, n=8, f0=0.0, f1=1.0, prof=None, shift=(0, 0), k=1.0, dec=1, ease=1.0):
    """A band along path d as a closed shape: width w0 at its start, w1 at its end (prof(f) multiplies the width at fraction f).
    Same n: same commands, so two ribbons morph into each other."""
    w1 = w0 if w1 is None else w1; A = []; B = []
    for i in range(n + 1):
        f = f0 + (f1 - f0) * i / n; x, y, a = at(d, f); g = (i / n) ** ease
        w = (w0 + (w1 - w0) * g) * (prof(f) if prof else 1.0); x += shift[0] * w; y += shift[1] * w; h = w * k / 2
        nx, ny = -math.sin(math.radians(a)), math.cos(math.radians(a))
        A.append((x + nx * h, y + ny * h)); B.append((x - nx * h, y - ny * h))
    B.reverse()
    return f"M{_fmt(A[0][0], dec)} {_fmt(A[0][1], dec)}" + _smooth(A, dec) + f" L{_fmt(B[0][0], dec)} {_fmt(B[0][1], dec)}" + _smooth(B, dec) + " Z"

# ---------------------------------------------------------------- primitives of this module
def limb(d, w0, w1=None, kind="art", ident="", n=10, prof=None, f0=0.0, f1=1.0, ease=1.0):
    """A vessel whose width changes along its length (w0 at the start, w1 at the end), lit like atlas.tube().
    Classes inside: .ol (outline) .dk .body .hi; dye .dk .body .hi to change its colour."""
    li, ba, dk, ol, _ = PAL[kind]; c = _id(); i = f' id="{ident}"' if ident else ""
    R = lambda k, f, dec=0: ribbon(d, w0, w1, n, f0, f1, prof, (-.9 * f, -f), k, dec, ease)
    w = max(w0, w1 or w0)
    return (f'<g{i}><path class="ol" d="{ribbon(d, w0 + 6, (w1 or w0) + 6, n, f0, f1, prof, dec=0, ease=ease)}" fill="{ol}"/>'
            f'<clipPath id="{c}"><path d="{R(1, 0)}"/></clipPath><g clip-path="url(#{c})">'
            f'<path class="dk" d="{R(1.04, 0)}" fill="{dk}"/><path class="body" d="{R(.92, .03)}" fill="{ba}" opacity=".55"/><path class="body" d="{R(.8, .075)}" fill="{ba}"/>'
            f'<path class="hi" d="{R(.52, .115)}" fill="{li}" opacity=".45"/><path class="hi" d="{R(.3, .16)}" fill="{li}" opacity=".8"/>'
            f'<path class="sp" d="{R(max(.07, 1.6 / w), .205, 1)}" fill="#fff" opacity=".5"/></g></g>')

def cor(d, w0, w1=None, ident="", kind="art", n=8, cls="", f0=0.0, f1=1.0):
    """A coronary artery on the surface of the heart: it tapers from w0 to w1. Parts: .body (dye its fill) and .hi."""
    li, ba, dk, ol, _ = PAL[kind]; i = f' id="{ident}"' if ident else ""; c = f' class="{cls}"' if cls else ""; w1 = w0 if w1 is None else w1
    return (f'<g{i}{c}><path class="body" d="{ribbon(d, w0, w1, n, f0, f1)}" fill="{ba}" stroke="{ol}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<path class="hi" d="{ribbon(d, w0 * .3, w1 * .3, n, f0, f1, shift=(-.42, -.5))}" fill="{li}"/></g>')

def ghost(d, w=8, ident="", kind="art", cls=""):
    """The hidden course of a vessel (behind the heart or under an appendage): a faint band with a dashed edge."""
    li, ba, dk, ol, _ = PAL[kind]; i = f' id="{ident}"' if ident else ""; c = f' class="{cls}"' if cls else ""
    return (f'<g{i}{c}><path d="{d}" fill="none" stroke="{ba}" stroke-width="{w}" stroke-linecap="round" opacity=".3"/>'
            f'<path class="body" d="{d}" fill="none" stroke="{ol}" stroke-width="{max(2.4, w * .34):.1f}" stroke-linecap="round" stroke-dasharray="{w * .9:.0f} {w * .9:.0f}" opacity=".85"/></g>')

def glow(cx, cy, rx, ry, color="#fff", o=.4, rot=0, ident=""):
    """A soft patch of light or shade (no blur: a gradient that fades to nothing)."""
    g = _id(); i = f' id="{ident}"' if ident else ""; t = f' transform="rotate({rot} {cx} {cy})"' if rot else ""
    return (f'<defs><radialGradient id="{g}"><stop offset="0" stop-color="{color}" stop-opacity="{o}"/><stop offset=".6" stop-color="{color}" stop-opacity="{o * .45:.2f}"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs><ellipse{i} cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#{g})"{t}/>')

def soft(d, w, color, o=.3, cap="round"):
    """A soft-edged line (a groove, a cast shadow): three strokes of falling width."""
    return "".join(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w * k:.0f}" stroke-linecap="{cap}" stroke-linejoin="round" opacity="{o * a:.2f}"/>' for k, a in ((1, .34), (.66, .4), (.34, .5)))

def flowp(ident, d):
    """An invisible path for a flow."""
    return f'<path id="{ident}" d="{d}" fill="none" stroke="none"/>'

def inside(d, body):
    """body drawn only inside the closed path d."""
    c = _id()
    return f'<clipPath id="{c}"><path d="{d}"/></clipPath><g clip-path="url(#{c})">{body}</g>'

def fat(d, ident="", lob=""):
    """Epicardial fat: a lobulated yellow pad (lob: path data of the creases between its lobules)."""
    li, ba, dk, ol, _ = PAL["fat"]; g = _id(); i = f' id="{ident}"' if ident else ""
    o = (f'<g{i} class="fat"><defs><linearGradient id="{g}" x1=".1" y1="0" x2=".85" y2="1"><stop offset="0" stop-color="#FDF4CF"/><stop offset=".55" stop-color="{li}"/><stop offset="1" stop-color="{ba}"/></linearGradient></defs>'
         f'<path d="{d}" fill="url(#{g})" stroke="{dk}" stroke-width="2.2" stroke-linejoin="round"/>')
    if lob: o += f'<path d="{lob}" fill="none" stroke="{ol}" stroke-width="1.5" stroke-linecap="round" opacity=".42"/><path d="{lob}" fill="none" stroke="#fff" stroke-width="1.5" stroke-linecap="round" opacity=".6" transform="translate(-1.5 -2)"/>'
    return o + '</g>'

import random
def lobed(d, w0, w1=None, n=9, amp=.2, seed=1, f0=0.0, f1=1.0):
    """A lobulated band along path d (fat lying in a groove): returns (outline, creases between the lobules)."""
    rnd = random.Random(seed); w1 = w0 if w1 is None else w1; A = []; B = []; cr = ""; m = 2 * n
    fs = [i / m + (rnd.uniform(-.3, .3) / m if 0 < i < m else 0) for i in range(m + 1)]
    for i, u in enumerate(fs):
        f = f0 + (f1 - f0) * u; x, y, a = at(d, f); w = (w0 + (w1 - w0) * u) / 2
        nx, ny = -math.sin(math.radians(a)), math.cos(math.radians(a)); tx, ty = math.cos(math.radians(a)), math.sin(math.radians(a))
        e = 0 if i in (0, m) else 1
        ka = 1 + e * amp * (1 if i % 2 else -1) * rnd.uniform(.4, 1.5); kb = 1 + e * amp * (-1 if i % 2 else 1) * rnd.uniform(.4, 1.5)
        if i in (0, m): ka = kb = .5
        A.append((x + nx * w * ka, y + ny * w * ka)); B.append((x - nx * w * kb, y - ny * w * kb))
        if e and i % 2 == 0 and w > 9: cr += f"M{A[-1][0]:.0f} {A[-1][1]:.0f} q{-nx * w * .25 + tx * 5:.0f} {-ny * w * .25 + ty * 5:.0f} {-nx * w * .5 + tx * 3:.0f} {-ny * w * .5 + ty * 3:.0f} "
        if e and i % 2 == 1 and w > 9: cr += f"M{B[-1][0]:.0f} {B[-1][1]:.0f} q{nx * w * .25 + tx * 5:.0f} {ny * w * .25 + ty * 5:.0f} {nx * w * .5 + tx * 3:.0f} {ny * w * .5 + ty * 3:.0f} "
    B.reverse()
    return f"M{A[0][0]:.0f} {A[0][1]:.0f}" + _smooth(A, 0) + f" L{B[0][0]:.0f} {B[0][1]:.0f}" + _smooth(B, 0) + " Z", cr.strip()

def shadow(d, dx=7, dy=9, o=.2, color="#4A2520"):
    """The shadow a part casts on what lies under it (draw it just before the part)."""
    return f'<path d="{d}" transform="translate({dx} {dy})" fill="{color}" opacity="{o}"/>'

# ================================================================ the heart from the front
# Canvas 0 0 1000 950. The patient's left is on the picture's right.
H_AO = "M478 520 C466 450 432 370 420 290 C410 206 468 150 548 148 C622 146 690 186 700 262 C706 320 702 400 692 480"
H_PT = "M584 460 C580 400 580 352 590 314 C600 274 640 252 700 248 C740 245 780 242 812 240"
H_VENT = ("M372 452 C410 428 456 420 500 416 C520 384 560 372 600 372 C640 372 672 388 690 414 C730 424 780 440 818 468 C858 500 882 560 882 630 "
          "C882 720 842 810 786 868 C762 892 730 904 700 900 C600 890 430 850 300 790 C256 768 226 740 224 700 C228 610 290 510 372 452 Z")
H_RA = "M340 344 C272 326 196 356 176 452 C156 552 168 660 206 730 C236 772 300 772 322 730 C352 650 380 520 372 420 Z"
H_RAA = ("M270 380 C300 348 352 340 398 356 C436 370 470 394 482 420 C490 440 478 456 458 458 C446 460 440 468 428 470 C414 472 410 484 396 488 "
         "C382 492 378 506 362 512 C346 518 340 532 322 534 C300 538 280 528 272 506 C260 470 258 420 270 380 Z")
H_LAA = ("M846 408 C820 368 760 356 716 370 C690 378 668 398 660 422 C654 442 666 458 684 456 C696 454 700 462 712 464 C728 468 732 458 746 462 "
         "C762 468 770 478 790 476 C818 474 846 462 856 440 C860 428 856 416 846 408 Z")
COR = dict(
    rca="M440 436 C414 448 390 466 362 496 C310 552 252 640 236 712 C230 742 238 768 258 786",
    am="M238 722 C276 768 356 800 476 828",
    rvb="M300 566 C346 590 404 622 456 692",
    cb="M404 458 C436 444 476 440 524 462",
    lad="M662 428 C676 474 686 520 694 580 C704 660 722 760 734 830 C738 856 734 878 718 892",
    d1="M676 496 C710 522 772 560 802 620 C818 652 828 690 830 722",
    d2="M696 598 C726 640 764 690 786 772",
    cx="M662 428 C702 438 760 450 800 466 C830 478 850 496 858 524",
    om1="M800 466 C838 522 852 600 838 700 C832 732 820 762 802 792",
)
GHOST = dict(
    lm="M524 456 C564 440 612 428 662 428",
    rcad="M258 786 C300 806 352 810 414 802",
    pda="M414 802 C504 838 604 864 694 876",
    pl="M414 802 C484 808 564 808 644 778 C694 758 740 706 756 650",
    cxd="M858 524 C862 604 822 702 744 756",
)

H_SP = ["M671 478 C660 492 648 506 640 524", "M684 548 C672 562 660 576 652 594", "M693 618 C682 632 670 646 662 664"]
H_CREASE = dict(raa="M300 392 C340 372 400 380 440 412 M428 470 C420 452 404 440 388 436 M396 488 C388 470 370 458 352 456 M362 512 C352 494 336 484 318 484 M322 534 C314 516 300 508 288 510",
                laa="M700 392 C740 378 800 388 832 416 M712 464 C712 448 720 436 734 430 M746 462 C748 446 758 436 772 432 M790 476 C790 458 800 448 814 444")

def heart_front(veins=False, hidden=True):
    o = ground(520, 918, 300)
    # behind: the arch vessels, the right pulmonary artery, the pulmonary veins, the caval veins
    o += tube("M100 322 C300 306 460 300 560 296", 78, "ven", "rpa") + cut(100, 322, 78, 0, "ven")
    o += tube("M456 168 C446 128 432 96 418 64", 62, "art", "bct") + tube("M420 70 C388 44 300 36 196 66", 44, "art", "rsc") + cut(196, 66, 44, -16)
    o += tube("M420 70 L430 16", 40, "art", "rcc") + cut(430, 16, 40, -80)
    o += tube("M552 150 L560 16", 40, "art", "lcc") + cut(560, 16, 40, -86)
    o += tube("M640 164 C646 110 686 60 764 48 C812 42 852 48 902 66", 46, "art", "lsc") + cut(902, 66, 46, 18)
    if veins:
        o += tube("M930 400 L800 416 M934 474 L806 462", 40, "art", "lpv") + cut(930, 400, 40, -8) + cut(934, 474, 40, 6)
        o += tube("M96 478 L190 486 M98 566 L184 560", 40, "art", "rpv") + cut(96, 478, 40, 6) + cut(98, 566, 40, -4)
    o += tube("M258 124 L258 390", 100, "ven", "svc") + cut(258, 124, 100, 90, "ven")
    o += tube("M256 850 L256 730", 96, "ven", "ivc") + cut(256, 850, 96, 90, "ven")
    pa = lambda f: 1 if f < .3 else 1 - .36 * min(1.0, (f - .3) / .32)
    o += limb(H_AO, 156, 156, "art", "ao", n=16, prof=pa)
    pp = lambda f: 1 if f < .46 else 1 - .5 * min(1.0, (f - .46) / .3)
    o += inside(ribbon(H_AO, 156, 156, 16, prof=pa, dec=0), f'<path d="{ribbon(H_PT, 186, 186, 14, prof=pp, dec=0)}" fill="#4A2520" opacity=".22"/>')
    o += limb(H_PT, 150, 150, "ven", "pt", n=14, prof=pp)
    o += vol(H_RA, "atr", "ra", lx=.3, ly=.25)
    o += vol(H_VENT, "mus", "vent", lx=.34, ly=.22)
    lv = "M662 428 C676 474 686 520 694 580 C704 660 722 760 734 830 L718 892 L900 900 L900 420 Z"
    g = _id()
    o += inside(H_VENT, f'<defs><linearGradient id="{g}" gradientUnits="userSpaceOnUse" x1="690" y1="600" x2="890" y2="640"><stop offset="0" stop-color="#7C3A30" stop-opacity=".05"/><stop offset="1" stop-color="#7C3A30" stop-opacity=".36"/></linearGradient></defs>'
                f'<path d="{lv}" fill="url(#{g})"/>' + glow(470, 560, 190, 130, "#fff", .3, -30) + glow(590, 440, 80, 50, "#fff", .25)
                + soft(COR["lad"], 86, "#7C3A30", .22) + soft(COR["rca"], 90, "#7C3A30", .2) + shadow(H_LAA, 5, 10, .2) + shadow(H_RAA, 6, 10, .2))
    for k, (w0, w1, n, sd, f0, f1) in dict(rca=(64, 48, 7, 3, .1, .95), cx=(52, 40, 4, 8, 0, 1), am=(30, 8, 4, 2, 0, .5), rvb=(26, 8, 3, 4, 0, .45), d1=(28, 8, 4, 6, 0, .5),
                                           d2=(24, 8, 3, 7, 0, .45), om1=(30, 8, 4, 9, 0, .5), lad=(58, 16, 9, 5, 0, .97)).items():
        fa, fc = lobed(COR[k], w0, w1, n=n, seed=sd, f0=f0, f1=f1, amp=.2); o += fat(fa, "fat-" + k, fc)
    o += '<g id="sp">' + "".join(f'<path d="{d}" fill="none" stroke="#8C2B21" stroke-width="3.4" stroke-linecap="round" stroke-dasharray="7 6"/>' for d in H_SP) + '</g>'
    o += cor(COR["am"], 9, 4.5, "am") + cor(COR["rvb"], 7.5, 4, "rvb") + cor(COR["cb"], 6, 3, "cb")
    o += cor(COR["rca"], 15, 11.5, "rca", n=10)
    o += cor(COR["d1"], 9.5, 4.5, "d1") + cor(COR["d2"], 8.5, 4, "d2") + cor(COR["om1"], 10, 5, "om1")
    o += cor(COR["cx"], 13.5, 10.5, "cx") + cor(COR["lad"], 15, 7, "lad", n=12)
    cr = lambda d: f'<path d="{d}" fill="none" stroke="#96584E" stroke-width="2" stroke-linecap="round" opacity=".5"/><path d="{d}" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".35" transform="translate(-1.5 -2.5)"/>'
    o += inside(ribbon(H_AO, 156, 156, 16, prof=pa, dec=0), shadow(H_RAA, 6, 10, .22))
    o += '<g id="raa">' + vol(H_RAA, "atr", "", lx=.3, ly=.25) + cr(H_CREASE["raa"]) + '</g>'
    o += '<g id="laa">' + vol(H_LAA, "atr", "", lx=.3, ly=.25) + cr(H_CREASE["laa"]) + '</g>'
    if hidden: o += '<g id="hid">' + "".join(ghost(d, 9 if k in ("lm", "rcad", "cxd") else 7, "g-" + k) for k, d in GHOST.items()) + '</g>'
    return o
