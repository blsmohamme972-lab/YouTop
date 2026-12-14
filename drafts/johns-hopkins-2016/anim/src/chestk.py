"""chestk: the chest from the front, as on a chest film but drawn as anatomy: THE PATIENT'S RIGHT IS ON THE PICTURE'S LEFT."""
from atlas import *
from atlas import _id

RL = "M446 262 C392 206 304 232 254 332 C204 440 172 600 182 716 C232 760 384 742 434 702 C446 600 450 420 446 262 Z"
LL = "M554 262 C608 206 696 232 746 332 C796 440 828 600 818 716 C770 758 664 750 604 706 C574 650 600 566 574 486 C560 424 552 330 554 262 Z"
HEART = "M474 392 C444 430 434 520 446 600 C452 650 482 680 532 694 C592 710 652 708 680 680 C696 648 668 580 640 520 C612 460 584 404 556 380 C532 362 494 366 474 392 Z"
CHP = dict(rul=(318, 360), rll=(300, 640), lul=(690, 370), lll=(716, 640), heart=(560, 560), trachea=(500, 200), rupv=(396, 452))

def dome_d(side="l", top=706):
    """One half of the diaphragm with what lies under it, a closed shape. side "l" is the PATIENT'S left (the picture's right).
    top: the height of its summit: 706 normal, about 590 when it is raised (paralysed)."""
    if side == "r": return f"M140 840 L140 772 C196 {top + 16} 268 {top - 6} 330 {top} C392 {top + 6} 440 {top + 30} 486 772 L486 840 Z"
    return f"M514 840 L514 772 C560 {top + 30} 608 {top + 6} 670 {top} C732 {top - 6} 804 {top + 16} 860 772 L860 840 Z"

def _nerve(d, i): return f'<g id="{i}"><path d="{d}" fill="none" stroke="#7C6414" stroke-width="10" stroke-linecap="round"/><path class="body" d="{d}" fill="none" stroke="#E8C63A" stroke-width="6" stroke-linecap="round"/></g>'

def chest(ident="ch", veins=True, dia=False):
    """The chest from the front: both lungs with their fissures, the trachea and main bronchi, the aortic knob, the heart.
    viewBox "150 130 700 680". THE PATIENT'S RIGHT LUNG IS ON THE PICTURE'S LEFT.
    Ids: #ch-lungr #ch-lungl #ch-heart #ch-trachea #ch-ao; hidden washes of fluid (show them or raise their opacity): #ch-ed-ru (the upper
    and middle zones of the right lung) #ch-ed-r (the whole right lung) #ch-ed-l (the whole left lung); #ch-eff-r, #ch-eff-l (a pleural
    effusion at each base). dia=True: both halves of the diaphragm as shapes that can rise, #ch-dia-r and #ch-dia-l (one path each: morph
    it with to("#ch-dia-l", attr={"d": dome_d("l", 590)})), both phrenic nerves on the pericardium, #ch-phr-r and #ch-phr-l, and a cold
    wash round the heart, #ch-cold (hidden). veins=True: #ch-rupv, the right upper pulmonary vein, with the flow path #f-ch-rupv that runs BACKWARDS
    along it, from the heart into the right upper lobe, and #f-ch-in, air down the trachea. Points: chestk.CHP."""
    cr, cl = _id(), _id(); W = "#7F9CC9"
    o = DEFS + f'<defs><clipPath id="{cr}"><path d="{RL}"/></clipPath><clipPath id="{cl}"><path d="{LL}"/></clipPath></defs>'
    o += tube("M500 130 L500 300", 36, "tis", f"{ident}-trachea") + tube("M500 286 C478 318 452 338 420 352", 24, "tis", cap="round") + tube("M500 286 C524 320 556 342 590 360", 24, "tis", cap="round")
    o += "".join(f'<path d="M483 {y} L517 {y}" stroke="#A8935F" stroke-width="2.5" opacity=".6"/>' for y in range(150, 290, 22))
    o += vol(RL, "lung", f"{ident}-lungr", lx=.6, ly=.2) + vol(LL, "lung", f"{ident}-lungl", lx=.35, ly=.2)
    o += '<path d="M214 520 C290 500 370 440 442 400 M250 408 C310 420 380 428 444 428 M592 470 C660 520 740 560 806 600" fill="none" stroke="#A8726A" stroke-width="3" opacity=".55" stroke-linecap="round"/>'
    o += f'<path id="{ident}-ed-ru" d="M150 130 H470 V470 C380 500 280 520 150 540 Z" fill="{W}" opacity="0" clip-path="url(#{cr})"/>'
    o += f'<path id="{ident}-ed-r" d="M150 130 H470 V800 H150 Z" fill="{W}" opacity="0" clip-path="url(#{cr})"/><path id="{ident}-ed-l" d="M530 130 H850 V800 H530 Z" fill="{W}" opacity="0" clip-path="url(#{cl})"/>'
    o += f'<path id="{ident}-eff-r" d="M150 640 C250 610 360 650 470 660 V800 H150 Z" fill="#5E7FBF" opacity="0" clip-path="url(#{cr})"/><path id="{ident}-eff-l" d="M530 660 C640 650 750 610 850 640 V800 H530 Z" fill="#5E7FBF" opacity="0" clip-path="url(#{cl})"/>'
    if veins: o += tube("M470 470 C440 452 404 440 372 410 C350 388 336 366 322 340", 15, "art", f"{ident}-rupv", cap="round") + '<path id="f-ch-rupv" d="M486 480 C440 452 404 440 372 410 C350 388 330 356 300 318" fill="none" stroke="none"/>'
    if dia:
        for sd in "rl": o += f'<path id="{ident}-dia-{sd}" d="{dome_d(sd)}" fill="#EAD9BF" stroke="#A8726A" stroke-width="5" stroke-linejoin="round"/>'
        o += f'<ellipse id="{ident}-cold" cx="560" cy="545" rx="176" ry="196" fill="#9CC3E6" opacity="0"/>'
    o += tube("M512 404 C500 336 522 300 552 304 C578 308 584 342 574 392", 34, "art", f"{ident}-ao")
    o += vol(HEART, "mus", f"{ident}-heart", lx=.35, ly=.25)
    if dia: o += _nerve("M452 136 C448 230 452 320 462 392 C440 440 432 520 440 600 C444 650 452 690 458 712", f"{ident}-phr-r") + _nerve("M588 136 C592 210 596 290 600 350 C612 420 640 500 660 560 C680 620 694 670 696 712", f"{ident}-phr-l")
    else: o += '<path d="M168 748 C262 706 396 706 462 744 M540 748 C628 710 756 708 832 746" fill="none" stroke="#A8726A" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
    return o + '<path id="f-ch-in" d="M500 130 L500 290" fill="none" stroke="none"/>'

VB_CH = "150 130 700 680"
SHEET = [("chest()", lambda: chest(), VB_CH), ("oedema of the right upper zones", lambda: chest().replace('id="ch-ed-ru" ', 'id="ch-ed-ru" style="opacity:.6" '), VB_CH)]


# ---- the pulmonary arteries on chest(), old clots in them, and the lung scan ----
PAT = ("M548 474 C542 444 524 420 502 406", "M506 410 C470 404 440 414 410 436", "M500 406 C540 382 570 386 596 410")       # trunk, right artery, left artery
PAB = [("M412 436 C380 410 340 372 310 330", 14), ("M410 438 C360 452 310 470 262 500", 13), ("M410 440 C380 500 340 580 290 660", 16),
       ("M596 408 C630 380 664 346 690 310", 14), ("M598 412 C650 440 700 470 752 500", 12), ("M598 414 C640 480 690 580 740 660", 16)]
def _cub(d): v = [float(t) for t in d.replace("M", "").replace("C", "").split()]; return [(v[i], v[i + 1]) for i in range(0, 8, 2)]
def _part(d, t0, t1):
    """The piece of a one-curve path between t0 and t1."""
    P = _cub(d); L = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    def split(P, t):
        a, b, c = L(P[0], P[1], t), L(P[1], P[2], t), L(P[2], P[3], t); e, f = L(a, b, t), L(b, c, t); g = L(e, f, t); return [P[0], a, e, g], [g, f, c, P[3]]
    Q = split(P, t1)[0]; Q = split(Q, t0 / t1)[1] if t0 > 0 else Q
    return "M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f" % tuple(c for p in Q for c in p)
def _wedge(i, n=270, half=96):
    """The wedge of lung beyond branch i (a triangle that reaches past the pleura; clip it to the lung)."""
    P = _cub(PAB[i][0]); a = tuple((P[0][j] + 3 * P[1][j] + 3 * P[2][j] + P[3][j]) / 8 for j in (0, 1)); dx, dy = P[3][0] - a[0], P[3][1] - a[1]; m = (dx * dx + dy * dy) ** .5; dx, dy = dx / m, dy / m
    return f"M{a[0]:.0f} {a[1]:.0f} L{a[0] + dx * n - dy * half:.0f} {a[1] + dy * n + dx * half:.0f} L{a[0] + dx * n + dy * half:.0f} {a[1] + dy * n - dx * half:.0f} Z"
def pa_tree(blocked=(1, 2, 3), ident="pa"):
    """The pulmonary arteries laid over chest(): the trunk, the right and left artery (#pa-main) and three branches in each lung, #pa-b0..#pa-b5
    (0 1 2 = upper, middle, lower branch of the PATIENT'S RIGHT lung, on the picture's left; 3 4 5 = upper, lingular, lower of the left lung).
    For each branch in `blocked`, hidden until shown: #pa-clot<i> (an old, organised clot lining its first part), #pa-dead<i> (the branch beyond it
    gone pale) and #pa-wedge<i> (the wedge of lung it fed, without blood). Flows: #f-pa0..5 (from the heart along the trunk into each branch)."""
    o = f'<defs><clipPath id="{ident}-cr"><path d="{RL}"/></clipPath><clipPath id="{ident}-cl"><path d="{LL}"/></clipPath></defs>'
    for i in blocked: o += f'<g clip-path="url(#{ident}-c{"r" if i < 3 else "l"})"><path id="{ident}-wedge{i}" d="{_wedge(i)}" fill="#C4C8D4" opacity="0"/></g>'
    o += "".join(tube(d, w, "ven", f"{ident}-b{i}", cap="round") for i, (d, w) in enumerate(PAB))
    o += f'<g id="{ident}-main">' + tube(PAT[1], 26, "ven", cap="round") + tube(PAT[2], 26, "ven", cap="round") + tube(PAT[0], 34, "ven", cap="round") + '</g>'
    for i in blocked:
        d, w = PAB[i]
        o += f'<path id="{ident}-dead{i}" d="{_part(d, .5, 1)}" fill="none" stroke="#EFEAE2" stroke-width="{w + 2}" stroke-linecap="round" opacity="0"/>'
        o += (f'<g id="{ident}-clot{i}" opacity="0"><path d="{_part(d, .1, .55)}" fill="none" stroke="{PAL["tis"][4]}" stroke-width="{w - 1}" stroke-linecap="round"/>'
              f'<path d="{_part(d, .1, .55)}" fill="none" stroke="{PAL["tis"][1]}" stroke-width="{w - 5}" stroke-linecap="round"/></g>')
    for i, (d, w) in enumerate(PAB): o += f'<path id="f-{ident}{i}" d="{PAT[0]} {PAT[1 if i < 3 else 2][PAT[1 if i < 3 else 2].index("C"):]} {d[d.index("C"):]}" fill="none" stroke="none"/>'
    return o
def vq(ident="vq", x=200, y=200, s=.42, blocked=(), hide=False):
    """One view of a lung scan on its dark film, 700*s wide and 610*s high from (x, y): both lungs as a cloud of grains. blocked: the branches of
    pa_tree() whose wedges show no grains, #<id>-def (hide=True: hidden until shown). An empty `blocked` is a ventilation scan, or a normal one."""
    p = _id(); F = "#15161A"
    o = f'<g transform="translate({x} {y}) scale({s}) translate(-150 -180)"><defs><pattern id="{p}" width="13" height="13" patternUnits="userSpaceOnUse"><circle cx="3" cy="4" r="2.6" fill="#F4F3EE"/><circle cx="10" cy="9" r="2.2" fill="#DCDBD4"/><circle cx="8" cy="2" r="1.6" fill="#BEBDB6"/></pattern>'
    o += f'<clipPath id="{p}r"><path d="{RL}"/></clipPath><clipPath id="{p}l"><path d="{LL}"/></clipPath></defs><rect x="150" y="180" width="700" height="610" rx="30" fill="{F}"/>'
    o += "".join(f'<path d="{d}" fill="#4A4C55"/><path d="{d}" fill="url(#{p})"/>' for d in (RL, LL))
    o += f'<g id="{ident}-def" opacity="{0 if hide else 1}">' + "".join(f'<g clip-path="url(#{p}{"r" if i < 3 else "l"})"><path d="{_wedge(i)}" fill="{F}"/></g>' for i in blocked) + '</g>'
    return o + '</g>'
def _allon(s):
    return s.replace('opacity="0"', 'opacity="1"')
SHEET += [("chest + pa_tree", lambda: chest(veins=False) + pa_tree(), VB_CH), ("clots, dead branches, wedges", lambda: chest(veins=False) + _allon(pa_tree()), VB_CH),
          ("vq: ventilation | perfusion", lambda: vq("v", 160, 160, .46) + vq("q", 520, 160, .46, (1, 2, 3)), "150 130 700 400")]


ICD_LEAD = "M690 250 C650 200 580 190 522 214 C478 234 466 300 470 380 C474 470 520 560 590 624 C616 646 634 656 652 664"
def icd(on=False, ident="icd"):
    """An implanted defibrillator laid over chest(): the can under the PATIENT'S left collar bone (the picture's right), its lead through the veins into
    the right ventricle with the shock coil at its end. #icd (all; hidden unless on=True), #icd-flash (a flash over the heart, hidden: the shock)."""
    st = PAL["steel"]
    o = f'<g id="{ident}" opacity="{1 if on else 0}"><path d="{ICD_LEAD}" fill="none" stroke="{st[4]}" stroke-width="8" stroke-linecap="round"/><path d="{ICD_LEAD}" fill="none" stroke="{st[1]}" stroke-width="4" stroke-linecap="round"/>'
    o += f'<path d="{_part(ICD_LEAD.replace(" C", "|").split("|")[0] and "M520 560 C546 590 590 630 652 664", 0, 1)}" fill="none" stroke="{st[3]}" stroke-width="12" stroke-linecap="round" stroke-dasharray="3 5"/>'
    o += f'<rect x="668" y="214" width="104" height="80" rx="30" fill="{st[1]}" stroke="{st[4]}" stroke-width="4"/><rect x="684" y="206" width="52" height="20" rx="8" fill="{st[0]}" stroke="{st[4]}" stroke-width="3"/><path d="M690 262 L750 262" stroke="{st[3]}" stroke-width="4" stroke-linecap="round"/></g>'
    return o + f'<path id="{ident}-flash" d="M474 392 C444 430 434 520 446 600 C452 650 482 680 532 694 C592 710 652 708 680 680 C696 648 668 580 640 520 C612 460 584 404 556 380 C532 362 494 366 474 392 Z" fill="#FFE27A" opacity="0"/>'
SHEET += [("chest + icd", lambda: chest(veins=False) + icd(True), VB_CH)]
