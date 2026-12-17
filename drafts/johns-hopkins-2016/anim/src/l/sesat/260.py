from sb import *
from atlas import *
from propk import *
from h4 import h4, RV

RED = "#D9584A"; BLU = "#5B6EBA"; MIXF = "#D2A8C4"
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
RVT = "M240 496 L452 496 L464 764 C384 730 278 632 240 496 Z"
def pic(ill):
    h = h4()
    if ill: h = h.replace(f'd="{RV}"', f'd="{RVT}"')
    o = '<g id="hw">' + h + gauge("gra", 226, 290, 34, 130, BLU, "", .82 if ill else .35) + gauge("gla", 746, 290, 34, 130, RED, "", .55) + '</g>'
    o += fp("f-rlb", "M300 330 C380 340 440 356 500 356 C580 356 640 380 660 440 C664 520 664 620 644 720") + fp("f-pv", "M950 302 C860 312 760 330 700 350 C690 420 690 500 680 600 C670 660 660 700 640 730")
    o += txt(370, 306, "RA", "big") + txt(630, 306, "LA", "big") + txt(340, 610, "RV", "big") + txt(650, 660, "LV", "big")
    o += '<g id="sat">' + txt(215, 850, "sat 88%", "big") + '</g>'
    return o
d1 = SVG("100 30 860 900", pic(False))
bars = (gauge("gs", 1000, 260, 64, 420, RED, "", .9) + gauge("gr", 1104, 260, 64, 420, BLU, "", .02) + txt(1032, 240, "110", "big") + '<g id="n-r">' + txt(1136, 240, "40", "big") + '</g>'
        + txt(1032, 736, "aorta", "big") + txt(1136, 736, "RV", "big") + txt(1084, 126, "systolic", "big") + txt(1084, 174, "pressure", "big"))
d2 = SVG("100 30 1100 900", pic(True) + bars)
HID = ["#h-sv", "#h-pri", "#h-vsd"]

save(260, "Cyanosis with an atrial septal defect and a normal pulmonary pressure", "260", [
 Q("The question. A cyanosed woman of twenty-five has a secundum atrial septal defect, right ventricular hypertrophy, and a tricuspid jet of only thirty-five. Her lungs are clear. The mechanism?",
   "Age 25, cyanosis, saturation **88%**. Echo: **secundum ASD**, right ventricular hypertrophy, tricuspid regurgitant jet **35 mmHg**. Clear lung fields.", ask="The most likely mechanism of the cyanosis?"),
 A("The answer is {reveal}D. {state}Reduced right ventricular compliance.",
   ["Elevated pulmonary vascular resistance", "Pulmonary arteriovenous malformations", "Pulmonary venous desaturation", "Reduced right ventricular compliance"], 3,
   "A **stiff right ventricle**: reduced compliance."),
 DIV,
 D("Blood takes the easier ventricle",
   "{n}Across an atrial defect, blood flows toward the ventricle that fills more easily: normally the thin right one. {h}Here the right ventricle is thick and stiff. {r}Its filling pressure exceeds the left, so blue blood crosses over, {c}and she turns blue.",
   d1,
   [beat("#hw", bpm=70, scale=.985), flow("#f-lr", color=RED, r=7, count=3, dur=2.4, until="h"),
    note("Normally: left to right, into a thin RV.", "n"),
    to("#rv", "h", attr={"d": RVT}, dur=1.6, note="The right ventricle is thick and stiff."),
    to("#graf", "r", attr=gset(290, 130, .82), dur=1.2), flow("#f-rlb", "r", color=BLU, r=7, count=3, dur=2.6, at=.6, note="Its filling pressure exceeds the left."),
    to("#la, #lv", "c", fill=MIXF, dur=1.2), show("#sat", "c", at=.6, note="Blue blood reaches the body: cyanosis.")],
   hidden=HID),
 D("Not Eisenmenger",
   "{j}The jet of thirty-five puts the right ventricular pressure far below systemic, {e}so pulmonary resistance is not the cause. {l}And clear lungs return red blood: no malformations, no venous desaturation.",
   d2,
   [beat("#hw", bpm=70, scale=.985), to("#la, #lv", fill=MIXF, dur=.01), flow("#f-rlb", color=BLU, r=7, count=3, dur=2.6),
    to("#grf", "j", attr=gset(260, 420, .34), dur=1.4), show("#n-r", "j", at=.8, note="Jet of 35: right ventricle about 40."),
    pulse("#gsf", "e", times=1), note("Far below systemic: not Eisenmenger.", "e"),
    pulse("#pvs", "l", times=2), flow("#f-pv", "l", color=RED, r=7, count=3, dur=2.4, note="Clear lungs return fully red blood.")],
   hidden=HID),
 WN("{a}High resistance would bring near-systemic pressure. {b}Arteriovenous malformations and {c}desaturated pulmonary veins are lung diseases.",
    [W("a", 0, "Would bring **near-systemic** pressure."), W("b", 1, "A **lung** disease: the fields are clear."), W("c", 2, "A **lung** disease: the fields are clear.")]),
 R("Take home. {a}Atrial shunts follow ventricular compliance. {b}A stiff right ventricle sends blue blood left. {answer}Reduced right ventricular compliance.",
   [("a", "Atrial shunts follow **ventricular compliance**"), ("b", "A stiff right ventricle sends **blue blood left**")],
   "**Reduced** right ventricular **compliance**"),
])
