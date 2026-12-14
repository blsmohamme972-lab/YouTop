from sb import *
from atlas import *
from propk import *

RED = "#D9584A"; GY, GH = 170, 300
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
HR = "M330 80 C230 80 170 160 170 250 C170 340 240 400 330 400 C400 400 440 350 440 250 C440 150 400 80 330 80 Z"
HL = "M630 80 C730 80 790 160 790 250 C790 340 720 400 630 400 C560 400 520 350 520 250 C520 150 560 80 630 80 Z"
gy = lambda ds: "".join(f'<path d="{d}" fill="none" stroke="#B5645A" stroke-width="3" stroke-linecap="round" opacity=".6"/>' for d in ds)
gyri = gy(["M220 180 C260 160 290 200 330 176", "M210 270 C250 250 290 290 340 262", "M250 340 C290 320 330 356 380 330", "M330 110 C360 130 380 110 400 140",
           "M740 180 C700 160 670 200 630 176", "M750 270 C710 250 670 290 620 262", "M710 340 C670 320 630 356 580 330", "M630 110 C600 130 580 110 560 140"])
cath = lambda i, a, b: (f'<g id="{i}"><path d="M{a[0]} {a[1]} L{b[0]} {b[1]}" stroke="#2F6FA8" stroke-width="7" stroke-linecap="round" fill="none"/>'
                        f'<circle cx="{b[0]}" cy="{b[1]}" r="11" fill="#DCEBFA" stroke="#2F6FA8" stroke-width="4"/></g>')
def pic(lf, rf, lcol):
    o = vol(HR, "atr", "hemR") + vol(HL, "atr", "hemL") + gyri + f'<path id="iscL" d="{HL}" fill="#7F8CA8" opacity="0"/>'
    o += tube("M400 760 C400 640 396 560 396 480 C396 430 370 390 340 350", 28, "art", "carR") + tube("M560 760 C560 640 564 560 564 480 C564 430 590 390 620 350", 28, "art", "carL")
    o += tube("M396 470 L458 470", 14, "art", "comR") + tube("M502 470 L564 470", 14, "art", "comL") + tube("M452 470 L508 470", 14, "art", "comM")
    o += cath("canR", (290, 738), (398, 690)) + cath("canL", (670, 738), (562, 690))
    o += txt(300, 262, "R", "big") + txt(660, 262, "L", "big")
    o += gauge("gR", 50, GY, 60, GH, GOOD, "", rf) + txt(80, GY + GH + 52, "right", "big") + txt(80, GY - 22, "rSO2")
    o += gauge("gL", 850, GY, 60, GH, lcol, "", lf) + txt(880, GY + GH + 52, "left", "big") + txt(880, GY - 22, "rSO2")
    o += lab("l-cw", 300, 816, "circle of Willis", (480, 474), frm=(480, 774), size="big")
    o += fp("f-r", "M400 700 C400 620 396 560 396 480 C396 430 370 390 340 350 C320 320 300 280 290 230")
    o += fp("f-x", "M396 520 L396 470 L564 470 C564 430 590 390 620 350 C640 320 660 280 670 230")
    o += fp("f-l", "M560 700 C560 620 564 560 564 480 C564 430 590 390 620 350 C640 320 660 280 670 230")
    return SVG("0 60 960 780", o)
d1, d2 = pic(.76, .74, GOOD), pic(.48, .68, "#C0483A")

save(110, "One-sided fall in cerebral saturation", "110", [
 Q("The question. During arch replacement with unilateral antegrade cerebral perfusion, the left-sided cerebral saturation falls to forty-eight percent, while the right holds. Flow and pressure are adequate. The next step?",
   "Arch replacement, **unilateral** antegrade cerebral perfusion. Left saturation **76 to 48%**; right 74 to 68%. Flow 850 mL/min, right radial mean 80 mmHg.", ask="The next step?"),
 A("The answer is {reveal}D. {state}Add a second cannula, in the left common carotid artery.",
   ["Decrease the temperature of the cerebral perfusion", "Increase antegrade cerebral flow rate to 1000 mL/min", "Initiate retrograde cerebral perfusion",
    "Insert an additional antegrade cannula in the left common carotid artery"], 3,
   "**A second cannula**, in the left common carotid."),
 DIV,
 D("One side feeds both, if the circle is whole",
   "{r}Blood enters on the right, and reaches the right hemisphere directly. {w}The left hemisphere is fed only across the circle of Willis. {g}If the circle has a gap, the left side starves: {s}its saturation falls while the right holds.",
   d1,
   [flow("#f-r", color=RED, r=6, count=3, dur=2.0), flow("#f-x", color=RED, r=6, count=3, dur=2.6, until="g"),
    pulse("#canR", "r", times=2, note="Blood enters on the right only."),
    show("#l-cw", "w", note="Left side: fed across the circle of Willis."),
    hide("#comM", "g"), to("#iscL", "g", opacity=.6, dur=1.6, at=.4, note="A gap in the circle: the left side starves."),
    to("#gLf", "s", attr=gset(GY, GH, .48), fill="#C0483A", dur=1.6), to("#gRf", "s", attr=gset(GY, GH, .68), dur=1.6, note="Left saturation falls; the right holds.")],
   hidden=["#canL"]),
 D("Make it bilateral",
   "{c}A second cannula goes straight into the left common carotid artery. {f}Now each hemisphere has its own supply, {u}and the left saturation recovers.",
   d2,
   [to("#iscL", opacity=.6, dur=.01), flow("#f-r", color=RED, r=6, count=3, dur=2.0),
    show("#canL", "c", note="A second cannula: the left common carotid."),
    flow("#f-l", "f", color=RED, r=6, count=3, dur=2.0, note="Each hemisphere has its own supply."),
    to("#iscL", "u", opacity=0, dur=1.6), to("#gLf", "u", attr=gset(GY, GH, .74), fill=GOOD, dur=1.6, note="The left saturation recovers.")],
   hidden=["#comM"]),
 WN("{b}More flow {a}or a colder perfusate cannot cross a circle that has a gap. {c}Retrograde perfusion is less reliable.",
    [W("b", 1, "Cannot cross a **gap in the circle**."), W("a", 0, "Cold does not **deliver blood**."), W("c", 2, "**Less reliable** than antegrade flow.")]),
 R("Take home. {a}One-sided fall in saturation on unilateral perfusion: an incomplete circle of Willis. {b}Perfuse both sides. {answer}Cannulate the left common carotid artery.",
   [("a", "One-sided desaturation: **incomplete circle of Willis**"), ("b", "Make the perfusion **bilateral**")],
   "**Cannulate the left common carotid**"),
])
