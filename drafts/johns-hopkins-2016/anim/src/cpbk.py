"""cpbk: the heart-lung machine's physiology for the plate look: the oxygen dissociation curve, a capillary in the heart muscle."""
from atlas import *
from propk import txt, GREY

OC = dict(x=150, y=620, w=720, h=460)

def oc_pt(p, p50=27, x=150, y=620, w=720, h=460):
    """Where the curve of haemoglobin with half-saturation at p50 mmHg passes at an oxygen tension of p mmHg."""
    s = p ** 2.7 / (p50 ** 2.7 + p ** 2.7) if p > 0 else 0.0
    return (x + w * p / 100.0, y - h * s)

def oc_d(p50=27): return "M" + " L".join("%.1f %.1f" % oc_pt(p, p50) for p in range(0, 101, 2))

def o2curve(ident="oc", p50=27, tissue=30):
    """The oxygen dissociation curve on its axes (tension 0 to 100 mmHg across, saturation 0 to 100% up). viewBox about "40 60 920 700".
    Ids: #oc-curve (one path: to("#oc-curve", attr={"d": oc_d(9)}) moves it to the left, as cold does), #oc-tis (a dashed line at the
    tension of the tissue), #oc-dot (a ring on the curve there: to(attr={"cy": oc_pt(30, 9)[1]})), #oc-rel (a green bar from full
    saturation down to the ring: what haemoglobin gives up; to(attr={"d": oc_rel(9)}))."""
    x, y, w, h = OC["x"], OC["y"], OC["w"], OC["h"]; tx, ty = oc_pt(tissue, p50)
    o = f'<path d="M{x} {y - h - 30} L{x} {y} L{x + w + 20} {y}" fill="none" stroke="{GREY}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    for p in (0, 20, 40, 60, 80, 100): o += f'<path d="M{x + w * p / 100:.0f} {y} l0 14" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>' + txt(x + w * p / 100, y + 52, str(p), cls="s")
    for sat in (50, 100): o += f'<path d="M{x} {y - h * sat / 100:.0f} l-14 0" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>' + txt(x - 24, y - h * sat / 100 + 11, f"{sat}%", cls="s", anchor="end")
    o += f'<path d="M{x} {y - h} L{x + w} {y - h}" stroke="{GREY}" stroke-width="2" stroke-dasharray="4 10" opacity=".5"/>'
    o += f'<path id="{ident}-tis" d="M{tx:.0f} {y} L{tx:.0f} {y - h}" stroke="#5563B8" stroke-width="5" stroke-dasharray="10 10" fill="none"/>'
    o += f'<path id="{ident}-rel" d="{oc_rel(p50, tissue)}" stroke="#2E7D66" stroke-width="18" stroke-linecap="butt" fill="none"/>'
    o += f'<path id="{ident}-curve" d="{oc_d(p50)}" fill="none" stroke="#D63C20" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
    return o + f'<circle id="{ident}-dot" cx="{tx:.0f}" cy="{ty:.0f}" r="17" fill="#FBF9F4" stroke="#25282D" stroke-width="7"/>'

def oc_rel(p50=27, tissue=30):
    tx, ty = oc_pt(tissue, p50); return f"M{tx:.0f} {OC['y'] - OC['h']} L{tx:.0f} {ty:.0f}"

VB_OC = "40 60 920 700"


def capillary(ident="cap"):
    """A capillary running through heart muscle, cut lengthwise: plasma, red cells that carry oxygen on their haemoglobin (white dots on
    each cell), oxygen dissolved in the plasma (blue dots). viewBox VB_CAP; the band above y 120 is left empty for a legend.
    Ids: #cap-cells (the row of red cells: to("#cap-cells", x=220, dur=5, ease="none", repeat=8) runs them past: 220 is one spacing),
    #cap-dis (the dissolved oxygen standing in the plasma), #cap-mus (the muscle below); flow paths #f-cap-1 ... #f-cap-4 from the
    plasma down into the muscle."""
    c = "cap-clip"
    o = cel("M40 128 L960 128 L960 176 L40 176 Z", "muscle", ident + "-mus0", hatch=True) + cel("M40 424 L960 424 L960 800 L40 800 Z", "muscle", ident + "-mus", hatch=True)
    o += f'<defs><clipPath id="{c}"><rect x="40" y="184" width="920" height="232"/></clipPath></defs><rect x="40" y="180" width="920" height="240" fill="#F6E3BC"/>'
    o += '<path d="M40 180 L960 180 M40 420 L960 420" stroke="#B03D31" stroke-width="9" fill="none"/>'
    cells = ""
    for k in range(-1, 6):
        x, y = 70 + 220 * k, (280 if k % 2 else 322)
        cells += (f'<ellipse cx="{x}" cy="{y}" rx="66" ry="42" fill="#D9584A" stroke="#8C2B21" stroke-width="4"/><ellipse cx="{x}" cy="{y}" rx="32" ry="17" fill="#C2463A"/>'
                  + "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="10" fill="#FFFFFF" stroke="#2D6CB0" stroke-width="3.5"/>' for dx, dy in ((-40, -14), (38, -18), (-34, 18), (42, 14))))
    o += f'<g clip-path="url(#{c})"><g id="{ident}-cells">{cells}</g></g>'
    o += f'<g id="{ident}-dis">' + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#BFE0FF" stroke="#2D6CB0" stroke-width="3"/>' for x, y in ((150, 214), (300, 396), (372, 222), (520, 390), (600, 212), (746, 392), (838, 218), (916, 384), (86, 388))) + '</g>'
    for i, d in enumerate(("M210 330 C216 430 232 540 256 690", "M420 250 C430 410 446 540 470 716", "M640 340 C640 450 660 560 678 680", "M830 270 C836 410 846 560 862 730"), 1): o += f'<path id="f-{ident}-{i}" d="{d}" fill="none" stroke="none"/>'
    return o

VB_CAP = "40 40 920 760"
SHEET = [("o2curve()", lambda: o2curve(), VB_OC), ("capillary()", lambda: capillary(), VB_CAP)]


# ---- the veins of the heart, for retrograde cardioplegia (laid over cabgk.heart_front(), viewBox "0 0 1000 950") ----
CV = dict(gcv="M862 544 C852 514 832 498 802 486 C762 470 720 460 698 464 C686 468 690 492 700 528 C708 560 716 600 722 650 C730 720 744 780 752 826 C756 850 752 868 742 880",
          mar="M806 490 C828 540 836 604 822 700 C816 732 804 760 788 786", cs="M862 548 C866 620 826 712 748 764 C700 792 600 818 500 822 C440 824 390 816 350 800",
          mcv="M424 818 C504 852 604 878 690 890", acv=("M318 520 C360 524 420 536 470 566", "M272 592 C320 604 380 626 432 664", "M240 668 C290 690 350 716 404 760"))
CVP = dict(cs=(690, 796), gcv=(718, 620), mar=(826, 640), acv=(380, 626), cath=(120, 612), ostium=(350, 800), balloon=(470, 825), rv=(480, 640), lv=(812, 690), ra=(226, 580))
def veins_front(cath=False):
    """The veins of the heart laid over cabgk.heart_front(): #cv-gcv (the great cardiac vein: up beside the LAD, then round the left border in the
    groove) #cv-mar (a marginal vein) #cv-acv1..3 (anterior cardiac veins: from the front of the right ventricle STRAIGHT into the right atrium)
    and, behind the heart (faint, dashed): #cv-cs (the coronary sinus, ending in the right atrium) #cv-mcv (the middle cardiac vein).
    Hidden: #cv-cath (the retrograde cannula: through the right atrial wall into the sinus, its balloon blown up; cath=True shows it from the start),
    #cv-cool (a cold wash over the left ventricle and the front of the septum) #cv-cool-rv (the same over the right ventricle, for antegrade delivery).
    Flows: #f-cv-cs (from the cannula along the sinus) #f-cv-gcv (BACKWARDS down the great vein to the apex) #f-cv-mar, #f-cv-ra1..3 (the usual
    way: from the right ventricle's wall into the right atrium), #f-an-lad #f-an-rca #f-an-cx (down the arteries: antegrade). Points: CVP."""
    import cabgk as k
    o = k.ghost(CV["cs"], 20, "cv-cs", "ven") + k.ghost(CV["mcv"], 8, "cv-mcv", "ven") + k.cor(CV["gcv"], 12, 5, "cv-gcv", "ven") + k.cor(CV["mar"], 8, 4, "cv-mar", "ven")
    for i, d in enumerate(CV["acv"]):
        x, y = d.split()[0][1:], d.split()[1]
        o += k.cor(d, 7, 3, f"cv-acv{i + 1}", "ven") + f'<circle cx="{x}" cy="{y}" r="5.5" fill="{PAL["ven"][4]}"/>' + k.flowp(f"f-cv-ra{i + 1}", "M" + " ".join(d.replace("M", "").replace("C", "").split()[6:8]) + " C" + " ".join(d.replace("M", "").replace("C", "").split()[4:6] + d.replace("M", "").replace("C", "").split()[2:4] + d.replace("M", "").replace("C", "").split()[0:2]))
    a, b = "M30 590 C110 604 170 640 214 676", "M214 676 C260 714 300 770 350 798 C400 818 450 826 500 822"; st = PAL["steel"]
    o += (f'<g id="cv-cath" opacity="{1 if cath else 0}"><path d="{a}" fill="none" stroke="{st[4]}" stroke-width="14" stroke-linecap="round"/><path d="{a}" fill="none" stroke="#F4F1EA" stroke-width="8" stroke-linecap="round"/>'
          f'<path d="{b}" fill="none" stroke="{st[4]}" stroke-width="12" stroke-linecap="round" opacity=".55"/><path d="{b}" fill="none" stroke="#F4F1EA" stroke-width="7" stroke-dasharray="16 8" opacity=".95"/>'
          f'<ellipse cx="470" cy="825" rx="24" ry="15" fill="{PAL["gold"][0]}" stroke="{PAL["gold"][3]}" stroke-width="3" opacity=".95"/></g>')
    o += '<g id="cv-cool" opacity="0">' + k.glow(796, 660, 110, 240, "#2F74D6", .62, -8) + k.glow(700, 640, 64, 210, "#2F74D6", .42, -8) + '</g>'
    o += '<g id="cv-cool-rv" opacity="0">' + k.glow(470, 640, 230, 200, "#2F74D6", .5, -28) + '</g>'
    o += k.flowp("f-cv-cs", "M500 822 C600 818 700 792 748 764 C826 712 866 620 862 548") + k.flowp("f-cv-gcv", CV["gcv"]) + k.flowp("f-cv-mar", CV["mar"])
    return o + k.flowp("f-an-lad", k.COR["lad"]) + k.flowp("f-an-rca", k.COR["rca"]) + k.flowp("f-an-cx", k.COR["cx"])

def _hf():
    import cabgk
    return cabgk.heart_front()
SHEET += [("heart_front + veins_front(cath)", lambda: _hf() + veins_front(True).replace('id="cv-cool" opacity="0"', 'id="cv-cool"'), "0 0 1000 950")]


# ---- venous drainage through one femoral cannula, and what retraction of the left atrium does to it (viewBox VB_VD) ----
VB_VD = "0 0 1000 1000"
VD = dict(svc=("M400 96 C400 170 400 250 400 336", "M400 96 C400 180 394 262 466 344"), ivc=("M400 970 C400 880 400 720 400 612", "M400 970 C400 880 394 700 466 604"),
          can="M404 1000 C404 900 404 700 408 540", scan="M760 150 C640 150 480 176 412 196 C402 176 400 158 400 140",
          f_ivc="M408 560 C406 700 404 860 404 990", f_svc="M400 100 C400 200 400 300 404 380 C408 440 408 500 408 556", f_svc2="M400 100 L400 190 C460 178 620 152 760 150", f_low="M400 960 C398 860 398 720 402 620")
VDP = dict(svc=(400, 220), ivc=(400, 800), ra=(430, 470), la=(650, 470), can=(404, 900), kink=(440, 336), scan=(600, 160), ret=(800, 330))
def venous_drain(kink=False):
    """Venous drainage on bypass through ONE long cannula passed up from the femoral vein (a diagram, not anatomy): the superior vena cava #vd-svc
    (with both innominate veins) above, the right atrium #vd-ra with the left atrium #vd-la behind it (one group, #vd-heart: move it with x), the
    inferior vena cava #vd-ivc below, and in it the cannula #vd-can with its holes in the atrium. The retractor #vd-ret (hidden) lifts the left atrium.
    To kink the veins as the heart is pulled over: to("#vd-heart", x=66) with to("#vd-svc path", attr={"d": VD["svc"][1]}) and the same for #vd-ivc.
    Hidden: #vd-svc-big (the vena cava above the kink swollen with dammed blood) #vd-scan (a second cannula, in the superior vena cava).
    Flows: #f-vd-svc (head and arms, down the vena cava, into the cannula's holes) #f-vd-low (legs, up the inferior vena cava) #f-vd-ivc (down the
    cannula to the pump) #f-vd-svc2 (down the vena cava and out through the second cannula). Points: VDP. kink=True draws the kinked state."""
    k = 1 if kink else 0; st = PAL["steel"]
    cann = lambda d, w=18: f'<path d="{d}" fill="none" stroke="{st[4]}" stroke-width="{w}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#F4F1EA" stroke-width="{w - 7}" stroke-linecap="round"/>'
    o = tube("M400 110 C380 70 330 44 262 30", 30, "ven", cap="round") + tube("M400 110 C430 70 500 44 574 30", 30, "ven", cap="round")
    o += tube(VD["svc"][k], 46, "ven", "vd-svc") + f'<g id="vd-svc-big" opacity="0">{tube("M400 96 C400 170 398 240 404 290", 70, "ven", cap="round")}{tube("M400 110 C380 70 330 44 262 30", 42, "ven", cap="round")}{tube("M400 110 C430 70 500 44 574 30", 42, "ven", cap="round")}</g>'
    o += tube(VD["ivc"][k], 50, "ven", "vd-ivc")
    o += f'<g id="vd-heart"{" transform=" + chr(34) + "translate(66 0)" + chr(34) if kink else ""}>' + vol("M560 372 C640 330 760 350 780 440 C796 520 740 590 650 590 C590 590 548 560 540 500 C534 450 540 400 560 372 Z", "atr", "vd-la", sw=3.5)
    o += vol("M400 330 C470 318 548 372 552 468 C556 560 492 622 400 614 C330 606 292 540 296 462 C300 388 340 340 400 330 Z", "ven", "vd-ra", sw=3.5) + '</g>'
    o += f'<g id="vd-can">{cann(VD["can"])}' + "".join(f'<circle cx="{406 + (3 if i % 2 else -3)}" cy="{556 + i * 22}" r="3.4" fill="{st[4]}"/>' for i in range(5)) + '</g>'
    o += f'<g id="vd-scan" opacity="0">{cann(VD["scan"], 16)}</g>'
    o += (f'<g id="vd-ret" opacity="0"><path d="M930 250 C880 280 820 320 772 372" fill="none" stroke="{st[4]}" stroke-width="20" stroke-linecap="round"/><path d="M930 250 C880 280 820 320 772 372" fill="none" stroke="{st[1]}" stroke-width="12" stroke-linecap="round"/>'
          f'<path d="M772 372 C750 400 720 430 700 470" fill="none" stroke="{st[4]}" stroke-width="30" stroke-linecap="round"/><path d="M772 372 C750 400 720 430 700 470" fill="none" stroke="{st[1]}" stroke-width="21" stroke-linecap="round"/></g>')
    return o + "".join(f'<path id="f-vd-{n}" d="{VD["f_" + n]}" fill="none" stroke="none"/>' for n in ("ivc", "svc", "svc2", "low"))
SHEET += [("venous_drain()", lambda: venous_drain(), VB_VD), ("kinked, dammed, second cannula", lambda: venous_drain(True).replace('opacity="0"', 'opacity="1"'), VB_VD)]


# ---------------------------------------------------------------- bicaval cannulation (a diagram, not anatomy)
VB_BC = "0 0 1000 1000"
BC = dict(svc="M540 40 L540 330", ivc="M540 614 L540 990",
          ra="M540 330 C610 318 688 372 692 468 C696 560 632 622 540 614 C470 606 432 540 436 462 C440 388 480 340 540 330 Z",
          la="M700 372 C780 330 900 350 920 440 C936 520 880 590 790 590 C730 590 688 560 680 500 C674 450 680 400 700 372 Z",
          hep1="M534 706 C490 728 450 764 420 816", hep2="M546 710 C590 734 620 772 640 818",
          cs="M200 330 C320 330 420 372 480 396 C530 414 544 330 542 200",
          ci=("M200 560 C320 560 420 524 484 522 C536 520 542 590 542 650 C542 668 542 684 542 700", "M200 560 C320 560 420 524 484 522 C536 520 548 610 534 690 C520 722 476 756 440 790"),
          lsvc="M940 40 L940 400 C940 560 860 640 740 630 C680 626 640 610 604 590", bridge="M940 120 C800 76 680 76 560 120",
          cl="M1000 330 C980 330 950 320 942 290 C938 260 938 230 938 200")
BCP = dict(svc=(540, 150), ivc=(540, 900), ra=(564, 470), la=(800, 470), hep=(440, 790), res=(110, 810), y=(200, 445), cs=(360, 356), ci=(360, 546), lsvc=(940, 250),
           sinus=(740, 630), tape_s=(540, 290), tape_i=(540, 652), bridge=(750, 84), cl=(960, 322))
RES = (40, 690, 140, 240)
def res_set(frac):
    """The attr that sets the level of the reservoir of bicaval(): to("#bc-resf", attr=res_set(.2))."""
    x, y, w, h = RES; return {"y": round(y + 8 + (h - 16) * (1 - frac)), "height": round((h - 16) * frac)}

def bicaval(hep=False, lsvc=False, deep=False, level=.7):
    """Venous drainage on bypass through TWO cannulas, one in each vena cava, passed through the wall of the right atrium (a diagram): the superior
    vena cava #bc-svc, the right atrium #bc-ra with the left atrium #bc-la behind it, the inferior vena cava #bc-ivc; the cannulas #bc-cs (tip up in
    the superior vena cava) and #bc-ci (tip in the inferior one), joined by a Y to the venous line #bc-line, which falls to the reservoir #bc-res
    (its level #bc-resf: res_set()). hep=True adds both hepatic veins #bc-hep under the atrium; deep=True draws the lower cannula pushed too far, into
    a hepatic vein (or morph it: to("#bc-ci path", attr={"d": BC["ci"][1]})). lsvc=True adds a persistent LEFT superior vena cava #bc-lsvc, which runs
    behind the left atrium into the coronary sinus and so into the right atrium.
    Hidden: #bc-ra-big (the right atrium distended) #bc-tape-s #bc-tape-i (tapes snugged round each vena cava) #bc-flood (blood welling up in the
    opened right atrium); with lsvc: #bc-bridge (an innominate vein that joins the two superior venae cavae) #bc-clamp-l (a clamp on the left one)
    #bc-lsvc-big (the left one swollen above a clamp) #bc-can-l (a third cannula, in the left one).
    Flows: #f-bc-svc #f-bc-ivc (each vena cava into its cannula) #f-bc-low (up the inferior vena cava only) #f-bc-hep #f-bc-line (to the reservoir)
    #f-bc-lsvc (down the left vena cava, through the coronary sinus, into the right atrium) #f-bc-lcan (into the third cannula) #f-bc-bridge (across
    the innominate vein to the right). Points: BCP. viewBox VB_BC."""
    st = PAL["steel"]; k = 1 if deep else 0
    cann = lambda d, w=18: f'<path d="{d}" fill="none" stroke="{st[4]}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#F4F1EA" stroke-width="{w - 7}" stroke-linecap="round" stroke-linejoin="round"/>'
    tape = lambda i, x, y: (f'<g id="{i}" opacity="0"><path d="M{x - 36} {y} L{x + 36} {y}" stroke="#25282D" stroke-width="10" stroke-linecap="round"/><path d="M{x + 36} {y} L{x + 104} {y - 26}" stroke="#25282D" stroke-width="5" stroke-linecap="round"/>'
                            f'<rect x="{x + 52}" y="{y - 30}" width="36" height="16" rx="5" fill="#C8CCD2" stroke="#25282D" stroke-width="3" transform="rotate(-21 {x + 70} {y - 22})"/></g>')
    o = ""
    if lsvc:
        o += tube(BC["lsvc"], 36, "ven", "bc-lsvc") + f'<g id="bc-lsvc-big" opacity="0">{tube("M940 40 L940 196", 58, "ven", cap="round")}</g><g id="bc-bridge" opacity="0">{tube(BC["bridge"], 28, "ven")}</g>'
    o += tube(BC["svc"], 46, "ven", "bc-svc") + tube(BC["ivc"], 50, "ven", "bc-ivc")
    if hep: o += '<g id="bc-hep">' + tube(BC["hep1"], 30, "ven", cap="round") + tube(BC["hep2"], 26, "ven", cap="round") + '</g>'
    o += vol(BC["la"], "atr", "bc-la", sw=3.5) + vol(BC["ra"], "ven", "bc-ra", sw=3.5)
    o += f'<g id="bc-ra-big" opacity="0" transform="translate(564 470) scale(1.17) translate(-564 -470)">{vol(BC["ra"], "ven", sw=3.5)}</g>'
    o += '<ellipse id="bc-flood" cx="566" cy="520" rx="104" ry="70" fill="#3E4A9A" opacity="0"/>'
    o += f'<g id="bc-line">{cann("M200 330 L200 560 M200 445 L110 445 L110 690", 20)}</g><g id="bc-cs">{cann(BC["cs"])}</g><g id="bc-ci">{cann(BC["ci"][k])}</g>'
    o += tape("bc-tape-s", *BCP["tape_s"]) + tape("bc-tape-i", *BCP["tape_i"])
    if lsvc:
        o += f'<g id="bc-can-l" opacity="0">{cann(BC["cl"], 16)}</g><g id="bc-clamp-l" opacity="0"><path d="M896 218 L984 218 M896 236 L984 236" stroke="{st[4]}" stroke-width="9" stroke-linecap="round"/></g>'
    x, y, w, h = RES
    o += (f'<g id="bc-res"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#FBF9F4" stroke="#8F8A80" stroke-width="4"/>'
          f'<rect id="bc-resf" x="{x + 8}" y="{res_set(level)["y"]}" width="{w - 16}" height="{res_set(level)["height"]}" rx="8" fill="#5B6EBA"/></g>')
    F = dict(svc="M540 40 L542 200 C544 330 530 414 480 396 C420 372 320 330 200 330", ivc="M540 990 L542 700 C542 684 542 668 542 650 C542 590 536 520 484 522 C420 524 320 560 200 560",
             low="M540 990 L540 730", hep="M420 816 C450 764 490 728 534 706", line="M200 445 L110 445 L110 690",
             lsvc=BC["lsvc"] + " C590 570 575 540 560 500", lcan="M940 40 L938 200 C938 230 938 260 942 290 C950 320 980 330 1000 330", bridge="M940 40 L940 120 C800 76 680 76 560 120 L542 200")
    return o + "".join(f'<path id="f-bc-{n}" d="{d}" fill="none" stroke="none"/>' for n, d in F.items())
