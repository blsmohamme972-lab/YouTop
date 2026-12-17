from sb import *
from atlas import *
from propk import *
import atlas as AT

RN, LN = "M777 392 C756 438 750 460 750 480 C750 500 762 522 789 568", "M682 416 C704 448 714 464 714 480 C714 496 708 512 691 544"
OL, PG, RED, DOT = PAL["art"][3], "#F3F0EA", "#D9584A", "#8E2419"
COLA, COLB = "M676 140 C860 140 950 380 910 560 C890 650 850 700 786 716", "M670 178 C820 190 880 400 850 540 C836 610 810 640 786 652"
PRE = "M300 900 C290 640 300 400 420 300 C520 230 660 250 710 340"
GY, GH = 500, 280
def arch():
    o = DEFS + '<g id="colls">' + tube(COLA, 13, "art") + tube(COLB, 11, "art") + '</g>'
    o += tube("M430 262 L410 110 M540 236 L540 90 M650 262 L676 116", 40, "art", "neck") + AT.cut(410, 110, 40, 82) + AT.cut(540, 90, 40, 90) + AT.cut(676, 116, 40, 100)
    o += tube(AT.AO_ARCH, 92, "art", "ao")
    o += f'<g id="biteR"><path d="M799 392 L{RN[1:]} L799 568 Z" fill="{PG}"/><path d="{RN}" fill="none" stroke="{OL}" stroke-width="4"/></g>'
    o += f'<g id="biteL"><path d="M679 416 L{LN[1:]} L679 544 Z" fill="{PG}"/><path d="{LN}" fill="none" stroke="{OL}" stroke-width="4"/></g>'
    return o + "".join(f'<path id="{i}" d="{d}" fill="none" stroke="none"/>' for i, d in (("f-pre", PRE), ("f-all", AT.AO_ARCH), ("f-ca", COLA), ("f-cb", COLB)))
def gg(a, b):
    return ('<g id="gauges">' + gauge("gu", 400, GY, 54, GH, RED, "", a) + gauge("gl", 520, GY, 54, GH, RED, "", b) + txt(427, GY + GH + 46, "arms") + txt(547, GY + GH + 46, "legs") + '</g>')
def mesh(x0, y0, x1, y1, w, n=10):
    a, b = [], []
    for k in range(n + 1):
        f = k / n; x = x0 + (x1 - x0) * f; y = y0 + (y1 - y0) * f; s = (w / 2 - 4) * (1 if k % 2 else -1); a.append(f"{x + s:.0f} {y:.0f}"); b.append(f"{x - s:.0f} {y:.0f}")
    return "".join(f'<path d="M{" L".join(p)}" fill="none" stroke="#5F6670" stroke-width="5" stroke-linejoin="round"/>' for p in (a, b))
labs = lab("l-co", 430, 440, "coarctation", (708, 478), frm=(628, 432)) + lab("l-cl", 800, 96, "collaterals", (849, 236), frm=(862, 108))
cath = ('<g id="cath" opacity="0"><path d="M740 900 C740 760 741 640 737 372" fill="none" stroke="#4E545B" stroke-width="5" stroke-linecap="round"/>'
        '<ellipse id="balloon" cx="737" cy="480" rx="14" ry="98" fill="#9DB7E8" stroke="#5563B8" stroke-width="3"/></g>')
VBX = "-60 40 1080 900"
d1 = SVG(VBX, arch() + gg(.65, .65) + labs)
d2 = SVG(VBX, arch() + cath + '<g id="stent" opacity="0">' + mesh(730, 386, 740, 574, 84) + '</g>' + gg(.92, .4) + labs)
OR, OLF, OB = "792 480", "684 480", "737 480"

save(83, "A discrete coarctation in an adult", "83", [
 Q("The question. A man of twenty-three has hypertension, leg claudication and a discrete coarctation at the isthmus: gradient forty, with rib notching and collaterals. The best treatment?",
   "Age 23: hypertension, leg claudication. **Discrete coarctation** at the isthmus, mean gradient **40 mmHg**, rib notching, collaterals.", ask="The best treatment?"),
 A("The answer is {reveal}D. {state}A transcatheter stent across the coarctation.",
   ["Optimal antihypertensive medical management", "Surgical resection of the coarctation segment with end-to-end reconstruction",
    "Transcatheter intravascular balloon angioplasty of the coarctation segment", "Transcatheter intravascular stent placement of the coarctation segment"], 3,
   "**A transcatheter stent** across the coarctation."),
 DIV,
 D("A shelf in the aorta",
   "{n}A tight shelf narrows the aorta just beyond the left subclavian artery. {g}Pressure is high in the arms and low in the legs. {c}Blood reaches the legs through enlarged collaterals, which notch the ribs.",
   d1,
   [flow("#f-pre", color=DOT, r=8, count=3, dur=2.6),
    show("#l-co", "n"), pulse("#biteR, #biteL", "n", times=2, note="A tight shelf beyond the left subclavian."),
    show("#gauges", "g"), to("#guf", "g", attr=gset(GY, GH, .92), dur=1.2, at=.3), to("#glf", "g", attr=gset(GY, GH, .4), dur=1.2, at=.3, note="Arms high, legs low: gradient 40 mmHg."),
    show("#colls", "c"), show("#l-cl", "c"), flow("#f-ca", "c", color=DOT, r=5, count=3, dur=2.8), flow("#f-cb", "c", color=DOT, r=5, count=3, dur=2.4, note="Collaterals feed the legs; ribs notch.")]),
 D("A balloon recoils; a stent holds",
   "{b}A balloon alone stretches the narrowing, {r}but in an adult the wall recoils, and may tear. {s}A stent is expanded across the segment {h}and holds it open. {e}The gradient falls, with no thoracotomy.",
   d2,
   [flow("#f-pre", color=DOT, r=8, count=3, dur=2.6, until="e"), flow("#f-ca", color=DOT, r=5, count=3, dur=2.8, until="e"),
    show("#cath", "b"), to("#balloon", "b", scaleX=2.9, svgOrigin=OB, dur=.9, at=.5), to("#biteR", "b", scaleX=.25, svgOrigin=OR, dur=.9, at=.5),
    to("#biteL", "b", scaleX=.25, svgOrigin=OLF, dur=.9, at=.5, note="A balloon stretches the narrowing,"),
    to("#balloon", "r", scaleX=1, svgOrigin=OB, dur=.6), to("#biteR", "r", scaleX=.8, svgOrigin=OR, dur=.9, at=.2), to("#biteL", "r", scaleX=.8, svgOrigin=OLF, dur=.9, at=.2, note="but an adult wall recoils, or tears."),
    to("#balloon", "s", scaleX=2.9, svgOrigin=OB, dur=.9), to("#biteR", "s", scaleX=.02, opacity=0, svgOrigin=OR, dur=.9), to("#biteL", "s", scaleX=.02, opacity=0, svgOrigin=OLF, dur=.9),
    show("#stent", "s", at=.6, note="A stent is expanded across the segment."),
    to("#balloon", "h", scaleX=1, svgOrigin=OB, dur=.4), hide("#cath", "h", at=.5, note="It holds the aorta open."),
    to("#guf", "e", attr=gset(GY, GH, .7), dur=1.4), to("#glf", "e", attr=gset(GY, GH, .66), dur=1.4), flow("#f-all", "e", color=DOT, r=8, count=4, dur=3.2, note="The gradient falls, with no thoracotomy.")]),
 WN("{a}Drugs alone leave the obstruction in place. {c}Balloon angioplasty alone brings recoil, restenosis and wall injury. {b}Resection is the classic operation in children; in adults the stent comes first.",
    [W("a", 0, "Leaves the **obstruction**."), W("c", 2, "Recoil, **restenosis**, wall injury."), W("b", 1, "Classic in **children**; more invasive here.")]),
 R("Take home. {a}A discrete coarctation in an adult: {b}a stent holds better than a balloon. {answer}Transcatheter stent placement.",
   [("a", "Adult, **discrete** coarctation, real gradient"), ("b", "A stent **holds**; a balloon recoils")],
   "**Transcatheter stent placement**"),
])
