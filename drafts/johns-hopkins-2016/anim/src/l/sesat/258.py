from sb import *
from atlas import *
from propk import *

RED = "#D9584A"; MIXC = "#8E5C80"
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
d1 = SVG("0 40 1000 880", coarct().replace(cut(616, 606, 30, -44, "mix"), '<g id="dcut">' + cut(616, 606, 30, -44, "mix") + '</g>')
         + f'<path id="sut" d="M700 460 L788 476" {STITCH} style="stroke-width:5"/>'
         + fp("f-pre", "M300 900 C290 640 300 400 420 300 C520 230 660 250 710 340 C728 372 740 420 746 470") + fp("f-post", "M748 480 C750 600 742 740 740 900")
         + fp("f-du", "M616 606 C650 574 690 540 722 516 C744 600 742 740 740 900") + fp("f-full", AO_ARCH)
         + txt(540, 70, "head and arms") + lab("l-lv", 20, 730, ["from the", "left", "ventricle"], (258, 800), frm=(196, 790))
         + lab("l-co", 440, 440, ["coarctation"], (700, 480), frm=(654, 430)) + lab("l-du", 430, 720, ["duct"], (650, 574), frm=(510, 706)) + lab("l-leg", 800, 800, ["to the", "lower body"]))
VA, VB_, VC_ = "M450 600 L512 600 L512 626 L450 626 Z", "M452 660 L514 660 L514 686 L452 686 Z", "M464 754 L524 754 L524 778 L464 778 Z"
VBS = "M472 668 L494 668 L494 676 L472 676 Z"
hole = lambda i, d: f'<path id="{i}" d="{d}" fill="#C9B6DA" stroke="#8C3B30" stroke-width="3"/>'
band = ('<g id="pab" opacity="0"><path d="M470 306 L536 356" stroke="#6F6A60" stroke-width="22" stroke-linecap="round"/>'
        '<path d="M470 306 L536 356" stroke="#FBF9F4" stroke-width="14" stroke-linecap="round"/></g>')
d2 = SVG("100 40 820 920", '<g id="hw">' + heart() + hole("vh-a", VA) + hole("vh-b", VB_) + hole("vh-c", VC_) + band + '</g>'
         + fp("f-va", "M620 640 C570 630 520 616 456 612 C436 560 452 470 468 404 C480 350 516 308 566 270")
         + fp("f-vb", "M620 690 C570 688 520 678 458 673 C436 610 450 480 468 404 C480 350 516 308 566 270")
         + fp("f-ao", "M640 700 C610 600 590 530 566 476 C530 430 470 390 436 330 C420 250 500 150 612 160 C700 176 746 280 742 390")
         + lab("l-lv", 800, 700, ["LV"], (672, 700)) + lab("l-rv", 130, 770, ["RV"], (340, 700), frm=(180, 758)))

save(258, "Coarctation with several muscular septal defects", "258", [
 Q("The question. A three-week-old in shock has severe coarctation, several large muscular septal defects and a weak left ventricle. After resuscitation, the next step?",
   "Age 3 weeks, 3.5 kg, cardiogenic shock. **Severe coarctation**, several large **muscular VSDs** (anterior and apical), depressed left ventricular function. Now resuscitated.", ask="The most appropriate next step?"),
 A("The answer is {reveal}C. {state}Coarctation repair and a pulmonary artery band.",
   ["Balloon angioplasty with device closure of VSDs", "Coarctation repair and closure of VSDs", "Coarctation repair and pulmonary artery band", "Transcatheter coarctation stent"], 2,
   "**Repair the coarctation** and **band** the pulmonary artery."),
 DIV,
 D("First, relieve the left ventricle",
   "{c}The left ventricle pumps against a wall. {s}When the duct closes, the lower body loses its supply: shock. {p}Prostaglandin reopens the duct. {r}Then the narrowing is resected through a left thoracotomy, without bypass.",
   d1,
   [flow("#f-pre", color=RED, r=8, count=4, dur=2.4, until="r"), flow("#f-post", color=RED, r=4, count=1, dur=2.4, until="s"), flow("#f-du", color=MIXC, r=6, count=2, dur=2.0, until="s"),
    pulse("#co", "c", times=2, note="The left ventricle pumps against a wall."),
    to("#dcut", "s", opacity=.2, dur=1.2), to("#duct", "s", opacity=.2, dur=1.2, note="The duct closes: the lower body starves."),
    to("#duct, #dcut", "p", opacity=1, dur=.8), flow("#f-du", "p", color=MIXC, r=7, count=3, dur=2.0, until="r", note="Prostaglandin reopens the duct."),
    hide("#co", "r"), to("#duct, #dcut", "r", opacity=0, dur=.5), hide("#l-co, #l-du", "r"), show("#sut", "r", at=.3),
    flow("#f-full", "r", color=RED, r=8, count=5, dur=3.0, at=.4, note="Resected by left thoracotomy, no bypass.")]),
 D("Then protect the lungs",
   "{v}The septal holes still flood the lungs. {w}Closing them in a small, weak heart needs a long bypass run. {b}A band round the pulmonary trunk limits the flow instead. {l}Later, many muscular defects shrink or close.",
   d2,
   [beat("#hw", bpm=110, scale=.985), flow("#f-ao", color=RED, r=7, count=2, dur=2.6),
    flow("#f-va", color=RED, r=7, count=3, dur=2.2, until="b"), flow("#f-vb", color=RED, r=7, count=3, dur=2.4, until="b"),
    pulse("#vh-a, #vh-b, #vh-c", "v", times=2, note="Several muscular defects flood the lungs."),
    note("Closing them all: a long bypass run.", "w"),
    to("#pab", "b", opacity=1, dur=.6), pulse("#pab", "b", times=2, at=.6), flow("#f-vb", "b", color=RED, r=5, count=1, dur=2.6, at=.4, note="A band limits the flow to the lungs."),
    to("#vh-a, #vh-c", "l", opacity=0, dur=1.4), to("#vh-b", "l", attr={"d": VBS}, dur=1.4, note="Later, many shrink or close.")]),
 WN("{a}Balloon angioplasty in a neonate often recurs. {d}Stents and devices are too large. {b}Closing the defects now is the risky part.",
    [W("a", 0, "Neonatal coarctation **recurs**; devices too large."), W("d", 3, "**Too large** for a 3.5 kg neonate."), W("b", 1, "A **long bypass** run in a weak heart.")]),
 R("Take home. {a}Relieve the left ventricle without bypass. {b}Limit lung flow; the defects wait. {answer}Coarctation repair and pulmonary artery band.",
   [("a", "Relieve the left ventricle **without bypass**"), ("b", "Limit lung flow; the muscular defects **wait**")],
   "**Coarctation repair** and **pulmonary artery band**"),
])
