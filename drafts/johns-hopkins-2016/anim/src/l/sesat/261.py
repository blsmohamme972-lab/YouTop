from sb import *
from atlas import *
from propk import *
from h4 import h4

RED = "#D9584A"; BLU = "#5B6EBA"; MIXF = "#E4BCD0"
HID = ["#h-sv", "#h-sec", "#h-pri", "#h-vsd"]
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
CSP = "M860 40 L860 250 C860 340 830 400 760 414 C680 428 580 426 468 424"
TAIL = " C400 430 350 470 340 540 C340 600 350 650 372 690"
RVB = "M188 496 L466 496 L483 818 C376 778 234 658 188 496 Z"
svg = SVG("100 30 980 900", '<g id="hw">' + h4() + tube(CSP, 44, "ven", "lsvc") + '<g id="mouth">' + cut(468, 424, 44, 0, "ven") + '</g>'
          + '<ellipse id="unroof" cx="650" cy="406" rx="60" ry="13" fill="#2C3670"/></g>'
          + fp("f-n", CSP + TAIL)
          + fp("f-u", "M860 40 L860 250 C860 340 830 400 760 414 C720 420 680 416 656 402 C640 370 670 350 690 380 C700 440 692 520 680 600 C670 660 660 700 640 730")
          + fp("f-m", "M620 320 C600 360 610 390 640 404 C600 424 540 426 468 424" + TAIL)
          + fp("f-pv", "M950 302 C900 306 880 312 800 324 C740 334 700 340 690 380 C700 440 692 520 680 600 C670 660 660 700 640 730")
          + fp("f-sv", "M330 60 L330 300 C330 380 340 440 340 500 C340 580 350 640 372 690")
          + txt(330, 330, "RA", "big") + txt(650, 312, "LA", "big") + txt(330, 620, "RV", "big") + txt(650, 660, "LV", "big")
          + lab("l-ls", 560, 100, ["left superior", "caval vein"], (838, 124), frm=(812, 112)) + lab("l-cs", 890, 560, ["coronary", "sinus"], (772, 418))
          + '<g id="sat">' + txt(210, 806, "saturation") + txt(210, 858, "91%", "big") + '</g>')

save(261, "A well child with a saturation of ninety-one", "261", [
 Q("The question. A four-year-old, well and awaiting tonsillectomy, has a saturation of ninety-one percent and mild cardiomegaly. The most likely defect?",
   "Age 4, routine tonsillectomy. Arterial saturation **91%**. Chest film: only **mild cardiomegaly**.", ask="The most likely defect?"),
 A("The answer is {reveal}A. {state}A coronary sinus defect with a left superior caval vein.",
   ["Coronary sinus atrial septal defect with left superior caval vein", "Inferior sinus venosus defect with partial anomalous pulmonary venous return",
    "Primum atrial septal defect with left atrioventricular valve regurgitation", "Secundum atrial septal defect with pulmonary valve stenosis"], 0,
   "An **unroofed coronary sinus** with a left SVC."),
 DIV,
 D("The left caval vein's normal route",
   "{v}A persistent left superior caval vein normally runs behind the left atrium into the coronary sinus, {r}and so reaches the right atrium: no shunt.",
   svg,
   [beat("#hw", bpm=90, scale=.985), flow("#f-sv", color=BLU, r=7, count=2, dur=2.6), flow("#f-pv", color=RED, r=7, count=2, dur=2.6),
    show("#l-ls", "v"), pulse("#lsvc", "v", times=2), flow("#f-n", "v", color=BLU, r=7, count=3, dur=3.4, at=.6, note="A left caval vein joins the coronary sinus,"), show("#l-cs", "v", at=1.4),
    pulse("#mouth", "r", times=2, note="and reaches the right atrium: no shunt.")],
   hidden=HID + ["#unroof", "#sat"]),
 D("A sinus without a roof",
   "{u}If the wall between the sinus and the left atrium is missing, blue caval blood spills into the left atrium: {c}mild cyanosis. {m}Through the mouth of the sinus, left atrial blood also crosses to the right atrium: {h}a little volume load, and mild cardiomegaly.",
   svg,
   [beat("#hw", bpm=90, scale=.985), flow("#f-sv", color=BLU, r=7, count=2, dur=2.6), flow("#f-pv", color=RED, r=7, count=2, dur=2.6),
    show("#unroof", "u"), pulse("#unroof", "u", times=2, at=.3), flow("#f-u", "u", color=BLU, r=7, count=3, dur=3.6, at=.4, note="No roof: blue blood enters the left atrium."),
    to("#la, #lv", "c", fill=MIXF, dur=1.2), show("#sat", "c", at=.5, note="Mild cyanosis: saturation 91%."),
    pulse("#mouth", "m", times=2), flow("#f-m", "m", color=RED, r=7, count=3, dur=3.0, at=.4, note="Through the sinus mouth: left to right."),
    to("#rv", "h", attr={"d": RVB}, dur=1.4, note="A small volume load: mild cardiomegaly.")],
   hidden=HID),
 WN("{b}A sinus venosus defect, {c}a primum defect, {d}and a secundum defect with mild pulmonary stenosis all shunt left to right: the saturation stays normal.",
    [W("b", 1, "Shunts **left to right**: saturation normal."), W("c", 2, "Shunts **left to right**: saturation normal."), W("d", 3, "Shunts **left to right**: saturation normal.")]),
 R("Take home. {a}Mild cyanosis in a well child means a small right-to-left shunt. {b}A left caval vein entering the left atrium explains it. {answer}An unroofed coronary sinus.",
   [("a", "Mild cyanosis, well child: a small **right-to-left** shunt"), ("b", "A left caval vein enters the **left atrium**")],
   "**Unroofed coronary sinus** with a left SVC"),
])
