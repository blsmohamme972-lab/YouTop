"""aok: the whole aorta from the front, for dissection, aneurysm, grafts, stent grafts, cannulation and brain protection (plate look),
and the chest as the CT scanner shows it at the level of the great vessels.
THE PATIENT'S LEFT IS ON THE PICTURE'S RIGHT. viewBox of aorta(): VB_AO "190 0 640 1030"; the arch and the head alone: VB_ARCH.
Everything that a film may show later is in the drawing, hidden (opacity 0): show it with show() or to(opacity=1)."""
import math
from atlas import *
from atlas import _id

# ---------------------------------------------------------------- the centre line
# s runs 0..1 from the valve to the top of the arch, 1..2 from there to the upper descending aorta, 2..3 down to the bifurcation
B1 = [(400, 480), (392, 380), (420, 280), (500, 250)]
B2 = [(500, 250), (590, 220), (640, 290), (640, 380)]
B3 = [(640, 380), (640, 524), (640, 668), (640, 812)]
SEG = (B1, B2, B3)
S = dict(valve=0, stj=.14, inn=.87, lcc=1.13, lsc=1.42, isth=1.58, diaph=2.65, cel=2.72, sma=2.79, ren=2.86, bif=3.0)

def _bp(P, t):
    u = 1 - t
    return tuple(u ** 3 * P[0][k] + 3 * u * u * t * P[1][k] + 3 * u * t * t * P[2][k] + t ** 3 * P[3][k] for k in (0, 1))
def _bt(P, t):
    u = 1 - t; d = tuple(3 * u * u * (P[1][k] - P[0][k]) + 6 * u * t * (P[2][k] - P[1][k]) + 3 * t * t * (P[3][k] - P[2][k]) for k in (0, 1)); L = math.hypot(*d) or 1
    return (d[0] / L, d[1] / L)
def C(s, d=0.0, segs=SEG):
    """The point at s on the centre line, moved d units towards the OUTER curve of the aorta (d < 0: towards the inner curve)."""
    i = max(0, min(int(s), len(segs) - 1)); t = s - i; (x, y), (tx, ty) = _bp(segs[i], t), _bt(segs[i], t)
    return (x + ty * d, y - tx * d)
def side(s0, s1, d=0.0, n=None, segs=SEG, d1=None):
    """Path data along the centre line from s0 to s1, d units towards the outer curve (d1: the distance at the end, for a taper)."""
    n = n or max(4, int(abs(s1 - s0) * 26))
    return "M" + " L".join("%.1f %.1f" % C(s0 + (s1 - s0) * k / n, d + ((d1 - d) * k / n if d1 is not None else 0), segs) for k in range(n + 1))
def _ln(p, q): return [p, (p[0] + (q[0] - p[0]) / 3, p[1] + (q[1] - p[1]) / 3), (p[0] + 2 * (q[0] - p[0]) / 3, p[1] + 2 * (q[1] - p[1]) / 3), q]
def _cd(P): return "M%.0f %.0f C%.0f %.0f %.0f %.0f %.0f %.0f" % (*P[0], *P[1], *P[2], *P[3])
def _fp(i, d): return f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'

O_INN, O_LCC, O_LSC = C(S["inn"]), C(S["lcc"]), C(S["lsc"]); I_TOP = (O_INN[0] - 14, O_INN[1] - 84)
BR = {  # every branch: one cubic and its width. r = the patient's right (the picture's left)
    "inn": (_ln(O_INN, I_TOP), 28), "rsc": ([I_TOP, (I_TOP[0] - 6, I_TOP[1] - 34), (372, 146), (226, 160)], 20), "rcc": ([I_TOP, (I_TOP[0] + 8, I_TOP[1] - 40), (462, 118), (462, 66)], 18),
    "lcc": (_ln(O_LCC, (O_LCC[0] + 2, 66)), 18), "lsc": ([O_LSC, (O_LSC[0] + 8, O_LSC[1] - 70), (660, 168), (780, 166)], 20),
    "cel": (_ln((640, 691), (590, 700)), 14), "sma": ([(640, 721), (606, 728), (592, 770), (590, 812)], 14),
    "renr": (_ln((640, 751), (552, 778)), 16), "renl": (_ln((640, 751), (728, 778)), 16),
    "ilr": ([(640, 806), (632, 870), (606, 910), (580, 1010)], 34), "ill": ([(640, 806), (648, 870), (674, 910), (700, 1010)], 34)}
def bpt(name, t, d=0.0): return C(t, d, (BR[name][0],))
AOP = dict(root=C(.06), asc=C(.45), arch=C(1.05), isth=C(1.6), desc=C(2.3), abd=C(2.78), bif=C(3.0), inn=bpt("inn", .5), ax=bpt("rsc", .78), rcc=bpt("rcc", .6), lcc=bpt("lcc", .55),
           lsc=bpt("lsc", .5), cel=bpt("cel", .8), sma=bpt("sma", .7), renr=bpt("renr", .8), renl=bpt("renl", .8), femr=bpt("ilr", .9), feml=bpt("ill", .9), heart=(370, 610),
           brain=(470, 52), gut=(520, 850), svc=(322, 380), tear_a=C(.38, 3), tear_b=C(1.6, 3))

FL, FLAP, CRIMP, STEEL = "#6E3B6B", "#F6EBD9", "#A9A392", "#5B6168"
def _fl(ident, s0, s1, segs=SEG, w=62.0, on=False):
    h = w / 2; c = h * .52; ww = h * .9; d = side(s0, s1, c, segs=segs); f = side(s0, s1, c - ww / 2, segs=segs)
    return (f'<g id="{ident}" opacity="{1 if on else 0}"><path d="{d}" fill="none" stroke="{FL}" stroke-width="{ww:.1f}"/>'
            f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{ww * .18:.1f}" opacity=".2" transform="translate(-2 -2)"/><path d="{f}" fill="none" stroke="{FLAP}" stroke-width="3.5" stroke-linecap="round"/></g>')
def _tear(ident, s, on=False):
    a, b = C(s - .03, 2.5), C(s + .03, 2.5); m, q = C(s, -5), C(s, 12)
    return (f'<g id="{ident}" opacity="{1 if on else 0}"><path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="#E0584A" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M{m[0]:.0f} {m[1]:.0f} L{q[0]:.0f} {q[1]:.0f}" stroke="#FFF3E2" stroke-width="3" stroke-linecap="round"/></g>')
def _bulge(ident, s0, s1, out, inn, p=1.0, base=31.0, on=False, n=30):
    f = lambda u: math.sin(math.pi * u ** p)
    A = [C(s0 + (s1 - s0) * k / n, base + out * f(k / n)) for k in range(n + 1)]; B = [C(s0 + (s1 - s0) * k / n, -(base + inn * f(k / n))) for k in range(n + 1)]
    P = lambda L: "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in L); ol = PAL["art"][3]
    return (f'<g id="{ident}" opacity="{1 if on else 0}">' + vol(P(A) + " L" + " L".join(f"{x:.1f} {y:.1f}" for x, y in B[::-1]) + " Z", "art", sw=0, lx=.3, ly=.3)
            + f'<path d="{P(A)}" fill="none" stroke="{ol}" stroke-width="3.5" stroke-linecap="round"/><path d="{P(B)}" fill="none" stroke="{ol}" stroke-width="3.5" stroke-linecap="round"/></g>')
def _graft(ident, s0, s1, w=62.0, segs=SEG, on=False, sut=True):
    n = max(3, int(abs(s1 - s0) * 34 * (w / 62) ** -.3)); o = f'<g id="{ident}" opacity="{1 if on else 0}">' + tube(side(s0, s1, 0, segs=segs), w, "graft")
    for k in range(1, n):
        s = s0 + (s1 - s0) * k / n; a, b = C(s, -w / 2 + 3, segs), C(s, w / 2 - 3, segs); o += f'<path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}" stroke="{CRIMP}" stroke-width="2" opacity=".75"/>'
    if sut:
        for s in (s0, s1):
            a, b = C(s, -w / 2 - 2, segs), C(s, w / 2 + 2, segs); o += f'<path class="suture" d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}" fill="none" stroke-dasharray="5 5" style="stroke-width:4"/>'
    return o + '</g>'
def _stent(ident, s0, s1, w=56.0, on=False):
    n = int(abs(s1 - s0) * 40); z = [C(s0 + (s1 - s0) * k / n, (w / 2 - 5) * (1 if k % 2 else -1)) for k in range(n + 1)]
    return (f'<g id="{ident}" opacity="{1 if on else 0}">' + tube(side(s0, s1), w, "graft", cap="round")
            + '<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in z) + f'" fill="none" stroke="{STEEL}" stroke-width="2.6" stroke-linejoin="round" opacity=".85"/></g>')
def _thin(ident, d, kind="neu", w=13, on=False): return f'<g id="{ident}" opacity="{1 if on else 0}">' + tube(d, w, kind, cap="round") + '</g>'
def _rev(d):
    pts = [p.split() for p in d[1:].split(" L")]
    return "M" + " L".join(" ".join(p) for p in pts[::-1])

HEART = "M330 470 C262 500 238 600 292 690 C340 760 450 760 492 680 C524 612 506 520 452 474 C420 452 370 452 330 470 Z"
GUT = "M588 812 C560 800 500 796 478 818 C460 840 500 856 536 854 C572 852 584 878 560 894 C536 910 490 904 470 888"
BRAIN = "M378 56 C380 22 430 6 470 8 C520 6 562 24 562 56 C560 84 520 98 470 98 C420 98 380 86 378 56 Z"

def aorta(brain=False, gut=False, kidneys=False, heart=True):
    """The whole aorta from the front: root, ascending aorta, arch with its three branches (the innominate dividing into the right
    subclavian-axillary and the right carotid; the left carotid; the left subclavian), descending and abdominal aorta with the coeliac,
    superior mesenteric and renal arteries, both iliac-femoral arteries; a small heart. viewBox VB_AO.
    Ids: #ao-body (the aorta) and the branches #ao-inn #ao-rsc #ao-rcc #ao-lcc #ao-lsc #ao-cel #ao-sma #ao-renr #ao-renl #ao-ilr
    #ao-ill (pale one with to(opacity=.3) for malperfusion), #ao-heart; brain=True: #ao-brain (#ao-brain-isc: a grey wash, hidden);
    gut=True: #ao-gut (#ao-gut-isc: the same loops dusky, hidden); kidneys=True: #ao-kid-r, #ao-kid-l.
    HIDDEN, to show:
    a false lumen along the outer curve, in pieces: #ao-fl-asc #ao-fl-arch #ao-fl-isth #ao-fl-desc #ao-fl-abd, and in branches
    #ao-fl-inn #ao-fl-rsc #ao-fl-ill (type A = all five; type B = isth, desc, abd); entry tears #ao-tear-a (ascending) #ao-tear-b
    (just beyond the left subclavian) #ao-tear-arch (a rent along the outer curve of the arch into the bases of the head vessels);
    aneurysms #ao-an-root (pear-shaped root) #ao-an-asc #ao-an-arch #ao-an-desc; blood round the heart #ao-eff;
    grafts #ao-g-root #ao-g-asc #ao-g-hemi (the under-side of the arch) #ao-g-arch (the whole arch with a limb to each head
    vessel); stent grafts #ao-tevar (descending aorta, from the left subclavian down) #ao-fet (a frozen elephant trunk: the short
    stented part beyond an arch graft); cannulas #ao-can-fem (left femoral artery) #ao-can-ax (a side graft on the right axillary
    artery) #ao-can-cen (the distal ascending aorta); #ao-svc (the superior vena cava and right jugular vein) with #ao-can-rcp
    (a cannula in it, for retrograde cerebral perfusion); #ao-acp (two balloon catheters in the innominate and left carotid
    openings: antegrade cerebral perfusion); #ao-clamp (a clamp across the ascending aorta).
    Flow paths: #f-ao-out (valve to bifurcation) #f-ao-true (the same on the inner side) #f-ao-fl-a (through the ascending tear and
    down the false lumen) #f-ao-fl-b (through the tear beyond the subclavian and down) #f-ao-fem (from the femoral cannula up the
    aorta to the arch) #f-ao-ax (from the axillary cannula into the arch and down) #f-ao-rcc #f-ao-lcc (arch to brain)
    #f-ao-rcp (from the caval cannula up the jugular vein to the brain) #f-ao-ill #f-ao-ilr (down each leg) #f-ao-sma.
    Points for labels: AOP; a point on the centre line: C(s, d) (landmarks in S)."""
    o = DEFS
    for k in ("inn", "rsc", "rcc", "lcc", "lsc", "cel", "sma", "renr", "renl", "ilr", "ill"): o += tube(_cd(BR[k][0]), BR[k][1], "art", f"ao-{k}")
    o += tube("M400 480 C392 380 420 280 500 250 C590 220 640 290 640 380 L640 824", 62, "art", "ao-body")
    o += f'<path id="ao-eff" d="{HEART}" fill="#B8322A" stroke="#7A1E19" stroke-width="3" opacity="0" transform="translate(375 606) scale(1.17) translate(-375 -606)"/>'
    if kidneys:
        for k, x, f in (("r", 540, 1), ("l", 740, -1)):
            o += vol(f"M{x} 752 C{x - 30 * f} 748 {x - 44 * f} 780 {x - 38 * f} 812 C{x - 32 * f} 842 {x - 4 * f} 846 {x + 6 * f} 824 C{x + 12 * f} 808 {x - 6 * f} 800 {x - 4 * f} 786 C{x - 2 * f} 772 {x + 10 * f} 760 {x} 752 Z", "liver", f"ao-kid-{k}")
    if gut: o += tube(GUT, 22, "atr", "ao-gut", cap="round") + '<g id="ao-gut-isc" opacity="0">' + tube(GUT, 22, "liver", cap="round") + '</g>'
    # dissection
    for name, a, b in (("asc", .1, S["inn"]), ("arch", S["inn"], S["isth"] - .08), ("isth", S["isth"] - .08, 2.0), ("desc", 2.0, S["diaph"]), ("abd", S["diaph"], 3.0)): o += _fl(f"ao-fl-{name}", a, b)
    o += _fl("ao-fl-inn", 0, 1, (BR["inn"][0],), 28) + _fl("ao-fl-rsc", 0, 1, (BR["rsc"][0],), 20) + _fl("ao-fl-ill", 0, 1, (BR["ill"][0],), 34)
    o += _tear("ao-tear-a", .38) + _tear("ao-tear-b", 1.6)
    jag = [C(S["inn"] - .1 + k * .03, 27 + (5 if k % 2 else -4)) for k in range(int((S["lsc"] + .12 - S["inn"] + .1) / .03) + 1)]
    o += '<path id="ao-tear-arch" d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in jag) + '" fill="none" stroke="#7A1E19" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" opacity="0"/>'
    # grafts and stents
    o += _graft("ao-g-asc", .15, .8) + _graft("ao-g-hemi", .8, 1.0) + '<g id="ao-g-arch" opacity="0">' + _graft("", .8, S["isth"] - .04, on=True).replace(' id=""', "")
    for k in ("inn", "lcc", "lsc"): o += _graft("", 0, .5, BR[k][1], (BR[k][0],), on=True, sut=False).replace(' id=""', "")
    o += '</g>' + _stent("ao-tevar", S["lsc"] + .12, 2.56) + _stent("ao-fet", S["isth"] - .04, 2.12)
    if heart: o += vol(HEART, "mus", "ao-heart") + artery("M414 490 C444 524 472 584 468 652", 8) + artery("M380 486 C340 520 300 590 306 660", 8)
    o += _graft("ao-g-root", .0, .15, 66) + _bulge("ao-an-root", 0, .34, 34, 30, p=.62) + _bulge("ao-an-asc", .12, .82, 30, 18) + _bulge("ao-an-arch", .78, 1.62, 28, 10) + _bulge("ao-an-desc", 1.62, 2.6, 26, 20)
    if brain:
        o += vol(BRAIN, "atr", "ao-brain", lx=.35, ly=.3) + '<path d="M410 40 C430 30 444 46 462 36 M480 26 C500 40 520 26 540 42 M400 68 C424 60 440 78 468 70 M490 74 C510 62 530 80 548 66 M470 12 L470 94" fill="none" stroke="#B5645A" stroke-width="2.5" stroke-linecap="round" opacity=".7"/>'
        o += f'<path id="ao-brain-isc" d="{BRAIN}" fill="#7F8CA8" opacity="0"/>'
    # veins, cannulas, catheters, clamp
    o += '<g id="ao-svc" opacity="0">' + tube("M322 540 L322 250 C322 196 372 140 420 84", 36, "ven") + '</g>' + _thin("ao-can-rcp", "M214 372 L318 398", "neu", 14)
    o += _thin("ao-can-fem", "M700 1028 C692 990 684 960 672 928", "neu", 14) + '<g id="ao-can-ax" opacity="0">' + tube("M%.0f %.0f L%.0f %.0f" % (*bpt("rsc", .78), bpt("rsc", .78)[0] - 14, bpt("rsc", .78)[1] - 92), 18, "graft") + '</g>'
    cen = C(.66, 24); o += _thin("ao-can-cen", f"M{cen[0] - 96:.0f} {cen[1] - 70:.0f} L{cen[0]:.0f} {cen[1]:.0f}", "neu", 14)
    acp = ""
    for k in ("inn", "lcc"):
        a, b = C(1.02, -8), bpt(k, .34); acp += f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="#2F6FA8" stroke-width="4.5" stroke-linecap="round" fill="none"/><circle cx="{b[0]:.0f}" cy="{b[1]:.0f}" r="8" fill="#DCEBFA" stroke="#2F6FA8" stroke-width="3"/>'
    o += f'<g id="ao-acp" opacity="0">{acp}</g>'
    a, b = C(.6, -52), C(.6, 52); o += f'<g id="ao-clamp" opacity="0"><path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="{STEEL}" stroke-width="11" stroke-linecap="round"/><path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="#C9CED4" stroke-width="4" stroke-linecap="round"/></g>'
    # flows
    ill, ilr, inn, rcc, lcc, rsc = (side(0, 1, 0, 12, (BR[k][0],)) for k in ("ill", "ilr", "inn", "rcc", "lcc", "rsc"))
    o += _fp("f-ao-out", side(0, 3, 0)) + _fp("f-ao-true", side(.02, 3, -10)) + _fp("f-ao-fl-a", side(.08, .38, -8) + " L" + side(.4, 3, 16)[1:]) + _fp("f-ao-fl-b", side(1.2, 1.6, -8) + " L" + side(1.62, 3, 16)[1:])
    o += _fp("f-ao-fem", _rev(ill) + " L" + side(3, .9, 0)[1:]) + _fp("f-ao-ax", _rev(rsc) + " L" + _rev(inn)[1:] + " L" + side(S["inn"], 2.6, 0)[1:])
    o += _fp("f-ao-rcc", inn + " L" + rcc[1:]) + _fp("f-ao-lcc", lcc) + _fp("f-ao-rcp", "M214 372 L318 398 L322 250 C322 196 372 140 420 84")
    return o + _fp("f-ao-ill", ill) + _fp("f-ao-ilr", ilr) + _fp("f-ao-sma", side(0, 1, 0, 10, (BR["sma"][0],)))

def flon(kind="A", cue=None, dur=1.2, note=None, **kw):
    """The steps that lay the false lumen of a type "A" (root to iliac) or type "B" (from the left subclavian down) dissection, with its entry tear."""
    from sb import to
    names = (["asc", "arch"] if kind == "A" else []) + ["isth", "desc", "abd"]
    out = [to(f"#ao-tear-{kind.lower()}", cue, opacity=1, dur=.4, **kw)] + [to(f"#ao-fl-{n}", cue, opacity=1, dur=dur * .5, at=.3 + k * dur * .3) for k, n in enumerate(names)]
    if note: out[0]["note"] = note
    return out

def ct_aorta(ident="cta"):
    """The chest as the CT scanner shows it at the level of the pulmonary artery, with contrast, on its black film. viewBox VB_CT.
    As on every CT: the front is up, the patient's left is on the picture's right. #cta-asc (ascending aorta, on the picture's left of
    the pulmonary trunk #cta-pa) #cta-desc (descending aorta, beside the spine). Hidden: #cta-fl-a and #cta-fl-d (the false lumen,
    a greyer half with the dark line of the flap) in each; #cta-eff (blood in front of the heart's vessels). Texts on the film need class "inv"."""
    BR_, SOFT, BONE, AIR = "#F2F1EC", "#7C7D84", "#FBFBF8", "#15161A"
    o = '<rect x="100" y="70" width="800" height="700" rx="26" fill="#0E0F12"/><ellipse cx="500" cy="424" rx="366" ry="300" fill="#8E8F96"/><ellipse cx="500" cy="424" rx="344" ry="278" fill="' + SOFT + '"/>'
    o += f'<path d="M452 232 C380 200 250 236 196 330 C150 420 170 560 250 630 C330 690 420 640 428 560 C434 470 420 400 404 330 C410 290 440 262 452 232 Z" fill="{AIR}"/>'
    o += f'<path d="M560 250 C640 200 760 240 806 334 C850 424 830 560 750 630 C690 680 640 650 640 590 C700 560 700 470 640 440 C640 380 610 330 590 300 C580 280 566 266 560 250 Z" fill="{AIR}"/>'
    for x, y, r in ((300, 380, 7), (268, 470, 6), (330, 540, 6), (720, 400, 7), (744, 500, 6), (690, 320, 5), (240, 400, 4), (770, 440, 4)): o += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#A5A6AC"/>'
    o += f'<rect x="448" y="150" width="104" height="34" rx="15" fill="{BONE}"/><path d="M450 640 C450 596 550 596 550 640 C560 690 540 716 500 716 C460 716 440 690 450 640 Z" fill="{BONE}"/><circle cx="500" cy="690" r="17" fill="{SOFT}"/>'
    o += f'<path d="M470 720 L456 760 M530 720 L544 760" stroke="{BONE}" stroke-width="14" stroke-linecap="round"/>'
    o += f'<circle id="{ident}-svc" cx="386" cy="376" r="22" fill="#D9D8D2"/><path id="{ident}-pa" d="M510 300 C540 270 590 280 600 320 C620 350 640 390 690 410 C676 432 640 430 606 410 C580 440 520 450 470 440 C440 436 420 420 410 410 C440 408 470 400 500 380 C490 350 494 320 510 300 Z" fill="#DDDCD6"/>'
    o += f'<circle id="{ident}-asc" cx="444" cy="318" r="56" fill="{BR_}"/><circle id="{ident}-desc" cx="598" cy="548" r="40" fill="{BR_}"/>'
    o += f'<g id="{ident}-fl-a" opacity="0"><path d="M398 286 C430 300 470 330 492 348 A56 56 0 0 1 398 286 Z" fill="#A9AAB0"/><path d="M398 286 C430 300 470 330 492 348" fill="none" stroke="#2B2C31" stroke-width="5" stroke-linecap="round"/></g>'
    o += f'<g id="{ident}-fl-d" opacity="0"><path d="M572 518 C590 536 610 560 624 578 A40 40 0 0 0 572 518 Z" fill="#A9AAB0"/><path d="M572 518 C590 536 610 560 624 578" fill="none" stroke="#2B2C31" stroke-width="5" stroke-linecap="round"/></g>'
    return o + f'<path id="{ident}-eff" d="M376 268 C400 232 480 224 540 250 C590 262 620 290 624 316 C600 296 560 280 520 276 C476 250 410 256 386 300 Z" fill="#B9BAC0" opacity="0"/>'

VB_AO, VB_ARCH, VB_CT = "190 0 640 1030", "200 0 620 560", "90 60 820 720"
def on(svg, *ids):
    """The drawing with these hidden parts visible from the start: on(aorta(), *FLA, "ao-eff")."""
    import re
    for i in ids: svg = re.sub(r'(id="%s"[^>]*?) opacity="0"' % re.escape(i), r'\1', svg)
    return svg
# the parts of a type A and of a type B dissection, for on()
FLA = ("ao-fl-asc", "ao-fl-arch", "ao-fl-isth", "ao-fl-desc", "ao-fl-abd", "ao-tear-a"); FLB = ("ao-fl-isth", "ao-fl-desc", "ao-fl-abd", "ao-tear-b")
SHEET = [("aorta()", lambda: aorta(brain=True, gut=True, kidneys=True), VB_AO), ("type A", lambda: on(aorta(brain=True), *FLA, "ao-eff"), VB_AO), ("type B, gut", lambda: on(aorta(gut=True, kidneys=True), *FLB, "ao-gut-isc"), VB_AO),
         ("root aneurysm", lambda: on(aorta(), "ao-an-root"), VB_AO), ("ascending + arch aneurysm", lambda: on(aorta(), "ao-an-asc", "ao-an-arch"), VB_AO),
         ("root + ascending + hemi-arch graft", lambda: on(aorta(), "ao-g-root", "ao-g-asc", "ao-g-hemi", "ao-fl-isth", "ao-fl-desc", "ao-fl-abd"), VB_AO),
         ("total arch, ACP, brain", lambda: on(aorta(brain=True), "ao-g-asc", "ao-g-arch", "ao-acp"), VB_ARCH), ("arch tear, clamp, central cannula", lambda: on(aorta(brain=True), "ao-fl-asc", "ao-fl-arch", "ao-tear-arch", "ao-clamp", "ao-can-cen"), VB_ARCH),
         ("TEVAR over tear b", lambda: on(aorta(), "ao-fl-desc", "ao-fl-abd", "ao-tevar"), VB_AO), ("frozen elephant trunk", lambda: on(aorta(), "ao-g-asc", "ao-g-arch", "ao-fet", "ao-fl-desc", "ao-fl-abd"), VB_AO),
         ("femoral cannula, SVC + RCP, axillary dissected", lambda: on(aorta(brain=True), *FLA, "ao-fl-inn", "ao-fl-rsc", "ao-can-fem", "ao-svc", "ao-can-rcp", "ao-can-ax", "ao-an-desc"), VB_AO),
         ("ct_aorta()", lambda: ct_aorta(), VB_CT), ("ct, type A", lambda: on(ct_aorta(), "cta-fl-a", "cta-fl-d", "cta-eff"), VB_CT)]


# ---- a stent graft that must cover the left subclavian artery, with a mammary graft that depends on it ----
LSA = dict(lima="M628 196 C640 250 600 330 540 420 C490 496 430 560 396 618", vert="M642 184 C646 150 648 110 650 66", csb="M538 150 C580 106 660 106 712 162")
def _sac(ident, s, r=30, on=False):
    """A false aneurysm: a round sac on the inner curve of the aorta at s, joined to it by a short neck."""
    (x0, y0), (x1, y1) = C(s, -24), C(s, -(31 + r * .8)); ol = PAL["art"][3]
    return (f'<g id="{ident}" opacity="{1 if on else 0}"><path d="M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f}" stroke="{ol}" stroke-width="26" stroke-linecap="round"/>' + vol(ring(x1, y1, r), "art", sw=3.5)
            + f'<path d="M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f}" stroke="{PAL["art"][1]}" stroke-width="19" stroke-linecap="round"/></g>')
def lsa_kit():
    """Laid over aorta(): #ao-vert (the left vertebral artery) #ao-lima (a mammary graft from the left subclavian artery to the front of the heart)
    and, hidden until shown: #ao-pseudo (a false aneurysm at the isthmus) #ao-tevar2 (a stent graft from just beyond the left carotid down the
    descending aorta, ACROSS the mouth of the left subclavian) #ao-csb (a carotid-subclavian bypass) #ao-ant-isc (the front of the heart dusky).
    Flows: #f-ao-lima (arch, subclavian, mammary graft, heart) #f-ao-csb (up the carotid, through the bypass, back along the subclavian and down
    the mammary graft) #f-ao-vert (up the vertebral artery)."""
    o = tube(LSA["vert"], 9, "art", "ao-vert", cap="round") + _sac("ao-pseudo", 1.62) + _stent("ao-tevar2", 1.2, 2.2)
    o += tube(LSA["lima"], 9, "art", "ao-lima", cap="round") + f'<g id="ao-csb" opacity="0">{tube(LSA["csb"], 16, "graft", cap="round")}</g>'
    o += '<ellipse id="ao-ant-isc" cx="392" cy="628" rx="44" ry="56" fill="#6F6A8E" opacity="0"/>'
    o += f'<path id="f-ao-lima" d="M596 252 C600 215 612 200 628 196 {LSA["lima"][LSA["lima"].index("C"):]}" fill="none" stroke="none"/>'
    o += f'<path id="f-ao-csb" d="M533 240 L536 152 {LSA["csb"][LSA["csb"].index("C"):]} C690 170 652 178 628 196 {LSA["lima"][LSA["lima"].index("C"):]}" fill="none" stroke="none"/>'
    return o + f'<path id="f-ao-vert" d="M596 252 C600 215 620 196 642 184 {LSA["vert"][LSA["vert"].index("C"):]}" fill="none" stroke="none"/>'
SHEET += [("lsa_kit: covered subclavian, bypass", lambda: on(aorta() + lsa_kit(), "ao-pseudo", "ao-tevar2", "ao-csb", "ao-ant-isc"), VB_AO), ("lsa_kit: before", lambda: on(aorta() + lsa_kit(), "ao-pseudo"), VB_AO)]
