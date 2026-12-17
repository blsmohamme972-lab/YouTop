from sb import *
from atlas import *
from propk import *
from h4 import h4

RED = "#D9584A"; BLU = "#5B6EBA"
HID = ["#h-sv", "#h-sec", "#h-pri", "#h-vsd"]
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
lung = '<g id="lung"><path d="M-150 150 C-70 110 40 160 60 310 C70 450 30 590 -50 650 C-140 610 -170 420 -150 150 Z" fill="#F3D9D5" stroke="#C9A39C" stroke-width="4"/></g>'
d1 = SVG("-170 30 1130 900", lung + tube("M84 940 C84 760 110 560 206 430", 58, "ven", "ivc") + h4() + tube("M-40 330 C-10 470 10 610 92 716", 32, "art", "sci", cap="round")
         + fp("f-an", "M-40 330 C-10 470 10 610 92 716 C98 640 120 520 206 432 C260 400 330 420 340 480 C346 560 352 640 380 700")
         + fp("f-pv", "M950 302 C860 312 760 330 700 360 C660 400 650 480 660 560 C664 620 660 680 640 720")
         + fp("f-sv", "M330 60 L330 300 C330 380 340 440 340 500 C340 580 350 640 372 690")
         + txt(-50, 250, "right", "big") + txt(-50, 298, "lung", "big") + txt(348, 366, "RA", "big") + txt(655, 366, "LA", "big") + txt(340, 620, "RV", "big") + txt(650, 660, "LV", "big")
         + lab("l-v", -165, 92, ["anomalous vein"], (-22, 396), frm=(-40, 106), size="big")
         + lab("l-i", 150, 846, ["inferior", "vena cava"], (95, 800), frm=(144, 830), size="big"))

def box(x, y, w, h, r=30):
    return (f"M{x + r} {y} L{x + w - r} {y} C{x + w} {y} {x + w} {y} {x + w} {y + r} L{x + w} {y + h - r} C{x + w} {y + h} {x + w} {y + h} {x + w - r} {y + h} "
            f"L{x + r} {y + h} C{x} {y + h} {x} {y + h} {x} {y + h - r} L{x} {y + r} C{x} {y} {x} {y} {x + r} {y} Z")
PA_, PV_, AO_, VC_, AN_ = ("M220 330 C220 200 280 135 350 135", "M650 135 C720 135 780 200 780 330", "M780 480 C780 600 730 670 650 670",
                           "M350 670 C270 670 220 600 220 480", "M440 196 C440 300 420 370 350 398")
d2 = SVG("0 0 1000 780", tube(PA_, 36, "ven", "t-pa") + tube(PV_, 36, "art", "t-pv") + tube(AO_, 36, "art", "t-ao") + tube(VC_, 36, "ven", "t-vc") + tube(AN_, 26, "art", "t-an")
         + vol(box(340, 60, 320, 150), "lung", "lungs") + txt(500, 150, "lungs", "big")
         + '<g id="body">' + vol(box(340, 600, 320, 140), "tis") + txt(500, 685, "body", "big") + '</g>'
         + '<g id="rhs"><g id="rhb">' + vol(box(100, 310, 240, 180), "ven") + txt(220, 392, "right", "big") + txt(220, 442, "heart", "big") + '</g></g>'
         + '<g id="lhb">' + vol(box(660, 310, 240, 180), "art") + txt(780, 392, "left", "big") + txt(780, 442, "heart", "big") + '</g>'
         + '<g id="gp">' + gauge("gpg", 60, 30, 46, 150, BLU, "", .28) + txt(83, 216, "lung") + txt(83, 250, "pressure") + '</g>'
         + fp("f-pa", PA_) + fp("f-pvb", PV_) + fp("f-ao", AO_) + fp("f-vc", VC_) + fp("f-anb", AN_))

save(253, "A pulmonary vein that drains to the wrong side", "253", [
 Q("The question. A ten-year-old tires easily. Valves and septa are normal, but imaging shows a pulmonary vein draining to a systemic vein. The most common result?",
   "Age 10, tires easily. Normal valves and septa. CT and angiogram: **a pulmonary vein drains to a systemic vein** (partial anomalous pulmonary venous return).", ask="The physiologic abnormality it most commonly causes?"),
 A("The answer is {reveal}D. {state}Right ventricular volume overload.",
   ["Cyanosis", "Low cardiac output", "Pulmonary artery hypertension", "Right ventricular volume overload"], 3,
   "**Volume overload** of the right ventricle."),
 DIV,
 D("A vein that returns to the wrong side",
   "{n}Pulmonary veins should carry red blood to the left atrium. {v}Here one vein from the right lung drains into the inferior vena cava. {r}Its oxygenated blood returns to the right atrium and goes to the lungs again: a left-to-right shunt.",
   d1,
   [flow("#f-pv", color=RED, r=7, count=3, dur=2.6), flow("#f-sv", color=BLU, r=7, count=3, dur=2.6),
    pulse("#pvs", "n", times=2, note="Pulmonary veins belong to the left atrium."),
    show("#sci", "v"), show("#l-v", "v", at=.3), pulse("#sci", "v", times=2, at=.5, note="One vein drains to the inferior vena cava."), show("#l-i", "v", at=1.2),
    flow("#f-an", "r", color=RED, r=8, count=4, dur=3.4, note="Red blood goes back to the right heart.")],
   hidden=HID),
 D("The right heart pumps it twice",
   "{l}The right heart and lungs carry the body's flow plus the shunt, {d}so the right atrium and ventricle dilate. {b}Blood sent to the body stays fully red, and its flow is kept. {p}The lungs accept the extra flow at low pressure for decades.",
   d2,
   [beat("#rhb", bpm=80, scale=.96), beat("#lhb", bpm=80, scale=.96),
    flow("#f-pa", color=BLU, r=7, count=2, dur=1.6), flow("#f-pvb", color=RED, r=7, count=2, dur=1.6), flow("#f-ao", color=RED, r=7, count=2, dur=1.6), flow("#f-vc", color=BLU, r=7, count=2, dur=1.6),
    show("#t-an", "l"), flow("#f-anb", "l", color=RED, r=7, count=3, dur=1.6, at=.3), flow("#f-pa", "l", color=RED, r=7, count=2, dur=1.6, at=.9, note="Right heart and lungs carry the extra flow."),
    to("#rhs", "d", scale=1.22, svgOrigin="220 400", dur=1.6, note="The right atrium and ventricle dilate."),
    pulse("#t-ao", "b", times=2), pulse("#body", "b", times=1, at=.7, note="The body still gets red blood, in full."),
    pulse("#gp", "p", times=2, note="The lungs accept it at low pressure.")]),
 WN("{a}No cyanosis: the shunted blood is already oxygenated. {b}Systemic output is preserved. {c}Pulmonary hypertension is uncommon and late.",
    [W("a", 0, "The shunted blood is **already red**."), W("b", 1, "Systemic output is **kept**."), W("c", 2, "**Uncommon**, and late.")]),
 R("Take home. {a}An anomalous pulmonary vein is a left-to-right shunt. {b}The right heart pumps that blood twice. {answer}Right ventricular volume overload.",
   [("a", "Anomalous pulmonary vein: a **left-to-right shunt**"), ("b", "The right heart pumps that blood **twice**")],
   "**Right ventricular volume overload**"),
])
