from sb import *
from atlas import *
from propk import *
from cpbk import *
from aok import on

BL = "#5B6EBA"; GY, GH = 660, 250
names = lambda dx=0: txt(424 + dx, 440, "right atrium", ident="t-ra") + txt(664 + dx, 474, "left atrium", ident="t-la")
cvp = lambda f: gauge("cvp", 850, GY, 60, GH, BL, "", f) + txt(880, 592, "venous") + txt(880, 630, "pressure") + txt(880, 962, "20 mmHg", ident="t20")
labs = lab("l-svc", 60, 240, ["superior", "vena cava"], (376, 250)) + lab("l-ivc", 60, 740, ["inferior", "vena cava"], (374, 750))
d1 = SVG(VB_VD, venous_drain() + names() + cvp(.3) + labs + lab("l-can", 520, 880, ["cannula from", "the femoral vein"], (416, 880)))
d2 = SVG(VB_VD, on(venous_drain(True), "vd-ret", "vd-svc-big") + names(66) + cvp(.92) + labs + lab("l-sc", 700, 110, ["second", "cannula"], VDP["scan"]))

save(59, "Poor venous drainage on femoral bypass", "59", [
 Q("The question. On femoral bypass for a redo mitral operation, retracting the left atrium cuts the venous drainage: the venous pressure reaches twenty. The best next step?",
   "Redo mitral replacement on **femoral arterial and venous cannulation**. On **retracting the left atrium**: flow cannot be kept, **CVP 20 mmHg**, right heart distended.", ask="The best next step?"),
 A("The answer is {reveal}A. {state}Add a cannula in the superior vena cava.",
   ["Add an additional cannula in the superior vena cava", "Pull the femoral venous cannula back into the right atrium", "Switch to ascending aortic cannulation",
    "Upsize the venous cannula to a larger size"], 0,
   "**Add a cannula in the superior vena cava**."),
 DIV,
 D("One cannula, and a kink",
   "{c}One long femoral cannula drains both venae cavae through the right atrium. {r}Retracting the left atrium pulls the heart over and kinks them. {s}Blood from the head and arms is dammed: the vena cava swells and the pressure climbs.",
   d1,
   [flow("#f-vd-svc", color=BL, r=7, count=3, dur=2.6, until="r"), flow("#f-vd-low", color=BL, r=7, count=3, dur=2.6), flow("#f-vd-ivc", color=BL, r=6, count=3, dur=2.2),
    show("#l-can", "c", note="One long cannula drains both venae cavae."),
    show("#vd-ret", "r"), to("#vd-heart, #t-ra, #t-la", "r", x=66, dur=1.4, at=.3), to("#vd-svc path", "r", attr={"d": VD["svc"][1]}, dur=1.4, at=.3),
    to("#vd-ivc path", "r", attr={"d": VD["ivc"][1]}, dur=1.4, at=.3, note="Retraction pulls the heart over: a kink."),
    to("#vd-svc-big", "s", opacity=1, dur=1.4), to("#cvpf", "s", attr=gset(GY, GH, .92), dur=1.6), show("#t20", "s", at=1.2, note="Head and arm blood is dammed above it.")]),
 D("Drain the upper body directly",
   "{s}A second cannula, placed directly in the superior vena cava, {d}drains the upper body above the kink. {p}The pressure falls, the heart empties, and full flow returns.",
   d2,
   [flow("#f-vd-low", color=BL, r=7, count=3, dur=2.6), flow("#f-vd-ivc", color=BL, r=6, count=3, dur=2.2),
    show("#vd-scan", "s", note="A second cannula, in the vena cava."), show("#l-sc", "s", at=.5),
    flow("#f-vd-svc2", "d", color=BL, r=7, count=3, dur=2.4, note="It drains the upper body above the kink."),
    to("#vd-svc-big", "p", opacity=0, dur=1.4), to("#cvpf", "p", attr=gset(GY, GH, .3), dur=1.6), hide("#t20", "p", note="The pressure falls; full flow returns.")]),
 WN("{b}Pulling the cannula back leaves the blood above the kink trapped. {c}Moving the arterial cannula does nothing for venous drainage. {d}A larger cannula meets the same kink.",
    [W("b", 1, "Blood above the kink stays **trapped**."), W("c", 2, "Nothing to do with **venous** drainage."), W("d", 3, "Meets the **same kink**.")]),
 R("Take home. {a}Drainage falls when the heart is retracted: {b}the upper body is not draining. {answer}Add a superior vena cava cannula.",
   [("a", "Drainage falls on **retraction**"), ("b", "The **upper body** is not draining")],
   "**Add an SVC cannula**"),
])
