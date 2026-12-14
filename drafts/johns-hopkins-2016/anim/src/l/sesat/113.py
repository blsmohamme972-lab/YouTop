from sb import *
from atlas import *
from propk import *

DRK = "#B8322A"
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
def row(i, y, s):
    return (f'<g id="{i}"><rect x="50" y="{y - 40}" width="52" height="52" rx="11" fill="{PAPER}" stroke="{LINE}" stroke-width="4"/>'
            f'<path d="M61 {y - 14} L73 {y - 1} L93 {y - 29}" fill="none" stroke="{GOOD}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>' + txt(122, y, s, "big", anchor="start") + '</g>')
rows = row("rowA", 170, "heparin reversed") + row("rowB", 260, "platelets given") + row("rowC", 350, "labs corrected") + row("rowD", 440, "no surgical bleeder") + row("rowE", 530, "topical agents tried")
field = cel("M670 150 C750 130 860 130 940 150 L940 420 C860 440 750 440 670 420 Z", "muscle", "field", hatch=True)
d1 = SVG("0 90 960 600", rows + field + '<ellipse id="pool" cx="805" cy="640" rx="110" ry="20" fill="#9E2A22"/>'
         + fp("f-oa", "M725 400 L725 632") + fp("f-ob", "M805 410 L805 636") + fp("f-oc", "M885 400 L885 630"))
wallp = lambda x0, x1, y0, y1: f"M{x0} {y0} L{x1} {y0} L{x1} {y1} L{x0} {y1} Z"
stud = lambda x, y: f'<rect x="{x}" y="{y}" width="18" height="20" rx="3" fill="#E0A526" stroke="#8C6510" stroke-width="2.5"/>'
plt = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="26" ry="16" fill="#F3E3A8" stroke="#A8935F" stroke-width="3"/>'
sev = lambda x, y: f'<circle cx="{x}" cy="{y}" r="16" fill="#4F6FD0" stroke="#27407F" stroke-width="3"/>'
def star(x, y, r=22):
    k = r * .3
    return (f'<path d="M{x} {y - r} L{x + k:.0f} {y - k:.0f} L{x + r} {y} L{x + k:.0f} {y + k:.0f} L{x} {y + r} L{x - k:.0f} {y + k:.0f} L{x - r} {y} L{x - k:.0f} {y - k:.0f} Z" '
            'fill="#F4C542" stroke="#8C6510" stroke-width="2.5"/>')
G0, G1 = 350, 610
d2 = SVG("0 40 960 640",
         '<rect x="30" y="110" width="900" height="220" fill="#F5D3CC"/>' + cel(wallp(30, 930, 70, 110), "tissue") + cel(wallp(30, G0, 330, 420), "tissue") + cel(wallp(G1, 930, 330, 420), "tissue")
         + '<g id="tfs">' + "".join(stud(G0 - 9, y) + stud(G1 - 9, y) for y in (338, 365, 392)) + '</g>'
         + '<ellipse id="pool" cx="480" cy="640" rx="130" ry="20" fill="#9E2A22"/>'
         + '<g id="plts">' + "".join(plt(*p) for p in ((400, 352), (452, 370), (508, 350), (560, 372), (426, 396), (482, 404), (536, 398), (480, 334))) + '</g>'
         + '<g id="fsev" transform="translate(-230 -120)">' + "".join(sev(*p) for p in ((G0 + 22, 346), (G0 + 22, 386), (G1 - 22, 346), (G1 - 22, 386), (480, 318))) + '</g>'
         + '<g id="thr">' + "".join(star(*p) for p in ((424, 318), (540, 316), (392, 424), (572, 426), (482, 440))) + '</g>'
         + f'<path id="fib" d="M{G0 + 6} 340 L{G1 - 6} 384 M{G0 + 6} 380 L{G1 - 6} 344 M{G0 + 10} 412 L{G1 - 10} 398 M390 334 L570 414 M570 334 L390 414" fill="none" stroke="#6B4A2A" stroke-width="6" stroke-linecap="round"/>'
         + txt(60, 160, "factor VIIa", "big", anchor="start", ident="t-sv") + txt(890, 160, "blood", anchor="end")
         + lab("l-tf", 50, 520, ["tissue factor", "at the wound"], (G0 - 2, 404), frm=(284, 508))
         + '<g id="gft">' + tube("M690 490 L920 490", 70, "graft") + '</g>' + '<ellipse id="clot" cx="805" cy="490" rx="46" ry="22" fill="#7A1E19" stroke="#4E0F0B" stroke-width="3"/>'
         + '<g id="t-cl">' + txt(805, 574, "a graft can") + txt(805, 612, "clot too") + '</g>' + txt(805, 666, "low dose", "big", ident="t-low")
         + fp("f-lk", "M150 220 C300 220 440 250 480 330 L480 430 L480 630"))

save(113, "Bleeding that will not stop", "113", [
 Q("The question. After arch replacement under circulatory arrest, a patient bleeds diffusely. Heparin is reversed, platelets and clotting factors are corrected, there is no surgical bleeding, and topical agents have failed. The next step?",
   "After root, ascending and arch replacement with circulatory arrest: **diffuse bleeding**. Heparin reversed, platelets given, labs corrected, **no surgical bleeding**, topical agents failed.", ask="The best next step?"),
 A("The answer is {reveal}A. {state}Low-dose recombinant activated factor seven.",
   ["Administer low-dose recombinant activated factor VII", "Return to cardiopulmonary bypass and warm the patient to 38 °C", "Transfuse cryoprecipitate", "Transfuse fresh frozen plasma"], 0,
   "**Low-dose recombinant factor VIIa**."),
 DIV,
 D("Everything standard has been done",
   "{h}Heparin has been reversed, {p}platelets given, {l}the laboratory values corrected, {s}no surgical bleeder found, {t}and topical agents tried. {o}And the field still oozes.",
   d1,
   [flow("#f-oa", color=DRK, r=7, count=2, dur=1.8), flow("#f-ob", color=DRK, r=7, count=2, dur=2.1), flow("#f-oc", color=DRK, r=7, count=2, dur=1.6),
    show("#rowA", "h", note="Heparin reversed,"), show("#rowB", "p", note="platelets given,"), show("#rowC", "l", note="laboratory values corrected,"),
    show("#rowD", "s", note="no surgical bleeder,"), show("#rowE", "t", note="topical agents tried."),
    to("#pool", "o", scaleX=1.3, scaleY=1.3, svgOrigin="805 640", dur=1.6, note="And the field still oozes.")]),
 D("A burst of thrombin",
   "{f}Activated factor seven binds tissue factor at the wound, {b}and sets off a burst of thrombin on the platelets. {c}Fibrin forms, and the oozing stops. {r}But it can clot vessels and grafts too, so the dose is kept low.",
   d2,
   [flow("#f-lk", color=DRK, r=8, count=4, dur=2.4, until="c"),
    show("#fsev", "f"), show("#t-sv", "f"), to("#fsev", "f", x=0, y=0, dur=1.6, at=.3), show("#l-tf", "f", at=1.6, note="VIIa binds tissue factor at the wound,"),
    show("#thr", "b"), pulse("#thr", "b", times=3, at=.2, note="a burst of thrombin on the platelets."),
    drw("#fib", "c", dur=1.6), to("#plts", "c", scale=.94, svgOrigin="480 366", dur=1.2, note="Fibrin forms, and the oozing stops."),
    show("#gft", "r"), show("#clot", "r", at=.6), show("#t-cl", "r", at=.6), show("#t-low", "r", at=1.6, note="It can clot grafts too: keep the dose low.")]),
 WN("{c}More cryoprecipitate {d}or plasma adds nothing once the values are corrected. {b}Going back on bypass to rewarm means more heparin, and more bleeding.",
    [W("c", 2, "Values are **already corrected**."), W("d", 3, "Adds **nothing** more."), W("b", 1, "More heparin: **more bleeding**.")]),
 R("Take home. {a}Refractory non-surgical bleeding, with everything corrected: {b}a rescue drug, at a low dose. {answer}Recombinant activated factor seven.",
   [("a", "Refractory **non-surgical** bleeding"), ("b", "A rescue drug, at a **low dose**")],
   "**Low-dose recombinant factor VIIa**"),
])
