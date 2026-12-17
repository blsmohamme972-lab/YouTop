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

CW = dict(rca=(15, 11.5), am=(9, 4.5), rvb=(7.5, 4), cb=(6, 3), lad=(15, 7), d1=(9.5, 4.5), d2=(8.5, 4), cx=(13.5, 10.5), om1=(10, 5),
          lm=(15, 15), rcad=(11, 10), pda=(9, 5), pl=(9, 5), cxd=(10, 6))          # width of each artery at its start and at its end
BRANCH = dict(lad=[("d1", .145), ("d2", .365)], rca=[("cb", .1), ("rvb", .445), ("am", .835)], cx=[("om1", .625)])   # where each branch leaves its parent (fraction)
GHOST_L = dict(lm=GHOST["lm"], cxd="M858 524 C862 604 822 702 744 756 C660 806 520 822 414 802", pda=GHOST["pda"])   # left dominance: the circumflex reaches the crux
RCA_SMALL = "M440 436 C414 448 390 466 362 496 C316 546 268 620 246 688"
FRONT = dict(ao=(424, 300), arch=(548, 112), pt=(584, 356), lpa=(760, 246), rpa=(150, 320), svc=(258, 240), ivc=(256, 806), ra=(226, 580), raa=(360, 424),
             laa=(772, 416), rv=(480, 610), conus=(590, 424), lv=(812, 690), apex=(718, 894), acute=(238, 742), crux=(414, 802), bct=(440, 112), rsc=(300, 42),
             lcc=(556, 80), lsc=(770, 48), o_rca=(440, 436), o_lm=(524, 456), bif=(662, 428), lm=(596, 434), lad=(700, 628), d1=(796, 610), d2=(764, 706),
             sp=(652, 594), cx=(722, 442), om1=(846, 600), rca=(291, 589), cb=(470, 444), rvb=(404, 624), am=(349, 791), pda=(552, 847), pl=(704, 744))
"""FRONT: where a label's leader should touch each part of heart_front()."""

def heart_front(dom="right", veins=False, hidden=True):
    """The heart from the front with its great vessels and the whole coronary tree, as in a surgical atlas. The patient's left is on
    the picture's right. viewBox "0 0 1000 950" (the heart itself lies in x 170-900, y 10-910).
    Parts: #ao (ascending aorta and arch) #bct #rsc #rcc #lcc #lsc (brachiocephalic trunk, right subclavian, right and left common carotid,
    left subclavian) #pt (pulmonary trunk and left pulmonary artery) #rpa #svc #ivc #ra #raa #laa (the appendages) #vent (both ventricles;
    the right one is the large front surface, the left one the strip right of the anterior groove) and the fat .fat (#fat-rca #fat-lad ...).
    Arteries, each a group with .body (dye its fill) and .hi: #rca #cb (conus branch) #rvb (right ventricular branch) #am (acute marginal)
    #lad #d1 #d2 (diagonals) #sp (septal branches, dashed) #cx #om1 (obtuse marginal). Under #raa lies the first part of #rca, under #laa
    the circumflex: fade or move the appendage to show them.
    #hid holds what is hidden from the front, as dashed bands: #g-lm (left main, behind the pulmonary trunk) #g-rcad (right coronary beyond
    the acute margin, to the crux) #g-pda (posterior descending) #g-pl (posterolateral) #g-cxd (circumflex behind the left ventricle).
    Invisible targets for the camera: #o-rca #o-lm (the two ostia) #bif (left main bifurcation) #crux #apex.
    Flow paths (from the aorta outwards): #f-rca (ostium to crux) #f-pda #f-pl #f-am #f-rvb #f-cb #f-lm #f-lad #f-d1 #f-d2 #f-cx #f-om1,
    and whole ways #f-lmlad #f-lmcx #f-rcapda.
    dom="left": a small right coronary artery that ends before the acute margin; the circumflex reaches the crux and gives the
    posterior descending artery (#g-cxd is longer, there is no #g-rcad and no #g-pl). veins=True adds the pulmonary veins (#lpv #rpv).
    hidden=False leaves #hid out. Path data: COR (visible arteries), GHOST (hidden ones); points for labels: FRONT."""
    L = dom == "left"; G = GHOST_L if L else GHOST; rca = RCA_SMALL if L else COR["rca"]
    o = ground(520, 918, 300)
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
    aod = ribbon(H_AO, 156, 156, 12, prof=pa, dec=0)
    o += limb(H_AO, 156, 156, "art", "ao", n=12, prof=pa)
    pp = lambda f: 1 if f < .46 else 1 - .5 * min(1.0, (f - .46) / .3)
    o += inside(aod, f'<path d="{ribbon(H_PT, 186, 186, 10, prof=pp, dec=0)}" fill="#4A2520" opacity=".22"/>')
    o += limb(H_PT, 150, 150, "ven", "pt", n=10, prof=pp)
    o += vol(H_RA, "atr", "ra", lx=.3, ly=.25)
    o += vol(H_VENT, "mus", "vent", lx=.34, ly=.22)
    lv = "M662 428 C676 474 686 520 694 580 C704 660 722 760 734 830 L718 892 L900 900 L900 420 Z"
    g = _id()
    o += inside(H_VENT, f'<defs><linearGradient id="{g}" gradientUnits="userSpaceOnUse" x1="690" y1="600" x2="890" y2="640"><stop offset="0" stop-color="#7C3A30" stop-opacity=".05"/><stop offset="1" stop-color="#7C3A30" stop-opacity=".36"/></linearGradient></defs>'
                f'<path d="{lv}" fill="url(#{g})"/>' + glow(470, 560, 190, 130, "#fff", .3, -30) + glow(590, 440, 80, 50, "#fff", .25)
                + soft(COR["lad"], 86, "#7C3A30", .22) + soft(rca, 90, "#7C3A30", .2) + shadow(H_LAA, 5, 10, .2) + shadow(H_RAA, 6, 10, .2))
    FAT = dict(rca=(64, 48, 7, 3, .1, .95), cx=(52, 40, 4, 8, 0, 1), am=(30, 8, 4, 2, 0, .5), rvb=(26, 8, 3, 4, 0, .45), d1=(28, 8, 4, 6, 0, .5), d2=(24, 8, 3, 7, 0, .45),
               om1=(30, 8, 4, 9, 0, .5), lad=(58, 16, 9, 5, 0, .97))
    for k, (w0, w1, n, sd, f0, f1) in FAT.items():
        if L and k in ("am", "rvb"): continue
        fa, fc = lobed(COR[k], w0, w1, n=n, seed=sd, f0=f0, f1=f1, amp=.2); o += fat(fa, "fat-" + k, fc)
    o += '<g id="sp">' + "".join(f'<path d="{d}" fill="none" stroke="#8C2B21" stroke-width="3.4" stroke-linecap="round" stroke-dasharray="7 6"/>' for d in H_SP) + '</g>'
    if L: o += cor(RCA_SMALL, 10, 5, "rca", n=8) + cor(COR["cb"], 5, 3, "cb") + cor("M304 569 C340 592 380 620 410 668", 6, 3, "rvb") + cor("M246 688 C262 730 300 760 350 784", 5, 2.5, "am", n=5)
    else: o += cor(COR["am"], 9, 4.5, "am") + cor(COR["rvb"], 7.5, 4, "rvb") + cor(COR["cb"], 6, 3, "cb") + cor(COR["rca"], 15, 11.5, "rca", n=10)
    o += cor(COR["d1"], 9.5, 4.5, "d1") + cor(COR["d2"], 8.5, 4, "d2") + cor(COR["om1"], 10, 5, "om1")
    o += cor(COR["cx"], 13.5, 12 if L else 10.5, "cx") + cor(COR["lad"], 15, 7, "lad", n=12)
    cr = lambda d: f'<path d="{d}" fill="none" stroke="#96584E" stroke-width="2" stroke-linecap="round" opacity=".5"/><path d="{d}" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".35" transform="translate(-1.5 -2.5)"/>'
    o += inside(aod, shadow(H_RAA, 6, 10, .22))
    o += '<g id="raa">' + vol(H_RAA, "atr", "", lx=.3, ly=.25) + cr(H_CREASE["raa"]) + '</g>'
    o += '<g id="laa">' + vol(H_LAA, "atr", "", lx=.3, ly=.25) + cr(H_CREASE["laa"]) + '</g>'
    if hidden: o += '<g id="hid">' + "".join(ghost(d, 9 if k in ("lm", "rcad", "cxd") else 7, "g-" + k) for k, d in G.items()) + '</g>'
    T = lambda i, k, r=16: f'<circle id="{i}" cx="{FRONT[k][0]}" cy="{FRONT[k][1]}" r="{r}" fill="none" stroke="none"/>'
    o += T("o-rca", "o_rca") + T("o-lm", "o_lm") + T("bif", "bif", 20) + T("crux", "crux", 22) + T("apex", "apex", 30)
    F = dict(lm=GHOST["lm"], lad=COR["lad"], d1=COR["d1"], d2=COR["d2"], cx=join(COR["cx"], G["cxd"]), om1=COR["om1"], cb=COR["cb"], pda=GHOST["pda"],
             lmlad=join(GHOST["lm"], COR["lad"]), lmcx=join(GHOST["lm"], COR["cx"], G["cxd"]))
    if L: F.update(rca=RCA_SMALL, rvb="M304 569 C340 592 380 620 410 668", am="M246 688 C262 730 300 760 350 784", rcapda=join(GHOST["lm"], COR["cx"], G["cxd"], GHOST["pda"]))
    else: F.update(rca=join(COR["rca"], GHOST["rcad"]), rvb=COR["rvb"], am=COR["am"], pl=GHOST["pl"], rcapda=join(COR["rca"], GHOST["rcad"], GHOST["pda"]))
    return o + "".join(flowp("f-" + k, d) for k, d in F.items())

# ---------------------------------------------------------------- stenoses, occlusions, stents (laid over an artery of a heart view)
GRADE = dict(mild=.35, moderate=.55, tight=.85, occluded=1.0)
def _path(name, view="front"):
    V = BACK if view == "back" else {**GHOST, **COR}
    return V[name]
def _wat(name, f, view="front"):
    w0, w1 = (BW if view == "back" else CW)[name]; return w0 + (w1 - w0) * f
def sten_d(name, f=.3, grade="tight", view="front"):
    """Path data of a narrowing of the artery `name` at fraction f of its length: {"pq": the plaque, "lum": the lumen left inside it}.
    Every grade has the same commands: morph "#<ident> .pq" and "#<ident> .lum" from one grade to another."""
    d = _path(name, view); g = GRADE.get(grade, grade); w = _wat(name, f, view); L = length(d); span = max(44, w * 3.6)
    a, b = max(0.0, f - span / 2 / L), min(1.0, f + span / 2 / L)
    bump = lambda u: max(0.0, math.sin(math.pi * (u - a) / (b - a))) ** 1.2
    return dict(pq=ribbon(d, w + 2.6, None, 8, a, b, prof=lambda u: 1 + .85 * bump(u) * (.45 + .55 * g)),
                lum=ribbon(d, w * .8, None, 8, a, b, prof=lambda u: 1 - (g if g >= 1 else g * .96) * bump(u) ** .6))
def stenosis(name, f=.3, grade="tight", ident=None, view="front"):
    """A narrowing to lay over the artery `name` ("lad", "rca", "cx", "d1", "om1", "lm", "pda" ...) of heart_front() (view="back": of
    heart_back()) at fraction f of its length (0 = its origin). grade: "mild", "moderate", "tight", "occluded" or a number 0 to 1.
    #<ident> (default "st-<name>"): a yellow plaque (.pq) with the red lumen left in it (.lum) and a dark clot (.clot, seen when occluded).
    Show it with pop; morph it between grades with sten_d(). See also beyond() and stent()."""
    ident = ident or "st-" + name; D = sten_d(name, f, grade, view); x, y, a = at(_path(name, view), f); g = GRADE.get(grade, grade); w = _wat(name, f, view)
    fa, ar = PAL["gold"], PAL["art"]
    return (f'<g id="{ident}" class="sten"><path class="pq" d="{D["pq"]}" fill="{fa[1]}" stroke="{fa[4]}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<path class="lum" d="{D["lum"]}" fill="{ar[1]}" stroke="{ar[3]}" stroke-width="1.5" stroke-linejoin="round"/>'
            f'<ellipse class="clot" cx="{x:.0f}" cy="{y:.0f}" rx="{w * .4:.1f}" ry="{w * .62:.1f}" transform="rotate({a:.0f} {x:.0f} {y:.0f})" fill="{ar[4]}" opacity="{1 if g >= 1 else 0}"/></g>')
def beyond(name, f=.3, ident=None, view="front"):
    """The artery `name` beyond fraction f, with the branches that leave it there, drawn pale and empty (no flow beyond an occlusion):
    #<ident> (default "by-<name>"). Show it; hide it again when a graft or a stent restores the flow."""
    ident = ident or "by-" + name; d = _path(name, view); w1 = (BW if view == "back" else CW)[name][1]
    o = cor(d, _wat(name, f, view), w1, "", "neu", f0=f, f1=1.0)
    if view != "back":
        for b, fb in BRANCH.get(name, []):
            if fb > f: o += cor(COR[b], CW[b][0], CW[b][1], "", "neu")
    return f'<g id="{ident}">{o}</g>'
def stent(name, f=.3, ident=None, view="front", span=64):
    """A stent (a fine steel mesh) on the artery `name` round fraction f: #<ident> (default "stent-<name>")."""
    ident = ident or "stent-" + name; d = _path(name, view); w = _wat(name, f, view) + 6; L = length(d); a, b = max(0.0, f - span / 2 / L), min(1.0, f + span / 2 / L)
    n = max(6, int(span / 8)) // 2 * 2; P = [at(d, a + (b - a) * i / n) for i in range(n + 1)]; st = PAL["steel"]
    S = lambda i, k: f"{P[i][0] - k * math.sin(math.radians(P[i][2])) * w / 2:.1f} {P[i][1] + k * math.cos(math.radians(P[i][2])) * w / 2:.1f}"
    z = "M" + " L".join(S(i, 1 if i % 2 else -1) for i in range(n + 1)) + " M" + " L".join(S(i, -1 if i % 2 else 1) for i in range(n + 1))
    return (f'<g id="{ident}" class="stent"><path d="{ribbon(d, w, None, 6, a, b)}" fill="{st[0]}" fill-opacity=".3" stroke="{st[4]}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<path d="{z}" fill="none" stroke="{st[4]}" stroke-width="1.6" stroke-linejoin="round"/></g>')

# ---------------------------------------------------------------- bypass grafts, one layer each (over heart_front())
SITE = dict(lima=(790, 60), rima=(296, 56), ao1=(404, 344), ao2=(452, 300), ao3=(470, 368))
"""SITE: where grafts begin on heart_front(): the two mammary origins under the subclavian arteries and three places for proximal
anastomoses on the front of the ascending aorta (ao1 on its right side, for grafts to the right coronary system; ao2, ao3 for the left)."""
def _g(name):
    lad52, lad38, lad60 = at(COR["lad"], .52), at(COR["lad"], .38), at(COR["lad"], .6)
    G = {
        "lima":     dict(kind="art", w=11, parts=[("t", "M790 60 C814 170 842 300 822 420 C806 516 742 590 707 671")], to=[("lad", .52)]),
        "lima-seq": dict(kind="art", w=11, parts=[("t", "M790 60 C814 170 842 300 826 410 C814 470 780 520 744 548 C716 572 708 640 713 708")], to=[("d1", .3), ("lad", .6)]),
        "rima-rca": dict(kind="art", w=11, parts=[("t", "M296 56 C262 150 196 300 190 440 C186 540 212 620 244 687")], to=[("rca", .75)]),
        "rima-lad": dict(kind="art", w=11, parts=[("t", "M296 56 C330 170 420 260 520 330 C610 392 680 500 697 605")], to=[("lad", .38)]),
        "rima-om":  dict(kind="art", w=11, parts=[("t", "M296 56 C312 130 330 200 346 262"), ("g", "M346 262 C440 300 560 330 676 366"), ("t", "M676 366 C760 380 836 470 842 612")], to=[("om1", .45)]),
        "y-om":     dict(kind="art", w=10, parts=[("t", "M828 366 C856 430 866 540 843 629")], to=[("om1", .5)], src="y"),
        "ao-om":    dict(kind="ven", w=15, parts=[("t", "M452 300 C540 250 700 270 790 360 C850 420 862 540 843 629")], to=[("om1", .5)], src="ao2"),
        "ao-rca":   dict(kind="ven", w=15, parts=[("t", "M404 344 C330 380 230 470 208 580 C200 630 214 676 237 707")], to=[("rca", .8)], src="ao1"),
        "ao-pda":   dict(kind="ven", w=15, parts=[("t", "M404 344 C320 380 200 480 186 600 C178 680 190 740 226 776"), ("g", "M226 776 C300 830 400 838 496 831")], to=[("pda", .3)], src="ao1"),
        "ao-seq":   dict(kind="ven", w=15, parts=[("t", "M470 368 C560 330 690 330 740 420 C770 474 770 540 783 589 C796 630 826 640 842 663")], to=[("d1", .5), ("om1", .6)], src="ao3"),
    }
    return G[name]
GRAFTS = ("lima", "lima-seq", "rima-rca", "rima-lad", "rima-om", "y-om", "ao-om", "ao-rca", "ao-pda", "ao-seq")
def graft_d(name):
    """The whole course of a graft as one path, from its source to its last anastomosis."""
    return join(*[d for _, d in _g(name)["parts"]])
def graft(name, kind=None, ident=None):
    """One bypass graft as a layer over heart_front(); a film draws it with drw("#<ident> path") (ident defaults to "g-<name>").
    name: "lima" (left internal mammary artery in situ, from the left subclavian artery to the mid LAD); "lima-seq" (the same, sewn side
    to side to the first diagonal on its way to the LAD); "rima-rca" (right internal mammary in situ to the right coronary artery);
    "rima-lad" (right mammary across the front of the aorta to the LAD); "rima-om" (right mammary through the transverse sinus, dashed
    behind the great arteries, to the obtuse marginal); "y-om" (a radial artery sewn to the side of the left mammary as a Y or T graft,
    to the obtuse marginal: use it with "lima"); "ao-om", "ao-rca", "ao-pda" (from the ascending aorta to the obtuse marginal, to the
    distal right coronary, round the acute margin to the posterior descending artery, dashed where it is behind the heart); "ao-seq"
    (a sequential graft from the aorta: side to side to the first diagonal, end to side to the obtuse marginal).
    kind: "ven" (saphenous vein, blue; default for the "ao-" grafts) or "art" (an arterial graft, red: a radial artery from the aorta).
    Ids: #<ident> (the conduit) #<ident>-a (its distal anastomosis; #<ident>-a1 the side-to-side one of a sequential graft)
    #<ident>-p (the proximal anastomosis on the aorta or on the mammary).
    Flow paths: #f-<ident> (down the graft) #f-<ident>-on (from the anastomosis on down the grafted artery)
    #f-<ident>-nat (the artery's own flow from its origin to the anastomosis: with #f-<ident> it shows competitive flow)."""
    G = _g(name); kind = kind or G["kind"]; ident = ident or "g-" + name; li, ba, dk, ol, lu = PAL[kind]; w = G["w"] if kind == G["kind"] else 11
    o = f'<g id="{ident}">' + "".join(tube(d, w, kind, cap="round") if t == "t" else ghost(d, w, kind=kind) for t, d in G["parts"]) + '</g>'
    def hood(i, x, y, a, k=1.0):
        return (f'<g id="{i}" transform="rotate({a:.0f} {x:.0f} {y:.0f})"><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{w * 1.05 * k:.1f}" ry="{w * .66 * k:.1f}" fill="{ba}" stroke="{ol}" stroke-width="2.4"/>'
                f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{w * 1.05 * k - 3.2:.1f}" ry="{w * .66 * k - 3.2:.1f}" fill="none" stroke="#25282D" stroke-width="1.5" stroke-dasharray="1.5 3.5" opacity=".8"/>'
                f'<path d="M{x - w * .5 * k:.0f} {y:.0f} L{x + w * .5 * k:.0f} {y:.0f}" stroke="{lu}" stroke-width="2.2" stroke-linecap="round"/></g>')
    d0 = G["parts"][0][1]; x0, y0, a0 = at(d0, 0)
    if G.get("src"): o += hood(ident + "-p", x0, y0, a0 + 90, .92)
    for j, (art, f) in enumerate(G["to"]):
        x, y, a = at(_path(art), f); last = j == len(G["to"]) - 1
        o += hood(ident + ("-a" if last else "-a1"), x, y, a, 1.0 if last else .85)
    art, f = G["to"][-1]; nat = _path(art)
    pre = {"lad": GHOST["lm"], "cx": GHOST["lm"], "om1": join(GHOST["lm"], piece(COR["cx"], 0, .625)), "d1": join(GHOST["lm"], piece(COR["lad"], 0, .145)), "pda": join(COR["rca"], GHOST["rcad"])}.get(art)
    n = piece(nat, 0, f); n = join(pre, n) if pre else n
    return o + flowp("f-" + ident, graft_d(name)) + flowp("f-" + ident + "-on", piece(nat, f, 1)) + flowp("f-" + ident + "-nat", n)

# ================================================================ a coronary artery cut lengthwise (blood runs left to right)
AL_STATES = dict(normal={}, plaque=dict(tu=40, tl=62, core=.7), tight=dict(tu=78, tl=106, core=1), rupture=dict(tu=78, tl=106, core=1, th=34),
                 occluded=dict(tu=78, tl=106, core=1, th=50), stent=dict(tu=12, tl=14, core=.12), restenosis=dict(tu=12, tl=14, core=.12, nu=52, nl=64),
                 scad=dict(hem=150), aneurysm=dict(bulge=104), spasm=dict(bulge=-86))
def _ell(cx, cy, rx, ry):
    k = .5523; f = lambda *v: " ".join(f"{x:.0f}" for x in v)
    return (f"M{f(cx + rx, cy)} C{f(cx + rx, cy - k * ry, cx + k * rx, cy - ry, cx, cy - ry)} C{f(cx - k * rx, cy - ry, cx - rx, cy - k * ry, cx - rx, cy)}"
            f" C{f(cx - rx, cy + k * ry, cx - k * rx, cy + ry, cx, cy + ry)} C{f(cx + k * rx, cy + ry, cx + rx, cy + k * ry, cx + rx, cy)} Z")
def along_d(state="normal"):
    """Path data of every part of artery_long() in one state (a name of AL_STATES): keys wu wl (walls) lum pu pl (plaques) core th
    (thrombus) hem flap nu nl (tissue grown inside a stent). All states have the same commands."""
    P = dict(tu=0, tl=0, core=0, th=0, hem=0, bulge=0, nu=0, nl=0); P.update(AL_STATES[state] if isinstance(state, str) else state)
    tu, tl, b, h, t = P["tu"], P["tl"], P["bulge"], P["th"], P["hem"]; yc = 414 - tl; k = 1 if h else 0; top = lambda q: f"{yc + 6 - (h * q + 6) * k:.0f}"
    wu = f"M60 168 C250 168 330 {168 - b} 500 {168 - b} C670 {168 - b} 750 168 940 168"
    wl = f"M60 432 C250 432 330 {432 + b} 500 {432 + b} C670 {432 + b} 750 432 940 432"
    return dict(wu=wu, wl=wl, lum=wu + f" L940 432 C750 432 670 {432 + b} 500 {432 + b} C330 {432 + b} 250 432 60 432 Z",
                pu=f"M290 186 C380 186 410 {186 + tu} 500 {186 + tu} C590 {186 + tu} 620 186 710 186 Z",
                pl=f"M290 414 C380 414 410 {414 - tl} 500 {414 - tl} C590 {414 - tl} 620 414 710 414 Z",
                core=_ell(500, 414 - tl * .44, 118 * P["core"] * min(1, tl / 60), tl * .25 * P["core"]),
                th=f"M452 {yc + 8} C452 {top(.9)} 496 {top(1)} 530 {top(1)} C574 {top(1)} 610 {top(.8)} 664 {top(.1)} C620 {yc + 14} 560 {yc + 10} 452 {yc + 8} Z",
                hem=f"M230 186 C340 186 380 {186 + t} 500 {186 + t} C620 {186 + t} 660 186 770 186 Z",
                flap=f"M230 186 C340 186 380 {186 + t} 500 {186 + t} C620 {186 + t} 660 186 770 186",
                nu=f"M300 204 C360 204 420 {204 + P['nu']} 500 {204 + P['nu']} C580 {204 + P['nu']} 640 204 700 204 Z",
                nl=f"M300 396 C360 396 420 {396 - P['nl']} 500 {396 - P['nl']} C580 {396 - P['nl']} 640 396 700 396 Z")
_AL_ON = dict(pu="tu", pl="tu", core="tu", tear="th", th="th", hem="hem", flap="hem", stent="st", mesh="st", nu="nu", nl="nu")
def _al_on(state):
    S = AL_STATES[state]; st = state in ("stent", "restenosis")
    return {k for k, q in _AL_ON.items() if (st if q == "st" else S.get(q, 0))}
def along_to(state, ident="al"):
    """What a film changes to take artery_long() to another state: a list of (selector, path data). Use
    [to(sel, attr={"d": d}, dur=1.2) for sel, d in along_to("tight")], and first show the parts the new state needs: along_vis()."""
    D = along_d(state); grp = ("wu", "wl", "flap")
    return [(f"#{ident}-{k}" + (" path" if k in grp else ""), d) for k, d in D.items()]
def along_vis(state, ident="al"):
    """The parts of artery_long() that a state shows and those it does not, as two selectors: (to show, to hide)."""
    on = _al_on(state); sel = lambda ks: ", ".join(f"#{ident}-{k}" for k in sorted(ks))
    return sel(on), sel(set(_AL_ON) - on)
def artery_long(state="normal", ident="al", wire=False):
    """A coronary artery cut lengthwise; blood runs from left to right. viewBox "0 100 1000 400" (the artery lies in x 60-940, y 130-470;
    an aneurysm reaches y 30-570: use "0 20 1000 560").
    state (AL_STATES): "normal", "plaque", "tight", "rupture" (the cap torn, thrombus on it), "occluded" (thrombus fills the lumen), "stent"
    (the plaque pressed flat under a stent), "restenosis" (new tissue grown inside the stent), "scad" (spontaneous dissection: blood in the
    wall squeezes the true lumen; no plaque), "aneurysm", "spasm" (the wall drawn in, no plaque).
    To animate from one state to another: show the parts the new state needs (along_vis(state) gives the selectors to show and to hide),
    then morph every part with along_to(state).
    Ids: #<ident>-wu #<ident>-wl (upper and lower wall: adventitia, media, intima; morph "#<ident>-wu path") #<ident>-lum (blood)
    #<ident>-pu #<ident>-pl (upper and lower plaque, with their fibrous caps) #<ident>-core (lipid core) #<ident>-tear (the torn cap)
    #<ident>-th (thrombus) #<ident>-hem (blood in the wall) #<ident>-flap (the inner layers pushed in) #<ident>-stent (struts)
    #<ident>-mesh #<ident>-nu #<ident>-nl (tissue inside the stent) and, with wire=True, #<ident>-wire and #<ident>-sensor (move it with x).
    Parts a state does not use are in the drawing but hidden.
    Flow paths: #f-<ident> (the stream through the narrowest point) #f-<ident>-in (from the left up to the lesion: blood that stops)
    #f-<ident>-hem (into the wall, for a dissection)."""
    D = along_d(state); S = AL_STATES[state]; ar, ti, go, st, mu = PAL["art"], PAL["tis"], PAL["gold"], PAL["steel"], PAL["mus"]; L = 'fill="none" stroke-linecap="butt"'
    on = _al_on(state); hid = lambda k: "" if k in on else ' opacity="0"'
    def wall(k, s):
        d = D[k]
        return (f'<g id="{ident}-{k}"><path d="{d}" {L} stroke="{ti[3]}" stroke-width="22" transform="translate(0 {-20 * s})"/><path d="{d}" {L} stroke="{ti[1]}" stroke-width="17" transform="translate(0 {-20 * s})"/>'
                f'<path d="{d}" {L} stroke="{ar[3]}" stroke-width="38"/><path d="{d}" {L} stroke="{ar[1]}" stroke-width="32"/><path d="{d}" {L} stroke="{ar[0]}" stroke-width="9" opacity=".7" transform="translate(0 -6)"/>'
                f'<path d="{d}" {L} stroke="#8C7A46" stroke-width="8" transform="translate(0 {17 * s})"/><path d="{d}" {L} stroke="#F4E9D2" stroke-width="5" transform="translate(0 {17 * s})"/></g>')
    o = f'<path id="{ident}-lum" d="{D["lum"]}" fill="{RED}"/>' + wall("wu", 1) + wall("wl", -1)
    o += f'<path id="{ident}-hem" d="{D["hem"]}" fill="{ar[2]}" stroke="{ar[4]}" stroke-width="3"{hid("hem")}/>'
    o += f'<g id="{ident}-flap"{hid("flap")}><path d="{D["flap"]}" fill="none" stroke="#8C7A46" stroke-width="13" stroke-linecap="round"/><path d="{D["flap"]}" fill="none" stroke="#F4E9D2" stroke-width="8" stroke-linecap="round"/></g>'
    pq = lambda k: f'<path id="{ident}-{k}" d="{D[k]}" fill="{PAL["fat"][1]}" stroke="{go[3]}" stroke-width="6" stroke-linejoin="round"{hid(k)}/>'
    o += pq("pu") + pq("pl") + f'<path id="{ident}-core" d="{D["core"]}" fill="{PAL["fat"][0]}" stroke="{go[2]}" stroke-width="2.5" stroke-dasharray="3 6"{hid("core")}/>'
    zz = "M304 206 " + " ".join(f"L{304 + 28 * i} {394 if i % 2 else 206}" for i in range(1, 15)) + " M304 394 " + " ".join(f"L{304 + 28 * i} {206 if i % 2 else 394}" for i in range(1, 15))
    sq = "".join(f'<rect x="{298 + 28 * i}" y="{y}" width="12" height="12" rx="3" fill="{st[1]}" stroke="{st[4]}" stroke-width="2.2"/>' for i in range(15) for y in (194, 394))
    ns = lambda k: f'<path id="{ident}-{k}" d="{D[k]}" fill="{mu[0]}" stroke="{mu[3]}" stroke-width="3" stroke-linejoin="round"{hid(k)}/>'
    o += f'<path id="{ident}-mesh" d="{zz}" fill="none" stroke="{st[3]}" stroke-width="2.4" stroke-linejoin="round" stroke-opacity=".55"{hid("mesh")}/>'
    o += ns("nu") + ns("nl") + f'<g id="{ident}-stent"{hid("stent")}>{sq}</g>'
    o += (f'<g id="{ident}-tear"{hid("tear")}><path d="M478 310 L522 308" stroke="{ar[4]}" stroke-width="7" stroke-linecap="round"/>'
          f'<path d="M480 312 C474 304 470 296 472 286 M520 310 C528 302 532 294 530 284" fill="none" stroke="{go[3]}" stroke-width="6" stroke-linecap="round"/></g>')
    o += f'<path id="{ident}-th" d="{D["th"]}" fill="{ar[3]}" stroke="{ar[4]}" stroke-width="3" stroke-linejoin="round"{hid("th")}/>'
    if wire:
        o += (f'<g id="{ident}-wire"><path d="M-10 288 L900 288" stroke="{st[4]}" stroke-width="6" stroke-linecap="round"/><path d="M-10 287 L900 287" stroke="{st[0]}" stroke-width="2.4" stroke-linecap="round"/></g>'
              f'<g id="{ident}-sensor"><rect x="800" y="281" width="34" height="14" rx="5" fill="#25282D"/><rect x="806" y="284" width="10" height="4" rx="2" fill="{st[0]}"/></g>')
    return o + flowp("f-" + ident, "M70 288 L930 288") + flowp("f-" + ident + "-in", "M70 300 C200 300 360 296 452 290") + flowp("f-" + ident + "-hem", "M150 240 C230 226 300 222 380 250 C440 270 520 300 600 270")

def ffr(state="tight", pa=1.0, pd=.7, ident="ff", labels=("Pa", "Pd")):
    """Fractional flow reserve: artery_long(state) with a guiding catheter at its mouth (#<ident>-guide; its tip reads the aortic pressure Pa)
    and a pressure wire across the lesion (#<ident>-wire; its sensor #<ident>-sensor reads the distal pressure Pd), and two gauges under
    them: #paf and #pdf (set them with atlas.gset(GA_Y, GA_H, fraction)); pa, pd: what they show at first. viewBox "0 100 1000 720".
    All ids of artery_long() with the prefix <ident>; flow #f-<ident>."""
    from atlas import gauge
    st = PAL["steel"]; lead = lambda x, x2: f'<path class="lead" d="M{x} 320 L{x2} {GA_Y - 8}" fill="none" stroke-dasharray="3 7"/>'
    o = artery_long(state, ident, wire=True)
    o += f'<g id="{ident}-guide">' + tube("M-10 288 L150 288", 46, "neu") + cut(150, 288, 46, 0, "neu") + '</g>'
    o += lead(150, 175) + lead(817, 795)
    return o + gauge("pa", 130, GA_Y, 90, GA_H, PAL["art"][1], labels[0], pa) + gauge("pd", 750, GA_Y, 90, GA_H, PAL["art"][2], labels[1], pd)
GA_Y, GA_H = 540, 220

AX = dict(normal=(400, 400, 224), plaque=(376, 368, 150), tight=(366, 356, 72), scad=(452, 456, 92), stent=(400, 400, 206), restenosis=(400, 400, 96))
"""AX: the lumen of artery_cross() in each state, as (cx, cy, r) for atlas.ring()."""
def artery_cross(state="normal", ident="ax"):
    """A coronary artery cut across. viewBox "60 60 680 680".
    Ids: #<ident>-adv (adventitia) #<ident>-med (media) #<ident>-pq (plaque: all that lies inside the media and is not lumen)
    #<ident>-hem (blood in the wall, for a dissection; hidden otherwise) #<ident>-lum (the lumen with its intima: morph it with
    atlas.ring(*AX[state])) #<ident>-th (thrombus in the lumen; hidden unless state is "rupture" or "occluded": morph it with ring)
    #<ident>-stent (a ring of struts; hidden unless state is "stent" or "restenosis").
    state: "normal", "plaque" (eccentric), "tight", "rupture", "occluded", "scad", "stent", "restenosis"."""
    ar, go, st = PAL["art"], PAL["gold"], PAL["steel"]; base = "tight" if state in ("rupture", "occluded") else state; cx, cy, r = AX[base]
    hid = lambda on: "" if on else ' opacity="0"'
    o = cel(ring(400, 400, 304), "tissue", ident + "-adv")
    o += f'<g id="{ident}-med"><path d="{ring(400, 400, 270)}" fill="{ar[1]}" stroke="{ar[3]}" stroke-width="3.5"/><path d="{ring(400, 400, 270)}" fill="url(#hatch)" opacity=".4"/></g>'
    o += f'<path id="{ident}-pq" d="{ring(400, 400, 230)}" fill="{PAL["fat"][1]}" stroke="{go[3]}" stroke-width="4"/>'
    if base in ("plaque", "tight"): o += f'<path d="{_ell(446, 462, 96 if base == "tight" else 70, 60 if base == "tight" else 40)}" transform="rotate(-42 446 462)" fill="{PAL["fat"][0]}" stroke="{go[2]}" stroke-width="2.5" stroke-dasharray="3 6"/>'
    o += f'<path id="{ident}-hem" d="{ring(400, 400, 228)}" fill="{ar[2]}" stroke="{ar[4]}" stroke-width="3"{hid(state == "scad")}/>'
    stn = state in ("stent", "restenosis")
    if stn: o += f'<path d="{ring(400, 400, 212)}" fill="{PAL["mus"][0]}" stroke="{PAL["mus"][3]}" stroke-width="3"/>'
    o += f'<path id="{ident}-lum" d="{ring(cx, cy, r)}" fill="{RED}" stroke="#F4E9D2" stroke-width="7"/><path d="{ring(cx, cy, r)}" fill="none" stroke="#8C7A46" stroke-width="1.6" opacity="0"/>'
    o += f'<g id="{ident}-stent"{hid(stn)}>' + "".join(f'<rect x="{400 + 210 * math.cos(math.radians(a)) - 8:.0f}" y="{400 + 210 * math.sin(math.radians(a)) - 8:.0f}" width="16" height="16" rx="4" fill="{st[1]}" stroke="{st[4]}" stroke-width="2.4"/>' for a in range(0, 360, 20)) + '</g>'
    th = state in ("rupture", "occluded")
    o += f'<path id="{ident}-th" d="{ring(cx + (10 if state == "rupture" else 0), cy + (12 if state == "rupture" else 0), 50 if state == "rupture" else 70 if th else 4)}" fill="{ar[3]}" stroke="{ar[4]}" stroke-width="3"{hid(th)}/>'
    return o

# ================================================================ the arterial roots from above (coronary origins and their anomalies)
RT_A, RT_P = (420, 470, 170), (669, 302, 140)      # centre and radius of the aortic and of the pulmonary root
def _tre(th, c=RT_A, phi=None):
    """A point on the wall of a root (a trefoil) at the angle th (degrees; 0 = towards the picture's right, -90 = up)."""
    cx, cy, r = c; mids = (-90, 30, 150) if phi is None else phi; m = min(mids, key=lambda q: abs((th - q + 180) % 360 - 180)); a = math.radians(th - m)
    rho = .285 * r * math.cos(a) + math.sqrt((.74 * r) ** 2 - (.285 * r * math.sin(a)) ** 2)
    return cx + rho * math.cos(math.radians(th)), cy + rho * math.sin(math.radians(th))
def _arc(t0, t1, n=8, inward=0.0):
    P = []
    for i in range(n + 1):
        t = t0 + (t1 - t0) * i / n; x, y = _tre(t); k = inward / math.hypot(x - RT_A[0], y - RT_A[1]); P.append((x - (x - RT_A[0]) * k, y - (y - RT_A[1]) * k))
    return f"M{P[0][0]:.1f} {P[0][1]:.1f}" + _smooth(P, 1)
ROOT = dict(
    rca="M392 312 C380 250 320 216 250 222 C180 228 120 280 100 360", lm="M572 524 C620 540 680 540 730 520",
    lad="M730 520 C790 500 840 420 850 320 C856 240 840 160 810 90", cx="M730 520 C790 540 840 600 860 700",
    rca_a="M456 300 C450 250 380 212 300 216 C210 220 130 270 100 360",        # the right coronary beyond its course in the wall (from the left sinus)
    lm_a="M588 498 C640 496 690 506 730 520",                                  # the left main beyond its course in the wall (from the right sinus)
    lm_pa="M692 436 C700 470 712 500 730 520",                                 # the left main arising from the pulmonary trunk (ALCAPA)
    coll_a="M300 216 C350 110 540 40 690 66 C750 78 800 110 830 146", coll_p="M100 360 C90 560 240 740 480 760 C640 772 780 750 860 700")
ROOT_IM = dict(arca=dict(slit=ribbon(_arc(-12, -79), 7, None, 8), open=ribbon(_arc(-12, -79, inward=9), 26, None, 8)),
               alca=dict(slit=ribbon(_arc(-48, 9), 7, None, 8), open=ribbon(_arc(-48, 9, inward=9), 26, None, 8)))
"""ROOT_IM[kind]["slit" | "open"]: the course inside the aortic wall, before and after unroofing (morph #im between them)."""
ROOT_PT = dict(ao=(420, 470), pt=(669, 302), rcs=(420, 372), lcs=(496, 520), ncs=(344, 520), o_rca=(390, 322), o_lca=(563, 522), bif=(730, 520),
               between=(560, 372), rca=(250, 222), lm=(650, 536), lad=(850, 320), cx=(836, 610), front=(500, 40), back=(500, 770))
BTN_SHIFT = (-120, 88)      # how far the button of the left coronary moves from the pulmonary trunk to the aorta (ALCAPA repair)
def roots(kind="normal", unroofed=False, repaired=False, ident=""):
    """The aortic and pulmonary roots cut across just above their valves, with the origins of the coronary arteries, laid out as on a CT
    slice or a short-axis echo (as atlas.root_top()): ANTERIOR IS UP, THE PATIENT'S LEFT IS ON THE PICTURE'S RIGHT. The aortic root
    (#rt, cusps #rtc) is in the middle: right coronary sinus in front, left coronary sinus behind on the right, non-coronary sinus behind on
    the left; the pulmonary root (#pv, cusps #pvc) lies in front of it and to the left (upper right of the picture). viewBox "40 0 920 800".
    Always: #base (the base of the heart, a pale plate) #rca #lm #lad #cx (morph "#lm path") #bif (invisible: the bifurcation)
    and the flows #f-rca #f-lm #f-lad #f-cx (from the aorta outwards).
    kind="normal": ostia #o-rca (right sinus) and #o-lca (left sinus).
    kind="arca": the right coronary artery arises from the LEFT sinus by a slit (#o-slit) and runs inside the aortic wall (#im), between
    the aorta and the pulmonary trunk, before it leaves towards the right. kind="alca": the left coronary arises from the RIGHT sinus
    and runs in the wall the other way. unroofed=True (or morph #im to ROOT_IM[kind]["open"], hide #o-slit, show #neo): the wall between
    that course and the aortic lumen is opened, so the mouth (#neo, tacked with stitches) is wide and lies in the proper sinus.
    #squeeze: two arrows' worth of invisible paths #f-sq1 #f-sq2 from each great artery towards the course in the wall.
    kind="alcapa": the left coronary arises from the pulmonary trunk (#o-pa); the right coronary is large; collaterals #coll (#coll-a round
    the front, #coll-p round the back) carry blood from it to the left system and on into the pulmonary trunk: flows #f-steal-a and
    #f-steal-p (aorta, right coronary, collateral, left coronary backwards, pulmonary trunk). repaired=True (or morph "#lm path" from
    ROOT["lm_pa"] to ROOT["lm"], move #lm-btn by BTN_SHIFT, show #pt-patch, hide #coll): the artery with its button (#lm-btn) re-implanted
    into the aorta. Points for labels: ROOT_PT."""
    from atlas import root_top
    ax, ay, ar_ = RT_A; px, py, pr = RT_P; A = PAL["art"]
    o = vol("M96 430 C80 250 250 70 520 60 C770 52 930 220 930 440 C930 640 770 770 520 770 C290 770 110 630 96 430 Z", "tis", "base", lx=.35, ly=.25)
    ost = lambda i, th, c=RT_A, k=.88, rx=15, ry=11: (lambda x, y: f'<ellipse id="{i}" cx="{x:.0f}" cy="{y:.0f}" rx="{rx}" ry="{ry}" transform="rotate({th + 90:.0f} {x:.0f} {y:.0f})" fill="{A[4]}" stroke="{A[3]}" stroke-width="3"/>')(
        c[0] + (_tre(th, c)[0] - c[0]) * k if c is RT_A else c[0] + c[2] * .86 * math.cos(math.radians(th)), c[1] + (_tre(th, c)[1] - c[1]) * k if c is RT_A else c[1] + c[2] * .86 * math.sin(math.radians(th)))
    rca = ROOT["rca_a"] if kind == "arca" else ROOT["rca"]; lm = ROOT["lm_a"] if kind == "alca" else ROOT["lm_pa"] if kind == "alcapa" and not repaired else ROOT["lm"]
    F = dict(rca=rca, lm=lm, lad=ROOT["lad"], cx=ROOT["cx"])
    if kind == "alcapa":
        o += '<g id="coll"' + (' opacity="0"' if repaired else '') + '>' + artery(ROOT["coll_a"], 7, "art", "coll-a") + artery(ROOT["coll_p"], 7, "art", "coll-p") + '</g>'
        fa = 0.2
        F["steal-a"] = join(piece(rca, 0, .3), ROOT["coll_a"], rev(piece(ROOT["lad"], 0, .82)), rev(ROOT["lm_pa"]), "M692 436 C684 400 676 350 669 302")
        F["steal-p"] = join(rca, ROOT["coll_p"], rev(ROOT["cx"]), rev(ROOT["lm_pa"]), "M692 436 C684 400 676 350 669 302")
    o += artery(rca, 30 if kind == "alcapa" else 22, "art", "rca") + artery(ROOT["lad"], 20, "art", "lad") + artery(ROOT["cx"], 20, "art", "cx") + artery(lm, 26, "art", "lm")
    o += f'<g transform="rotate(56 {px} {py})">' + root_top(px, py, pr, "ven", "pv", cor=False) + '</g>' + root_top(ax, ay, ar_, "art", "rt", cor=False)
    if kind in ("arca", "alca"):
        th0 = -12 if kind == "arca" else -48; th1 = -79 if kind == "arca" else 9; V = ROOT_IM[kind]
        o += f'<path id="im" d="{V["open" if unroofed else "slit"]}" fill="{A[1]}" stroke="{A[4]}" stroke-width="2.6" stroke-linejoin="round"/>'
        o += f'<g id="o-slit"{" opacity=\'0\'" if unroofed else ""}>'.replace("'", '"') + ost("", th0, k=.925, rx=17, ry=4.5).replace(' id=""', '') + '</g>'
        o += f'<path id="neo" d="{_arc(th0, th1, inward=22)}" fill="none" stroke="#25282D" stroke-width="3.4" stroke-dasharray="3 8" stroke-linecap="round"{"" if unroofed else " opacity=\'0\'"}/>'.replace("'", '"')
        o += ost("o-rca", -100) if kind == "alca" else ost("o-lca", 20)
        o += flowp("f-sq1", "M470 420 C500 400 520 384 540 366") + flowp("f-sq2", "M640 330 C614 344 590 356 566 372")
    else:
        o += ost("o-rca", -100)
        if kind == "alcapa":
            o += ost("o-pa", 80, RT_P) if not repaired else ""
            bx, by = (572, 524) if repaired else (692, 436)
            o += f'<path id="pt-patch" d="M664 436 C680 446 704 444 718 430" fill="none" stroke="#FBF9F4" stroke-width="12" stroke-linecap="round"{"" if repaired else " opacity=\'0\'"}/>'.replace("'", '"')
            o += f'<g id="lm-btn"><circle cx="{bx}" cy="{by}" r="21" fill="{PAL["ven"][0]}" stroke="{PAL["ven"][3]}" stroke-width="3"/><circle cx="{bx}" cy="{by}" r="15.5" fill="none" stroke="#25282D" stroke-width="2.4" stroke-dasharray="2.5 5"/><circle cx="{bx}" cy="{by}" r="8" fill="{A[4]}"/></g>'
        else: o += ost("o-lca", 20)
    o += '<circle id="bif" cx="730" cy="520" r="22" fill="none" stroke="none"/>'
    return o + "".join(flowp("f-" + k, d) for k, d in F.items())

BACK = {}; BW = {}




def sew(name, cue=None, ident=None, dur=1.2, until=None, at=None, blood=True, r=7, note=None):
    """The film's steps that sew one graft of graft() in: its mouth on the aorta appears, the conduit is drawn from its source, the
    distal anastomosis appears, and blood runs down it until the cue `until` (or the scene's end). What they show starts hidden."""
    from sb import drw, show, flow
    i = ident or "g-" + name; k = {} if at is None else {"at": at}
    st = [drw(f"#{i} path", cue, dur=dur, **k)]
    if name.startswith(("ao-", "y-")): st.append(show(f"#{i}-p", pop=True))
    if name.endswith("-seq"): st.append(show(f"#{i}-a1", at=dur * .6, pop=True))
    st.append(show(f"#{i}-a", at=dur * .9, pop=True))
    if blood: st.append(flow(f"#f-{i}", at=dur, color="#D9584A", r=r, **({"until": until} if until else {})))
    if note: st[0]["note"] = note
    return st


def ischemia(name, f0=.3, ident=None, w=120, o=.36):
    """The territory of the artery `name` beyond fraction f0 gone dusky, without blood: a soft grey-blue band along it on
    heart_front(). #<ident> (default "isc-<name>"): show it when the artery blocks, hide it when flow returns."""
    return f'<g id="{ident or "isc-" + name}">{soft(piece(COR[name], f0, 1), w, "#3A416E", o)}</g>'

def along_go(frm, state, cue=None, ident="al", dur=1.2):
    """The film's steps that take artery_long(frm) to another state: new parts appear, those no longer needed go, every part morphs."""
    from sb import show, hide, to
    a, b = set(_al_on(frm)), set(_al_on(state)); sel = lambda ks: ", ".join(f"#{ident}-{k}" for k in sorted(ks)); st = []
    if b - a: st.append(show(sel(b - a), cue, dur=.5))
    if a - b: st.append(hide(sel(a - b), None if st else cue, dur=.4))
    for s_, d in along_to(state, ident): st.append(to(s_, None if st else cue, attr={"d": d}, dur=dur))
    return st

def pivsd():
    """A rupture of the ventricular septum after an infarction, to lay over atlas.heart(): #vsd (the ragged hole) and the flow path
    #f-vsd (from the left ventricle through it into the right)."""
    return (f'<g id="vsd"><path d="M452 668 C470 660 500 664 516 672 L512 726 C494 734 468 732 450 724 Z" fill="{MIX}" stroke="{PAL["art"][4]}" stroke-width="3" stroke-linejoin="round" stroke-dasharray="7 4"/></g>'
            + flowp("f-vsd", "M640 640 C580 672 530 694 484 698 C440 702 400 690 366 664"))

SHEET = [
    ("heart_front()", lambda: heart_front(), "0 0 1000 950"),
    ("heart_front(dom='left')", lambda: heart_front("left"), "0 0 1000 950"),
    ("arterial grafts + stenoses", lambda: heart_front() + stenosis("lad", .2, "tight") + stenosis("rca", .3, "occluded") + beyond("rca", .3) + stenosis("cx", .3, "moderate")
     + graft("lima") + graft("y-om") + graft("rima-rca"), "0 0 1000 950"),
    ("vein grafts, sequential, stent", lambda: heart_front() + stenosis("lm", .5, "tight") + stent("rca", .55) + graft("lima-seq") + graft("ao-seq") + graft("ao-pda"), "0 0 1000 950"),
    ("artery_long: plaque / tight / rupture", lambda: artery_long("plaque") + f'<g transform="translate(0 420)">{artery_long("tight", "b")}</g><g transform="translate(0 840)">{artery_long("rupture", "c")}</g>', "0 100 1000 1240"),
    ("artery_long: stent / restenosis / scad", lambda: artery_long("stent") + f'<g transform="translate(0 420)">{artery_long("restenosis", "b")}</g><g transform="translate(0 840)">{artery_long("scad", "c")}</g>', "0 100 1000 1240"),
    ("artery_long('aneurysm')", lambda: artery_long("aneurysm"), "0 20 1000 560"),
    ("ffr()", lambda: ffr(), "0 100 1000 720"),
    ("artery_cross: normal / tight", lambda: artery_cross() + f'<g transform="translate(700 0)">{artery_cross("tight", "b")}</g>', "60 60 1380 680"),
    ("artery_cross: scad / restenosis", lambda: artery_cross("scad") + f'<g transform="translate(700 0)">{artery_cross("restenosis", "b")}</g>', "60 60 1380 680"),
    ("roots()", lambda: roots(), "40 0 920 800"),
    ("roots('arca'): slit, in the wall", lambda: roots("arca"), "40 0 920 800"),
    ("roots('arca', unroofed=True)", lambda: roots("arca", unroofed=True), "40 0 920 800"),
    ("roots('alca')", lambda: roots("alca"), "40 0 920 800"),
    ("roots('alcapa')", lambda: roots("alcapa"), "40 0 920 800"),
    ("roots('alcapa', repaired=True)", lambda: roots("alcapa", repaired=True), "40 0 920 800"),
    ("rima-lad, rima-om, radial ao-pda", lambda: heart_front() + graft("rima-om") + graft("rima-lad") + graft("ao-pda", "art") + graft("ao-rca"), "0 0 1000 950"),
]
