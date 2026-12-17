from sb import *
from atlas import *
from propk import *
from h4 import h4

RED = "#D9584A"; BLU = "#5B6EBA"
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
CVD = "M300 470 C380 520 460 540 500 540 C540 540 620 520 700 470"
cv = f'<g id="cv"><path d="{CVD}" fill="none" stroke="#8C7A46" stroke-width="16" stroke-linecap="round"/><path d="{CVD}" fill="none" stroke="#F4E9D2" stroke-width="10" stroke-linecap="round"/></g>'
mid = '<path id="h-mid" d="M484 448 L516 448 L540 530 L462 530 Z" fill="#C9B6DA"/>'
patch = ('<g id="patch" opacity="0"><path d="M500 404 L500 592" stroke="#6F6A60" stroke-width="22" stroke-linecap="round"/><path d="M500 404 L500 592" stroke="#FBF9F4" stroke-width="14" stroke-linecap="round"/>'
         f'<path d="M500 410 L500 586" {STITCH}/></g>')
core = ('<g id="hw">' + h4() + mid + cv + patch + '</g>' + fp("f-v", "M660 700 C600 660 550 590 500 560 C450 560 400 600 380 680")
        + fp("f-rlb", "M340 640 C400 590 450 562 500 558 C560 562 610 600 640 690")
        + fp("f-nr", "M330 300 C330 380 340 440 340 500 C340 580 350 640 372 690") + fp("f-nl", "M700 330 C670 400 650 480 660 560 C664 620 660 680 640 720")
        + txt(348, 366, "RA", "big") + txt(655, 366, "LA", "big") + txt(318, 650, "RV", "big") + txt(668, 670, "LV", "big"))
d1 = SVG("100 30 1160 900", core + arteriole(1090, 300, 110, 62) + txt(1090, 110, "lung artery", "big")
         + gauge("pvr", 1060, 500, 60, 270, "#C0392B", "", .18) + txt(1090, 826, "resistance", "big"))
X = lambda m: 160 + m * 61.7
d2 = SVG("100 30 860 1050", core
         + f'<rect x="{X(0):.0f}" y="962" width="{X(12) - X(0):.0f}" height="26" rx="8" fill="#E4E0D8"/>'
         + f'<rect id="win" x="{X(3):.0f}" y="962" width="{X(6) - X(3):.0f}" height="26" fill="#3E9B6E"/>'
         + f'<rect id="late" x="{X(6):.0f}" y="962" width="{X(12) - X(6):.0f}" height="26" fill="#C0392B" opacity=".75"/>'
         + f'<g id="now"><circle cx="{X(4):.0f}" cy="975" r="17" fill="#25282D" stroke="#FBF9F4" stroke-width="5"/></g>'
         + txt(X(3), 1040, "3", "big") + txt(X(6), 1040, "6", "big") + txt(X(10.4), 1040, "months", "big") + txt(X(1.2), 1040, "birth", "big"))

save(259, "A complete atrioventricular septal defect that seems to improve", "259", [
 Q("The question. A four-month-old with trisomy twenty-one has a complete atrioventricular septal defect and a duct. Asleep, her saturation is in the high eighties, and her weight gain has improved. Next step?",
   "Age 4 months, trisomy 21. Balanced **complete AVSD** and a duct, flow left to right. Saturation **high 80s asleep**. Earlier poor growth; **better weight gain** this month.", ask="The best next step?"),
 A("The answer is {reveal}D. {state}Repair the defect and ligate the duct.",
   ["Cardiac catheterization to determine operability", "Device closure of the PDA", "Pulmonary artery banding and PDA ligation", "Repair of complete AVSD and ligation of the PDA"], 3,
   "**Repair now**, and ligate the duct."),
 DIV,
 D("Better feeding is a warning",
   "{f}At first a torrent floods the lungs, and she feeds poorly. {r}Then the small lung arteries thicken and resistance rises. {s}The shunt falls, so she gains weight, {c}and in sleep blue blood begins to cross.",
   d1,
   [beat("#hw", bpm=120, scale=.985), flow("#f-pri", color=RED, r=8, count=4, dur=1.8, until="s"), flow("#f-v", color=RED, r=8, count=4, dur=1.8, until="s"),
    note("A torrent floods the lungs: poor feeding.", "f"),
    to("#lumen", "r", attr={"d": ring(1090, 300, 30)}, dur=2.0), to("#endo", "r", attr={"d": ring(1090, 300, 42)}, dur=2.0),
    to("#pvrf", "r", attr=gset(500, 270, .72), dur=2.0, note="Lung arteries thicken: resistance rises."),
    flow("#f-pri", "s", color=RED, r=6, count=1, dur=2.4), flow("#f-v", "s", color=RED, r=6, count=1, dur=2.4, note="The shunt falls: she gains weight."),
    flow("#f-rlb", "c", color=BLU, r=7, count=2, dur=2.2, note="Asleep, blue blood begins to cross.")],
   hidden=["#h-sv", "#h-sec"]),
 D("Repair before the lungs are lost",
   "{t}Repair belongs at three to six months, {d}and trisomy twenty-one damages the vessels earlier. {n}At four months she is still operable: {p}patch both defects, divide the common valve, and ligate the duct.",
   d2,
   [beat("#hw", bpm=120, scale=.985), flow("#f-pri", color=RED, r=6, count=1, dur=2.4, until="p"), flow("#f-v", color=RED, r=6, count=1, dur=2.4, until="p"),
    show("#win", "t", note="Repair belongs at three to six months."),
    to("#late", "d", attr={"x": round(X(5)), "width": round(X(12) - X(5))}, dur=1.2, note="Trisomy 21: vessels are damaged earlier."),
    show("#now", "n", pop=True, note="At four months she is still operable."),
    to("#patch", "p", opacity=1, dur=.8), hide("#cv, #h-mid, #h-pri, #h-vsd", "p", at=.4),
    flow("#f-nr", "p", color=BLU, r=7, count=3, dur=2.2, at=1.0), flow("#f-nl", "p", color=RED, r=7, count=3, dur=2.2, at=1.0, note="Patch both defects; ligate the duct.")],
   hidden=["#h-sv", "#h-sec"]),
 WN("{a}Catheterization is unnecessary while flow is left to right. {b}Closing the duct alone leaves the shunt. {c}Banding is for hearts that cannot be repaired yet.",
    [W("a", 0, "Unnecessary while flow is **left to right**."), W("b", 1, "Leaves the **large shunt**."), W("c", 2, "For hearts that **cannot yet** be repaired.")]),
 R("Take home. {a}Better growth with falling saturation means rising resistance. {b}Waiting adds risk. {answer}Repair the defect and ligate the duct.",
   [("a", "Better growth + lower saturation: **rising resistance**"), ("b", "Waiting only **adds risk**")],
   "**Repair** the AVSD and **ligate** the duct"),
])
