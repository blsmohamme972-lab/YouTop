from sb import *
from atlas import *
from propk import *
from cpbk import *
from aok import on

BL = "#5B6EBA"
names = (txt(564, 462, "right atrium") + txt(800, 480, "left atrium") + txt(110, 972, "reservoir") + lab("l-svc", 230, 130, ["superior", "vena cava"], (516, 150))
         + lab("l-ivc", 640, 920, ["inferior", "vena cava"], (568, 930)) + lab("l-h", 230, 900, "hepatic vein", (424, 812)))
vac = txt(200, 740, "vacuum 100", anchor="start", ident="t-v1") + txt(200, 740, "vacuum 150", anchor="start", ident="t-v2")
d1 = SVG(VB_BC, bicaval(hep=True) + names + vac)
d2 = SVG(VB_BC, on(bicaval(hep=True, deep=True, level=.1), "bc-ra-big") + names + vac)

save(66, "A full atrium and an empty reservoir", "66", [
 Q("The question. On bypass with bicaval cannulation, the right atrium is distended and the venous reservoir is not filling, despite a vacuum of one hundred. The best next step?",
   "Mitral replacement, **bicaval cannulation**. On bypass the **right atrium is distended**; the venous **reservoir is not filling** despite a vacuum of 100 mmHg.", ask="The best next step?"),
 A("The answer is {reveal}B. {state}Adjust the position of the inferior vena cava cannula.",
   ["Add 500 cc of volume to the pump", "Adjust the inferior vena cava cannula position", "Decrease the negative pressure to 50 mmHg", "Increase the negative pressure to 150 mmHg"], 1,
   "**Adjust the inferior vena cava cannula**."),
 DIV,
 D("Blood that cannot reach the cannula",
   "{n}Each cannula should drain its vena cava into the reservoir. {p}Pushed too far, the lower one slips into a hepatic vein, {b}and blood from the lower body dams back: the atrium distends and the reservoir runs empty.",
   d1,
   [flow("#f-bc-svc", color=BL, r=6, count=3, dur=2.4), flow("#f-bc-ivc", color=BL, r=6, count=3, dur=2.6, until="p"), flow("#f-bc-line", color=BL, r=6, count=2, dur=1.2, until="b"),
    note("Each cannula drains its vena cava.", "n"),
    to("#bc-ci path", "p", attr={"d": BC["ci"][1]}, dur=1.4, note="Pushed too far: into a hepatic vein."), show("#l-h", "p", at=.8),
    flow("#f-bc-low", "b", color=BL, r=6, count=3, dur=3.2), to("#bc-ra-big", "b", opacity=1, dur=1.4), to("#bc-resf", "b", attr=res_set(.1), dur=2.2, note="The atrium fills; the reservoir empties.")],
   hidden=["#t-v2"]),
 D("Not more suction: a better position",
   "{v}More suction cannot clear an obstruction: it only risks haemolysis and air. {a}Draw the cannula back into the vena cava, {f}and the atrium empties as the reservoir fills.",
   d2,
   [flow("#f-bc-svc", color=BL, r=6, count=3, dur=2.4), flow("#f-bc-low", color=BL, r=6, count=3, dur=3.2, until="a"),
    hide("#t-v1", "v"), show("#t-v2", "v", at=.2), pulse("#t-v2", "v", times=2, at=.5, note="More suction: haemolysis and air, no flow."),
    to("#bc-ci path", "a", attr={"d": BC["ci"][0]}, dur=1.4, note="Draw the cannula back into the vena cava."),
    flow("#f-bc-ivc", "f", color=BL, r=6, count=3, dur=2.6), flow("#f-bc-line", "f", color=BL, r=6, count=2, dur=1.2), to("#bc-ra-big", "f", opacity=0, dur=1.4),
    to("#bc-resf", "f", attr=res_set(.7), dur=2.2, note="The atrium empties; the reservoir fills.")]),
 WN("{a}Added volume cannot reach a reservoir that is not draining. {c}Less vacuum {d}or more vacuum leaves the obstruction in place.",
    [W("a", 0, "The reservoir is **not draining**."), W("c", 2, "The obstruction **stays**."), W("d", 3, "The obstruction stays; **haemolysis**, air.")]),
 R("Take home. {a}A full heart with an empty reservoir means obstruction, not weak suction. {b}Check the cannula first. {answer}Adjust the inferior vena cava cannula.",
   [("a", "Full heart, empty reservoir: **obstruction**"), ("b", "**Check the cannula** first")],
   "**Adjust the IVC cannula**"),
])
