from sb import *
from atlas import *
from propk import *
from cpbk import *
from aok import on

BL = "#5B6EBA"
bigv = tube(BC["lsvc"], 70, "ven", "lsvc2")
sw = '<g id="sw" opacity="0">' + tube("M940 40 L940 208", 92, "ven") + '</g>'
vp = '<g id="vp" opacity="0">' + gauge("vpg", 846, 190, 44, 140, "#C0392B", "", .25) + txt(834, 250, "venous", anchor="end") + txt(834, 286, "pressure", anchor="end") + '</g>'
names = (txt(564, 462, "right atrium") + txt(800, 480, "left atrium") + txt(110, 972, "reservoir") + txt(420, 120, "right SVC")
         + lab("l-l", 600, 130, ["left SVC:", "twice the right"]) + lab("l-cs", 700, 730, ["coronary", "sinus"], BCP["sinus"]))
d1 = SVG(VB_BC, bigv + bicaval(lsvc=True) + sw + vp + names)
d2 = SVG(VB_BC, bigv + on(bicaval(lsvc=True, level=.4), "bc-tape-s", "bc-tape-i", "bc-flood") + sw + vp + names)
run = [flow("#f-bc-svc", color=BL, r=6, count=3, dur=2.4), flow("#f-bc-ivc", color=BL, r=6, count=3, dur=2.6), flow("#f-bc-line", color=BL, r=6, count=2, dur=1.2)]

save(255, "A large left caval vein with no bridging vein", "255", [
 Q("The question. An infant for atrioventricular septal defect repair has two superior caval veins. The left is twice the right, with no bridging vein. Best bypass strategy?",
   "Age 4 months, complete AVSD repair. **Bilateral SVCs**: the left drains to the coronary sinus, is **twice the size** of the right, and there is **no bridging vein**.", ask="The best bypass strategy?"),
 A("The answer is {reveal}C. {state}Cannulate all three caval veins.",
   ["Cannulate the RSVC and IVC, with cardiotomy suction drainage of the LSVC", "Cannulate the RSVC and IVC, and ligate the LSVC", "Cannulate the RSVC, the IVC and the LSVC",
    "Single venous cannula with deep hypothermic circulatory arrest"], 2,
   "**Three cannulas**: RSVC, IVC and LSVC."),
 DIV,
 D("A big vein through the back door",
   "{t}With the right superior and the inferior caval veins drained, the opened heart should be dry. {l}But the left vein, the larger one, runs into the coronary sinus {f}and floods the right atrium.",
   d1,
   [*run, to("#bc-tape-s, #bc-tape-i", "t", opacity=1, dur=.5, note="Two caval veins drained and snared."),
    pulse("#lsvc2", "l", times=2), flow("#f-bc-lsvc", "l", color=BL, r=8, count=5, dur=3.0, note="The big left vein joins the coronary sinus,"), show("#l-cs", "l", at=1.4),
    to("#bc-flood", "f", opacity=.8, dur=1.4), to("#bc-resf", "f", attr=res_set(.4), dur=2.0, note="and floods the opened right atrium.")],
   hidden=["#bc-lsvc"]),
 D("Snare it, or drain it?",
   "{b}With a bridging vein, its blood could cross to the right, and a snare would be safe. {n}Here there is none: a tie dams the left head and arm, and endangers the brain. {c}So it gets its own cannula, and the field clears.",
   d2,
   [*run, flow("#f-bc-lsvc", color=BL, r=8, count=5, dur=3.0, until="b"),
    to("#bc-bridge", "b", opacity=.6, dur=.8), to("#bc-clamp-l", "b", opacity=1, dur=.4, at=1.0), flow("#f-bc-bridge", "b", color=BL, r=6, count=3, dur=2.4, at=1.0, until="n", note="A bridging vein would make a snare safe."),
    to("#bc-bridge", "n", opacity=0, dur=.6), to("#sw", "n", opacity=1, dur=1.2, at=.5), to("#vp", "n", opacity=1, dur=.4, at=.5),
    to("#vpgf", "n", attr=gset(190, 140, .92), dur=1.6, at=.8, note="No bridge: the left head and arm are dammed."),
    to("#bc-clamp-l, #sw, #vp", "c", opacity=0, dur=.6), to("#bc-can-l", "c", opacity=1, dur=.6, at=.4), flow("#f-bc-lcan", "c", color=BL, r=7, count=4, dur=2.0, at=.8),
    to("#bc-flood", "c", opacity=0, dur=1.4, at=1.2), to("#bc-resf", "c", attr=res_set(.7), dur=2.0, at=1.2, note="A third cannula: the field clears.")],
   hidden=["#bc-lsvc", "#l-l"]),
 WN("{a}Suction cannot keep up with so large a vein. {b}Ligation causes venous hypertension. {d}Circulatory arrest is not needed for this repair.",
    [W("a", 0, "Cannot **keep up** with so large a vein."), W("b", 1, "**Venous hypertension** of the head and arm."), W("d", 3, "**Not needed** for this repair.")]),
 R("Take home. {a}A left caval vein drains through the coronary sinus. {b}Large, with no bridge: never tie it. {answer}Cannulate all three veins.",
   [("a", "Left SVC: drains through the **coronary sinus**"), ("b", "Large, no bridging vein: **never tie it**")],
   "**Cannulate** RSVC, IVC and LSVC"),
])
