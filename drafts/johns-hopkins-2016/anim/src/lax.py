"""lax: the left heart cut along its long axis: the left atrium above, the left ventricle below with its apex down, the aorta leaving
up and to the left, the septum and a rim of right ventricle on the left. The mitral and the aortic valve can be put into every state
a film needs, and the whole heart beats (lax_beat). viewBox "150 20 810 950"."""
import math
from atlas import *
circle_d = ring          # atlas.ring: the path of a circle (lax() has a parameter called ring)

A_H, AV_L, AV_R, C0 = (482, 412), (372, 408), (478, 410), (560, 600)
LVS = {  # o: outer wall; c: cavity; ph: posterior mitral hinge; k: how far the cavity shrinks in systole; pm: papillary heads; b: their feet
    "normal": dict(o=[(300, 400), (270, 570), (350, 810), (500, 900), (660, 830), (836, 650), (832, 440)], c=[(372, 560), (430, 760), (505, 838), (600, 780), (760, 620)],
                   ph=(762, 446), k=.84, pm=[(524, 668), (676, 634)], b=[((428, 752), (484, 812)), ((708, 690), (664, 770))]),
    "dilated": dict(o=[(292, 400), (232, 590), (330, 850), (500, 936), (690, 860), (884, 660), (868, 446)], c=[(352, 580), (410, 800), (505, 880), (630, 810), (808, 640)],
                    ph=(800, 452), k=.95, pm=[(500, 716), (716, 684)], b=[((404, 790), (458, 852)), ((748, 724), (702, 806))]),
    "hcm": dict(o=[(296, 400), (256, 570), (346, 812), (500, 900), (660, 830), (836, 650), (832, 440)], c=[(462, 496), (452, 760), (505, 838), (600, 780), (752, 620)],
                ph=(762, 446), k=.78, pm=[(534, 662), (672, 632)], b=[((440, 752), (492, 812)), ((704, 690), (660, 770))]),
    "lvh": dict(o=[(296, 400), (262, 570), (346, 812), (500, 902), (662, 832), (840, 650), (834, 440)], c=[(392, 560), (452, 750), (505, 820), (590, 772), (742, 620)],
                ph=(762, 446), k=.8, pm=[(528, 662), (670, 630)], b=[((436, 740), (484, 798)), ((696, 684), (650, 760))]),
    "small": dict(o=[(300, 400), (270, 570), (350, 810), (500, 900), (660, 830), (836, 650), (832, 440)], c=[(392, 556), (450, 744), (505, 812), (588, 762), (738, 618)],
                  ph=(762, 446), k=.74, pm=[(528, 660), (668, 630)], b=[((440, 736), (488, 790)), ((694, 682), (650, 756))]),
    "dysk": dict(o=[(300, 400), (270, 570), (350, 810), (500, 900), (660, 830), (836, 650), (832, 440)], c=[(372, 560), (430, 760), (505, 838), (604, 782), (774, 622)],
                 ph=(770, 448), k=.86, pm=[(524, 668), (694, 654)], b=[((428, 752), (484, 812)), ((724, 696), (682, 776))])}
RING_PH = (716, 440)        # where an annuloplasty ring holds the posterior annulus
CLOSED_A, CLOSED_P = [(548, 438), (620, 468), (656, 500), (660, 540)], [(736, 462), (700, 484), (672, 500), (668, 540)]
MVS = {  # anterior and posterior leaflet: two control points, the knee (where they meet) and the free edge
    "open": (([(502, 470), (524, 540), (540, 596), (546, 650)]), [(756, 486), (744, 520), (734, 548), (730, 574)]),
    "closed": (CLOSED_A, CLOSED_P),
    "tethered": ([(548, 460), (606, 520), (642, 556), (646, 592)], [(746, 486), (718, 530), (684, 560), (680, 592)]),
    "prolapse": (CLOSED_A, [(744, 410), (706, 398), (672, 424), (654, 456)]),
    "flail": (CLOSED_A, [(752, 396), (724, 352), (692, 334), (668, 312)]),
    "rupture": (CLOSED_A, [(752, 396), (724, 352), (692, 334), (668, 312)]),
    "flail-a": ([(524, 384), (566, 346), (600, 326), (628, 304)], CLOSED_P),
    "sam": ([(528, 452), (556, 492), (512, 526), (430, 548)], [(736, 462), (690, 488), (640, 506), (596, 528)]),
    "restricted": ([(516, 490), (566, 548), (600, 566), (608, 592)], [(752, 494), (722, 540), (676, 562), (660, 590)]),
    "dilated": ([(548, 436), (600, 452), (628, 462), (646, 470)], [(740, 458), (716, 464), (700, 468), (688, 472)]),
    "spared": ([(486, 426), (490, 440), (494, 452), (498, 464)], [(760, 470), (756, 494), (750, 516), (744, 536)]),
    "barlow": ([(536, 394), (598, 380), (638, 410), (650, 452)], [(748, 404), (712, 388), (682, 414), (664, 454)])}
AVS = {"closed": ("C382 392 404 384 424 392", "C468 394 446 386 426 392"), "open": ("C374 380 378 350 384 328", "C474 382 468 352 462 330"),
       "stenosis": ("C384 380 400 362 412 350", "C466 382 450 362 438 352"), "leak": ("C380 396 396 392 408 398", "C470 398 454 394 442 400")}
AVS.update({"caught": (AVS["closed"][0], "C474 400 468 392 462 388"), "caught-open": (AVS["open"][0], "C474 400 468 392 462 388")})      # a cusp held by a stitch
LAS = {"normal": "C478 300 508 150 640 142 C780 134 834 270", "big": "C464 270 496 84 654 78 C842 72 900 256"}
JETS = {"mr": ((0, 400), (654, 226), 44), "mrp": ((14, 424), (812, 300), 36), "mra": ((-16, 404), (522, 246), 38), "ar": ((432, 560), (496, 740), 32), "as": ((414, 230), (394, 104), 19)}     # each jet: the point it bends at (x from its origin), its end, its half width
JB = {"closed": (664, 498), "tethered": (663, 580), "prolapse": (656, 452), "flail": (668, 478), "rupture": (668, 478), "flail-a": (652, 482), "sam": (592, 512), "restricted": (634, 582), "dilated": (667, 466), "open": (664, 498), "spared": (664, 498), "barlow": (657, 450)}     # where a mitral jet starts
LXP = dict(la=(650, 270), lv=(585, 700), ao=(400, 180), sept=(336, 640), wall=(748, 700), rv=(256, 600), apex=(505, 872), lvot=(428, 492), mv=(640, 470), av=(425, 392), pv=(884, 196))

def _f(p): return f"{p[0]:.0f} {p[1]:.0f}"
def _sc(p, k): return (C0[0] + (p[0] - C0[0]) * k, C0[1] + (p[1] - C0[1]) * k)
def _mid(p, q, t=.5): return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)

def _leaf(mv, lv, ring=False):
    a, p = MVS[mv]; g = LVS[lv]; dx, dy = g["ph"][0] - 762, g["ph"][1] - 446
    p = [(x + dx * w, y + dy * w) for (x, y), w in zip(p, (1, .8, .5, .4))]
    if dx > 20 and mv == "tethered": a = a[:2] + [(a[2][0] + 4, a[2][1] + 10), (a[3][0] + 6, a[3][1] + 14)]; p = p[:2] + [(p[2][0] + 2, p[2][1] + 6), (p[3][0] + 2, p[3][1] + 12)]
    if ring:       # the hinge has come in with the ring; the edge stays where its chords hold it
        rx, ry = RING_PH[0] - g["ph"][0], RING_PH[1] - g["ph"][1]; p = [(x + rx * w, y + ry * w) for (x, y), w in zip(p, (.9, .55, .2, .08))]
    return a, p

def _smooth(pts):
    n = len(pts); d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for k in range(n):
        p0, p1, p2, p3 = pts[k - 1], pts[k], pts[(k + 1) % n], pts[(k + 2) % n]
        d += f" C{p1[0] + (p2[0] - p0[0]) / 6:.1f} {p1[1] + (p2[1] - p0[1]) / 6:.1f} {p2[0] - (p3[0] - p1[0]) / 6:.1f} {p2[1] - (p3[1] - p1[1]) / 6:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d + " Z"

def plume_d(b, c, e, w):
    """The outline of a plume that leaves b, bends near c, ends at e and is w wide on each side at its widest: a jet of blood."""
    L, R = [], []
    for k in range(13):
        t = k / 12; x = (1 - t) ** 2 * b[0] + 2 * t * (1 - t) * c[0] + t * t * e[0]; y = (1 - t) ** 2 * b[1] + 2 * t * (1 - t) * c[1] + t * t * e[1]
        tx = 2 * (1 - t) * (c[0] - b[0]) + 2 * t * (e[0] - c[0]); ty = 2 * (1 - t) * (c[1] - b[1]) + 2 * t * (e[1] - c[1]); m = math.hypot(tx, ty) or 1
        h = w * (.17 * (1 - t) + .95 * math.sin(math.pi * t ** 1.45) ** .8) if 0 < t < 1 else (w * .17 if t == 0 else 0)
        L.append((x - ty / m * h, y + tx / m * h)); R.append((x + ty / m * h, y - tx / m * h))
    return _smooth(L + R[-2::-1])

def _jet(b, name):
    (cx, cy), e, w = JETS[name]; c = (b[0] + cx, cy) if name.startswith("mr") else (cx, cy); return plume_d(b, c, e, w)

def jet_line(b, name):
    (cx, cy), e, w = JETS[name]; c = (b[0] + cx, cy) if name.startswith("mr") else (cx, cy)
    return f"M{_f(b)} Q{_f(c)} {_f(e)}"

def lax_d(mv="open", av="closed", lv="normal", la="normal", sys=False, ident="lx", ring=False, torn=False):
    """Path data of every moving part of lax() in one state: {selector: d}. sys=True: the cavity as small as systole makes it."""
    g = LVS[lv]; o = g["o"]; ph = RING_PH if ring else g["ph"]; c = [_sc(q, g["k"]) for q in g["c"]] if sys else g["c"]; a, p = _leaf(mv, lv, ring); pm1, pm2 = g["pm"]; (b1, b2), (b3, b4) = g["b"]; i = ident
    if sys and lv == "dysk": c = c[:3] + [(614, 792), (798, 602)]; pm2 = (pm2[0] + 16, pm2[1] - 4); b3 = (b3[0] + 14, b3[1] - 6); b4 = (b4[0] + 12, b4[1] - 2)      # the scar bulges out and takes the muscle with it
    outer = f"M{_f(o[0])} C{_f(o[1])} {_f(o[2])} {_f(o[3])} C{_f(o[4])} {_f(o[5])} {_f(o[6])} L{_f(ph)} L{_f(A_H)} L{_f(AV_R)} L{_f(AV_L)} Z"
    endo = f"M{_f(AV_L)} C{_f(c[0])} {_f(c[1])} {_f(c[2])} C{_f(c[3])} {_f(c[4])} {_f(ph)}"
    al = f"M{_f(A_H)} C{_f(a[0])} {_f(a[1])} {_f(a[2])} L{_f(a[3])}"; pl = f"M{_f(ph)} C{_f(p[0])} {_f(p[1])} {_f(p[2])} L{_f(p[3])}"
    h1, h3 = pm1, pm2; head = circle_d(pm2[0], pm2[1] + 6, 20); T = lambda q: f"M{_f(q)} L{_f((q[0] + 10, q[1] + 42))}"; U = lambda q: f"M{_f((q[0] - 4, q[1] - 46))} L{_f(q)}"
    c1, c2, c3, c4 = f"M{_f(a[3])} L{_f(h1)}", f"M{_f(a[2])} L{_f(h1)}", f"M{_f(p[3])} L{_f(h3)}", f"M{_f(p[2])} L{_f(h3)}"
    if mv == "flail" or torn == "chord": c3, c4 = T(p[3]), U(h3)              # torn chords: one hangs from the leaflet's edge, a stub stays on the muscle
    if mv == "flail-a": c1, c2 = T(a[3]), U(h1)
    if torn is True or mv == "rupture":       # a papillary muscle torn through: its head hangs on the leaflet by its chords, a stump stays on the wall
        m = _mid(b3, b4); pm2 = (m[0] - 34, m[1] - 34); h3 = (p[3][0] + 26, p[3][1] + 62) if p[3][1] < p[0][1] else (p[3][0] - 16, p[3][1] + 60)
        head = circle_d(h3[0], h3[1] + 4, 22); c3, c4 = f"M{_f(p[3])} L{_f(h3)}", f"M{_f(p[2])} L{_f(h3)}"
    P1 = f"M{_f(b1)} C{_f((b1[0] + 20, b1[1] - 50))} {_f((pm1[0] - 26, pm1[1] + 30))} {_f(pm1)} C{_f((pm1[0] + 22, pm1[1] + 26))} {_f((b2[0] + 16, b2[1] - 50))} {_f(b2)} Z"
    P2 = f"M{_f(b3)} C{_f((b3[0] - 8, b3[1] - 40))} {_f((pm2[0] + 22, pm2[1] + 26))} {_f(pm2)} C{_f((pm2[0] - 24, pm2[1] + 30))} {_f((b4[0] - 22, b4[1] - 44))} {_f(b4)} Z"
    law = f"M486 404 {LAS[la]} {o[6][0] - 26} 440"
    return {f"#{i}-wall path": outer, f"#{i}-cav": endo + f" L{_f(A_H)} L{_f(AV_R)} Z", f"#{i}-endo": endo, f"#{i}-al path": al, f"#{i}-pl path": pl,
            f"#{i}-c1": c1, f"#{i}-c2": c2, f"#{i}-c3": c3, f"#{i}-c4": c4, f"#{i}-base": f"M{_f(AV_L)} L{_f(AV_R)} L{_f(A_H)} L{_f(ph)}",
            f"#{i}-pm1": P1, f"#{i}-pm2": P2, f"#{i}-pmh": head, f"#{i}-ac1 path": f"M{_f(AV_L)} {AVS[av][0]}", f"#{i}-ac2 path": f"M{_f(AV_R)} {AVS[av][1]}",
            f"#{i}-law path": law, f"#{i}-lac": law + f" L{_f(ph)} L{_f(A_H)} Z"}

def lax(mv="open", av="closed", lv="normal", la="normal", sys=False, thick=False, calc=False, sysmv=None, syslv=None, jet=None, ring=False, torn=False, scar=False, ident="lx"):
    """The left heart in long axis. It is drawn in diastole by default: mitral valve open, aortic valve closed.
    mv (MVS): "open"; "closed"; "tethered" (both edges held down towards the apex, a gap: ischaemic or functional regurgitation);
    "prolapse" (the posterior leaflet billows above the annulus); "flail" (its edge turned into the atrium, a torn chord);
    "rupture" (a papillary muscle torn through: the posterior leaflet flails with the muscle's head on it, a stump on the wall);
    "flail-a" (the anterior leaflet flail, its chords torn); "sam" (the anterior
    leaflet drawn against the septum in systole); "restricted" (rheumatic: thick doming leaflets, a small opening; use thick=True);
    "dilated" (a wide annulus: flat leaflets that do not meet).
    "barlow" (both leaflets billow above the annulus and do not meet: myxomatous disease with excess tissue).
    av (AVS): "closed", "open", "stenosis" (thick cusps, a small opening; use calc=True), "leak" (the cusps do not meet).
    lv (LVS): "normal", "dilated" (thin, large, papillary muscles moved out and down), "hcm" (a septal bulge under the aortic valve),
    "lvh" (thick walls, a small cavity), "small" (an underfilled ventricle that squeezes hard: a narrow cavity), "dysk" (the basal inferior wall is scar: thin, bulging out in systole and taking its papillary
    muscle with it; scar=True draws the scar #lx-scar). la: "normal", "big". sys=True draws the cavity squeezed.
    "spared" (mv): what is left of the leaflets after a chordal-sparing replacement, folded to the annulus with their chords (lx_mvr()).
    ring=True: the posterior annulus held in by an annuloplasty ring (draw the ring itself with lx_ring()). torn=True: a papillary
    muscle torn through in any mitral state (the head hangs on the posterior leaflet: #lx-pmh).
    torn="chord": the chords of the posterior leaflet are torn in every state (a flail leaflet that beats: lax(torn="chord"),
    lax_beat("flail", torn="chord")).
    Jets are in the drawing, hidden: #lx-jet-mr (straight up into the atrium) -mrp (towards the back wall, right) -mra (towards the
    aorta, left) -ar (down into the ventricle) -as (a fine jet up the aorta); jet="mrp" shows one. They start where the leaflets of
    state `sysmv` (default: mv) meet.
    Ids: #lx-wall (cut muscle) #lx-cav #lx-endo #lx-la (#lx-law wall, #lx-lac cavity) #lx-ao #lx-rv #lx-pv #lx-al #lx-pl (leaflets)
    #lx-c1..4 (chords) #lx-pm1 #lx-pm2 #lx-pmh (a torn-off papillary head, hidden) #lx-ac1 #lx-ac2 (aortic cusps).
    Flow paths: #f-lx-in (atrium to apex) #f-lx-out (apex, outflow, aorta) #f-lx-mr #f-lx-mrp #f-lx-mra #f-lx-ar #f-lx-pv.
    Points for labels: LXP. To move it: lax_to() for one change, lax_beat() for the heartbeat."""
    i = ident; D = lax_d(mv, av, lv, la, sys, i, ring, torn); mu, ti, ar, at_ = PAL["mus"], PAL["tis"], PAL["art"], PAL["atr"]; g = LVS[lv]
    S = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    o = f'<g id="{i}-pv">' + tube("M936 168 L790 214", 46, "art") + tube("M946 330 L812 338", 46, "art") + '</g>'
    o += f'<g id="{i}-la"><path id="{i}-lac" d="{D[f"#{i}-lac"]}" fill="{RED}"/><g id="{i}-law"><path d="{D[f"#{i}-law path"]}" {S} stroke="{at_[3]}" stroke-width="28"/><path d="{D[f"#{i}-law path"]}" {S} stroke="{at_[1]}" stroke-width="21"/></g></g>'
    AO = "M425 420 C425 330 404 200 388 52"; B = 'fill="none" stroke-linecap="butt"'
    o += (f'<g id="{i}-ao"><path d="{AO}" {B} stroke="{ar[3]}" stroke-width="127"/><path d="{AO}" {B} stroke="{ar[1]}" stroke-width="120"/>'
          + "".join(f'<ellipse cx="{x}" cy="364" rx="27" ry="47" fill="{RED}" stroke="{ar[3]}" stroke-width="17"/><ellipse cx="{x}" cy="364" rx="27" ry="47" fill="{RED}" stroke="{ar[1]}" stroke-width="10"/>' for x in (368, 479))
          + f'<path d="{AO}" {B} stroke="{RED}" stroke-width="100"/></g>')
    o += (f'<g id="{i}-rv"><path d="M312 376 C196 432 182 712 430 892 L500 900 L300 400 Z" fill="{BLUE}"/><path d="M312 372 C190 430 176 716 428 896" {S} stroke="{mu[3]}" stroke-width="34"/>'
          f'<path d="M312 372 C190 430 176 716 428 896" {S} stroke="{mu[1]}" stroke-width="27"/></g>')
    o += cel(D[f"#{i}-wall path"], "muscle", f"{i}-wall", hatch=True)
    if scar: o += f'<path id="{i}-scar" d="M800 464 C796 520 786 560 772 590 C756 628 736 656 712 686" fill="none" stroke="#EDE3D0" stroke-width="36" stroke-linecap="round" opacity=".92"/>'
    o += f'<path id="{i}-base" d="{D[f"#{i}-base"]}" fill="none" stroke="{RED}" stroke-width="8"/>'
    o += f'<path id="{i}-cav" d="{D[f"#{i}-cav"]}" fill="{RED}"/><path id="{i}-endo" d="{D[f"#{i}-endo"]}" fill="none" stroke="{mu[3]}" stroke-width="3.5" stroke-linecap="round"/>'
    sm = sysmv or mv; gl = LVS[syslv or lv]; dx = (gl["ph"][0] - 762) * .3; jb = JB[sm]; jb = (jb[0] + dx, jb[1] + (16 if dx > 6 and sm == "tethered" else 0)); JO = {n: ((425, 400) if n == "ar" else (425, 350) if n == "as" else jb) for n in JETS}
    for n in JETS: o += f'<path id="{i}-jet-{n}" d="{_jet(JO[n], n)}" fill="#C7392B" opacity="{.82 if jet == n else 0}"/>'
    o += f'<path id="{i}-pm1" d="{D[f"#{i}-pm1"]}" fill="{mu[2]}" stroke="{mu[3]}" stroke-width="3.5" stroke-linejoin="round"/><path id="{i}-pm2" d="{D[f"#{i}-pm2"]}" fill="{mu[2]}" stroke="{mu[3]}" stroke-width="3.5" stroke-linejoin="round"/>'
    o += "".join(f'<path id="{i}-c{k}" d="{D[f"#{i}-c{k}"]}" fill="none" stroke="{ti[3]}" stroke-width="3" stroke-linecap="round"/>' for k in (1, 2, 3, 4))
    o += f'<path id="{i}-pmh" d="{D[f"#{i}-pmh"]}" fill="{mu[2]}" stroke="{mu[3]}" stroke-width="3.5" opacity="{1 if torn is True or mv == "rupture" else 0}"/>'
    lw = (26, 19) if thick else (15, 9); cw = (20, 14) if calc else (12, 7); cc = "#E9E2CC" if calc else ti[0]
    for k in ("al", "pl"): o += f'<g id="{i}-{k}"><path d="{D[f"#{i}-{k} path"]}" {S} stroke="{ti[3]}" stroke-width="{lw[0]}"/><path d="{D[f"#{i}-{k} path"]}" {S} stroke="{ti[0]}" stroke-width="{lw[1]}"/></g>'
    for k in ("ac1", "ac2"): o += f'<g id="{i}-{k}"><path d="{D[f"#{i}-{k} path"]}" {S} stroke="{ti[3]}" stroke-width="{cw[0]}"/><path d="{D[f"#{i}-{k} path"]}" {S} stroke="{cc}" stroke-width="{cw[1]}"/></g>'
    fp = lambda n, d: f'<path id="f-{i}-{n}" d="{d}" fill="none" stroke="none"/>'
    J = lambda n: jet_line(JO[n], n)
    return (o + fp("in", "M650 200 C650 330 640 450 628 560 C612 670 560 770 520 806") + fp("out", "M530 806 C470 720 432 580 426 440 C422 330 404 200 390 70")
            + fp("mr", J("mr")) + fp("mrp", J("mrp")) + fp("mra", J("mra")) + fp("ar", "M410 250 C420 330 424 400 430 470 C442 560 470 660 494 730") + fp("as", J("as")) + fp("pv", "M930 250 C860 250 780 250 690 260"))

MOVING = ("base", "cav", "endo", "al path", "pl path", "c1", "c2", "c3", "c4", "pm1", "pm2", "pmh", "ac1 path", "ac2 path")
def lax_beat(mv="closed", av="open", lv="normal", cue=None, until=None, dur=.45, jet=None, djet=None, note=None, ident="lx", ring=False, torn=False, **kw):
    """The steps that make lax() beat from a cue (or the start) until another (or the scene's end). The drawing must stand in diastole
    (lax("open", "closed", lv), or after lax_to()); each beat takes it to systole (mitral state mv, aortic state av, the cavity
    squeezed) and back. jet: a jet seen in systole ("mr", "mrp", "mra", "as"); djet: one seen in diastole ("ar").
    ring, torn: as the drawing stands. With a prosthesis add lx_mvr_beat() from the same cue."""
    from sb import loop, to
    k = dict(kw)
    if until: k["until"] = until
    D = lax_d(mv, av, lv, "normal", True, ident, ring, torn); out = [loop(f"#{ident}-{m}", cue, attr={"d": D[f"#{ident}-{m}"]}, dur=dur, **k) for m in MOVING]
    if jet: out.append(loop(f"#{ident}-jet-{jet}", cue, opacity=.82, dur=dur, **k))
    if djet: out += [to(f"#{ident}-jet-{djet}", cue, opacity=.82, dur=.01), loop(f"#{ident}-jet-{djet}", cue, opacity=0, dur=dur, **k)]
    if note: out[0]["note"] = note
    return out

def lax_to(cue=None, dur=.9, note=None, at=None, ident="lx", only=None, **state):
    """The steps that take lax() to one state and leave it there: lax_to("c", mv="flail", av="open", sys=True). State words as lax_d():
    mv, av, lv, la, sys, ring, torn. only: part names (as in MOVING, or "wall path", "law path", "lac") to move just those."""
    from sb import to
    D = lax_d(ident=ident, **state); names = only or (MOVING + (("wall path", "law path", "lac") if "lv" in state or "la" in state or "ring" in state else ()))
    out = [to(f"#{ident}-{m}", cue, attr={"d": D[f"#{ident}-{m}"]}, dur=dur, **({"at": at} if at is not None else {})) for m in names]
    if note: out[0]["note"] = note
    return out

# ---------------------------------------------------------------- what is laid over lax()
CLOTH, EDGE = "#F3EFE2", "#7A7362"
def _pv(ph):
    L = math.hypot(ph[0] - A_H[0], ph[1] - A_H[1]); ux, uy = (ph[0] - A_H[0]) / L, (ph[1] - A_H[1]) / L
    return lambda u, v: (A_H[0] + ux * u * L - uy * v, A_H[1] + uy * u * L + ux * v)

def lx_mvr_d(state="open", kind="bio", ph=(762, 446), ident="lx"):
    G = _pv(ph)
    if kind == "mech": K = [(.30, 8), (.36, 76)] if state == "open" else [(.09, 30), (.49, 8)]; f = lambda m: "M" + " L".join(_f(G(m(u), v)) for u, v in K)
    else: K = {"open": [(.12, 10), (.16, 30), (.20, 60), (.215, 88)], "stiff": [(.12, 10), (.20, 24), (.30, 50), (.37, 76)]}.get(state, [(.12, 10), (.24, 12), (.42, 30), (.492, 58)]); f = lambda m: "M{} C{} {} {}".format(*[_f(G(m(u), v)) for u, v in K])
    return {f"#{ident}-mvr-a path": f(lambda u: u), f"#{ident}-mvr-p path": f(lambda u: 1 - u)}

def lx_mvr(kind="bio", on=False, ph=(762, 446), ident="lx", stuck=None, state="open"):
    """A prosthesis in the mitral position over lax(), hidden until show("#lx-mvr") (on=True: there from the start). kind "bio": a sewing
    ring, two stent posts and two cusps; "mech": a ring and two tilting discs. It is drawn open (diastole): lx_mvr_beat() closes it in
    systole. stuck="a" (or "p"): that disc or cusp stands closed (leave it out of lx_mvr_beat with only=("p",)); lx_clot() lays a
    thrombus on disc "a". With it, put the native valve in state "spared" (lax_to(cue, mv="spared")) or hide #lx-al, #lx-pl and the chords.
    state="stiff" (bio): the cusps are thick and open only a little (lx_bioclot() lays the thrombus on them; free them with
    to(selector, attr={"d": lx_mvr_d("open")[selector]}))."""
    G = _pv(ph); D = lx_mvr_d(state, kind, ph, ident); ti = PAL["tis"]; S = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    if stuck: D[f"#{ident}-mvr-{stuck} path"] = lx_mvr_d("closed", kind, ph, ident)[f"#{ident}-mvr-{stuck} path"]
    o = f'<g id="{ident}-mvr" opacity="{1 if on else 0}">'
    if kind == "bio":
        for u0, u1 in ((.12, .17), (.88, .83)): o += "".join(f'<path d="M{_f(G(u0, 6))} L{_f(G(u1, 94))}" {S} stroke="{c}" stroke-width="{w}"/>' for c, w in ((EDGE, 14), (CLOTH, 8)))
    for k in ("a", "p"):
        d = D[f"#{ident}-mvr-{k} path"]
        o += f'<g id="{ident}-mvr-{k}">' + (f'<path d="{d}" {S} stroke="#2E3138" stroke-width="10"/>' if kind == "mech" else f'<path d="{d}" {S} stroke="{ti[3]}" stroke-width="12"/><path d="{d}" {S} stroke="{ti[0]}" stroke-width="6.5"/>') + '</g>'
    for u in (.05, .95): x, y = G(u, -2); o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="17" fill="{CLOTH}" stroke="{EDGE}" stroke-width="3.5"/><path d="M{x - 8:.0f} {y - 5:.0f} L{x + 8:.0f} {y + 5:.0f} M{x - 8:.0f} {y + 5:.0f} L{x + 8:.0f} {y - 5:.0f}" stroke="{EDGE}" stroke-width="2" fill="none"/>'
    return o + '</g>'

def lx_mvr_beat(cue=None, until=None, dur=.45, kind="bio", ph=(762, 446), ident="lx", only=("a", "p"), **kw):
    """The steps that close lx_mvr() in each systole: give them the same cue and until as lax_beat()."""
    from sb import loop
    k = dict(kw)
    if until: k["until"] = until
    return [loop(s_, cue, attr={"d": d}, dur=dur, **k) for s_, d in lx_mvr_d("closed", kind, ph, ident).items() if s_.split("-mvr-")[1][0] in only]

def _pv2(h0, h1):
    L = math.hypot(h1[0] - h0[0], h1[1] - h0[1]); ux, uy = (h1[0] - h0[0]) / L, (h1[1] - h0[1]) / L
    return lambda u, v: (h0[0] + ux * u * L - uy * v, h0[1] + uy * u * L + ux * v)

def lx_avr_d(state="closed", kind="bio", ident="lx"):
    """Path data of the cusps (or discs) of lx_avr() in one state, "closed" (diastole) or "open": {selector: d}."""
    G = _pv2(AV_R, AV_L)
    if kind == "mech": K = [(.30, 3), (.36, 30)] if state == "open" else [(.09, 12), (.49, 3)]; f = lambda m: "M" + " L".join(_f(G(m(u), v)) for u, v in K)
    else: K = [(.12, 4), (.16, 13), (.20, 25), (.215, 36)] if state == "open" else [(.12, 4), (.24, 5), (.42, 12), (.492, 24)]; f = lambda m: "M{} C{} {} {}".format(*[_f(G(m(u), v)) for u, v in K])
    return {f"#{ident}-avr-a path": f(lambda u: u), f"#{ident}-avr-p path": f(lambda u: 1 - u)}

def lx_avr(kind="bio", on=False, ident="lx"):
    """A prosthesis in the aortic position over lax(), hidden until show("#lx-avr") (on=True: there from the start); hide the native
    cusps #lx-ac1, #lx-ac2 with it. kind "bio" (a ring, two posts, two cusps) or "mech" (a ring, two discs). It is drawn closed, as
    lax() stands in diastole: lx_avr_beat() opens it in each systole."""
    G = _pv2(AV_R, AV_L); D = lx_avr_d("closed", kind, ident); ti = PAL["tis"]; S = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    o = f'<g id="{ident}-avr" opacity="{1 if on else 0}">'
    if kind == "bio":
        for u0, u1 in ((.12, .17), (.88, .83)): o += "".join(f'<path d="M{_f(G(u0, 3))} L{_f(G(u1, 40))}" {S} stroke="{c}" stroke-width="{w}"/>' for c, w in ((EDGE, 8), (CLOTH, 4.5)))
    for k in ("a", "p"):
        d = D[f"#{ident}-avr-{k} path"]
        o += f'<g id="{ident}-avr-{k}">' + (f'<path d="{d}" {S} stroke="#2E3138" stroke-width="6.5"/>' if kind == "mech" else f'<path d="{d}" {S} stroke="{ti[3]}" stroke-width="8"/><path d="{d}" {S} stroke="{ti[0]}" stroke-width="4.2"/>') + '</g>'
    for u in (.03, .97): x, y = G(u, -1); o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="{CLOTH}" stroke="{EDGE}" stroke-width="3"/>'
    return o + '</g>'

def lx_avr_beat(cue=None, until=None, dur=.45, kind="bio", ident="lx", **kw):
    """The steps that open lx_avr() in each systole: give them the same cue and until as lax_beat()."""
    from sb import loop
    k = dict(kw)
    if until: k["until"] = until
    return [loop(s_, cue, attr={"d": d}, dur=dur, **k) for s_, d in lx_avr_d("open", kind, ident).items()]

def lx_ring(on=False, ident="lx"):
    """An annuloplasty ring cut across, over lax(ring=True) or after lax_to(cue, ring=True, ...): #lx-ring, hidden until shown."""
    x0, y0 = A_H[0] + 8, A_H[1] - 8; x1, y1 = RING_PH[0] + 2, RING_PH[1] - 10
    return (f'<g id="{ident}-ring" opacity="{1 if on else 0}"><path d="M{x0} {y0} C{x0 + 70} {y0 - 34} {x1 - 60} {y1 - 36} {x1} {y1}" fill="none" stroke="{EDGE}" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="14" fill="{CLOTH}" stroke="{EDGE}" stroke-width="3.5"/>' for x, y in ((x0, y0), (x1, y1))) + '</g>')

def lx_groove(mac=False, ident="lx"):
    """What lies in the groove behind the posterior mitral annulus, over lax(): fat, the coronary sinus #lx-cs and the circumflex artery
    #lx-cx (its lumen #lx-cx-l: to(attr={"r": 2}) blocks it). mac=True: calcium in the annulus, #lx-mac. #lx-st: a stitch that goes
    deep and round the artery (draw it with drw). Points: LXP["cx"], LXP["mac"]."""
    ar = PAL["art"]
    o = ('<path d="M820 402 C838 374 896 370 908 402 C916 432 884 456 852 452 C834 450 814 432 820 402 Z" fill="#F4E2A8" stroke="#C9A85A" stroke-width="3"/>'
         f'<circle id="{ident}-cs" cx="882" cy="402" r="17" fill="#A9B4E2" stroke="#4A5596" stroke-width="3.5"/>'
         f'<g id="{ident}-cx"><circle cx="846" cy="424" r="14" fill="{ar[1]}" stroke="{ar[3]}" stroke-width="3.5"/><circle id="{ident}-cx-l" cx="846" cy="424" r="7" fill="#B3261E"/></g>')
    if mac: o += f'<path id="{ident}-mac" d="M746 446 C750 430 772 426 786 432 C802 426 816 440 810 456 C814 472 794 480 780 472 C764 480 746 468 746 446 Z" fill="#F1EAD3" stroke="#A89F7C" stroke-width="3.5" stroke-linejoin="round"/>'
    return o + f'<path id="{ident}-st" d="M738 426 C780 412 838 396 862 414 C878 430 858 452 838 444 C812 456 780 466 750 464" fill="none" stroke="#2F6FA8" stroke-width="5" stroke-linecap="round"/>'

def lx_feeders(which=("fd1a", "fd1b", "fd2"), ident="lx"):
    """The blood supply of the two papillary muscles, over lax(): two arteries to the anterolateral muscle (#lx-fd1a, #lx-fd1b) and one
    to the posteromedial (#lx-fd2), with flow paths #f-lx-fd1a, -fd1b, -fd2, and a plug #lx-occ in the single one (hidden)."""
    F = {"fd1a": "M330 684 C368 700 404 726 446 762", "fd1b": "M404 902 C426 872 446 840 462 806", "fd2": "M880 742 C830 742 770 736 700 722"}
    o = "".join(f'<g id="{ident}-{k}">' + artery(d, 7) + f'</g><path id="f-{ident}-{k}" d="{d}" fill="none" stroke="none"/>' for k, d in F.items() if k in which)
    return o + f'<g id="{ident}-occ" opacity="0"><circle cx="812" cy="741" r="15" fill="#2B2B2B"/><path d="M804 733 L820 749 M804 749 L820 733" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/></g>'

def lx_clot(ph=(762, 446), ident="lx-clot"):
    """A thrombus on disc "a" of a mechanical prosthesis that stands closed (lx_mvr("mech", stuck="a")): #lx-clot."""
    x, y = _pv(ph)(.30, 1); C = [(x - 9, y - 3, 11), (x + 8, y - 5, 12), (x + 1, y + 5, 10)]
    return (f'<g id="{ident}">' + "".join(f'<circle cx="{a:.0f}" cy="{b:.0f}" r="{r + 2.5}" fill="#3D0E0E"/>' for a, b, r in C) + "".join(f'<circle cx="{a:.0f}" cy="{b:.0f}" r="{r}" fill="#7A2323"/>' for a, b, r in C) + '</g>')

def lx_bioclot(ph=(762, 446), ident="lx-bclot"):
    """Thrombus in the pockets between the cusps of a bioprosthesis and its posts, on the ventricular side (lx_mvr(state="stiff")): #lx-bclot."""
    G = _pv(ph); C = [G(u, v) + (r,) for u, v, r in ((.165, 36, 10), (.19, 54, 12), (.225, 72, 11), (.835, 36, 10), (.81, 54, 12), (.775, 72, 11))]
    return (f'<g id="{ident}">' + "".join(f'<circle cx="{a:.0f}" cy="{b:.0f}" r="{r + 2.5}" fill="#3D0E0E"/>' for a, b, r in C) + "".join(f'<circle cx="{a:.0f}" cy="{b:.0f}" r="{r}" fill="#7A2323"/>' for a, b, r in C) + '</g>')

def lx_leaf_pt(which="pl", t=.7, mv="open", lv="normal", ring=False):
    """A point on a mitral leaflet ("al" or "pl") at fraction t from its hinge, in mitral state mv."""
    a, p = _leaf(mv, lv, ring); h = A_H if which == "al" else (RING_PH if ring else LVS[lv]["ph"]); q = a if which == "al" else p; u = 1 - t
    return tuple(u ** 3 * h[k] + 3 * u * u * t * q[0][k] + 3 * u * t * t * q[1][k] + t ** 3 * q[2][k] for k in (0, 1))

def lx_veg(which="pl", t=.7, r=19, lv="normal", ident="lx-veg"):
    """A vegetation on a mitral leaflet of lax() (drawn in diastole): #lx-veg. lx_ride() keeps it on the leaflet while the heart beats."""
    x, y = lx_leaf_pt(which, t, "open", lv); C = [(x - r * .45, y - r * .35, r * .7), (x + r * .45, y - r * .2, r * .75), (x, y + r * .45, r * .7)]
    return (f'<g id="{ident}">' + "".join(f'<circle cx="{a:.0f}" cy="{b:.0f}" r="{q + 3:.0f}" fill="#8F7E2E"/>' for a, b, q in C) + "".join(f'<circle cx="{a:.0f}" cy="{b:.0f}" r="{q:.0f}" fill="#DCCB78"/>' for a, b, q in C) + '</g>')

def lx_ride(sel="#lx-veg", which="pl", t=.7, mv="closed", cue=None, until=None, dur=.45, lv="normal", **kw):
    """The step that keeps what is drawn on a leaflet (lx_veg) on it during lax_beat(mv, ...): same cue, until and dur."""
    from sb import loop
    (x0, y0), (x1, y1) = lx_leaf_pt(which, t, "open", lv), lx_leaf_pt(which, t, mv, lv); k = dict(kw)
    if until: k["until"] = until
    return loop(sel, cue, x=round(x1 - x0, 1), y=round(y1 - y0, 1), dur=dur, **k)

def lx_abscess(ident="lx-abs"):
    """An abscess in the posterior mitral annulus of lax(): #lx-abs."""
    return f'<path id="{ident}" d="M776 440 C782 424 806 420 820 430 C832 440 830 458 816 464 C800 470 780 462 776 440 Z" fill="#C6CC55" stroke="#70761F" stroke-width="3.5" stroke-dasharray="7 5" stroke-linejoin="round"/>'

def lx_bite(ident="lx-bite"):
    """A ring stitch at the anterior annulus that has caught the aortic cusp next to it (aortic state "caught"): #lx-bite."""
    return f'<path id="{ident}" d="M502 398 C490 382 468 378 461 392 C456 404 470 414 486 410" fill="none" stroke="#2F6FA8" stroke-width="4.5" stroke-linecap="round"/>'

def lx_fit(body, x=140, y=-10, k=.78):
    """lax() (with what lies over it) made smaller, to leave room for a chart under it: it then lies in x 150k+x .. 960k+x and
    y 20k+y .. 970k+y. Texts inside shrink too: only class "big" stays readable at .78."""
    return f'<g transform="translate({x},{y}) scale({k})">{body}</g>'

def lx_names(la=(716, 226), lv=(590, 716), ao=(408, 150), ident="lx"):
    """The chambers' short names in large letters: #lx-n-la, #lx-n-lv, #lx-n-ao (None leaves one out)."""
    return "".join(f'<text id="{ident}-n-{k}" class="big" x="{p[0]}" y="{p[1]}" text-anchor="middle">{t}</text>' for k, p, t in (("la", la, "LA"), ("lv", lv, "LV"), ("ao", ao, "Ao")) if p)

LXP.update(pm1=(476, 746), pm2=(690, 704), ph=(762, 446), ah=(482, 412), cx=(846, 424), cs=(882, 402), mac=(778, 452), scar=(778, 578))
VB = "150 20 810 950"
SHEET = [("lax() diastole", lambda: lax(), VB), ("systole", lambda: lax("closed", "open", sys=True), VB),
         ("tethered, dilated, jet mrp", lambda: lax("tethered", "open", "dilated", "big", sys=True, jet="mrp"), VB), ("prolapse, jet mra", lambda: lax("prolapse", "open", sys=True, jet="mra"), VB),
         ("flail", lambda: lax("flail", "open", sys=True, jet="mra", la="big"), VB), ("rupture (papillary muscle)", lambda: lax("rupture", "open", sys=True, jet="mra"), VB), ("flail-a", lambda: lax("flail-a", "open", sys=True, jet="mrp"), VB),
         ("sam, hcm", lambda: lax("sam", "open", "hcm", sys=True, jet="mrp"), VB), ("restricted, thick (diastole)", lambda: lax("restricted", "closed", la="big", thick=True), VB),
         ("aortic stenosis, lvh", lambda: lax("closed", "stenosis", "lvh", sys=True, calc=True, jet="as"), VB), ("aortic regurgitation", lambda: lax("open", "leak", "dilated", jet="ar"), VB),
         ("annular dilatation", lambda: lax("dilated", "open", "dilated", "big", sys=True, jet="mr"), VB),
         ("torn, diastole + feeders + names", lambda: lax(torn=True) + lx_feeders().replace('opacity="0"', 'opacity="1"') + lx_names(), VB),
         ("dysk, scar, systole", lambda: lax("tethered", "open", "dysk", sys=True, scar=True, jet="mrp"), VB),
         ("ring, closed (dysk)", lambda: lax("closed", "open", "dysk", sys=True, ring=True, scar=True) + lx_ring(True), VB),
         ("ring, tethered again", lambda: lax("tethered", "open", "dysk", sys=True, ring=True, scar=True, jet="mrp") + lx_ring(True), VB),
         ("bioprosthesis, spared, diastole", lambda: lax("spared") + lx_mvr(on=True), VB),
         ("bioprosthesis, systole", lambda: lax("spared", "open", sys=True) + lx_mvr(on=True).replace(lx_mvr_d()["#lx-mvr-a path"], lx_mvr_d("closed")["#lx-mvr-a path"]).replace(lx_mvr_d()["#lx-mvr-p path"], lx_mvr_d("closed")["#lx-mvr-p path"]), VB),
         ("mechanical, diastole", lambda: lax("spared") + lx_mvr("mech", on=True), VB),
         ("groove, mac, stitch", lambda: lax() + lx_groove(mac=True), "520 220 440 516"),
         ("small ventricle, SAM", lambda: lax("sam", "open", "small", sys=True, ring=True, jet="mrp") + lx_ring(True), VB),
         ("aortic bioprosthesis (diastole)", lambda: lax().replace('<g id="lx-ac1">', '<g id="lx-ac1" opacity="0">').replace('<g id="lx-ac2">', '<g id="lx-ac2" opacity="0">') + lx_avr(on=True), VB),
         ("aortic mechanical, open", lambda: lax("closed", "open", sys=True).replace('<g id="lx-ac1">', '<g id="lx-ac1" opacity="0">').replace('<g id="lx-ac2">', '<g id="lx-ac2" opacity="0">') + lx_avr("mech", on=True).replace(lx_avr_d("closed", "mech")["#lx-avr-a path"], lx_avr_d("open", "mech")["#lx-avr-a path"]).replace(lx_avr_d("closed", "mech")["#lx-avr-p path"], lx_avr_d("open", "mech")["#lx-avr-p path"]), "280 250 330 330"),
         ("barlow, systole", lambda: lax("barlow", "open", sys=True, jet="mr", la="big"), VB),
         ("bioprosthesis stiff with thrombus", lambda: lax("spared", la="big") + lx_mvr(on=True, state="stiff") + lx_bioclot(), VB)]


# ---- a left ventricular assist device on the dilated ventricle ----
def _mx(p, q, t): return (round(p[0] + (q[0] - p[0]) * t), round(p[1] + (q[1] - p[1]) * t))
def _unloaded():
    d, n = LVS["dilated"], LVS["normal"]
    return dict(o=[_mx(a, b, t) for a, b, t in zip(d["o"], n["o"], (.6, .6, .35, 0, .35, .6, .6))], c=[_mx(a, b, t) for a, b, t in zip(d["c"], n["c"], (.6, .45, 0, .45, .6))],
                ph=_mx(d["ph"], n["ph"], .6), k=.92, pm=[_mx(a, b, .5) for a, b in zip(d["pm"], n["pm"])], b=[(_mx(a[0], b[0], .35), _mx(a[1], b[1], .35)) for a, b in zip(d["b"], n["b"])])
LVS["unloaded"] = _unloaded()      # the dilated ventricle emptied by a pump: narrower, its apex where it was (the cannula stays in place)
VB_LVAD = "40 20 920 1100"
def lx_lvad(on=False, ident="lvad"):
    """A continuous-flow left ventricular assist device on lax(lv="dilated") (and lv="unloaded", whose apex is in the same place). viewBox VB_LVAD.
    #lvad: the inflow cannula in the apex, the pump under it (#lvad-rotor: turn it with to("#lvad-rotor", rotation=360, svgOrigin="502 1020",
    repeat=60, dur=.7, ease="none")), the outflow graft round the right ventricle to the ascending aorta, the driveline. Hidden until shown (on=True: there).
    Flow: #f-lvad (ventricle, cannula, pump, graft, aorta). Points: LVADP."""
    st = PAL["steel"]; ax, ay = 502, 936; GR = "M462 1018 C320 1058 124 984 106 780 C88 560 128 322 250 228 C284 204 318 200 352 204"; DL = "M548 1034 C640 1076 780 1086 958 1092"
    o = f'<g id="{ident}" opacity="{1 if on else 0}">' + tube(GR, 34, "graft", cap="butt") + f'<path d="{GR}" fill="none" stroke="{PAL["graft"][3]}" stroke-width="30" stroke-dasharray="2 12" opacity=".45"/>'
    o += f'<path d="{DL}" fill="none" stroke="{st[4]}" stroke-width="12" stroke-linecap="round"/><path d="{DL}" fill="none" stroke="{st[2]}" stroke-width="5" stroke-linecap="round"/>'
    o += f'<rect x="{ax - 19}" y="{ay - 70}" width="38" height="120" rx="7" fill="{st[1]}" stroke="{st[4]}" stroke-width="3.5"/><rect x="{ax - 12}" y="{ay - 66}" width="8" height="112" rx="4" fill="{st[0]}" opacity=".8"/>'
    o += f'<ellipse cx="{ax}" cy="{ay + 4}" rx="40" ry="11" fill="{PAL["tis"][0]}" stroke="{PAL["tis"][3]}" stroke-width="3"/>'
    o += f'<circle cx="{ax}" cy="{ay + 84}" r="50" fill="{st[1]}" stroke="{st[4]}" stroke-width="4"/><circle cx="{ax}" cy="{ay + 84}" r="34" fill="{st[0]}" stroke="{st[3]}" stroke-width="3"/>'
    o += f'<g id="{ident}-rotor">' + "".join(f'<path d="M{ax} {ay + 84} C{ax + 10} {ay + 64} {ax + 26} {ay + 60} {ax + 30} {ay + 70}" fill="none" stroke="{st[4]}" stroke-width="7" stroke-linecap="round" transform="rotate({a} {ax} {ay + 84})"/>' for a in (0, 90, 180, 270)) + f'<circle cx="{ax}" cy="{ay + 84}" r="8" fill="{st[4]}"/></g></g>'
    return o + f'<path id="f-{ident}" d="M600 690 C556 770 512 840 504 900 L504 1000 C470 1052 330 1060 230 990 C120 900 84 640 130 400 C156 300 250 220 352 204 C392 196 404 140 402 40" fill="none" stroke="none"/>'
LVADP = dict(pump=(502, 1020), cannula=(502, 950), graft=(108, 700), join=(340, 204), line=(760, 1084))
SHEET += [("dilated + LVAD", lambda: lax("tethered", "closed", "dilated", la="big") + lx_lvad(True), VB_LVAD), ("unloaded + LVAD", lambda: lax("tethered", "closed", "unloaded", la="big") + lx_lvad(True), VB_LVAD)]
