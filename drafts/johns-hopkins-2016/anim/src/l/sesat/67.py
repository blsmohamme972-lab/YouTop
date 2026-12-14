from sb import *
from atlas import *
from propk import *
from cpbk import *
from aok import on

BL = "#5B6EBA"
names = (txt(564, 462, "right atrium") + txt(800, 480, "left atrium") + txt(110, 972, "reservoir") + lab("l-l", 690, 190, ["left superior", "vena cava"], (920, 210))
         + lab("l-cs", 700, 730, ["coronary", "sinus"], BCP["sinus"]))
d1 = SVG(VB_BC, bicaval(lsvc=True) + names)
d2 = SVG(VB_BC, on(bicaval(lsvc=True, level=.4), "bc-tape-s", "bc-tape-i", "bc-flood") + names)
run = [flow("#f-bc-svc", color=BL, r=6, count=3, dur=2.4), flow("#f-bc-ivc", color=BL, r=6, count=3, dur=2.6), flow("#f-bc-line", color=BL, r=6, count=2, dur=1.2)]

save(67, "A left superior vena cava on bypass", "67", [
 Q("The question. On bicaval bypass, drainage is poor and the right heart stays distended. A left superior vena cava is found, with no innominate vein. The best next step?",
   "Mitral and tricuspid repair on **bicaval bypass**: poor drainage, distended right heart. A **left superior vena cava** is found, with **no innominate vein**.", ask="The best next step?"),
 A("The answer is {reveal}A. {state}Cannulate the left superior vena cava.",
   ["Cannulate the left SVC", "Clamp the left SVC", "Continue the case with a sucker in the right atrium", "Release the tapes and perform mitral repair only via left atriotomy"], 0,
   "**Cannulate the left superior vena cava**."),
 DIV,
 D("A vein that enters by the back door",
   "{t}With both venae cavae taped, the opened right atrium should stay dry. {l}But a left superior vena cava runs behind the heart into the coronary sinus, {f}and keeps pouring blood into it.",
   d1,
   [*run, to("#bc-tape-s, #bc-tape-i", "t", opacity=1, dur=.5, note="Both venae cavae are taped."),
    show("#l-l", "l"), pulse("#bc-lsvc", "l", times=2), flow("#f-bc-lsvc", "l", color=BL, r=6, count=4, dur=3.0, note="A left vena cava, to the coronary sinus."), show("#l-cs", "l", at=1.6),
    to("#bc-flood", "f", opacity=.8, dur=1.4), to("#bc-resf", "f", attr=res_set(.4), dur=2.0, note="Its blood floods the opened atrium.")]),
 D("Clamp it, or drain it?",
   "{b}With an innominate vein to carry its blood across, it could simply be clamped. {n}He has none: a clamp would dam the blood in the head and arm. {c}So it gets its own cannula.",
   d2,
   [*run, flow("#f-bc-lsvc", color=BL, r=6, count=4, dur=3.0, until="b"),
    to("#bc-bridge", "b", opacity=.6, dur=.8), to("#bc-clamp-l", "b", opacity=1, dur=.4, at=1.0), flow("#f-bc-bridge", "b", color=BL, r=6, count=3, dur=2.4, at=1.0, until="n", note="With a bridging vein: clamp it safely."),
    to("#bc-bridge", "n", opacity=0, dur=.6), to("#bc-lsvc-big", "n", opacity=1, dur=1.2, at=.5, note="No bridge: a clamp dams the head and arm."),
    to("#bc-clamp-l, #bc-lsvc-big", "c", opacity=0, dur=.6), to("#bc-can-l", "c", opacity=1, dur=.6, at=.4), flow("#f-bc-lcan", "c", color=BL, r=6, count=3, dur=2.0, at=.8),
    to("#bc-flood", "c", opacity=0, dur=1.4, at=1.2), to("#bc-resf", "c", attr=res_set(.7), dur=2.0, at=1.2, note="Its own cannula: the field clears.")]),
 WN("{b}Clamping without a bridging vein causes venous hypertension in the head and arm. {c}A sucker cannot keep up with the flow. {d}Giving up the tricuspid repair is unnecessary.",
    [W("b", 1, "No bridge: **venous hypertension**."), W("c", 2, "Cannot **keep up** with the flow."), W("d", 3, "**Unnecessary**: the vein can be drained.")]),
 R("Take home. {a}A left superior vena cava drains through the coronary sinus. {b}No bridging vein: do not clamp. {answer}Cannulate it.",
   [("a", "Left SVC: drains through the **coronary sinus**"), ("b", "No bridging vein: **do not clamp**")],
   "**Cannulate the left SVC**"),
])
